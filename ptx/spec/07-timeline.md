# 7 Timeline

## 7.1 Playlists and lanes
A track plays one **playlist**; alternate playlists are kept beside it. A playlist has one **lane** per channel,
and each lane holds the **placements** (7.3).

| | playlists | lanes | placements |
|---|---|---|---|
| audio | `1015/1014` | `1054/1052` | `1054/1052/1050/104f` |
| MIDI, instrument | (in the lane) | `1058/1057` | `1058/1057/1056/104f` |
| video | (in the lane) | `1055/1053` | `1055/1053/1051/104f` |

All of them carry a u32 count at +0x02.

**Audio playlist `1014`:**

| offset | type | field |
|---|---|---|
| +0x02 | str | playlist name |
| N+0x00 | u8 | channel format (0 mono, 1 stereo, 6 = 5.1; enum in 9.5) |
| N+0x01 | u32 | channel count *c* |
| N+0x05 | | *c* x u16 **lane index**: position of the channel's lane in `1054` |
| | 4 bytes | zero |
| | ref | playlist UID |

The bytes after the UID repeat the lane indices in some form (*inferred*). Ignore them.

**Lane `1052` / `1057` / `1053`:** +0x02 `str` name (= the playlist name), N+0x04 u8 **timebase** (1 samples, 2
ticks; not the parameter-record enum, 2.2). `1057` (MIDI) also carries the playlist UID. The lane's children are the placements.

**Track -> playlist:** the **active playlist has the track's name**, because Pro Tools renames the track after
its active playlist and keeps playlist names unique. Match the track name (8.1) against `1014` (audio) or the
lane name (MIDI, video). The other `1014` entries are alternate playlists. Which track an alternate belongs to
is not decoded (Appendix D). The active playlist is listed first (*sampled*). A frozen track has an extra hidden
playlist with an empty name (6.8): skip it.

`202d` holds two `202c` records (ids 1 and 3, 8-byte keys); switching playlists swaps a flag at `202c` +0x0e. Role
unknown, not needed.

A comp (copy from an alternate playlist lane to the main playlist) leaves ordinary subset clips and placements on
the main playlist. Pro Tools gives the copied placement and its source the clip colour 1 (7.3) and adds two names to
the `2107` registry (the source playlist and `gutter1`). Nothing else links them.

## 7.2 Multi-channel tracks
A stereo track's playlist has 2 lanes (L, R), a 5.1 track's 6 lanes in the order **L C R Ls Rs LFE**. Each lane
holds placements of the per-channel clips (`SRC.L`, `SRC.R`, ...). Nothing groups them: a reader pairs placements
by position (and clip name stem) into one multi-channel clip. Fades are stored per lane too (7.4).

The clips of an interleaved file go to the lanes in file order: file channel *k* (`SRC_51.A<k+1>`) plays on lane
*k*, whatever the WAV channel mask says. Checked by ear: `SRC_51.wav` has the mask L R C LFE Ls Rs, and Pro Tools
plays its channels 0 ... 5 on L C R Ls Rs LFE. A reader plays on each lane the channel its clip names (`2629`
+0x06) and does not reorder.

## 7.3 Placement `1050` / `104f`
`1050` own +0x03 u8: **clip effects on** (`01`, default), `00` = clip effects bypassed. Its child `104f`:

| offset | type | field |
|---|---|---|
| +0x02 | u8 | clip **mute** (`01`) |
| +0x03 | u8 | **edit lock** (`01`; also sets +0x20) |
| +0x04 | u32 | **index** of the object: clip (`262a`/`2634`/`262e`), fade (`2630`) or clip group (`262c`) |
| +0x09 | u64 | **position**: samples; on tick-based tracks ticks with the 0x40 flag (2.2); video: video frames with top byte `0x10` (13) |
| +0x11 | u8 | **kind**: `03` clip (also a video clip), `01` fade |
| +0x12 | i16 | clip **colour** (2.8), `-2` none, `-1` none / playlist colour |
| +0x14 | u8 | `01` = +0x04 indexes a clip group (`262c`) |
| +0x15 | u8 | `01` = looped (child `242b`, 7.5) |
| +0x20 | u8 | **time lock** (`01`; with +0x03 = edit lock) |
| +0x21 | u8 | clip **gain bypassed** (`01`) |

