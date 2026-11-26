# 8 Tracks

## 8.1 Track list `2519`
`2519` lists all tracks of every kind, **in track order** (top to bottom in the Edit window). Its own payload
interleaves its own data with its children:

| offset | type | field |
|---|---|---|
| +0x02 | 10 bytes | unknown |
| +0x0c | u32 | *m* = number of WAV format tags in use |
| +0x10 | | *m* x u16 format tag (3 = IEEE float, as in `1001` +0x10) |
| | u32 | track count *n* |
| | | *n* track entries (below) |
| | | [*n* `251a` children] |
| | u32 | *n* again |
| | | [*n* `251a` children] |
| | 3 bytes | **session format** (3.1): u8 float, u8 interleaved, u8 bit depth |
| | u8 | 0 |
| | u32 *k*, *k* x u16 | bit depths in use (32) |
| | u32 *j*, *j* x u16 | channel counts in use (1; 1 and 6 with an interleaved 5.1 file) |

The track count is at +0x10 + 2*m*. The three lists (format tags, bit depths, channel counts) summarise the
audio files: they match the `1001` records in every session of the corpus but one, `cl_playlist`, whose active
playlist is empty: its lists are empty although the alternate playlist still holds a clip. Read the files from
`1001`, not from here.

**Finding the session format:** in a session without audio files the lists are empty and the format is in the
last 12 bytes (`01 00 20` + 9 zero bytes). Otherwise walk back from the end: *j* x u16 and u32 *j*, then *k* x
u16 and u32 *k*, one zero byte, then the three format bytes.

**Track entry:**

| field | type | |
|---|---|---|
| kind | u16 | table 8.2 |
| name | str | |
| channel format | u8 | 0 mono, 1 stereo, 6 = 5.1 (9.5) |
| | 5 bytes | unknown |
| track UID | ref | stable across saves and edits |
| visible row | u16 | 1-based row among the *shown* tracks; **0 = not shown** (hidden, or inside a collapsed folder) |
| | u8 | 0 |

Use the list order for track order and the row only for visibility.

**`251a` (track details):** two lists of *n* (*inferred*: Edit and Mix window). The two copies agree.
N = end of the name:

| offset | type | field |
|---|---|---|
| +0x02 | u16 | kind |
| +0x04 | str | name |
| N+0x12 | u16 | visible row |
| N+0x14 | u8 | `02` shown, `00` hidden |
| N+0x16 | u8 | `01` = elastic audio enabled |
| N+0x17 | u8 | `01` = frozen |
| N+0x2f | u8 | `01` active, `00` inactive |
| N+0x30 | u8 | `01` shown, `00` hidden |
| N+0x33 | i16 | track colour (2.8), `-2` none |
| N+0x3d | u8 | `01` = has a track-marker lane (*sampled*) |

## 8.2 Track kinds
| kind | track | mixer strip `2624/...` |
|---|---|---|
| 0 | audio | `261c` |
| 1 | MIDI | `2620` |
| 2 | aux input; also a **routing folder** (listed in `210c`) | `261e` |
| 5 | master | `261d` |
| 7 | instrument | `2621` |
| 8 | video | `2623` |
| 9 | VCA master | `261f` |
| 0x0b | basic folder | `263b` |

## 8.3 Linking a track to its data
- **Mixer strip:** every strip in `2624` contains a `.../102d/2619` record: +0x02 `str` track name, then a `ref`
  = the track UID. Match on the UID (`2624/261c/261b/102d/2619`; for MIDI `2624/2620/102d/2619`). The name is
  the one the track was created with: renaming the track does not update it, so take the name from `2519`.
- **Playlists:** by name (7.1).
- `2107/210b` is a registry of names and UIDs (tracks, playlists). Not needed.

## 8.4 Track settings
| setting | location | encoding |
|---|---|---|
| comment | `.../200a/2015` +0x0a | str |
| colour | `251a` N+0x33 (also `2015` C+0x0b) | i16 palette index |
| hidden | `251a` N+0x14, N+0x30 (also `2015` +0x03) | `00` = hidden |
| active | `251a` N+0x2f (also `.../261b` +0x05, `260e` +0x05) | `01` active |
| timebase | `2015` C+0x0a (also lane `1052` N+0x04) | 1 samples, 2 ticks (not the parameter-record enum, 2.2) |
| record arm | `2015` +0x04 | `01` armed |
| input monitor | `2624/261c` own +0x12 | `01` on |
| solo safe | `2624/261x/200b/200a` +0x02 | `01` |
| folder collapsed | `2015` +0x05 (folder tracks) | `01` collapsed; members get visible row 0 (8.1). On other tracks the byte is view state (set on the master once) |
| selected | `2015` +0x02 | UI state, ignore |
| marker target | `2015` C+0x3f, `201f` +0x32 | 12.3 |

`2015` = the track's view record; C = end of the comment string. Its parent depends on the kind: `261x/200b/200a`
(audio, aux, MIDI, instrument), `261d/200c/200a` (master), `261f/2515/200a` (VCA), `263b/4701/200a` (folder).

## 8.5 Folders `210c`
+0x02 u32 folder count, then per folder:
```
5 zero bytes, ref folder UID, u32 member count, member count x { 5 zero bytes, ref member UID }
```
A member can be a folder (nesting). The UIDs are track UIDs from `2519`. Basic folders are kind `0x0b`. A
**routing folder** is an aux track (kind 2) that appears in `210c`.

## Test vectors
`tr_mono_1`, `tr_mono_2`, `tr_mono_3`, `tr_rename`, `tr_utf8`, `tr_reorder`, `tr_delete_mid`, `tr_stereo_1`, `tr_aux_1`,
`tr_master_1`, `tr_midi_1`, `tr_inst_1`, `tr_51`, `vd_track_b`, `vc_1`; `tr_hide`, `tr_color`, `tr_comment`,
`tr_flags`, `tr_timebase_ticks`, `mx_inactive`, `mx_solo_safe`, `mx_solo_safe_b`; `tr_folder_1`, `fo_basic`,
`fo_two`, `fo_nested`, `fo_closed`.
