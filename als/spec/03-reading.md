# 3 Reading a set

**Words used.** *song beats* = beats (quarter notes) from the start of the Arrangement. *inferred* = a guess that
fits the data. Everything still open is collected in [Appendix C](C-open.md).

## 3.1 Pipeline

A converter can follow these steps top to bottom.

1. **Unpack** the gzip, parse the XML, check `Ableton/@MinorVersion` (1.1, 1.2).
2. **Index the pointees** (2.3): a map from pointee id to parameter record. Automation, clip envelopes and MIDI
   controller envelopes resolve through it.
3. **Song** (4): the tempo map and signature map from the master track's envelopes (4.1), the arrangement loop
   (4.2), grooves (4.3), key (4.4).
4. **Tracks** (5) in document order: kind, name, colour, group membership (`TrackGroupId`), frozen or not. Return
   tracks are in the same list; the master is separate (5.1).
5. **Mixer and routing** per track (7): volume, pan, mute, solo, sends, output. Resolve `Track.<id>` targets by
   track `@Id` (2.2).
6. **Devices** per track (10): kind, on / off, parameter values; plugin state as a blob.
7. **Clips** (6, 8): per track the arrangement clips (8.1), the take lanes (8.4) and the clip slots (8.2). Per
   clip: position, loop, warp, file or notes, clip envelopes.
8. **Automation** (9): every `AutomationEnvelope` -> its target parameter -> events in song beats.
9. **Locators** (11).

## 3.2 Arrangement and Session

A set holds both of Live's views at once, and they are independent:

- The **Arrangement** is a timeline per track: clips at song-beat positions (8.1), automation in song beats (9).
  It is what plays when the user presses play in the Arrangement, and what "the song" means for an export.
- The **Session** is a grid of clip slots, tracks x scenes (8.2, 8.3). It is a palette of material: carry it as
  clips with their track and scene, do not place it on the timeline.

A track plays the Arrangement unless a Session clip was launched on it (Live then lights "Back to Arrangement").
`<Track>/SavedPlayingSlot` says which: -1 or -2 = the Arrangement, a slot index = the Session clip in that slot,
also when the transport is stopped (8.2). For "the song", read the Arrangement anyway; report tracks that were
following a Session clip.

## 3.3 Recipe: what plays on a track at song beat x

1. **Frozen track** (`<Track>/Freeze` true): Live plays the render in `DeviceChain/FreezeSequencer` and bypasses
   the devices. Use either the render or the original clips + devices (8.5).
2. Otherwise find the **arrangement clip** with `CurrentStart <= x < CurrentEnd` (8.1). Clips of one track never
   overlap.
3. Skip it if it is **muted** (`Disabled` true, 6.1).
4. **Clip time** at x: the formula in 6.1 (`Loop`). Audio: clip beat -> file seconds through the warp markers,
   and which file (6.2). MIDI: the notes with `Time <= t < Time + Duration` sound (6.1).
5. Apply the clip's gain, pitch and fades (6.2: smoothstep curves, lengths in clip time) and its clip envelopes
   (6.3): a Session clip envelope sets the value, an arrangement clip envelope modulates it (-1 .. 1).
6. Apply the track's devices (10), then the mixer (7.1) with each parameter's value at x (automation, 9.1;
   volume moves in fader position, pan with the pan law of 7.1).
7. Send the result to the output target (7.2) and, through the sends, to the return tracks (7.3).

Take lanes (8.4) do **not** play: only the main lane does. A comp is already copied into the main lane.

## 3.4 Song beats -> seconds

Everything on the Arrangement is in song beats. Wall-clock time needs the tempo map (4.1):

```
seconds(x) = integral from 0 to x of 60 / bpm(b) db
constant tempo:  seconds(x) = x * 60 / bpm        sample position = seconds * the target's sample rate
between two tempo points Live holds the tempo for each 16th note (4.1):
                 seconds(x) = sum over the quarters q = 0, 0.25, ... below x of 0.25 * 60 / bpm(q)
                              (the last quarter only up to x)
```

## 3.5 Two copies of one value

Some values are stored twice. From `at_tempo.als`, the song tempo after a tempo point of 140 BPM was drawn:

```xml
<MasterTrack>
  ...
  <AutomationEnvelope Id="1">
    <EnvelopeTarget>
      <PointeeId Value="8" />                       <!-- the master mixer's Tempo, below -->
    </EnvelopeTarget>
    <Automation>
      <Events>
        <FloatEvent Id="79" Time="-63072000" Value="140" />   <!-- the envelope: 140 BPM. THIS WINS -->
        <FloatEvent Id="78" Time="8" Value="140" />
      </Events>
      ...
  <DeviceChain>
    <Mixer>
      ...
      <Tempo>
        <Manual Value="120" />                      <!-- stale copy: drawing automation does not update it -->
        ...
        <AutomationTarget Id="8">...</AutomationTarget>
```

The same rule for every pair:

| value | copies | read |
|---|---|---|
| song tempo | the master's tempo envelope; `Mixer/Tempo/Manual` | the envelope (4.1) |
| time signature | the master's signature envelope; `Mixer/TimeSignature/Manual` | the envelope (4.1) |
| any automated parameter | its envelope; `Manual` | the envelope (2.4) |
| arrangement clip start | `@Time`; `CurrentStart` | equal in every clip; `CurrentStart` (6.1) |
| track name | `Name/EffectiveName`; `Name/UserName` | `EffectiveName`, the name Live shows (5.2) |
| routing | `Target`; `UpperDisplayString` / `LowerDisplayString` | `Target`; the strings are a display cache (7.2) |
| file location | `RelativePath` (+ `RelativePathType`); `Path` | `RelativePath` first, `Path` if that fails (6.2) |

## 3.6 Evidence

| topic | test sets |
|---|---|
| envelope wins over `Manual` | at_tempo, at_sig_change, so_tempo_frac |
| `SavedPlayingSlot` after Session recording / playback | tk_rec_audio, tk_rec_midi, tk_rec_midi2, cc_*, sc_playing, sc_stopped, sc_back_arr, sc_back_arr_play |
| clips never overlap, `@Time` = `CurrentStart` | all 151 clip lists in the corpus |
| tempo between points (audio probes) | pv_tempo_up, pv_tempo_down, pv_tempo_curve |
