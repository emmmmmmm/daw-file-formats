# 8 Arrangement and Session

*Where* clips sit. What a clip contains is chapter 6. Paths are relative to a track (`<Track>`).

**Questions this chapter answers**

| question | section |
|---|---|
| where are a track's arrangement clips? | 8.2 |
| which clip is in which Session slot? | 8.3 |
| scenes: names, tempo, signature | 8.4 |
| take lanes and comping: which clip came from which take? | 8.5 |
| a frozen track: what plays, what is kept? | 8.6 |
| what happens to clips on split, move, reverse? | 8.7 |

## 8.1 Overview

| container | holds | path |
|---|---|---|
| arrangement, audio track | `AudioClip`s at song-beat positions | `DeviceChain/MainSequencer/Sample/ArrangerAutomation/Events` |
| arrangement, MIDI track | `MidiClip`s | `DeviceChain/MainSequencer/ClipTimeable/ArrangerAutomation/Events` |
| Session | one slot per scene, each empty or one clip | `DeviceChain/MainSequencer/ClipSlotList/ClipSlot` |
| take lanes | clips per lane | `TakeLanes/TakeLanes/TakeLane/ClipAutomation/Events` |
| freeze render | `AudioClip`s | `DeviceChain/FreezeSequencer/Sample/ArrangerAutomation/Events` (+ its `ClipSlotList`) |

The clip element is the same in all of them (6).

## 8.2 Arrangement clips

The `Events` list holds the track's arrangement clips, in time order (*observed*; sort by `CurrentStart` to be
safe). Each clip's position is `CurrentStart` .. `CurrentEnd` in song beats (6.2). Clips of one track do not
overlap.

The clips' list `@Id`s are not identities: moving or reversing a clip re-creates it with a new Id (au_move,
au_reverse); a split gives the right-hand part the next free Id (au_split).

## 8.3 Session clip slots

`DeviceChain/MainSequencer/ClipSlotList/ClipSlot@Id` = the **scene index** (0-based), one slot per scene, in
every track with a `MainSequencer`. The same list exists in `FreezeSequencer`.

| field | meaning | evidence |
|---|---|---|
| `ClipSlot/ClipSlot/Value` | empty, or one `MidiClip` / `AudioClip` | md_clip, sa_clip |
| `ClipSlot/HasStop` | the slot shows a stop button (true by default); *not tested* | |
| `ClipSlot/NeedRefreeze` | freeze bookkeeping (8.6); not content | fz_freeze |

A Session clip has no position (`Time`, `CurrentStart` 0, 6.2) and plays from its start marker when launched.
Duplicating a slot copies the clip into the next slot (md_dup_slot).

**Nothing records which slot is playing.** `<Track>/SavedPlayingSlot` (-1) and `SavedPlayingOffset` (0) never
changed in the corpus (*open*: maybe the state of a track that left the Arrangement, 3.2).

## 8.4 Scenes

`LiveSet/Scenes/Scene@Id` = scene index; document order = row order. Adding, deleting or duplicating a scene adds
or removes a `ClipSlot` in **every** track (both sequencers) (sc_create, sc_delete, sc_dup).

| field | meaning | evidence |
|---|---|---|
| `Name` | scene name; "" = none | sc_name |
| `Color` | palette index, -1 = none (2.7) | sc_color |
| `Tempo`, `IsTempoEnabled` | tempo set when the scene launches, if enabled | sc_tempo (140) |
| `TimeSignatureId`, `IsTimeSignatureEnabled` | signature set on launch, encoded as in 4.3 (201 = 4/4) | (default only) |
| `Annotation` | info text | |
| `FollowAction/*` | scene follow actions (Live 11): `FollowTime`, `FollowActionA/B`, `FollowChanceA/B`, `JumpIndexA/B`, `LoopIterations`, `IsLinked`, `FollowActionEnabled`; *not tested* | |

## 8.5 Take lanes and comping

Live 11 comping: recordings in the Arrangement create **take lanes** below the track; the user picks ranges from
the lanes, which are **copied** into the main lane.

