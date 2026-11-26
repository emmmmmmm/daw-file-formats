# 6 Clips

A **clip** is a piece of music on a track: MIDI notes (`MidiClip`) or a section of an audio file (`AudioClip`).
The same clip element appears in four places: a session clip slot, the arrangement, a take lane and the freeze
sequencer. *Where* a clip sits is chapter 8; this chapter covers what a clip contains and how to work out what
it plays.

Paths in this chapter are relative to the clip element (`<Clip>` = `AudioClip` or `MidiClip`).

**Questions this chapter answers**

| question | section |
|---|---|
| where does an arrangement clip start and end? | 6.2 |
| which part of its content plays at a given moment? (loop, start marker) | 6.3 |
| which second of the audio file is that? (warp markers) | 6.4 |
| which file is it, and where is it on disk? | 6.5 |
| gain, pitch, warp mode, fades, reverse | 6.6 |
| notes, note expressions (MPE), bank / program | 6.7 |
| clip envelopes | 6.8 |
| which recording pass (take) did it come from? | 6.9 |
| name, colour, mute, launch settings, groove | 6.10 |
| what can be ignored | 6.11 |

## 6.1 Time frames

Three time frames meet in a clip. Words marked * are this document's own.

| frame | unit | used by |
|---|---|---|
| **song beats** * | quarter notes from the arrangement start | `Time`, `CurrentStart`, `CurrentEnd` (arrangement clips) |
| **clip time** * | **beats** when `IsWarped` is true, **seconds** of the file when false | `Loop/*`, note times, envelope events, warp markers (`BeatTime`) |
| **file seconds** * | seconds from the start of the audio file | warp markers (`SecTime`) |

For a warped clip, one song beat is one clip beat: the clip follows the song tempo. Converting song beats to
wall-clock seconds needs the tempo map (chapter 4); nothing in this chapter does that, except the unwarped
case in 6.3.

## 6.2 Position on the timeline

| field | meaning | evidence |
|---|---|---|
| `CurrentStart` | arrangement clip: start, in song beats | md_arr, sa_arr, au_split, tl_comp |
| `CurrentEnd` | arrangement clip: end, in song beats. Length on the timeline = `CurrentEnd` - `CurrentStart` | same |
| `Time` attribute | equals `CurrentStart` in every arrangement clip seen (20 clips). Read `CurrentStart` | same |

**Session clips** (in a clip slot) have no position: `Time` and `CurrentStart` are 0 and `CurrentEnd` equals
`Loop/LoopEnd` (md_clip_loop, md_loop_start1, wp_double). Ignore all three there.

Clips of one track do not overlap: an edit that would overlap them shortens or splits the clip underneath
(au_split, tl_comp).

## 6.3 Which content plays: loop and markers

All `Loop/*` values are in **clip time** (6.1).

| field | loop on (`Loop/LoopOn` true) | loop off |
|---|---|---|
| `LoopStart` | loop start | **start marker** |
| `LoopEnd` | loop end | **end marker** |
| `StartRelative` | start marker - loop start (there is no start-marker field) | 0 in every case seen |
| `OutMarker` | end marker | *not used*: stale values (20 on freeze clips) |
| `HiddenLoopStart/End` | see 6.12 | see 6.12 |

Evidence: md_clip_loop (loop 0.5..3, start marker 0 -> `StartRelative` -0.5, `OutMarker` 4), md_start_marker
(start marker 2 -> `StartRelative` 2), md_loop_start1; loop off: au_split, tl_comp (the right-hand pieces of a
split start at `LoopStart` 2 / 1 / 3), the freeze tail clip (4..4.5495).

### Recipe: clip time at a song beat

For an arrangement clip and a song beat `x` with `CurrentStart <= x < CurrentEnd`:

```
u = x - CurrentStart                     # beats since the clip started

loop off:  t = LoopStart + u             # plays start marker .. end marker once
loop on:   S = LoopStart + StartRelative # start marker
           L = LoopEnd - LoopStart
           if S + u < LoopEnd:  t = S + u
           else:                t = LoopStart + (S + u - LoopStart) mod L
```

- With the loop off, `LoopEnd - LoopStart` equals the timeline length (confirmed on all split and comp pieces).
- With the loop on, the start marker may lie before the loop (md_clip_loop: plays 0..3, then 0.5..3 again).
  *Inferred*: the wrap-around follows Live's documented loop behaviour, but every looped arrangement clip in the
  corpus is exactly one loop long, so the `mod` branch is not observed yet.
