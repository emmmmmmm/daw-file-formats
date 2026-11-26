# 3 Reading a set

The pipeline from file to "what plays where", with pointers to the chapter for each step. A converter can follow
it top to bottom.

**Questions this chapter answers**

| question | section |
|---|---|
| in which order do I read things? | 3.1 |
| Arrangement or Session: which one is "the song"? | 3.2 |
| what plays on a track at song beat x? | 3.3 |
| how do I get from song beats to seconds? | 3.4 |
| which values have two copies, and which wins? | 3.5 |

## 3.1 Pipeline

1. **Unpack** the gzip, parse the XML, check `@MinorVersion` (1.1, 1.2).
2. **Index pointees** (2.3): a map from pointee ID to parameter record. Envelopes, clip envelopes and controller
   targets resolve through it.
3. **Song** (4): tempo map and signature map from the master track's envelopes, loop, grooves.
4. **Tracks** (5) in document order: kind, name, colour, group membership (`TrackGroupId`), frozen state.
   Returns are in the same list; the master is separate.
5. **Mixer and routing** per track (7): volume, pan, mute, solo, sends, output target. Resolve
   `Track.<id>` targets by track Id.
6. **Devices** per track (10): identity, on / off, parameter values; plugin state as a blob.
7. **Clips** (6, 8): for every track, the arrangement clips (8.2), the take lanes (8.5) and the clip slots
   (8.3). For each clip: position, loop, warp, file or notes, envelopes.
8. **Automation** (9): every `AutomationEnvelope` -> its target parameter -> events in song beats.
9. **Locators** (11).

## 3.2 Arrangement and Session

A set holds both views at once, and they are independent:

- The **Arrangement** is a timeline per track: clips at song-beat positions (8.2), automation in song beats (9).
  This is what plays when the user presses play in the Arrangement, and what an export of "the song" means.
- The **Session** is a grid of clip slots (tracks x scenes, 8.3). Nothing in the set says which slot is playing
  or will play: it is a palette of material. Carry it as clips with their slot and scene; do not place it on a
  timeline.

A track plays the Arrangement unless a Session clip was launched on it ("Back to Arrangement"). Whether that
state is saved is *open* (`SavedPlayingSlot`, `SavedPlayingOffset`, 8.3). Assume the Arrangement.

## 3.3 Recipe: what plays on a track at song beat x

1. **Track is frozen** (`<Track>/Freeze` true): the rendered audio in
   `DeviceChain/FreezeSequencer/Sample/ArrangerAutomation/Events` is what Live plays, with the devices bypassed.
   A reader may use either the rendered audio or the original clips + devices (8.6).
2. Otherwise take the arrangement clip with `CurrentStart <= x < CurrentEnd` (clips of one track do not overlap,
   6.2). The track's arrangement clips are in `DeviceChain/MainSequencer/Sample/ArrangerAutomation/Events`
   (audio track) or `.../ClipTimeable/ArrangerAutomation/Events` (MIDI track) (8.2).
3. Skip it if the clip is muted (`Disabled` true, 6.10).
4. Clip time at x: 6.3. For audio, the file position: 6.4, the file: 6.5. For MIDI, the notes whose
   `Time <= t < Time + Duration` sound (6.7).
5. Apply the clip's own gain / pitch / fades (6.6) and clip envelopes (6.8).
6. Apply the track's devices (10), then the mixer (7) with the automation value at x (9).
7. Route the result to the output target (7.3); sends go to the returns (7.4).

Take lanes (8.5) do **not** play: only the main lane does. The comp result is already in the main lane.

## 3.4 Song beats -> seconds

Everything on the Arrangement is in song beats. Wall-clock time needs the tempo map (4.2):

```
seconds(x) = integral from 0 to x of 60 / bpm(b) db
```

With a constant tempo: `seconds(x) = x * 60 / bpm`. Sample position = `seconds * sample rate` of the target.
How Live interpolates between two tempo points is *not decoded* (4.2).

## 3.5 Two copies of one value

| value | copies | which wins |
|---|---|---|
| song tempo | `MasterTrack/.../Mixer/Tempo/Manual`, the default event of its envelope | the **envelope** (at_tempo); `Manual` follows API changes only |
| time signature | `MasterTrack/.../Mixer/TimeSignature/Manual`, its envelope | the **envelope**: `Manual` stayed 201 (4/4) in all 8 signature cases |
| any automated parameter | `Manual`, the envelope | the envelope (2.4) |
| arrangement clip start | `@Time`, `CurrentStart` | equal in every clip; read `CurrentStart` (6.2) |
| track name | `Name/UserName`, `Name/EffectiveName` | `EffectiveName` is what Live shows (5.2) |
| routing | `Target`, `UpperDisplayString` / `LowerDisplayString` | `Target`; the strings are a display cache (7.3) |
| file location | `RelativePath`, `Path` | `RelativePath` first (6.5) |

## 3.6 Open

- Saved "Back to Arrangement" state.
- Tempo interpolation between automation points.
