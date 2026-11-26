# 8 Arrangement and Session

*Where* clips sit: the arrangement, the Session's clip slots and scenes, take lanes, and the rendered audio of a
frozen track. What is inside a clip is chapter 6; the track element around all of this is chapter 5. The clip
element is the same in every place:

| where | path inside the track |
|---|---|
| Arrangement, audio track | `DeviceChain/MainSequencer/Sample/ArrangerAutomation/Events/` |
| Arrangement, MIDI track | `DeviceChain/MainSequencer/ClipTimeable/ArrangerAutomation/Events/` |
| Session slot | `DeviceChain/MainSequencer/ClipSlotList/ClipSlot/ClipSlot/Value/` |
| take lane | `TakeLanes/TakeLanes/TakeLane/ClipAutomation/Events/` |
| frozen track (render) | `DeviceChain/FreezeSequencer/Sample/ArrangerAutomation/Events/` |

**Words used in the comments.** *song beats* = beats (quarter notes) from the start of the Arrangement. *ignore* =
carries no music. *not tested* = no test set changed it. *inferred* = a guess that fits the data. *sampled* = seen
in one test set. Everything still open is collected in [Appendix C](C-open.md).

## 8.1 Arrangement clips

From `md_arr.als`: the Session clip of 6.1 copied to the Arrangement at beat 8, on a MIDI track.

```xml
<MidiTrack Id="15">
  ...
  <DeviceChain>
    ...
    <MainSequencer>
      ...
      <ClipTimeable>                    <!-- MIDI track. An audio track has <Sample> here instead,
                                             with the same content -->
        <ArrangerAutomation>
          <Events>
            <!--
              The track's arrangement clips. Each covers CurrentStart <= x < CurrentEnd in song
              beats (6.1). In every test set the list is sorted by CurrentStart and clips do not
              overlap; sort by CurrentStart to be safe.
            -->
            <MidiClip Id="0" Time="8">  <!-- Id: list position, not an identity (below) -->
              <LomId Value="0" />
              <LomIdView Value="0" />
              <CurrentStart Value="8" />   <!-- song beats: from beat 8 (bar 3 in 4/4) ... -->
              <CurrentEnd Value="12" />    <!-- ... to beat 12 -->
              ...                          <!-- the rest of the clip: 6.1 -->
            </MidiClip>
          </Events>
          <AutomationTransformViewState>...</AutomationTransformViewState>   <!-- ignore -->
        </ArrangerAutomation>
      </ClipTimeable>
```

Edits re-create clips. From `au_move.als`: the clip `Op (Freeze)` (0 .. 4, `Id="0"`) dragged to beat 8; the
small tail clip stayed.

```xml
<Events>
  <AudioClip Id="1" Time="4">...</AudioClip>    <!-- the tail clip, untouched: 4 .. 4.5495 -->
  <AudioClip Id="2" Time="8">...</AudioClip>    <!-- the moved clip, 8 .. 12: NEW Id 2, the next free one -->
</Events>
<!--
  What edits look like in the data (details in chapter 6):
    move              the clip is re-created with a new Id at the new position (this example)
    split             the left part is shortened (CurrentEnd, LoopEnd); the right part is a new
                      clip with the next free Id, its LoopStart at the cut (6.3 "Loop off")
    crossfade         fades on both clips, no crossfade element (6.3)
    reverse           a new rendered file and a new clip Id (6.3)
    duplicate loop    LoopEnd, CurrentEnd and OutMarker doubled, notes copied with new NoteIds
    copy Session -> Arrangement   a new arrangement clip with the same content; the slot keeps
                      its clip (this section's first example)
  So never use a clip's Id to follow it across versions of a set.
-->
```

## 8.2 Session clip slots

From `md_clip.als`: a MIDI track with one clip in the first slot of eight.

