# 6 Clips

A **clip** is a section of a source (audio file, MIDI chunk, video file). Clips live in global lists. Tracks
place them through **placements** on playlist lanes (chapter 7). One clip can be placed many times.

| list | clips | entry | chapter |
|---|---|---|---|
| `262a` | audio | `2629` (+ `2628` name / bounds) | 6.1 |
| `2634` | MIDI | `2633` (+ `2628`) | 6.7 |
| `262e` | video | `262d` (+ `2628`) | 13 |
| `262c` | clip groups | `262b` (+ `2628`) | 6.6 |
| `2632` | freeze renders | `2631` | 6.8 |

Each list has a u32 count at +0x02. A placement refers to a clip by its **position in the list** (0-based).

## 6.1 Audio clip `262a/2629`
`2629` own payload:

| offset | type | field |
|---|---|---|
| +0x02 | u32 | **audio file index** (position in the file list, 5.1) |
| +0x06 | u32 | **channel** of the file, 0-based (0 for a mono file) |
| +0x2a | 8 bytes | clip effects key, zeros = none (6.3) |
| +0x89 | 8 bytes | modification stamp (ignore, Appendix B) |
| +0x91 | u8 | `01` |
| +0x92 | u8 | audio file index (copy) |

Child `2628` (name and bounds; the same layout is used by MIDI, video and group clips):

| offset | type | field |
|---|---|---|
| +0x02 | str | clip name |
| N+0x00 | u8 | `00` whole-file clip, `01` subset clip |
| N+0x01 | 4 bytes | field widths (2.4): byte 0 high nibble = width of *offset*, byte 1 high nibble = width of *length*, byte 2 high / low nibble = widths of *timestamp* / *timestamp 2*, byte 3 = width of a fifth field *x* (0 on whole-file clips, 8 on subset clips) |
| N+0x05 | | *offset*, *length*, *timestamp*, *timestamp 2*, *x*, each LE in its width (width 0 = value 0) |
| K | 2 bytes | `fe ff` (K = end of the fields) |
| K+0x20 | u8 | **rating** (0 = none) |
| K+0x21 | u32 | **clip gain index** into `2637` (6.4), `ff ff ff ff` = none |

- *offset* = start in the source, in samples; *length* = clip length in samples.
- *timestamp* = the file's original BWF time stamp + offset; *timestamp 2* is the same. Not needed.
- *x* was all `ff` in every sample (unknown, a "none" reference?). The low nibbles of bytes 0 and 1 are not
  widths: MIDI clips have byte 0 = `51` and no extra byte.
- Example (subset clip): header `20 30 44 08`, then `e8 03 | 98 a5 03 | 4 bytes | 4 bytes | ff * 8 | fe ff` =
  offset 1000, length 239000.

A clip of a multi-channel source exists once per channel: `SRC.L`, `SRC.R` on multi-mono files, `SRC.A1` ...
`SRC.A6` (+0x06 = 0 ... 5) on an interleaved file (5). Changing clip gain or clip effects
on one placement of a shared clip makes Pro Tools create a new clip entry for that placement.

## 6.2 Elastic audio and warp `2628/2636`
Time compression / expansion and warp markers add a child `2636` to the clip's `2628` (Pro Tools creates a new
clip entry for the placement):

