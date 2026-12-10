# 0 Introduction

## Why this exists
the `.ptx` file format holds the arrangement, edits, mix and automation of a production, often years of
work. The format is closed and undocumented, and only Pro Tools reads it. When a licence lapses, a version stops
running, or the software goes away, the audio files survive but the session that gives them meaning does not.

This document describes the format well enough to **read** a .ptx file without Pro Tools. It has two goals:
- **long-term availability:** keep archived sessions readable regardless of the software that wrote them.
- **interoperability:** move a session into other tools (AAF, Json, a plain-text dump) as faithfully as
  the target allows;

It is a description of observed data, written for people who are interested in how things work. It is not affiliated with or
endorsed by Avid. Pro Tools is a trademark of Avid Technology.

## Scope
- **Version:** Pro Tools 2026.R1 (26.4.1) on Windows. The container is unchanged since PT 10 (see chapter 1);
  the content layout of older or newer versions and of macOS sessions is not verified.
- **Coverage:** tracks, playlists, clips, fades, loops, clip gain, elastic audio / warp, clip groups, the
  mixer (volume, pan incl. surround, mute / solo, sends, I/O by name, inserts), automation, plugins
  (identity, bypass, automation, Avid parameter state), MIDI notes / controllers / program changes, tempo,
  meter, key signature, markers, video placement, session setup. That covers the content of most sessions.
- **Not covered:** the inside of third-party plugin state (carry it as an opaque blob), the hardware side of
  the I/O setup, Dolby Atmos / object tracks, ARA state, Track > Commit. See Appendix D.

## How the data was obtained
Black-box differential analysis. Sessions were made by hand in Pro Tools, each derived from a parent session by
**one** change (move a clip, set a fader, add a fade ...). Comparing each pair block by block shows which bytes
encode that change. Every field is backed by such a pair, listed as a test vector at the end of each chapter and
in Appendix C. No Pro Tools code was disassembled, and no Avid SDK or scripting API (incl. PTSL) was used.

**The corpus** is the set of published test vectors (Appendix C, [`data/sessions`](../data/sessions)): 320 sessions.
Statements about "every session" or "the corpus" refer to it.

The container layer (XOR obfuscation, block structure) and the clip three-point encoding were first documented by
the **ptformat** project (github.com/zamaudio/ptformat, PT 5-12). Their findings still apply.

## Notation
- **Block path:** `2624/261c/261b/260d#2/260a#1` = block content types from the top level down. `#n` = the
  n-th child *of that type* under its parent, 0-based (`#0` is omitted). `.../` = some parent path given earlier.
  `261x` = any of the track-kind blocks of chapter 8.
- **Offsets** `+0x..` are relative to the block's **own payload**: the payload with all child blocks cut out,
  starting at the 2 content type bytes (so `+0x02` is the first byte after the content type). See 1.4.
- **Relative offsets:** after a variable-length field, offsets are given from its end: `N+0x0a` = 10 bytes
  after the end of the name string.
- **Types:** `u8 u16 u32 u64`, `i8 i16 i32`, `f32 f64` (IEEE), all little-endian unless noted. `str` = u32
  length + bytes (2.1). `ref` = `2a 00 00 00` + 8-byte UID (2.3). `ticks` / `samples` see 2.2.
- **Confidence.** Every field is **confirmed** (several samples agree) unless marked:
  - *sampled*: seen in one sample only;
  - *inferred*: the order or meaning is a guess (e.g. enum entries taken from the order in the UI).

## Glossary
Terms follow Pro Tools 2026. Words marked * are this document's own, where Pro Tools has no name for the stored
structure.