```xml
<MainSequencer>
  ...
  <ClipSlotList>
    <!--
      One ClipSlot per scene, in every track that has a MainSequencer (audio and MIDI tracks).
      @Id = the SCENE INDEX, 0-based: ClipSlot Id="2" is the slot in the row of Scene Id="2" (8.3).
      FreezeSequencer has a ClipSlotList of the same length (8.5).
    -->
    <ClipSlot Id="0">
      <LomId Value="0" />               <!-- ignore -->
      <ClipSlot>
        <Value>
          <MidiClip Id="0" Time="0">...</MidiClip>
          <!-- The clip (6.1). A Session clip has no position: Time and CurrentStart are 0. When
               launched it plays from its start marker, quantised to LaunchQuantisation (6.1). -->
        </Value>
      </ClipSlot>
      <HasStop Value="true" />          <!-- the slot shows a stop button; true in every test set,
                                             not tested -->
      <NeedRefreeze Value="true" />     <!-- freeze bookkeeping: false right after freezing (8.5);
                                             ignore -->
    </ClipSlot>
    <ClipSlot Id="1">
      <LomId Value="0" />
      <ClipSlot>
        <Value />                       <!-- empty slot -->
      </ClipSlot>
      <HasStop Value="true" />
      <NeedRefreeze Value="true" />
    </ClipSlot>
    ...                                 <!-- slots 2 .. 7, empty -->
  </ClipSlotList>
```

What was playing in the Session. From `tk_rec_midi2.als`: a MIDI clip recorded into slot 2 (index 1):

```xml
<MidiTrack Id="15">
  ...
  <SavedPlayingSlot Value="1" />        <!-- WHICH SESSION CLIP THE TRACK PLAYS:
                                               -1  none (never launched since the set was made)
                                               -2  stopped with the track's stop button
                                               n   the clip in slot n: playing when the set was
                                                   saved, or launched and left there (here 1, the
                                                   slot just recorded). A clip launched over the
                                                   Arrangement keeps its slot here after the
                                                   transport stopped (sc_back_arr) -->
  <SavedPlayingOffset Value="4" />      <!-- 4 after a 1-bar recording; 8 when the clip was launched
                                             over the Arrangement (sc_back_arr, sc_back_arr_play);
                                             0 while just playing (sc_playing). Unit and meaning
                                             open (App. C) -->
```

So a slot >= 0 means the track follows that Session clip, not the Arrangement (3.2), until Back to Arrangement
is pressed. Whether Live resumes playback on load was not tested.

## 8.3 Scenes

From `sc_tempo.als`: scene 2 given its own tempo, 140 BPM.

```xml
<LiveSet>
  ...
  <Scenes>
    <!--
      One Scene per Session row, in row order. @Id = the scene index, the same number as the
      ClipSlot @Id of that row in every track. Adding, deleting or duplicating a scene adds or
      removes one ClipSlot in EVERY track (both sequencers).
    -->
    <Scene Id="0">...</Scene>
    <Scene Id="1">
      <FollowAction>                    <!-- scene follow actions (Live 11): same fields as a clip's
                                             (6.1). Not tested -->
        <FollowTime Value="4" />
        <IsLinked Value="true" />
        <LoopIterations Value="1" />
        <FollowActionA Value="4" />
        <FollowActionB Value="0" />
        <FollowChanceA Value="100" />
        <FollowChanceB Value="0" />
        <JumpIndexA Value="0" />        <!-- 0 here, 1 in clips and in a scene added later (sc_create) -->
        <JumpIndexB Value="0" />
        <FollowActionEnabled Value="false" />
      </FollowAction>
      <Name Value="" />                 <!-- scene name; "" = none (sc_name: "Intro") -->
      <Annotation Value="" />           <!-- info text -->
      <Color Value="-1" />              <!-- palette index (2.7), -1 = no colour -->
      <Tempo Value="140" />             <!-- BPM, set when the scene is launched ... -->
      <IsTempoEnabled Value="true" />   <!-- ... only if this is true. Setting a tempo turned it on -->
      <TimeSignatureId Value="201" />   <!-- signature set on launch, encoded as the song's (4.1):
                                             201 = 4/4 (sc_sig: 200 = 3/4, sc_sig_tempo: 303 = 7/8) -->
      <IsTimeSignatureEnabled Value="false" />   <!-- ... only if this is true. Setting a signature
                                                       turned it on -->
      <LomId Value="0" />               <!-- ignore -->
      <ClipSlotsListWrapper LomId="0" />   <!-- ignore -->
    </Scene>
    ...
  </Scenes>
```