| offset | type | field |
|---|---|---|
| +0x02 | 16 bytes | GUID |
| +0x16 | u32 | record length from here |
| +0x1c | u32 | number of points |
| +0x22 | u16 | number of segments (points - 1) |
| +0x24 | u32 | source offset (= the clip's *offset*) |
| +0x28 | | points, 12 bytes each: u32 clip-relative source position, u32 warped position + source offset, u32 0 |

The map is piecewise linear. The first point is (0, offset), the last (clip length, warped length + offset). For a
point (a, b): source sample = offset + a, timeline position = clip position + b - offset. A plain TCE to 200 % is
two points (0, 0), (240000, 480000).

After the GUID, the record starts `02 01 46 01 00 26`, like the clip gain entries (`01 46 01 00`, 6.4): `2636` is
probably a generic per-clip processing record (*inferred*). A TCE clip also holds 0x26 in its clip gain index
field without a matching `2637` entry (Appendix D); don't follow that index on clips with a `2636`.

The track's elastic algorithm is in 9.11.

## 6.3 Clip effects `4400`
Top-level `4400`: +0x02 u32 record count, one record per clip-effects key (`2629` +0x2a). A record holds chunks
`cfx_cscs` / `cfx_csc` / `hcmp` / `cfx_param_chnk` with 73 named parameters, each:
```
70 78 01 00, u32 size, str name, f64 normalised value 0..1
```
Names: `Input Trim`, `EQ Low-Mid Gain`, `EQ Low-Mid Frequency`, `Cmp Threshold`, ... Known ranges (*sampled*):
Input Trim linear +-36 dB (0.5 = 0 dB), EQ gains linear +-24 dB. A second record with all defaults is always
present (role unknown). The clip effects on/off switch is on the placement (7.3).

## 6.4 Clip gain `2637`
+0x02 u32 count, then entries:
```
01 46 01 00, u32 size (bytes that follow)
+0x00 u16  0
+0x02 u32  1 + n
+0x06 u16  4 (value width)
+0x08 u16  n = clip gain line breakpoints
+0x0a u64  time origin (0)
+0x12 f32  static clip gain, dB
+0x16      n x { u32 position, f32 dB }
```
This is the parameter record of 2.5 from its +0x0a on. **Positions are relative to the source file** (sample 0
of the file, not of the clip): trimming a clip leaves its gain line untouched. Values are stored as dragged
(-5.95 dB); keep the f32. The bypass switch is on the placement (7.3).

## 6.5 AudioSuite
An AudioSuite render is an ordinary new audio file plus clips, and the placement switches to the new clip. No
plugin or render history is stored.

## 6.6 Clip groups `262c`
- `262c/262b`: one entry per group, with a `2628` whose *offset* = `ZERO_TICKS` (as a time origin) and *length*
  = the group's span in samples. Pro Tools names a new group `<track>.grp`.
- Members: `2428/1054/1052/1050/104f` placements (layout 7.3), one `1054` per group in list order
  (*inferred*). Their positions are **relative to the group start + 0xe8d4a51000**, in samples.
- `2424/2423` +0x06 `str` group name; `2426/2425` path of the session the group was made in, probably for
  exporting / importing groups (ignore; E.2). Renaming a group changes only the names in `262b/2628` and `2424`.
- On the track, the group is one placement with +0x14 = `01` (7.3), +0x04 = group index. Moving the group
  changes only that placement.

## 6.7 MIDI clips `2634/2633`
`2633` +0x02 u32 = **index of the clip's note chunk** in `2000` (11.1). The child `2628` has the name and the
bounds in **ticks** (*offset* = `ZERO_TICKS`, *length* 3840000 = one 4/4 bar). With MIDI Real-Time Properties,
Pro Tools keeps an unplaced copy of the clip pointing to the original notes, and the placed clip points to the
rendered ones (11.4).

## 6.8 Freeze `2632`
Track > Freeze renders the track with its plugins and locks it. The original playlist, clips and plugins stay as
they were. The freeze adds:
- a rendered file `<clip>-FZ.wav` in a new folder `Rendered Files` (5.1);
- top-level `2632` (+0x02 u32 count) with one `2631` per render: a `2629`-style clip on the rendered file, a
  UUID and an empty `MdChun` (11.1);
- a hidden extra playlist: a `1054/1052` channel lane named `?` and a `1015/1014` entry with an **empty name** and
  a new UID. Skip it when matching playlists by name (7.1);
- frozen flags: `251a` N+0x17 = `01` (8.1, the reliable one); `261b` +0x76 `00 00 ff ff ff ff 00 ff 7f` -> `01 01 01
  00 00 00 00 ff ff` and `200a` +0x0c `ff ff ff ff` -> `00 03 00 00` (*sampled*, meaning open).

Read the original playlist and mark the track frozen. The rendered file can go along as an extra: it holds the
plugins' sound, which a target without the plugins can't reproduce. Track > Commit is not sampled.

## Test vectors
`cl_trim_start`, `cl_trim_start_2000`, `cl_trim_end`, `cl_rating`, `cl_two`, `cl_stereo`, `cl_51_place_b`;
`el_tce`, `el_warp_1`, `el_warp_2`, `el_warp_3`, `el_warp_off`; `cfx_gain`, `cfx_bypass`; `cl_gain_m6`,
`cl_gain_m12`, `cl_gain_p6`, `cl_gain_two`, `cl_gainline`, `cl_gainline_trim`; `cl_audiosuite`; `cg_group`,
`cg_rename`, `cg_move`; `md_1note`; `tr_freeze`.
Clip name: `cl_rename`.
