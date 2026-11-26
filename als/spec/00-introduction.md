# 0 Introduction

## Why this exists

A Live Set (`.als`) holds the arrangement, session clips, mix and automation of a production. Unlike most
session formats it is plain XML in a gzip wrapper, so it can be *opened* with any tool. It is still not
documented: element names say little about units, which of two copies of a value wins, which ids are
references and which are list positions, or how to turn clip loop values and warp markers into "this second of
that file plays now". This document answers those questions for someone who wants to **read** a set without
Live, to keep it readable long-term or to move it into another tool.

It is a description of observed data. It is not affiliated with or endorsed by Ableton. *Ableton* and *Live* are
trademarks of Ableton AG; other names (FabFilter Pro-Q, iZotope RX, VST) belong to their owners.

## How to use it

The chapters **are the file**: each section is a real excerpt from a test set, with every value's unit and
meaning in a comment next to it, and rules and formulas in comments where the values they use are. A reader
can go through a chapter top to bottom without looking anything up elsewhere.

- Chapter 2 holds the rules every chapter relies on (values, ids, references, units). Chapter 3 is the order to
  read a set in, for anyone writing a converter.
- Each chapter ends with an **evidence** table: the test sets behind its statements.
- Everything not yet known is in one place, [Appendix C](C-open.md), sorted by how much it matters for reading,
  each item with a proposed test case.
- Every built-in device's parameters (path, Live's name, stored unit, range, default) are listed in
  [Appendix D](D-device-parameters.md), with the same data as `data/device-parameters.csv`.

## Scope

- **Version:** Live 11.3.43 Suite on Windows (`MinorVersion` `11.0_11300`, 1.2). Other versions and macOS sets
  are not verified.
- **Coverage:** song tempo / signature / loop, grooves, key (4), tracks: audio, MIDI, group, return, master (5),
  clips: position, loop, audio files, warping, fades, gain, pitch, notes, note expressions, bank / program, clip
  envelopes (6), mixer and routing (7), arrangement clips, session clips and scenes, take lanes and comping,
  freeze (8), automation (9), devices: identity, parameters, racks, drum pads, VST3 plugins with their state as a
  blob, sidechain, Simpler (10), locators (11), the parameters of all 77 built-in and Max for Live devices (D).
- **How it sounds**, where a reader needs it to reproduce playback: the tempo of ramps, how volume and pan
  automation, curves, fades and crossfades are shaped, the pan law, how clip envelopes combine with automation,
  and how looped clips repeat. These were measured (below).
- **Not covered:** what a device does to the sound, the inside of Max for Live patches, VST2 / AU plugins,
  video, Link / Push / control-surface state, sets made by Live 10 or 12. See Appendix C.

## How the data was obtained