| term | meaning |
|---|---|
| **clip** | a section of a source (audio file, MIDI note chunk, video file). Pro Tools lists clips in the Clip List and shows them on tracks. Before PT 10 clips were called *regions* (ptformat and older documents use that word) |
| **whole-file clip**, **subset clip** | a clip covering its whole source, or only a part of it (made by trimming, splitting, ...) |
| **placement** * | one use of a clip on a track: position, mute, colour, locks, loop (7.3). One clip can be placed many times; Pro Tools just calls the placed object a clip |
| **playlist** | the arrangement a track plays. A track has one active playlist and any number of alternate playlists |
| **channel lane** * | the part of a playlist that holds one channel's placements (`1052`): a stereo playlist has two (7.1). Not the same as Pro Tools' *playlist lanes*, which show alternate playlists under a track |
| **fade**, **crossfade** | a timeline object of its own, placed next to the clips it fades (7.4) |
| **clip group** | several clips combined into one clip-like object (6.6) |
| **clip gain**, **clip gain line** | a static gain per clip and breakpoints on top of it (6.4) |
| **clip effects** | EQ / dynamics settings stored per clip (6.3) |
| **Elastic Audio**, **TCE**, **warp marker** | time stretching per track (algorithm) and per clip (time compression / expansion, warp points) (6.2, 9.11) |
| **timebase** | samples (absolute) or ticks (bar\|beat, follows the tempo) for a track and its data (2.2) |
| **memory location** | a stored marker or selection, optionally with view settings (12) |
| **track marker** | a marker on a track's own marker lane instead of the Markers ruler (12.3) |
| **channel strip** * | a track's mixer data in `2624` (9.1) |
| **bus**, **sub-path** | a named internal signal path from the I/O Setup (`Bus 3-4`); a sub-path is one or more channels of it (`Bus 3`) (9.5) |
| **height mode** | how the surround panner handles height: Freeform, Wedge, Sphere or Ceiling (panner parameter 11, 9.4) |
| **height automation override** * | whether the height mode overrides height automation: the blue (on, default) or yellow (off) state of the mode button (9.2) |
| **send**, **FMP** | a feed from a track to a bus, slots A-J; *Follow Main Pan* = the send pans like the track (9.6) |
| **insert** | a plugin slot on a track, A-J (9.7) |
| **VCA master** | a fader that offsets the volume of a group's tracks without carrying audio (9.8) |
| **HEAT** | Avid's saturation stage, global with per-track switches (9.10) |
| **RTP** | MIDI Real-Time Properties: non-destructive velocity / duration / transpose / quantize (11.4) |
| **freeze** | a track rendered to audio with its plugins, editing locked; the original data stays (6.8) |
| **parameter record** * | the block that holds one automatable value and its breakpoints (2.5) |
| **UID** | the 8-byte stable ID of a track, playlist, file or bus (2.3) |

## Reading a session: overview
```
 file -- chapter 1: unxor, parse 0x5A blocks, 143 top-level blocks
  |
  +- 0003 ............................... product, version, platform: check first (1.7)
  +- 1028 / 204d / 2519 trailer ......... session: rate, bit depth, timecode (ch. 3)
  +- 2028 / 2029 / 2433 ................. tempo, meter, key (ch. 4)
  +- 1004 ............................... audio files (ch. 5)
  +- 262a, 2634, 262e, 262c ............. clips: audio, MIDI, video, clip groups (ch. 6)
  +- 2519 ............................... tracks: order, kind, name, UID (ch. 8)
  |    +- name -> 1015/1014 playlist -lane index-> 1054/1052 lane -> 1050/104f placements (ch. 7)
  |    |                                  placement +0x04 -> clip (262a) | fade (2630) | clip group (262c)
  |    `- UID --> 2624/261x mixer strip: volume, pan, sends, inserts, automation (ch. 9, 10)
  +- 2000 ............................... MIDI note / controller chunks (ch. 11)
  `- 2030 ............................... markers (ch. 12)
```
Positions are samples from the session start, or ticks on tick-based tracks (2.2); the tempo map converts
between the two. Appendix F follows this path byte by byte through a session with one track and one clip.

## Chapters
1 Container / 2 Shared encodings / 3 Session / 4 Tempo, meter, key / 5 Audio files / 6 Clips / 7 Timeline /
8 Tracks / 9 Mixer / 10 Automation / 11 MIDI / 12 Markers / 13 Video /
A Block index / B What to ignore / C Test vectors / D Open questions / E Privacy considerations /
F Worked example
