# 13 Video

*Sampled: two sessions with one video track and one clip each.*

| part | location |
|---|---|
| track | kind 8, strip `2624/2623`; the `2519` entry carries an f64 video frame rate (60.0) |
| video files | `1006/103a`: path tree as in 5.1. The video is referenced where it was imported from, not copied into the session folder (`vd_track_b`: `...\sources\VID_SRC.mp4`). `1006/1005`: one record per file (below) |
| name registry | the track also gets a `2107/210b` entry (8.3) |
| clips | `262e/262d` with a `2628` (name, bounds; offset and length in video frames) |
| lane, placements | `1055/1053/1051/104f`, kind `03` like an audio clip |

`1006/1005` own payload (the child `1002`, empty UMID fields, sits between +0x05 and +0x06):

| offset | type | field |
|---|---|---|
| +0x02 | u32 | file id (1) |
| +0x06 | f64 | frame rate (60.0) |
| +0x0e | u32 | length in frames (600 = 10 s at 60 fps) |
| +0x16 | u32 | unknown: `ff ff ff ff` or 0 |
| +0x1e | u16 | height in pixels |
| +0x20 | u16 | width in pixels |
| +0x22 | u64 | FILETIME (import) |
| +0x2a | 16 bytes | ID, unknown |

The placement position (+0x09) is in **video frames**, with the top byte `0x10` as a flag (like the tick flag
`0x40`, 2.2): `e1 16 00 00 00 00 00 10` = frame 5857. Samples = frames / frame rate x sample rate
(5857 frames at 60 fps = 4685600 samples at 48 kHz). The video sync offset is not stored in the session.

## Session video format `2032/270a`
| offset | type | field |
|---|---|---|
| +0x22 | u8 | format id: `1d` not set (0 x 0), `0f` 1920 x 1080 at 29.97, `16` 1280 x 720 at 60 |
| +0x23 | u32 | width |
| +0x27 | u32 | height |
| +0x2b | u32, u32 | frame rate as numerator / denominator (30000 / 1001, 60000 / 1000) |
| +0x35 | u32, u32 | a second frame rate, unknown (it can change when a session with a video is reopened) |
| +0x4d | 64 bytes | not session data (Appendix B) |

A new session has `1d` and no size. Pro Tools fills in 1920 x 1080 at 29.97 when the session is saved after an
edit (every session derived from `base`, except the plain re-save `base_resave`, which keeps `1d`, and
`vd_track_b`). Importing a video sets the video's format (`vd_track_b`: 720p60, *sampled*). One
older session kept 1080p 29.97 although its video was 60 fps, so the rule is not clear (Appendix D). 

## Test vectors
`vd_track_b` (1280 x 720, 600 frames), `vd_syncoffset`. Video format: `base` -> any child, `vd_track_b`,
`vd_engine_off`.
