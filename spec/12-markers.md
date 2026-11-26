# 12 Markers

## 12.1 Marker list `2030`
+0x02 u32 count, one `2077` per memory location (marker or selection range). The record is mostly fixed-size,
with optional properties pre-filled with "unset" sentinels (f64 -1.0, `ff ff ff ff`). N = end of the name:

| offset | type | field |
|---|---|---|
| +0x02 | u16 | number (as shown in the Memory Locations window) |
| +0x04 | u8 | flags: `0x02` reference Absolute (cleared = Bar\|Beat), `0x04` track visibility stored, `0x40` zoom settings stored |
| +0x05 | u8 | kind: `09` marker, `0a` selection, `08` none, `01` track marker |
| +0x08 | str | name |
| N+0x00 | u64 | start |
| N+0x08 | u64 | end (= start for a marker) |
| N+0x10 | f64 | zoom setting, -1.0 = unset (2048.0, 8192.0 seen); more zoom fields at N+0x3e (u32) and N+0x4f (f64) |
| N+0x4b | str | comment (a second copy follows later) |
| C+0x28 | u8 | changed `05` -> `02` with the colour (index of the colour in the marker palette? *inferred*) |
| C+0x45 | 16 bytes | GUID, regenerated on every edit (C = end of the comment); ignore |
| before the first child | u32 | track markers: the track's **0-based display index** |
| after the last child | u32, u32 | reference kind (1 = Bar\|Beat, 2 = track marker), ruler (0 = Markers 1, 1 = Markers 2) |

- Start / end are samples, or **ticks** with the 0x40 flag (2.2) when the reference is Bar|Beat.
- Children: `4826` (twice) and `4827`. The first `4826` holds +0x02 u16 `01`, then at +0x04 the **colour** as
  `R 00 G 00 B` (default `ff 00 7c 00 d6`).
- Further children `2506` (`ff ff ff ff`): one on a track marker, a second one when it sits on another track.
- The tail can grow by a few bytes (a selection had 2 more, `01 00 05 00`); don't assume a fixed record size.

The Memory Locations dialog explains the sentinel fields: besides time (marker / selection / none), reference
(Absolute / Bar|Beat), location (ruler or track), colour (a 16-entry palette, Ctrl+1..8 / Alt+1..8) and comment,
a memory location can store 7 *General Properties*: zoom settings, pre/post roll times, track visibility, track
heights, group enables, window configuration, VENUE snapshot. Flags exist for zoom and track visibility (+0x04);
the others are not sampled.

## 12.2 Rulers and colours
Marker colours are RGB (above), not palette indices. Ruler visibility: `2519/251b` holds 5 `251c` records
(one per marker ruler): +0x02 u32 index, +0x08 u8 visible, +0x09 u32 display order.

## 12.3 Track markers
A track marker (kind `01`) sits on a marker lane inside a track (`251a` N+0x3d = `01`). It refers to its track by
**display index** (position in the track list), not by UID. A new track marker is named `Location 1` by default;
adding it also adds a `2038` child to the track's `2015` (8.4) and changes `201f` +0x23. `201f` +0x32 = the marker target ruler (`ff ff ff ff` =
a track, 5 = the Markers ruler); `2015` C+0x3f marks the target track. Both follow the selection and are UI state
unless set on purpose.

## Test vectors
`mk_1`, `mk_2`, `mk_range`, `mk_far`, `mk_bbt`, `mk_color`, `mk_comment`, `mk_ruler2`, `mk_zoom`,
`mk_trackvis`, `mk_none`, `mk_track`, `mk_track_b`, `mk_track_b_reorder`, `tr_marker_target`, `mk_utf8` (non-ASCII name and comment).
