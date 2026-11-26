# 5 Tracks

Paths in this chapter are relative to a track element (`<Track>`) unless they start at `LiveSet`.

**Questions this chapter answers**

| question | section |
|---|---|
| which tracks exist, of which kind, in which order? | 5.1 |
| what is a track called, which colour? | 5.2 |
| arm, monitoring, delay, freeze state | 5.3 |
| which tracks are in a group? | 5.4 |
| what is inside a track element? | 5.5 |

## 5.1 Track list

`LiveSet/Tracks` holds the tracks **in display order** (document order). The master and the pre-hear (cue)
channel are separate elements.

| element | kind | evidence |
|---|---|---|
| `Tracks/AudioTrack` | audio track | base |
| `Tracks/MidiTrack` | MIDI track (with or without an instrument) | tr_midi |
| `Tracks/GroupTrack` | group track: no clips, a mixer that its members feed | gr_group |
| `Tracks/ReturnTrack` | return track; **in the same list**, after the other tracks | tr_return, tr_return2 |
| `LiveSet/MasterTrack` | master: mixer, song parameters (4), devices | base |
| `LiveSet/PreHearTrack` | cue / preview channel: a mixer only (7.6) | mx_cue_vol |

Track `@Id`s are unique across all four kinds and stable (deleting a track does not renumber the rest:
tr_delete). They are referenced by routing (7.3), sidechains (10.6) and `TrackGroupId` (5.4).

A **group** track sits **before** its members in the list (gr_group: the new `GroupTrack Id="16"` was inserted
before tracks 14 and 15). Nesting follows from `TrackGroupId`.

## 5.2 Name and colour

| field | meaning | evidence |
|---|---|---|
| `Name/EffectiveName` | the name Live shows. Automatic names are `<position>-<kind>` (`1-Audio`, `2-MIDI`) or the instrument / sample name (`2-Operator`), and **renumber** when tracks are added, deleted or grouped | t_smoke, tr_delete, gr_group |
| `Name/UserName` | the name the user typed; "" = automatic | t_smoke |
| `Name/Annotation` | the track's info text | |
| `Name/MemorizedFirstClipName` | *not tested* | |
| `Color` | palette index (2.7) | tr_color |

Read `EffectiveName`.

## 5.3 Track state

| field | meaning | evidence |
|---|---|---|
| `DeviceChain/MainSequencer/Recorder/IsArmed` | record arm. Loading an instrument arms the MIDI track automatically | tr_arm, dv_operator |
| `DeviceChain/MainSequencer/MonitoringEnum` | monitoring: 0 In, 1 Auto, 2 Off | tr_monitor_in, tr_monitor_auto |
| `DeviceChain/MainSequencer/Recorder/TakeCounter` | the last take number (8.5) | tk_* |
| `TrackDelay/Value` | track delay: ms (`IsValueSampleBased` false) or samples (true, *not tested*); positive = later | tr_delay (10) |
| `Freeze` | the track is frozen (8.6) | fz_freeze |
| `TrackUnfolded` | group track open (true) or folded; view state for other kinds | gr_fold |
| `TrackGroupId` | Id of the group track this one belongs to; -1 = none | gr_group |
| `LinkedTrackGroupId` | *not tested* | |
| `SavedPlayingSlot`, `SavedPlayingOffset` | -1 / 0 in every set; *meaning open* (3.2) | |

Mute and solo are mixer values (7.2). "Deactivating" a track in the API (`track_activator`) is the same switch as
mute (tr_off = tr_mute).

## 5.4 Groups

A track belongs to the group whose `@Id` its `TrackGroupId` holds. Members route their output to
`AudioOut/GroupTrack` (displayed "Group", 7.3) when grouped. The group's own mixer (7) applies to the sum, then
it routes on like any track. Groups nest: a group track can have a `TrackGroupId` itself (*not tested*).

## 5.5 Inside a track

| path | content | chapter |
|---|---|---|
| `AutomationEnvelopes/Envelopes` | the track's automation | 9 |
| `TakeLanes/TakeLanes` | take lanes | 8.5 |
| `DeviceChain/AudioInputRouting`, `MidiInputRouting`, `AudioOutputRouting`, `MidiOutputRouting` | routing | 7.3 |
| `DeviceChain/Mixer` | volume, pan, sends, mute, solo, crossfade assign | 7 |
| `DeviceChain/MainSequencer` | clip slots, arrangement clips, recorder, monitoring; on MIDI tracks also `MidiControllers` (9.4) | 8 |
| `DeviceChain/FreezeSequencer` | the frozen render (same shape as `MainSequencer`) | 8.6 |
| `DeviceChain/DeviceChain/Devices` | the device chain | 10 |

`MainSequencer` holds the arrangement clips in `Sample/ArrangerAutomation/Events` (audio track) or
`ClipTimeable/ArrangerAutomation/Events` (MIDI track). Group, return and master tracks have no
`MainSequencer` (they have a `FreezeSequencer` that stays empty in the corpus). A group track has
`Slots/GroupTrackSlot`, one per scene (the group's scene-launch buttons, no content seen).

MIDI tracks also carry `PitchbendRange` (*not tested*) and `ReWireSlaveMidiTargetId` (legacy, ignore).

## 5.6 Open

- `TrackDelay` in samples, negative delays.
- Nested groups.
- `SavedPlayingSlot` / `SavedPlayingOffset`, `MemorizedFirstClipName`, `LinkedTrackGroupId`.