| field | meaning | evidence |
|---|---|---|
| `TakeLanes/TakeLanes/TakeLane@Id` | one lane | tl_lane, tk_rec_arr |
| `TakeLane/Name` | lane name ("Lane", "Take 1"...) | tl_comp |
| `TakeLane/ClipAutomation/Events` | the lane's clips (song-beat positions, like the main lane) | tl_comp |
| `TakeLane/Audition` | the lane is being auditioned; view state | |
| `TakeLane/Height`, `TakeLanes/AreTakeLanesFolded` | view state | |
| `<Clip>/TakeId` | the recording pass (take) a clip comes from (6.9) | tk_* |
| `DeviceChain/MainSequencer/Recorder/TakeCounter` | the last take number on this track | tk_* |

**There is no comp object.** The comp result is ordinary clips in the main lane. tl_comp: one take on a lane
(0..4); copying beats 1..3 to the main lane split the main clip into 0..1 (original, shortened), 1..3 (new) and
3..4. All pieces keep the source's `TakeId`.

**Take numbers.** Every recording pass increments `TakeCounter` (session and arrangement, audio and MIDI; freezing
counts too, in `FreezeSequencer`). An **arrangement** recording stamps the new value as `TakeId` on the recorded
clip *and* on a copy in a new take lane (tk_rec_arr: both 1). A **Session** recording leaves `TakeId` -1
(tk_rec_midi, tk_rec_audio).

### Recipe: which take does a main-lane clip come from?

Find a `TakeLane` clip with the same `TakeId` (> 0). If none: the clip is not from a recorded take (`TakeId` 0
and 1 also appear on clips never recorded, 6.9).

Take lanes do not play (3.3); a converter may carry them as muted lanes or alternate playlists.

## 8.6 Freeze and flatten

**Freeze** (fz_freeze) renders the track to audio and bypasses its devices; the original clips and devices stay.

| field | meaning |
|---|---|
| `<Track>/Freeze` | true = frozen |
| `<Track>/PostProcessFreezeClips` | 2 after freezing (*meaning open*) |
| `DeviceChain/FreezeSequencer/Sample/ArrangerAutomation/Events/AudioClip` | the render of the Arrangement: one clip for the content + one **tail** clip (the device tail after the last clip, fz_freeze: 4..4.5495) |
| `DeviceChain/FreezeSequencer/Recorder/TakeCounter` | +1 (the render is a take); the freeze clips carry it as `TakeId` |
| `ClipSlot/NeedRefreeze`, `<Track>/NeedArrangerRefreeze` | false once rendered; true = render out of date |

Render files: `Samples/Processed/Freeze/Freeze <track> [<date time>]-<n>.wav` (1.4). The freeze clips'
`FreezeStart` / `FreezeEnd` hold the rendered range.

Reading a frozen track: either play the freeze clips (what Live plays) or the original clips + devices (what can
be edited). Session clips on a frozen track: *not tested* (render into the `FreezeSequencer`'s slots expected).

**Flatten** (fz_flatten) replaces the track by a new `AudioTrack` (new track Id) with the freeze clips as normal
arrangement clips ("Op (Freeze)", "Op (Freeze tail)"). Nothing in the set remembers the original.

## 8.7 Edits seen as data

| edit | what the set shows | evidence |
|---|---|---|
| split | left clip shortened (`CurrentEnd`, `LoopEnd`); right part = new clip, new Id, its `LoopStart` at the cut | au_split |
| move | clip re-created with a new Id at the new position | au_move |
| crossfade | fades on both clips, no crossfade object (6.6) | au_xfade |
| reverse | new file, new clip Id, loop / markers mirrored (6.6) | au_reverse |
| duplicate loop | loop and `CurrentEnd` doubled, notes copied with new `NoteId`s | md_dup_loop |
| copy Session -> Arrangement | a new arrangement clip, same content; the slot clip stays | md_arr, sa_arr |

## 8.8 Open

- Which Session clip is playing / "Back to Arrangement" (`SavedPlayingSlot`).
- Freeze of Session clips; `PostProcessFreezeClips`.
- Scene follow actions, scene signature; `HasStop`.
- Several take lanes, take lane order vs `@Id`, auditioning.
