# 2 Shared encodings

## 2.1 Strings
`str` = u32 byte length + bytes, no terminator. An empty string is `00 00 00 00`. The bytes are **UTF-8** and
the length counts bytes, not characters (`MRK_Ü` = 6 bytes). Confirmed for track, marker, comment, file and clip
names with 2- and 3-byte sequences (`Ä` = `c3 84`, `€` = `e2 82 ac`). Names are stored as typed: Pro Tools
keeps a trailing space.

## 2.2 Time
- **Samples:** positions count samples from the **session start** (sample 0 = session start, whatever its
  timecode, see 3.2). Clip and marker positions are u64, automation positions u32.
- **Ticks:** **960000 ticks per quarter note** (Pro Tools displays 960 per quarter, 1 displayed tick = 1000).
  Used for tick-based tracks, MIDI and the tempo / meter / key maps.
- **`ZERO_TICKS` = 0xe8d4a51000** (10^12) is tick 0. Tick positions are stored as `ZERO_TICKS + ticks`.
- **Tick flag:** in u64 positions that may be either samples or ticks (placements, MIDI events, markers), a
  tick value has the top byte **`0x40`**:
  `00 40 1a d5 e8 00 00 40` = 0x400000e8d51a4000 -> strip 0x40 -> 0xe8d51a4000 - ZERO_TICKS = 7680000 = bar 3
  in 4/4. The tempo, meter and key maps store ticks without the flag.
- Converting ticks to samples requires the tempo map (4.1).
- **Two timebase enums.** Whether something runs on samples or ticks is stored with two different encodings:
  parameter records use `00` samples, `01` ticks (2.5, 10.3); track settings (`2015`, 8.4) and lanes (`1052`,
  7.1) use `01` samples, `02` ticks. Map the byte by the block it comes from.

## 2.3 References
- **UID reference** (`ref`): `2a 00 00 00` + 8-byte ID. Tracks, playlists, audio files, buses and folders
  have one. The audio file record `1001` uses a short form, `2a` + 8-byte ID (5.1). UIDs survive saves and edits of other objects. Use them to link objects.
  A UID is u32 milliseconds since Pro Tools was launched + a u32 counter (E.3); the value itself means nothing to a
  reader. Any 8 bytes that are unique in the session should do for a new UID (*inferred*: Pro Tools opened a
  session whose track and playlist UIDs were made up).
- **List positions:** many links are a 0-based index into a list: placement -> clip (`262a`), -> fade (`2630`),
  clip -> audio file (`1004`), clip -> clip gain (`2637`), group member -> track. Some index **visible track
  order** rather than a UID (group members 9.8, track markers 12.3); map them through the track list.
- **Object IDs:** u32 values from a counter that keeps increasing across saves (e.g. ten consecutive IDs in
  `261b` +0x20..+0x47). They are renumbered on save; ignore them.
- `ff ff ff ff` (or `ff ff` in u16 fields) = no reference.

## 2.4 Variable-width integers
Clip and fade records store some numbers with a per-field byte width (from ptformat). A header byte gives the
widths in its nibbles, then the values follow as little-endian integers of exactly that many bytes. **A width of 0
means the value is 0** and takes no bytes. The layouts are in 6.1 (clips) and 7.4 (fades).

## 2.5 Parameter record
Every automatable value (volume, mute, each panner parameter, send level, plugin parameters, VCA fader) is
stored in one record that holds the **static value** and the **automation breakpoints** together. If a
parameter is not automated, the breakpoint count is 0 and the static value is the setting.

Block `260a` (2-byte values) or `260b` (4-byte values, plugin parameters):