- **Unwarped clips** (`IsWarped` false): clip time is file seconds, so `u` must be seconds too:
  `u = seconds(x) - seconds(CurrentStart)` via the tempo map. au_warp_off: the loop values switched from beats to
  seconds (`LoopEnd` 4 -> 2) while the clip kept 0..4 song beats at 120 BPM (= 2 s). *Sampled*; with tempo
  changes inside the clip: not tested.

A session clip plays the same way from the moment it is launched, with `u` counted from the launch.

## 6.4 Clip beats -> file seconds: warp markers

Audio clips only. `WarpMarkers/WarpMarker Id SecTime BeatTime` maps clip beats (`BeatTime`) to file seconds
(`SecTime`).

### Recipe

1. Sort the markers by `BeatTime` (they are stored in order; `Id`s are not positions and churn on edits).
2. For a clip beat `t` between two markers, interpolate linearly:
   `sec = s1 + (t - b1) * (s2 - s1) / (b2 - b1)`.
3. After the last marker, extend with the slope of the **last pair**; before the first, with the slope of the
   **first pair**.
4. Sample index = `sec * SampleRef/DefaultSampleRate` (the file's own rate; `DefaultDuration` = its length in
   samples).

The extra marker: Live always keeps one marker **1/32 beat after the last real one**, only to store the tempo of
the last segment (Seg. BPM). That pair's slope is the clip's own tempo: `0.015625 beats / 0.0104167 s = 1.5
beats/s = 90 BPM` (sa_clip). Evidence: wp_seg_bpm (100 BPM), wp_double (`*2` -> 180), wp_half (`:2` -> 45),
wp_markers (two user markers; the tempo marker moved to last + 1/32).

Checks that make this solid:
- sa_clip: 235200 samples at 44100 Hz = 5.333 s = 8 beats at 90 BPM = the clip's loop end.
- ext_sample: 109189 samples at 48000 Hz = 2.2748 s; Live placed a marker at (2.2748 s, beat 4), so the file
  reads as 105.5 BPM, which Live then also adopted as the song tempo.
- au_reverse: the loop starts at clip beat 0.5495, *before* the first marker (beat 4.5495). Extending backwards
  with the first pair's slope (120 BPM) gives 0.2748 s .. 2.2748 s: exactly the last 2 s of the reversed file,
  i.e. the 2 s the clip played before reversing. (*Sampled*: the only case with a first marker after beat 0.)

`SavedWarpMarkersForStretched` holds the markers while warping is off (au_warp_off): not used for playback,
only kept for turning warp back on.

### Worked example (sa_arr)

Song tempo 90. The arrangement clip has `CurrentStart` 4, `CurrentEnd` 12, loop on, 0..8, `StartRelative` 0,
markers (0 s, 0) and (0.0104167 s, 0.015625). What plays at song beat 6?

- 6.3: `u` = 2, start marker `S` = 0, `S + u` = 2 < 8 -> clip beat 2.
- 6.4: past the last marker, slope 0.0104167 / 0.015625 = 0.6667 s per beat -> 1.3333 s.
- Sample 1.3333 * 44100 = 58800 of `80s Beat 90 bpm.wav`.

## 6.5 The audio file: `SampleRef`

| field | meaning |
|---|---|
| `SampleRef/FileRef/RelativePathType` | how to read `RelativePath`, see below |
| `SampleRef/FileRef/RelativePath` | path with `/` separators |
| `SampleRef/FileRef/Path` | absolute path on the machine that saved the set (contains the user name: Appendix E) |
| `SampleRef/FileRef/Type` | 1 in every case (meaning unknown) |
| `SampleRef/FileRef/LivePackName`, `LivePackId` | the pack for type 5 (`Core Library`, `www.ableton.com/0`) |
| `SampleRef/FileRef/OriginalFileSize` | file size in bytes |
| `SampleRef/FileRef/OriginalCrc` | a checksum, 16-bit range; algorithm unknown |
| `SampleRef/LastModDate` | file modification time, Unix seconds |
| `SampleRef/DefaultDuration` | length in samples |
| `SampleRef/DefaultSampleRate` | sample rate of the file |

### Recipe: find the file

1. By `RelativePathType`:

   | type | `RelativePath` is relative to | evidence |
   |---|---|---|
   | 3 | the project folder (the folder holding the `.als`): `Samples/Recorded/...`, `Samples/Processed/...` | tk_rec_audio, fz_freeze, au_reverse |
   | 1 | the project folder too, but outside it: `../../../../../Documents/OpenPT_ext/ext.wav` | ext_sample (*sampled*) |
   | 5 | the root of the Live Pack named in `LivePackName`; the Core Library is at `<Live install>/Resources/Core Library` | sa_clip, fz_freeze (device preset) |

   Other type values have not been seen.
