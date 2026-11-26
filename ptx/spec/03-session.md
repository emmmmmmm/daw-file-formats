# 3 Session

## 3.1 Audio format
| field | location | encoding |
|---|---|---|
| sample rate | `1028` +0x04 | u32 Hz (44100, 48000, 96000) |
| float / interleaved / bit depth | `2519` trailer (8.1) | u8 `01` = 32-bit float, u8 interleaved (`01`), u8 bit depth (0x18 = 24, 0x20 = 32) |
| (copy) | `1028` +0x6f | the same 3 bytes (in the 119-byte form of `1028`; older 33-byte forms differ) |
| (copy) | `204b` +0x06 | u8 bit depth, u32 sample rate; session name `str` at +0x30; also the bounce folder path (E.2); the text `Interleaved` is added for interleaved sessions |
| (copy) | `2028` trailer | f64 sample rate, last 8 bytes of the tempo map (4.1) |

The session file name and folder are also in `2067`, after the Session Info strings (3.5). They are absolute
paths; don't rely on them.

## 3.2 Timecode and session start
`204d` holds the settings twice: a **legacy** half (rates folded to <= 30 fps, probably for older versions)
and a **full** half. Read the full half.

| offset | type | field |
|---|---|---|
| +0x02 | u32 | timecode rate, legacy enum |
| +0x0b | u32 | session start in frames at the legacy rate |
| +0x13 | u32 | feet+frames rate: 0 = 23.976, 1 = 24, 2 = 25 |
| +0x17 | u32 | timecode 2 rate, legacy enum |
| +0x1b | str | session length limit at the legacy rate |
| L+0x00 | u32 | **timecode rate**, full enum (L = end of the legacy length string) |
| L+0x04 | u32 | **session start in frames** at the full rate |
| L+0x08 | u32 | **timecode 2 rate**, full enum |
| L+0x0c | str | **session length limit** |

With the default 11-byte limit string, L = 0x2a.

**Full enum** (all 19 entries of the dialog):

| value | rate | value | rate | value | rate |
|---|---|---|---|---|---|
| 1 | 24 | 10 | 50 | 16 | 48 |
| 2 | 25 | 11 | 59.94 | 17 | 100 |
| 3 | 29.97 | 12 | 59.94 drop | 18 | 119.88 |
| 5 | 29.97 drop | 13 | 60 | 19 | 119.88 drop |
| 7 | 30 | 14 | 60 drop | 20 | 120 |
| 8 | 30 drop | 15 | 47.952 | 21 | 120 drop |
| 9 | 23.976 | | | | |

Values 0, 4 and 6 never occur. The legacy enum uses the same values for the base rates. Higher rates are folded by 2 or 4 with drop-frame
kept: 47.952 -> 9, 48 -> 1, 50 / 100 -> 2, 59.94 / 119.88 -> 3, the drop variants -> 5, 60 / 120 -> 7, their drop
variants -> 8.

**Session start** is a frame count at the full rate (00:00:10:00 at 50 fps = 500). For drop-frame rates it is
the real frame count, not the label (01:00:00;00 at 29.97 drop = 107892). It is **only a timecode label** for
sample 0: positions in the session never include it. A converter keeps positions as they are and stores the
start as metadata (start time in seconds = frames / fps, with fps = 30000/1001 for 29.97 etc.).

**Length limit** is text, e.g. `24:00:00:00`, `;` before the frames for drop-frame rates, 3 frame digits above
99 fps. Pro Tools doesn't always re-render it after a rate change, so parse it leniently.

## 3.3 Pull-up / pull-down and pan depth
| field | location | encoding |
|---|---|---|
| audio pull, 0.1 % part | `1028` +0x08 | u8: 0 none, 1 up (x1.001), 2 down (/1.001) |
| audio pull, 4 % part | `1028` +0x68 | u8: 0 none, 1 up (x25/24), 2 down (x24/25) |
| (derived) | `2023` +0x40 | u16 = sample rate / 4 x pull factor (truncated: 4 % down = 11520, 0.1 % up = 12011 at 48 kHz); derived, ignore |
| pan depth | `1028` +0x6e | u8: 1 = -2.5 dB, 2 = -3.0 dB (default), 3 = -4.5 dB, 4 = -6.0 dB |

## 3.4 Edit mode and grid (optional)
| field | location | encoding |
|---|---|---|
| edit mode | `2024` +0x02 | u8: 1 Slip, 3 Grid; 0 Shuffle, 2 Spot *inferred* (menu order) |
| grid value | `1040/103d` +0x06 | f64 ticks (240000 = 1/16); +0x0e f64 half of it |
| grid note value | `1040/103d` +0x16 | u8 (5 = 1/16, 4 = 1/8) |
| swing / strength | `1040/103d` +0x22 / +0x32 | u8 % |
| (flags) | `1040/103d` +0x02 | u16, `0005` -> `0445` when swing and strength were set (enable flags? *inferred*) |

The same `103d` record holds the quantize settings of MIDI Real-Time Properties (11.4). The edit mode has copies
in `2056` +0x13.

## 3.5 Session Info fields
`2067` +0x14 u32 = 10, then 10 `str`: the 5 field **labels** (default `Info #1` ... `Info #5`, can be renamed),
then the 5 **values** (empty = length 0). Renaming a label changes only that string. The rest of `2067` is the
session path and the save history (Appendix B, E).

## 3.6 Not in the session
Delay compensation on/off, the video sync offset and most Options-menu toggles are preferences, not session
data. About 8 bytes in `2025`, `2058` and `2024` (+0x04, +0x07) do follow some Options toggles; which byte is which
toggle is not known, and none matter for conversion. A key `sessionMetadataBase64` (Title, Composer) exists but is always empty (`AQAAAAAAAAA=`).

## Test vectors
`s_48k_24`, `s_441k_24`, `s_441k_24_il`, `s_96k_24` (format); `s_fps_25`,
`s_tc_a`...`s_tc_h`, `s_start_01h`, `s_start_10s`, `s_tc_drop_start`, `s_length_limit`, `s_tc_feetFrames`
(timecode); `s_pullup`, `s_pullup_b`, `s_pullup_c`, `s_pandepth`, `s_pandepth_25`, `s_pandepth_45`;
`ui_editmode`, `ui_options`; `s_info`, `s_info_label`; `s_delaycomp_off`, `vd_syncoffset` (not stored).
More timecode rates: `s_fps_2997df`, `s_tc_b`, `s_tc_c`, `s_tc_d`, `s_tc_e`, `s_tc_f`, `s_tc_g`, `s_tc_timecode2`.