| offset | type | field |
|---|---|---|
| +0x06 | u32 | inner length = `0x14 + (4 + w) * n` |
| +0x0a | u8 | timebase: `00` samples, `01` ticks (not the track enum, 2.2) |
| +0x0c | u32 | `1 + n` |
| +0x10 | u16 | value width *w*: 2 (`260a`) or 4 (`260b`) |
| +0x12 | u16 | *n* = number of breakpoints |
| +0x14 | u64 | time origin: 0 for samples, `ZERO_TICKS` for ticks |
| +0x1c | i*w* | static value |
| +0x1c+*w* | | *n* x { u32 position, i*w* value } |
| | u16 | `00 00` |

Positions are u32 offsets from the time origin, in samples or ticks. Tick positions overflow after about 1118
bars of 4/4 (*inferred* from the field width).

Clip gain (6.4) uses the same record from +0x0a on, with f32 values.

**Reading rules**
- **A missing record means "default".** A fresh send or panner has presence flags `00` and no `260a`
  children. Pro Tools writes all of them on the first edit (2.7).
- **The static value does not follow the automation.** After the first breakpoint is drawn, the static value
  keeps the old fader position. Wherever breakpoints exist, use them.
- **Don't read the "current value" copies** (`1029`, `2514`, see 9.2) for values. They reflect the playhead,
  VCA offsets and mode overrides, and can be stale.

## 2.6 Value units
| unit | used for |
|---|---|
| i16 / i32 **0.1 dB**, -1440 = -inf | volume, trim, send level, LFE level, VCA fader |
| **f32 dB** | clip gain, clip gain line |
| i16 **-100 .. +100** | pan positions (L .. R, rear .. front), percentages 0..100 |
| i32 **normalised**: value = (v + 2^30) / 2^31, so -2^30 = 0.0, 0 = 0.5, 2^30-1 = 1.0 | plugin parameters, HEAT drive / tone |
| f64 **normalised** 0..1 | clip effects parameters |
| u8 0..127 | MIDI volume / pan, MIDI note data |
| f64 BPM | tempo |

## 2.7 Defaults and presence
- A record that is missing holds its default value (sends, panner parameters, the LFE level).
- The panner `260c` +0x02 has 14 presence flags, one per parameter record.
- An empty insert slot is a placeholder block `2625` (9.7).
- Colour index `-2` = no colour (2.8).

## 2.8 Colour palette
Tracks and clips use one palette index (i16). The palette is 3 rows x 23 columns; **index = 24 x row + column**
(both 1-based, row stride 24): row 1 = 25..47, row 2 = 49..71, row 3 = 73..95. `-2` = none, `-1` = none / track
colour (*inferred*, seen on clips). RGB values as Pro Tools displays them at default brightness (taken from a
screenshot, may be off by a few units):
```
row 1  2c00fb 5600fb 8700fb be00fb bd00bf bc0087 bc0054 bb000d bc1e0d bc520e bd8811 bfc414
       88c411 57c510 2ec50f 1cc50e 1ec554 20c387 23c2c0 27c0fc 2183fb 1c4afb 1900fb
row 2  1e00a2 3700a2 5500a2 7400a3 7c0088 7b0066 7a0046 7a000b 7a120b 7a310c 7b510d 887f10
       667f0e 487f0d 2d7f0c 187f0c 157f33 167f51 1a8b7e 1d8ca3 1969a3 1646a2 1423a2
row 3  14005f 21005f 31005f 41005f 4b0057 470042 470031 47000b 470c0b 471c0b 472c0c 574d0f
       424a0c 324a0c 234a0c 154b0b 0f4a1d 0f4a2c 14594c 16595f 14475f 13355f 11225f
```
Markers use their own RGB colour (12.2).

## Test vectors
`mx_vol_m6`, `mx_vol_inf` (static volume), `au_vol_1pt`, `au_vol_2pt` (breakpoints), `au_vol_ticks` (tick
origin), `au_plugin` (`260b`), `mx_send_pan` (record written on first edit), `tr_color`, `cl_colour`,
`cl_colour_2` (palette); `tr_utf8`, `mk_utf8`, `af_utf8` (UTF-8 strings).