## 8.4 Take lanes and comping

Live 11 comping: recording in the Arrangement puts each pass on a **take lane** below the track; the user copies
ranges from the lanes into the main lane. From `tk_rec_arr.als`: about one bar of MIDI recorded in the
Arrangement, on an empty track.

```xml
<MidiTrack Id="15">
  ...
  <TakeLanes>
    <TakeLanes>
      <TakeLane Id="0">                 <!-- one lane per recording pass. A second pass over the same
                                             range (tk_rec_arr2) adds lane Id 1 "MIDI 2" after lane 0
                                             "MIDI", and the main lane gets the new take -->
        <Height Value="51" />           <!-- ignore: view -->
        <IsContentSelectedInDocument Value="false" />   <!-- ignore: selection -->
        <ClipAutomation>
          <Events>
            <MidiClip Id="0" Time="0">...</MidiClip>
            <!-- A COPY of the recorded clip, in song beats like the main lane. Its TakeId is 1,
                 the same as the clip in the main lane (below). -->
          </Events>
          <AutomationTransformViewState>...</AutomationTransformViewState>
        </ClipAutomation>
        <Name Value="Lane" />           <!-- lane name, as shown -->
        <Annotation Value="" />
        <Audition Value="false" />      <!-- the lane is being auditioned; ignore -->
      </TakeLane>
    </TakeLanes>
    <AreTakeLanesFolded Value="true" />   <!-- ignore: lanes hidden -->
  </TakeLanes>
  ...
      <ClipTimeable>
        <ArrangerAutomation>
          <Events>
            <MidiClip Id="0" Time="0">
              ...
              <CurrentStart Value="0" />
              <CurrentEnd Value="6.5706665730103229" />   <!-- as long as the recording ran -->
              <Name Value="MIDI" />
              ...
              <TakeId Value="1" />      <!-- = the take lane clip's TakeId: this clip came from that take -->
      ...
      <Recorder>
        <IsArmed Value="false" />
        <TakeCounter Value="1" />       <!-- 0 -> 1: every recording pass counts one up -->
      </Recorder>
<!--
  TAKE NUMBERS. Every recording pass increments the sequencer's TakeCounter (Session and
  Arrangement, audio and MIDI; freezing counts as a pass of the FreezeSequencer, 8.5).
  An ARRANGEMENT recording writes the new number as TakeId on the recorded clip AND on its copy
  in a new take lane. A SESSION recording leaves TakeId -1.
  Which take a main-lane clip comes from: the take-lane clip with the same TakeId (> 0). If there
  is none, the clip is not from a recorded take (never-recorded clips have -1, 0 or 1, 6.1).
  Take lanes do not play (3.3). A converter may carry them as muted lanes or alternate playlists.
-->
```

**Comping** creates no comp object. From `tl_comp.als`: a take lane holding a copy of the clip `Op (Freeze)`
(0 .. 4); beats 1 .. 3 of it were copied into the main lane:

```xml
<!-- main lane, before (tl_lane): Id 0 at 0 .. 4 and the tail clip Id 1 at 4 .. 4.5495. After: -->
<Events>
  <AudioClip Id="0" Time="0">...</AudioClip>   <!-- 0 .. 1: the original, shortened -->
  <AudioClip Id="3" Time="1">...</AudioClip>   <!-- 1 .. 3: the range copied from the take lane -->
  <AudioClip Id="2" Time="3">...</AudioClip>   <!-- 3 .. 4: the rest of the original -->
  <AudioClip Id="1" Time="4">...</AudioClip>   <!-- the tail clip, untouched -->
</Events>
<!-- Ordinary clips (loop off, LoopStart 0 / 1 / 3 = their part of the file). All three keep the
     source's TakeId 2, here the freeze pass the clip was rendered in (8.5). -->
```

## 8.5 Freeze and flatten

**Freeze** renders a track to audio and bypasses its devices; the clips and devices stay. From `fz_freeze.als`: the
Operator track of `op_arr.als` (one MIDI clip, 0 .. 4) frozen.