Children: `242b` (loop, 7.5), `2502` (MIDI Real-Time Properties, 11.4).

The placement's length is the clip's *length* (6.1) unless it is looped. A tick-based placement keeps its tick
position when the tempo changes.

## 7.4 Fades
A fade is a timeline object, i.e. a placement of kind `01` in the lane, with +0x04 = index into `2630` and an
absolute position, the **anchor** A. The record `2630/262f` holds the lengths and the shape:

| offset | type | field |
|---|---|---|
| +0x02 | u32 | 0 |
| +0x07 | u8 | widths (2.4): high nibble = width of *length*, low nibble = width of *pre-anchor* (0 = 0) |
| +0x0a | | *pre-anchor* (low-nibble width), then *length* (high-nibble width), samples |
| S+0 | u8 | type: `03` fade-in, `02` fade-out, `01` crossfade |
| S+1 | u8 | slope: `02` equal gain, `01` equal power, `03` none (crossfade with unlinked shapes) |
| S+6, S+9 | 3 bytes | fade-in shape (both slots written) |
| S+12 | 3 bytes | fade-out shape; crossfade: shape of the outgoing clip |
| S+19 | 3 bytes | crossfade: shape of the incoming clip |

S = end of the length field. The record ends after the last slot its type uses.

**Span:** the fade covers `[A - pre-anchor, A - pre-anchor + length)` on the timeline.
- fade-in: A = clip start, pre-anchor 0;
- fade-out: A = clip end, pre-anchor = length;
- crossfade: A = start of the incoming clip (the cut), pre-anchor = the part before it (half the length when
  centred).

On a tick-based track A is in ticks and the length stays in samples. Stereo and 5.1 clips have one identical
fade per lane.

**Shape slot** `{u8 kind, i16 param}`:
- kind `00` **Standard**, `01` **S-curve**: param = curve amount *v*, -32768 (dragged fully left) .. 0
  (linear) .. +32767 (fully right). Same value in both fade-in slots.
- kind `02` **preset**: param = dropdown entry - 4 in the first slot (4 - entry in the second fade-in slot).
  Entries: 1 jump at start, 2 fast convex, 3 convex, 4 linear, 5 concave, 6 slow concave, 7 jump at end
  (entry 6 confirmed: `02 02 00 | 02 fe ff`; 5 and 7 *inferred*). Negative = convex.