Black-box differential analysis. Each test set is derived from a parent set by **one** change, made either by a
script running inside Live (through Live's public Remote Script API) or by hand following written steps.
Comparing each pair element by element shows which values encode that change. Every statement in this document
is backed by such pairs, listed in the evidence table of its chapter; [Appendix A](A-test-vectors.md) lists
every case with its parent and the change made. No Live code was disassembled.

Playback questions were answered with **probes**: a set written by hand (or changed by hand from a Live-made
parent), opened in Live, played, and what Live sent was recorded, then Live saved the set again.

- **MIDI probes** (`cc_*`, 9.4) play into a virtual MIDI port.
- **Audio probes** (`pv_*`) play test files and record Live's main output inside Live (input "Resampling"). The
  test file `pr_ramp.wav` has a constant left channel (0.5) and a ramp on the right (0.5 x position in the
  file), so every recorded sample tells both the gain applied and which sample of the file was playing.
  Accuracy: 0.01 dB and a fraction of a sample. They live in a second project, `probe Project/`, rooted in
  `pr_seed` (a copy of `base`). The probe sets themselves are not published, as they repeat XML shown by other
  sets; what was measured is: [`data/probes/<set>.csv`](../data/probes/) holds each probe's recording.

**The corpus** is the set of test cases in Appendix A: 432 sets (`base`, its copy `pr_seed`, 425 one-change
cases including 33 audio probes, and 5 MIDI probes), all descended from `base`. Six more cases produced no file
(the change was not stored, or Live refused it). Statements about "every set" or "the corpus" refer to the 432,
and were checked against all of them. Published in [`data/sessions/`](../data/sessions/), scrubbed (Appendix B):
the 388 sets of `base Project/`, and from `probe Project/` the three manual fade sets `au_xfade_b`,
`au_fade_curve_2` and `au_fade_unw` (run its `make_signals.py` to write the test files they play).

## Notation

**Excerpts.** Each XML block is copied from the test set named above it, re-indented with two spaces. Two
shortenings: `...` stands for elements left out (named in a comment when it matters), and `<Tag>...</Tag>`
is an element whose content is shown elsewhere or carries no music. Nothing else is changed. Excerpts match
the published, scrubbed files (paths and file name dates differ from the lab copies); the two excerpts from
probe sets (`pv_tempo_up`, `pv_ce_arr_neg`) come from unpublished sets.

**Paths** in the text are XML element paths, relative to `Ableton/LiveSet/` unless they start with `<Track>`,
`<Clip>` or `<Device>` (the element the section is about). A **value** is the element's `Value` attribute:
"`Tempo/Manual` = 120" is `<Manual Value="120" />` inside `<Tempo>`. Other attributes are written `@Name`.

**Time.** A *beat* is a quarter note, whatever the time signature. *Song beats* count from the start of the
Arrangement; *clip time* counts inside a clip (2.5, 6.1). Bars are counted from 1, as in Live: in 4/4, song beat
8 is the start of bar 3.

**Note names follow Live:** MIDI note 60 is **C3**, 36 is C1, 0 is C-2 and 127 is G8. This is one octave lower
than the scientific names many other tools use (60 = C4). Where a note matters, the MIDI number is given too.

**Status words** in the comments. A statement without one is confirmed: several sets agree, or the value was
set to a known number and found.

| word | meaning |
|---|---|
| *sampled* | seen in one test set only |
| *inferred* | a guess that fits the data, e.g. enum entries taken from the API's order |
| *not tested* | the field exists, but no test set changed it |
| *not decoded* | it matters for playback, but how is not known yet |
| *ignore* | carries no music (view state, caches, bookkeeping): skip it when reading, copy it from a template when writing |

Each chapter repeats the words it uses in its "Words used in the comments" paragraph.

## Glossary

Terms follow Live 11. Words marked * are this document's own, used where Live has no name for the stored thing.

| term | meaning |
|---|---|
| **Live Set**, **set** | the `.als` file. A **project** is the folder around it (`Samples/`, `Backup/`, ...) (1.4) |
| **Arrangement**, **Session** | Live's two views: a timeline per track, and a grid of clip slots (3.2) |
| **clip** | a piece of MIDI (`MidiClip`) or a section of an audio file (`AudioClip`) on a track (6) |
| **clip slot** | one cell of the Session grid: a track x a scene; may hold a clip (8.2) |
| **scene** | a row of the Session grid, launched as a whole (8.3) |
| **take lane** | a lane below an arrangement track holding recorded or copied takes for comping (8.4) |
| **freeze** | a track rendered to audio, its devices kept but bypassed; **flatten** replaces it with the audio (8.5) |
| **start / end marker**, **loop brace** | the clip region that plays, and the looped part of it (6.1) |
| **warp marker** | a pin between a beat in the clip and a time in the audio file (6.2) |
| **locator** | a named point in the Arrangement (11) |
| **device**, **rack**, **chain** | an effect / instrument on a track; a device holding parallel chains of devices (10, 10.4) |
| **macro** | one of a rack's 16 knobs that drive mapped parameters (10.4) |
| **drum pad** | one note of a Drum Rack, with its own chain (10.4) |
| **automation**, **clip envelope** | parameter changes over song time on a track (9), or over clip time inside a clip (6.3) |
| **return track**, **send** | an effect track fed only by sends; the per-track amount sent to it (7.3) |
| **song beats** * | time in quarter notes from the start of the Arrangement (2.5) |
| **clip time** * | time inside a clip: beats when the clip is warped, file seconds when not (6.1) |
| **file seconds** * | seconds from the start of an audio file (6.1) |
| **pointee id** * | the document-wide `Id` of an automatable or referable object, referenced by `PointeeId` (2.3) |
| **parameter record** * | the element of one automatable parameter: `Manual` value + `AutomationTarget` (+ ...) (2.4) |
| **default event** * | the first event of an envelope, at time -63072000: the value before the first point (2.6) |