2. If that fails (moved project, other machine), try `Path`.
3. Check the match with `OriginalFileSize` (and `DefaultDuration` / `DefaultSampleRate` against the file header).

Every clip carries its own full `SampleRef`, even when two clips use the same file (sa_two).

## 6.6 Audio clip fields

| field | meaning | evidence |
|---|---|---|
| `SampleVolume` | clip gain, **linear amplitude**: 1 = 0 dB, 1.58489585 = +4 dB | au_gain |
| `PitchCoarse` | transpose in semitones | au_pitch (3) |
| `PitchFine` | detune in cents | au_pitch (20) |
| `IsWarped` | warp on; switches the clip-time unit (6.1) | au_warp_off |
| `WarpMode` | 0 Beats, 1 Tones, 2 Texture, 3 Re-Pitch, 4 Complex, 6 Complex Pro (5 unused) | wp_* |
| `TransientResolution` | Beats "Preserve": 3 = 1/8, 6 = Transients; *inferred* 0 1 Bar, 1 1/2, 2 1/4, 4 1/16, 5 1/32 | wp_params |
| `TransientLoopMode` | Beats loop mode: 0 Off; 1 / 2 the two loop modes (not told apart) | wp_params |
| `TransientEnvelope` | Beats envelope, 0..100 | wp_params |
| `GranularityTones` | Tones grain size | wp_params |
| `GranularityTexture`, `FluctuationTexture` | Texture grain size, flux | wp_params |
| `ComplexProFormants`, `ComplexProEnvelope` | Complex Pro formants (0..100), envelope | wp_params |
| `Ram` | RAM mode | wp_ram |
| `HiQ` | high-quality interpolation | wp_hiq_fade |
| `Fade` | the short click-free fades at the clip edges are on | wp_hiq_fade |

All warp-mode parameters are stored as the values shown in the UI, and each mode keeps its own values when
the mode changes: read only the ones that belong to `WarpMode`.

**Fades** (`Fades/*`, arrangement clips):

| field | meaning | evidence |
|---|---|---|
| `FadeInLength`, `FadeOutLength` | fade lengths in beats; 0 = no fade | au_fade_in (0.9925), au_fade_out |
| `FadeInCurveSkew/Slope`, `FadeOutCurveSkew/Slope` | curve shape; meaning not decoded (au_fade_curve: skew 0.0477, slope -0.9) | au_fade_curve (*sampled*) |
| `IsDefaultFadeIn/Out` | the edge has the short default fade (a split sets it on the new edges); off together with `Fade` false | au_split, wp_hiq_fade |
| `CrossfadeInState` | 1 on the right-hand clip of a crossfade | au_xfade |

**Crossfades**: there is no crossfade object. au_xfade: the left clip ends at the cut (2.5) with
`FadeOutLength` 1; the right clip has `CrossfadeInState` 1 and no fade-in length. How the 1 beat is placed around
the cut is *not decoded* (6.12).

**Reverse** has no flag. Live renders a new file `Samples/Processed/Reverse/<name> R.wav`, points `SampleRef` at
it and mirrors the loop and markers (au_reverse). A reader just plays the referenced file.

## 6.7 MIDI clip content

**Notes** are grouped by key: `Notes/KeyTracks/KeyTrack Id` with `MidiKey` (MIDI note number) and
`Notes/MidiNoteEvent` elements:

| attribute | meaning |
|---|---|
| `Time` | start in **clip time** (beats); the same frame as the loop values, so notes do not move when the loop does |
| `Duration` | beats |
| `Velocity` | 1..127 |
| `VelocityDeviation` | Live 11 velocity range (random spread); 0 = none |
| `OffVelocity` | release velocity, default 64 |
| `Probability` | 0..1 chance that the note plays |
| `IsEnabled` | false = the note is muted (md_note_mute) |
| `NoteId` | the note's identity inside the clip; new ones come from `NoteIdGenerator/NextId` |

**Note expressions (MPE)**: `Notes/PerNoteEventStore/EventLists/PerNoteEventList Id NoteId CC` holds
`Events/PerNoteEvent TimeOffset Value` (+ curve controls, 0.5 = straight).

| `CC` | expression | value |
|---|---|---|
| -2 | pitch | about 170.7 per semitone (8192 / 48: a +-48 semitone range) |
| -1 | pressure | 0..127 |
| 74 | slide | 0..127 |

