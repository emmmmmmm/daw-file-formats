# 11 MIDI

## 11.1 Note chunks `2000`
Top-level `2000`: +0x02 u32 = number of **`MdChun`** chunks. Each MIDI clip refers to one by index (6.7). The data
uses tagged chunks: **ASCII tag (no length prefix), u16 version, u32 size** (bytes after the size field).
```
MdChun  v1  size
  MdNLB  v3  size          note list
    u32 note count, then notes (0x23 bytes each)
    u32 count, u32 0x0b, count x 11-byte records    one per pitch used: u8 pitch, u64 240000 (0x40 flag),
                                                    u8 80, u8 64; editor defaults, ignore
    ...
  u32 controller set count
  MdCDS  v2  size  x count  (11.2)
  MdES   v1  size          unknown
  MdTEL  v1  size          unknown
  ref, u8                  chunk UID
```
In the first chunk of `2000`, the `MdChun` size is at +0x0e, the note count at +0x1d and the first note at +0x21.
An empty `MdChun` (no notes) also appears in freeze clips (6.8).

**Note** (0x23 bytes):

| offset | type | field |
|---|---|---|
| +0x00 | u64 | position: `ZERO_TICKS + ticks`, 0x40 flag (2.2), relative to the clip source (*inferred*) |
| +0x08 | u8 | pitch (60 = C3 in Pro Tools' naming = MIDI 60) |
| +0x09 | u64 | length in ticks, 0x40 flag |
| +0x11 | u8 | velocity |
| +0x12 | u8 | release velocity |
| +0x13 | u64 | 0 with the 0x40 flag |
| +0x1b | u64 | length - 240000, with the 0x40 flag (derived; ignore) |

## 11.2 Controllers `MdCDS`
One set per controller lane:
```
MdCDS v2 size
  Mdss v1 5:  u8 kind, u8 number, 3 zero bytes
  MdCD v1 size: u32 event count, events of 12 bytes { u64 position (ticks, 0x40 flag), i32 value }
```
| kind | meaning | value |
|---|---|---|
| 1 | pitch bend (number 0) | i32, 8191 = max, 0 = centre (*inferred*) |
| 2 | control change, number = CC | i32 0..127 |
| 3 | program change (number 0) | 4 bytes: u8 program (the MIDI byte, as Pro Tools' MIDI export writes it), u8 0, u8 `c0`, u8 0 |

Read kind 3 bytewise, not as an i32. Program 10 = `0a 00 c0 00`, 127 = `7f 00 c0 00`. Pro Tools' dialog offers no
bank select, so the `c0` byte is unexplained. Aftertouch, sysex and bank select are not sampled.

## 11.3 Track settings
MIDI volume, pan and the output to an instrument track are in the strip (9.9). The MIDI track offset is
`2620` +0x0f (samples). Setting MIDI volume / pan from the mixer also writes CC7 / CC10 events at tick 0 into a
new clip. Keep both.

## 11.4 Real-Time Properties
RTP (non-destructive velocity, duration, transpose, quantize) is a `2502` record on the lane
(`1058/1057/2502`, track RTP) or on a placement (`.../1056/104f/2502`, clip RTP). **Pro Tools stores the rendered
notes**: the placed clip's `2633` +0x02 points at a chunk with the RTP already applied, and an unplaced copy of
the clip points at the original notes. Read the notes the placed clip points at and **don't apply `2502`
again**. Known `2502` fields (metadata at most): +0x1c i32 duration add (ticks; +0x24 u16 the same / 1000,
default 1), +0x55 i8 transpose octaves, +0x56 i8 semitones, and a `103d` quantize record (layout as the grid,
3.4). The track's `1057/2502` +0x53 became `01` when a clip had its own RTP (*sampled*).

Applying RTP adds a second `MdChun` and a second clip entry. The placed entry is rewritten (new UUID, 8 extra `ff`
bytes, +0x1b `08`, a trailing u32 1) and points at the transformed chunk; the unplaced copy keeps the old UUID and
the original chunk. **The chunk order is not fixed** (the transformed chunk was 1 in two samples and 0 in a third):
always follow `2633` +0x02.

Baking the RTP (the *Write to Clip* button in the RTP window, or Edit > Consolidate Clip) makes a new clip on a
chunk with the transformed notes, switches the placement to it and resets the `2502` record. The older clip
entries and chunks stay.

## Test vectors
`md_1note`, `md_note_pitch`, `md_note_vel`, `md_note_len`, `md_2notes`, `md_cc`, `md_pitchbend`, `md_vol`,
`md_program`, `md_program_bank`, `md_clip`, `md_offset`, `md_rtp`, `md_rtp_transpose`, `md_rtp_dur`, `md_rtp_write`,
`inst_route`.
`md_program.mid` (the MIDI export of `md_program`), `md_route` (output to a MIDI channel).