```xml
<MidiTrack Id="15">
  ...
  <Freeze Value="true" />               <!-- the track is frozen: Live plays the render below -->
  <NeedArrangerRefreeze Value="true" /> <!-- true in every test set, frozen or not; ignore -->
  <PostProcessFreezeClips Value="2" />  <!-- 0 -> 2 when frozen; meaning not decoded -->
  <DeviceChain>
    ...
    <MainSequencer>                     <!-- unchanged: the original clips. Every ClipSlot has
                                             NeedRefreeze false now -->
    ...
    <FreezeSequencer>
      <!--
        Same shape as MainSequencer (5.2): device fields to ignore, a ClipSlotList with one slot
        per scene, MonitoringEnum, the five *ModulationTarget, a Recorder. Its Sample holds the
        render of the Arrangement. A frozen Session clip gets its render in the same slot of
        FreezeSequencer/ClipSlotList ("OpS (Freeze)", its own file; fz_session).
      -->
      ...
      <Sample>
        <ArrangerAutomation>
          <Events>
            <AudioClip Id="0" Time="0">   <!-- "Op (Freeze)": the render of the clip, 0 .. 4.
                                               FreezeStart 0, FreezeEnd 4 = the rendered range -->
              ...
            </AudioClip>
            <AudioClip Id="1" Time="4">   <!-- "Op (Freeze tail)": what the devices still sound after
                                               the last clip, 4 .. 4.5495. FreezeStart / End 0 -->
              ...
            </AudioClip>
            <!-- Both play the SAME file, Samples/Processed/Freeze/Freeze 2-Operator
                 [2026-11-26 150039]-2.wav (1.4): the tail clip has LoopStart 4, i.e. it plays
                 the file from beat 4 on. Both have TakeId 2 (the freeze pass). -->
          </Events>
          ...
      <Recorder>
        <IsArmed Value="false" />
        <TakeCounter Value="2" />       <!-- 1 -> 2: the render counts as a recording pass -->
      </Recorder>
    </FreezeSequencer>
```

Reading a frozen track: play the freeze clips (what Live plays) or the original clips and devices (what the user
can edit).

**Flatten** replaces the frozen track with an audio track. From `fz_flatten.als`:

```xml
<Tracks>
  <AudioTrack Id="14">...</AudioTrack>
  <AudioTrack Id="16">                  <!-- a NEW track (new @Id) in place of MidiTrack 15 -->
    ...
    <Name>
      <EffectiveName Value="Operator" />
      <UserName Value="Operator" />     <!-- set by flattening: the frozen track was the unnamed
                                             "2-Operator" (UserName "") -->
      <Annotation Value="" />
      <MemorizedFirstClipName Value="Op (Freeze)" />   <!-- set by flattening; not decoded -->
    </Name>
    ...
          <Events>                      <!-- the two freeze clips, now ordinary arrangement clips -->
            <AudioClip Id="0" Time="0">...</AudioClip>   <!-- "Op (Freeze)" -->
            <AudioClip Id="1" Time="4">...</AudioClip>   <!-- "Op (Freeze tail)" -->
          </Events>
<!-- Nothing in the set remembers the MIDI track, its clips or its devices. -->
```

## 8.6 Evidence

| topic | test sets |
|---|---|
| arrangement clips, sorted, no overlap | md_arr, sa_arr, au_split, tl_comp, op_arr, all clip lists |
| edits re-create clips | au_move, au_split, au_reverse, au_xfade, md_dup_loop, md_arr |
| clip slots = scenes | md_clip, md_dup_slot, sa_clip, sc_create, sc_delete, sc_dup |
| saved playing slot | tk_rec_audio, tk_rec_midi, tk_rec_midi2, cc_bank, cc_smoke, sc_playing, sc_stopped, sc_back_arr, sc_back_arr_play |
| scenes | sc_name, sc_tempo, sc_color, sc_create, sc_delete, sc_dup, sc_sig, sc_sig_tempo |
| take lanes, take numbers | tk_rec_arr, tk_rec_arr2, tk_rec_midi, tk_rec_midi2, tk_rec_audio, tl_lane |
| comping | tl_comp |
| freeze, flatten | fz_freeze, fz_flatten, fz_session |
