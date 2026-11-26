# 5 Audio files

Audio files are referenced **by path**. Pro Tools does not relink a file that was renamed outside it, so the
path is the identity. Audio that Pro Tools writes (recordings, renders, converted imports) is **multi-mono**:
one mono file per channel (`.L` / `.R`, `.L .C .R .Ls .Rs .LFE`, or `.A1` ... `.A6`). An **interleaved** file that
already matches the session's rate and bit depth is imported as it is (*sampled*): one file with several
channels, and one clip per channel that selects it (`1001` +0x06, `2629` +0x06; 6.1).

## 5.1 File list `1004`
Two children describe the same files in the same order. **That order is the file index** used by clips (6.1).

### Path tree `1004/103a`
+0x02 u32 node count, then the nodes:
```
u8 kind, u32 x, str name, 4 bytes
```
| kind | node | u32 x | trailing 4 bytes |
|---|---|---|---|
| `02` | file (name incl. extension) | 0 or 2 (2 on a renamed file and on a freeze render; meaning unknown) | 4CC reversed: `EVAW` = WAVE |
| `01` | folder | folder id | `00 00 00 00` |
| `00` | volume (`c:\`) | `ff ff ff ff` | volume serial number |

The tree has two parts:
1. For every folder that holds files: the folder node, followed by its file nodes.
2. For each of those folders, in the same order: a **chain** from the volume down to the folder's parent (a
   volume node, then folder nodes top-down). Folder ids increase along a chain, and the folder from part 1 has
   the id of its chain's last node + 1.

```
01 #9  Audio Files    02 SRC_QQ.wav       01 #f Rendered Files   02 SRC_QQ-FZ.wav
00 c:\  01 #4 Users  01 #5 user    01 #6 Desktop  01 #7 Sessions  01 #8 Song   -> parent of #9
00 c:\  01 #a Users  01 #b user    01 #c Desktop  01 #d Sessions  01 #e Song   -> parent of #f
```
-> `c:\Users\user\Desktop\Sessions\Song\Audio Files\SRC_QQ.wav`. The **file index** (6.1) is the position among
the file nodes, counted across all folders (here SRC_QQ.wav = 0, SRC_QQ-FZ.wav = 1).

Every `103a` in the corpus parses exactly with this grammar.

**Volume list `0f3d`:** +0x02 u32 count, one child `0f3c` per volume that holds files: +0x02 `str` volume name
(`C:`), u32 volume serial (as in the `103a` volume node), `str` root path (`c:\`) (*sampled*: one volume).

### File records `1004/1003`
One `1003` per file: +0x02 u32 file id (1-based, not always contiguous; not the index). Children:

`1001` (format):

| offset | type | field |
|---|---|---|
| +0x02 | u32 | sample rate |
| +0x06 | u8 | **channel count** (1; 6 for an interleaved 5.1 file, *sampled*) |
| +0x07 | u8 | bit depth |
| +0x08 | u64 | length in samples |
| +0x10 | u8 | WAV format tag (3 = IEEE float) *sampled* |
| +0x18 | u8, 8 bytes | `2a` + **file UID** (short form of `ref`, 2.3); the same ID is in the WAV's `umid` chunk and UMID (E.1) |

`2106` (BWF-like metadata) has a child `4301` (role unknown). Its fields after the originator move with the
originator's length L and the time reference's width w:

| offset | type | field |
|---|---|---|
| +0x1f | FILETIME | time stamp |
| +0x33 | str | originator (`Pro Tools`, L = 9; empty for a WAV written by other software) |
| +0x59+L | u8 | high nibble = w, the byte width of the time reference (2.4): `40`, `30`, `00` seen |
| +0x5d+L | w bytes | BWF time reference in samples (w = 0: value 0, no bytes) |
| +0x5e+L+w | FILETIME | time stamp |
| +0x9e+L+w | 32 bytes | the file's SMPTE UMID (`06 0a 2b 34 ...`, the same as in the WAV's `bext` chunk; layout in E.1) |

With `Pro Tools` and a 4-byte time reference these are +0x62, +0x66, +0x6b and +0xab. Every `2106` record in
the corpus follows this layout.

**Changes to the list:**
- *Clear Unused* removes the file node, its `1003` record and its clips; the remaining indices close up.
- Renaming a clip with "name clip only" changes only the clip name (6.1); "name clip and disk file" also renames
  the file node, renames the file on disk and rewrites part of `2106` (+0x1f, a FILETIME at +0x98).

## 5.2 Resolving files
- Join the tree path. When the session has moved, fall back to `<session folder>/Audio Files/<file name>`,
  for video to `<session folder>/Video Files/<file name>` (Pro Tools' default layout; recommendation, not
  format). Video is referenced where it was imported from (13), so a moved session usually needs the fallback.
- Files imported with an existing name get a numeric suffix (`SRC_QQ.1.wav`); use the name as stored.
- Pro Tools does not relink a file that was renamed outside it: it reports the file as missing. There is no
  lookup by file ID or UMID.
- Imports with another rate or bit depth are converted on import, so the files usually match the session
  format. Read `1001` rather than assuming it.
- Renders have their own folders: `Rendered Files` (freeze, 6.8), AudioSuite results are ordinary new files.

## 5.3 Side effects on disk
Pro Tools writes metadata into the audio files it records, imports and analyses. The samples are never touched.
- Every file it writes carries a **`bext` chunk** (Broadcast Wave) with the originator `Pro Tools`, the time
  reference and the UMID that `2106` repeats (E.1).
- More chunks: `umid` (`2a` + the file UID from `1001`, zero-padded to 24 bytes), `minf`, `regn` (the whole-file
  clip: file UID, length, clip name) and `DGDA`; recordings and renders also have `JUNK`, `elm1` and `FLLR`. An
  imported file is copied with its audio data unchanged and these chunks appended after `data`.
- **Elastic Audio analysis** is written into the source WAV when a track uses Elastic Audio: a `DIGI` chunk
  (`AnalysisSetsHdr`, `PacketStreamSetHdr`, ...) before `data`, a larger `FLLR` padding chunk and a new `minf`
  stamp (+32768 bytes in one sample).
- "Name clip and disk file" renames the file on disk (5.1).

A converter needs none of this: the warp points are in the session (6.2). Archived sessions should be kept with
the WAVs as Pro Tools left them.

## Test vectors
`cl_import`, `cl_import_2`, `cl_stereo`, `af_order`, `af_third` (stereo 44.1 kHz import, converted),
`af_clear_unused`, `ren/ren_clip_only`, `ren/ren_clip_file`, `cl_place_rr_3` (files
in two folders), `el_poly` (analysis written into the WAV), `cl_51_place_b` (interleaved 6-channel file, WAV
chunks), `af_utf8` (non-ASCII file name).
Parents: `cl_place_rr` (a second SRC_QQ placement), `ren/ren_base` (of the rename pair).
