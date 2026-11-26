# Appendix F - Worked example

This appendix reads one small session from the first byte to a finished description, in the order an interested reader
would. The session is `EXAMPLE/ex_minimal` (75 876 bytes). It was made from an empty session with default
settings: one mono audio track `TRK_EXAMPLE`; the file `SRC_ÄÖü.wav` (2 s) imported with Copy; the clip's start
trimmed by 0.1 s and the clip moved to 1 s; a marker `LOC_EXAMPLE` at the clip start; the fader at -6.0 dB. The
edit mode is Grid.

All bytes are from the published copy of the file: the user folder reads `user01`, the
two folders above the session `Studio` and `Sessions`, the volume serial `01 00 00 00` and the MAC
`02 00 00 00 00 01`. File offsets are written `@0x...`; `+0x...` are own-payload offsets as everywhere else (1.4).

## F.1 Header and obfuscation (1.1, 1.2)
```
@0x00  03  30 30 31 30 31 31 31 31 30 30 31 30 31 30 31 31  00  05  7b
       |   magic "0010111100101011"                        |   |   ` key byte 0x7b
       ` 03                                                |   ` XOR type 05
                                                           ` little-endian
```
Type 05: `mul` = 11, so *d* = 0x51 (0x51 x 11 = 0x37b, low byte 0x7b), *delta* = -0x51 = 0xaf, and
`table[j] = (j * 0xaf) & 0xff`, i.e. `00 af 5e 0d ...`. The table index is `i >> 12`, so the first 4 KiB are XORed
with `table[0]` = 0 and stay plain:
```
             @0x1000                    @0x2000
file         af af af fc c1 ce df 9b    5e 5e 5e 5e 5e 5e 5e 5e
XOR with     af (table[1])              5e (table[2])
deobfuscated 00 00 00 53 6e 61 70 34    00 00 00 00 00 00 00 00
```

## F.2 Blocks (1.3-1.5)
The deobfuscated content starts at 0x14 with the pointer block:
```
@0x14  5a  01 00  04 00 00 00  80 0f 01 00
       |   type   size 4       u32 0x10f80 = position of the 0002 index
```
The next block is the first one with a content type:
```
@0x1f  5a  0d 00  67 01 00 00  67 20  ...
       |   type   size 0x167   content type 2067 (session path, Appendix B)
```
Parsing on gives the 143 top-level blocks; the last three are `4823`, `0003` at @0x10efd and `0002` at @0x10f80
(`5a 02 00 dd 18 00 00 02 00`). A reader can skip `0002`.

`2067` holds the Session Info fields (3.5), then the session's folder and file name and the save history
(Appendix B). Its first label reads `LABEL_1`, not the default `Info #1`: Pro Tools carried the label over from
an earlier session. The values are empty.

## F.3 Version check `0003` (1.7)
```
+0x02  01
+0x03  10 00 00 00 "Pro Tools Studio"
P+0x00 03 00 00 00  1a 00 00 00  04 00 00 00  01 00 00 00      3 components: 26, 4, 1
       08 00 00 00 "2026.4.1"  01  07 00 00 00 "Release"  00
       16 00 00 00 "Pro Tools Session File"  06 01  07 00 00 00 "Windows"
       00 00 00 00  05 00 00 00  00  2a 00 00 00 5a c5 40 cd 00 80 31 f5
```
Version 2026.4.1 on Windows: the layout in this document applies.

## F.4 Session format and edit mode (3.1, 3.3, 3.4)
`1028` (@0x404):
```
+0x02  03 18  80 bb 00 00          +0x04 u32 48000 Hz
+0x0e  08 00 00 00                 8 path parts as str: c:\ Users user01 AppData Roaming Avid Pro Tools Last Used.pio
+0x6e  02                          pan depth -3.0 dB (the default)
+0x6f  01 00 20                    32-bit float, not interleaved, bit depth 32
```
The same three bytes are in the `2519` trailer (F.7). The edit mode is in `2024` (@0x108d) +0x02: `03` = Grid.

## F.5 Audio file `1004` (5.1)
`1004` (@0x582) has the children `103a` (path tree), `1003` (one per file) and a second `103a` (here empty).

**Path tree `1004/103a`**, +0x02 u32 node count = 9:

| node | kind | u32 | name | 4 bytes |
|---|---|---|---|---|
| 1 | `01` folder | 8 | `Audio Files` | `00 00 00 00` |
| 2 | `02` file | 0 | `SRC_ÄÖü.wav` | `45 56 41 57` (`EVAW` = WAVE reversed) |
| 3 | `00` volume | `ff ff ff ff` | `c:\` | `01 00 00 00` (serial) |
| 4 | `01` folder | 2 | `Users` | 0 |
| 5 | `01` folder | 3 | `user01` | 0 |
| 6 | `01` folder | 4 | `Desktop` | 0 |
| 7 | `01` folder | 5 | `Studio` | 0 |
| 8 | `01` folder | 6 | `Sessions` | 0 |
| 9 | `01` folder | 7 | `EXAMPLE` | 0 |

Part 1 is folder #8 with its file; part 2 is the chain volume -> #2 -> ... -> #7, the parent of #8 (7 + 1 = 8). The
file is `c:\Users\user01\Desktop\Studio\Sessions\EXAMPLE\Audio Files\SRC_ÄÖü.wav`, **file index 0**
(the first file node): the `Audio Files` folder next to the session, where Import with Copy puts it. The name is
UTF-8 (2.1):
`0e 00 00 00  53 52 43 5f c3 84 c3 96 c3 bc 2e 77 61 76`.

**Format `1004/1003/1001`** (the `1003` above it: +0x02 u32 file id 1):
```
+0x02  80 bb 00 00                 48000 Hz
+0x06  01                          1 channel
+0x07  20                          32 bits
+0x08  00 77 01 00 00 00 00 00     96000 samples (2 s)
+0x10  03                          IEEE float
+0x18  2a 98 3d ec 85 ef 99 a5 00  file UID (short form)
```
**Metadata `1004/1003/2106`**: the WAV was not written by Pro Tools, so the originator at +0x33 is empty
(`00 00 00 00`, L = 0) and the time reference has width 0 (+0x59 `00`): no bytes, value 0. The UMID follows at
+0x9e (+0x9e + L + w, 5.1):
```
06 0a 2b 34 01 01 01 05 01 01 0f 10  13  00 00 00  98 3d ec 85 ef 99 a5 00  02 0f  02 00 00 00 00 01
universal label                      len instance  file UID                 random MAC (scrubbed)
```

## F.6 Clips `262a/2629` (6.1)
`262a` +0x02 u32 = 2 clips. Both `2629` start alike:
```
+0x02  00 00 00 00                 audio file index 0  -> SRC_ÄÖü.wav
+0x06  00 00 00 00                 channel 0
+0x2a  00 x 8                      no clip effects
+0x89  73 c6 02 00 ca 6e db 8e     modification stamp (ignore; ...cb... in clip 1)
+0x91  01 00                       01, file index copy
```
Clip 0, the whole-file clip, child `2628`:
```
+0x02  0a 00 00 00 "SRC_ÄÖü"       (10 bytes in UTF-8)
N+0x00 00                          whole-file clip
N+0x01 00 30 00 00                 widths: offset 0, length 3, timestamps 0 + 0, x 0
N+0x05 00 77 01                    length 96000
K      fe ff
K+0x20 00                          no rating
K+0x21 ff ff ff ff                 no clip gain
```
Clip 1, the subset clip left by the trim, child `2628`:
```
+0x02  0d 00 00 00 "SRC_ÄÖü-01"
N+0x00 01                          subset clip
N+0x01 20 30 22 08                 widths: offset 2, length 3, timestamps 2 + 2, x 8
N+0x05 c0 12                       offset 4800 (0.1 s into the file)
       40 64 01                    length 91200
       c0 12  c0 12                timestamps: time reference 0 + offset 4800 (not needed)
       ff ff ff ff ff ff ff ff     x
K      fe ff
K+0x20 00                          no rating
K+0x21 ff ff ff ff                 no clip gain
```
The whole-file clip stays in the list although nothing is placed from it.

## F.7 Track `2519` (8.1)
Own payload of `2519` (@0x18d; its `251a` children cut out):
```
+0x02  01 00 00 00 00 00 00 00 00 00
+0x0c  01 00 00 00                 m = 1 format tag
+0x10  03 00                       tag 3 (IEEE float)
+0x12  01 00 00 00                 n = 1 track
+0x16  00 00                       kind 0 = audio
+0x18  0b 00 00 00                 "TRK_EXAMPLE"
+0x27  00                          mono
+0x28  00 00 00 00 00
+0x2d  2a 00 00 00 8b 89 00 00 94 6e db 8e    track UID
+0x39  01 00                       visible row 1
+0x3b  00
+0x3c  01 00 00 00                 n again
+0x40  01 00 20                    session format: float, not interleaved, 32 bits
+0x43  00
+0x44  01 00 00 00  20 00          bit depths in use: 32
+0x4a  01 00 00 00  01 00          channel counts in use: 1
```
One audio track, `TRK_EXAMPLE`, mono, UID `8b 89 00 00 94 6e db 8e`.

## F.8 Playlist, lane, placement (7.1, 7.3)
**Playlist** `1015/1014` (@0xc6b2), matched by name:
```
+0x02  0b 00 00 00 "TRK_EXAMPLE"   = the track name: the active playlist
N+0x00 00                          mono
N+0x01 01 00 00 00                 1 channel
N+0x05 00 00                       lane index 0
       00 00 00 00
       2a 00 00 00 8b 89 00 00 95 6e db 8e    playlist UID (the track UID, second u32 + 1)
