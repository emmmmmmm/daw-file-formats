# 0 Introduction

## Why this exists

A Live Set (`.als`) holds the arrangement, session clips, mix and automation of a production. Unlike most
session formats it is plain XML in a gzip wrapper, so it can be *opened* with any tool. It is still not
documented: element names say little about units, which of two copies of a value wins, which IDs are
references and which are list positions, or how to turn clip loop values and warp markers into "this second of
that file plays now". This document answers those questions for someone who wants to **read** a set without
Live, to keep it readable long-term or to move it into another tool.

It is a description of observed data. It is not affiliated with or endorsed by Ableton. *Ableton* and *Live* are
trademarks of Ableton AG; other names (FabFilter Pro-Q, iZotope RX, VST) belong to their owners.

## How to use it

This is a **lookup**, not a tour of Live's architecture. Every chapter starts with the questions it answers, then
gives **recipes** (how to compute what plays) and **field tables** (path, meaning, unit, evidence). Chapter 3 is
the reading pipeline: start there if you are writing a converter.

## Scope

- **Version:** Live 11.3.43 Suite on Windows (`MinorVersion` `11.0_11300`, 1.2). Other versions and macOS sets
  are not verified.
- **Coverage:** song tempo / signature / loop, tracks (audio, MIDI, group, return, master), mixer and routing,
  session clips and scenes, arrangement clips, take lanes and comping, freeze, audio clips (file references,
  warping, fades, gain, pitch), MIDI clips (notes, note expressions, bank / program), clip envelopes,
  automation, device identity and parameters, racks, VST3 plugins (identity, exposed parameters, state as a
  blob), locators, grooves.
- **Not covered:** the meaning of most built-in device parameters beyond "value as shown in the UI" (10.3),
  Max for Live devices, VST2 / AU plugins, video, Link / Push / control-surface state, sets made by Live 10 or 12.
  See Appendix D.

## How the data was obtained

Black-box differential analysis. Each test set is derived from a parent set by **one** change, made either by a
script running inside Live (through Live's public Remote Script API) or by hand following written steps. Comparing
each pair element by element shows which values encode that change. Every field in this document is backed by
such a pair, cited as its **evidence**; the list of all cases is Appendix C. Some playback questions were
answered by playing hand-written sets into a virtual MIDI port and recording what Live sent (`cc_*`, 9.4).
No Live code was disassembled.

**The corpus** is the set of test cases in Appendix C: 169 sets (`base`, 163 one-change cases and 5 playback
probes), all descended from `base`. Four more cases produced no file (the change was not stored, or Live refused
it). Statements about "every set" or "the corpus" refer to the 169.

## Notation

- **Paths** are XML element paths, written relative to `Ableton/LiveSet/` unless they start with `<Track>`,
  `<Clip>` or `<Device>` (the element named in the chapter). `[Id=n]` selects by the `Id` attribute.
- A **value** means the element's `Value` attribute: "`Tempo/Manual` = 120" is `<Manual Value="120"/>` inside
  `<Tempo>`. Attributes other than `Value` are written `@Name`.
- **Evidence** names a test case (Appendix C): `au_gain` = the set `au_gain.als` compared with its parent.
- **Confidence.** Every statement is **confirmed** (several samples agree, or the value was set to a known
  number) unless marked:
  - *sampled*: seen in one sample only;
  - *inferred*: the meaning or order is a guess (e.g. enum entries taken from the API's order);
  - *not tested*: the field exists, but no case changed it.
- **Open points** are listed at the end of each chapter and collected in Appendix D.

## Glossary

Terms follow Live 11. Words marked * are this document's own, used where Live has no name for the stored thing.

| term | meaning |
|---|---|
| **Live Set**, **set** | the `.als` file. A **project** is the folder around it (`Samples/`, `Backup/`, ...) |
| **Arrangement**, **Session** | Live's two views: a timeline per track, and a grid of clip slots |
| **clip** | a piece of MIDI (`MidiClip`) or a section of an audio file (`AudioClip`) on a track (6) |
| **clip slot** | one cell of the Session grid: a track x a scene; may hold a clip (8.3) |
| **scene** | a row of the Session grid, launched as a whole (8.4) |
| **take lane** | a lane below an arrangement track holding recorded or copied takes for comping (8.5) |
| **freeze** | a track rendered to audio, its devices kept but bypassed; **flatten** replaces it with the audio (8.6) |
| **start / end marker**, **loop brace** | the clip region that plays, and the looped part of it (6.3) |
| **warp marker** | a pin between a beat in the clip and a time in the audio file (6.4) |
| **locator** | a named point in the Arrangement (11) |
| **device**, **rack**, **chain** | an effect / instrument on a track; a device holding parallel chains of devices (10) |
| **macro** | one of a rack's 16 knobs that drive mapped parameters (10.4) |
| **automation**, **clip envelope** | parameter changes over song time on a track (9), or over clip time inside a clip (6.8) |
| **return track**, **send** | an effect track fed only by sends; the per-track amount sent to it (7.4) |
| **song beats** * | time in quarter notes from the start of the Arrangement (2.5) |
| **clip time** * | time inside a clip: beats when the clip is warped, file seconds when not (6.1) |
| **file seconds** * | seconds from the start of an audio file (6.1) |
| **pointee ID** * | the document-wide `Id` of an automatable or referable object, referenced by `PointeeId` (2.3) |
| **parameter record** * | the element of one automatable parameter: `Manual` value + `AutomationTarget` (+ ...) (2.4) |
| **default event** * | the first event of an envelope, at time -63072000: the value before the first point (2.6) |