- Pro Tools keeps the previous fade's param when the kind changes. Read the param according to the kind.
- Shape and slope are independent: an S-curve can have the equal-power slope.
- New fades start with the last settings used, so a fresh fade is not necessarily linear.
- Closing the fade dialog with OK and no change writes nothing, and an undone change leaves no trace (only the
  clip's modification stamp changes, Appendix B).

**Curve formula** (fade-in, t = 0..1, gain g; approximated from screenshots of the fade dialog): `p = 1 + |v| / 1280`
- Standard: v < 0 -> `g = 1 - (1 - t)^p`; v >= 0 -> `g = t^p`.
- S-curve, v >= 0: `g = 0.5 (2t)^p` for t < 0.5, else `1 - 0.5 (2 - 2t)^p`.
- S-curve, v < 0: `g = 0.5 (1 - (1 - 2t)^p)` for t < 0.5, else `0.5 + 0.5 (2t - 1)^p`.
- **Fade-out**, same *v*: `g_out(t) = 1 - g_in(t)`. Dragging left makes both fades change fast at the start:
  v = -3817 gives `g = (1 - t)^p` (measured p ~ 3.8, formula 3.98). Note that this is not the time mirror of the
  fade-in with the same *v* (*sampled*).
- **Equal power**, Standard with v = 0: `g = sin(pi/2 * t)`, measured within 0.01. For other shapes, apply
  `sin(pi/2 * g)` to the equal-gain curve (*inferred*).
- **Preset 6** (slow concave): `g ~ t^3.2` (*sampled*). The other presets are not measured.

**Accuracy.** For |v| up to about 8000 the formula is within 10 % of the fit. At the ends of the range (|v| = 32768) the curve
is nearly vertical and spans few pixels, and the fits are 15-17 % off, in both directions. T

## 7.5 Loops `104f/242b`
A looped placement (+0x15 = `01`) has a child `242b`:

| offset | type | field |
|---|---|---|
| +0x02 | u16 | mode: 2 = number of loops, 1 = loop length ("loop until end" is stored as mode 1 with the resolved length) |
| +0x05 | u32 | total loop length in samples (mode 1; dialog leftover otherwise) |
| +0x1d | u32 | number of loops (mode 2; dialog leftover otherwise) |
| +0x0d | u8 | `01` in every sample (unknown) |
| +0x29 | u32 | iteration length = the clip's length |
| +0x31 | u8 | `01` = loop crossfade on (fields below present) |
| +0x32 | u8 | index of the loop crossfade record in `2630` |
| +0x36 | u16 | crossfade placement: 1 centred, 2 pre-slice, 3 post-slice |
| +0x38 | u32 | crossfade length in ms |

Looped length = loops x iteration length (mode 2) or the loop length (mode 1). The loop crossfade is an ordinary
`262f` record (type `01`) that **no fade object** references. It applies at every loop boundary. Two placements
of the same clip can have different `242b` records.

- "Loop until end" is resolved once, when it is set: a later edit of the following clip doesn't change the loop.
- A loop crossfade needs handles (source audio beyond the clip bounds); Pro Tools refuses one on a whole-file clip.
- A fade on a looped clip is an ordinary fade object (7.4); the loop crossfade record is separate.

## Test vectors
`pls_dup`, `pls_switch`, `pls_rename`, `pls_comp`; `tr_stereo_mono`, `cl_51_place_b`; `cl_place_123456`,
`cl_place_far`, `cl_mute`, `cl_mute_two`, `cl_lock_edit`, `cl_lock_time`, `cl_gain_bypass`, `cl_colour`,
`cl_ticks_place`, `cl_ticks_tempo`; `cl_fadein`, `cl_fadeout`, `cl_fadeboth`, `cl_xfade`, `cl_two_fade2`,
`fd_in_123456`, `fd_out_123456`, `fd_x_centred`, `fd_x_unlinked`, `fd_in_preset1`, `fd_in_std_drag_max`,
`fd_in_preset2`, `fd_in_preset3`, `fd_in_preset4`, `fd_out_preset2`, `fd_x_presets`, `fd_in_scurve_power`,
`fd_curve_l_small`, `fd_curve_l_mid`, `fd_curve_l_far`, `fd_curve_r_mid`, `fd_curve_s_mid`, `fd_in_scurve_drag`, `fd_in_std`, `fd_out_curve`, `fd_in_power_b`, `fd_in_preset6_b`, `cl_stereo_fade`, `fd_ticks`; `un_fade_undo`; `cl_loop`, `cl_loop_len`, `cl_loop_until`,
`cl_loop_xfade_b`, `cl_loop_xfade_pre`, `cl_loop_xfade_post`, `cl_loop_xfade_two`, `cl_loop_fade`.
Parents: `cl_place_0` (one clip at 0), `cl_fadein_9600` (of the fade dialog vectors). More playlists and
fades: `cl_playlist`; `fd_in_long` (3-byte length), `fd_in_scurve`, `fd_in_power`, `fd_in_std_drag_mid`,
`fd_in_std_drag_right`, `fd_out_scurve`, `fd_out_drag`, `fd_x_scurve`, `fd_x_power`, `fd_x_unlinked_in`;
first attempts `cl_fadein_9600_equalPower`, `cl_fadein_shape`.