`NoteId` points at the `MidiNoteEvent` it belongs to; `TimeOffset` is in beats from the note start (mp_pitch,
mp_press, mp_slide). Live 11 does not send these out through a MIDI port (cc_mpe, cc_mpe2).

**Bank and program**: `BankSelectCoarse`, `BankSelectFine`, `ProgramChange` (-1 = off; else the raw 0-based
value), sent at clip launch as CC 0, CC 32, program change, in that order (cc_bank).

## 6.8 Clip envelopes

`Envelopes/Envelopes/ClipEnvelope Id` modulates one parameter while the clip plays:

- `EnvelopeTarget/PointeeId`: the target parameter (resolve it as in chapter 2). On a MIDI track this can also be a
  MIDI controller, `ControllerTargets.N`: pitch bend `.0`, channel pressure `.1`, **CC n = `.(n+2)`** (chapter 9).
- `Automation/Events`: `FloatEvent Time Value`, `Time` in **clip time**, `Value` in the parameter's stored unit
  (volume linear, pan -1..1, filter frequency in Hz, pitch bend -8192..8191).
- The first event, at `Time` -63072000, is the value before the first point (chapter 2). A step is two events at
  the same time. With a single real point, the envelope is a constant.

Session and arrangement clips use the same element (sa_env, ce_arr). How clip envelopes combine with track
automation is chapter 9.

## 6.9 Takes: `TakeId`

The recording pass a clip comes from, linking arrangement clips to their take lanes (chapter 8).

**Reading**: treat `TakeId` <= 0 as "no take", unless a take-lane clip carries the same Id. Values of 0 and 1 on
clips that were never recorded appear without a clear rule (tk_* cases).
**Writing**: -1 for new clips.

## 6.10 Common fields

| field | meaning | evidence |
|---|---|---|
| `Name` | clip name | au_name |
| `Annotation` | the clip's info text | |
| `Color` | palette index, as for tracks (chapter 2) | md_clip_color |
| `Disabled` | true = clip **muted** (note: the opposite sense to the mixer's `Speaker`) | md_clip_mute |
| `LaunchMode` | 0 Trigger, 1 Gate, 2 Toggle, 3 Repeat (LOM order; 1 confirmed, others *inferred*) | md_clip_launch |
| `LaunchQuantisation` | LOM enum as-is, 0 = global | md_clip_launch (8) |
| `Legato` | legato mode | md_clip_launch |
| `VelocityAmount` | 0..1, how much note velocity affects clip volume | md_clip_launch |
| `TimeSignature/TimeSignatures/RemoteableTimeSignature` | the clip's own signature as plain `Numerator` / `Denominator` (unlike the song's encoded value, chapter 4) | md_clip_sig |
| `GrooveSettings/GrooveId` | the groove from the song's groove pool (chapter 4); -1 = none | gv_groove |
| `FollowAction/*` | follow actions; *not tested* | |

## 6.11 Not clip data

Safe to ignore when reading:

- **Ids**: the clip's own `Id` is a list position and changes on edits: moving or reversing a clip re-creates it
  with a new Id (au_move, au_reverse). `KeyTrack` Ids and envelope event Ids churn too. Never use them as
  identities.
- **View state**: `LomId`, `LomIdView`, `ScrollerTimePreserver`, `TimeSelection`, `Grid`, `NoteEditorFold*`,
  `ExpressionGrid`.
- **Browser and cache data**: `SampleRef/SourceContext` (the browser entry the file came from; its inner
  `FileRef Id` changes on every save), `Onsets` (edited transients, affect Beats mode only), `MarkersGenerated`,
  `ClipFadesAreInitialized`.
- **Freeze bookkeeping**: `FreezeStart`, `FreezeEnd` (0 outside frozen tracks).

## 6.12 Open

- `HiddenLoopStart/End`: they look like the loop brace while the loop is off (au_split: 0..4), but with the loop
  on they do not match the start marker (md_start_marker: hidden 0, start marker 2). Not needed for playback.
- `OutMarker` with the loop off (20 on freeze clips): stale value?
- Looped arrangement clips longer than one loop (6.3 `mod` branch): not in the corpus yet.
- Unwarped clips under tempo changes.
- Fade units on unwarped clips (beats or seconds?), the fade curve fields, crossfade placement around the cut.
- `Sync`, `IsSongTempoMaster`, `FileRef/Type`, the `OriginalCrc` algorithm, `TransientLoopMode` 1 vs 2.