```
**Lane** `1054/1052#0` (@0xc642): +0x02 `str` `TRK_EXAMPLE`, N+0x04 `01` = sample-based. Its one child is the
**placement** `1050` (+0x03 `01`: clip effects on) with `104f`:
```
+0x02  00                          not muted
+0x03  00                          not locked
+0x04  01 00 00 00                 index 1 ...
+0x09  80 bb 00 00 00 00 00 00     position: sample 48000 (1 s)
+0x11  03                          ... of a clip (262a #1 = SRC_ÄÖü-01)
+0x12  fe ff                       no clip colour
+0x15  00                          not looped
```
The position is where the clip's first sample plays: file sample 4800 sounds at timeline sample 48000.

## F.9 Marker `2030/2077` (12.1)
`2030` (@0xf91c) +0x02 u32 = 1 memory location. Its `2077`:
```
+0x02  01 00                       number 1
+0x04  03                          flags (0x02: reference Absolute, so the times are samples)
+0x05  09                          marker
+0x08  0b 00 00 00 "LOC_EXAMPLE"
N+0x00 80 bb 00 00 00 00 00 00     start 48000
N+0x08 80 bb 00 00 00 00 00 00     end = start
N+0x10 00 00 00 00 00 00 f0 bf     zoom setting unset (f64 -1.0)
```
The rest of the record holds unset properties and a GUID.

## F.10 Mixer strip `2624` (9.1-9.5)
The strip `2624/261c` is the audio track's; `.../261b/102d/2619` names it:
```
+0x02  0b 00 00 00 "TRK_EXAMPLE"  ...  2a 00 00 00 8b 89 00 00 94 6e db 8e  track UID -> TRK_EXAMPLE
```
In the main channel `.../261b/260d`, +0x02 = 1 output. The output `260e`:
```
+0x0a  2a 00 00 00 1a 3c 01 00 f9 bb 42 00    bus ID (built-in)
+0x26  0c 00 00 00 "Speakers 1-2"
N+0x00 01 01                                   stereo
```
Volume `260d/260a` and mute `260d/260a#1` (2.5):
```
+0x06  14 00 00 00   +0x0a 00 (samples)   +0x10 02 00 (w = 2)   +0x12 00 00 (no breakpoints)
+0x1c  c4 ff                                   volume: static value -60 -> -6.0 dB
+0x1c  00 00                                   mute: 0 -> off
```
The current-value record `260d/1029` repeats the volume as i32 at +0x03 and +0x59: `c4 ff ff ff` (9.2).
The panners `260c` and `260c#1` hold 14 such records each, one per parameter (9.4). A mono source uses only the
first panner, and on a stereo output only its p0 matters: static value 0 = centre.

## F.11 Result
```
session   48000 Hz, 32-bit float, not interleaved, Pro Tools 2026.4.1 (Windows); edit mode Grid
files     0  c:\Users\user01\Desktop\Studio\Sessions\EXAMPLE\Audio Files\SRC_ÄÖü.wav   mono, 32-bit float, 96000 samples
clips     0  SRC_ÄÖü      file 0, channel 0, whole file (0 + 96000)
          1  SRC_ÄÖü-01   file 0, channel 0, subset (4800 + 91200)
tracks    TRK_EXAMPLE   audio, mono, row 1
            playlist TRK_EXAMPLE, lane 0:  clip 1 at sample 48000 (1.0 s to 2.9 s)
            out Speakers 1-2, volume -6.0 dB, not muted, pan centre
markers   1  LOC_EXAMPLE at sample 48000
```
The diff against the parent `EXAMPLE/EXAMPLE` shows the same changes from the other side: the added track,
file, clips, placement, marker and strip, plus the edit mode and the editor state (Appendix B).

## Test vectors
`EXAMPLE/ex_minimal` (this appendix), its parent `EXAMPLE/EXAMPLE` (an empty session with default settings).
