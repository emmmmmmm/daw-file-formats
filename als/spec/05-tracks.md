# 5 Tracks

This chapter covers the track list and the track element itself. What sits inside a track has its own chapter:
the mixer and routing (7), clips (6) and where they sit (8), devices (10), automation (9).

**Words used in the comments.** *ignore* = carries no music: skip it when reading, copy it from a template when
writing. *not tested* = no test set changed it. *inferred* = a guess that fits the data. Everything still open is collected in [Appendix C](C-open.md).

## 5.1 The track list

From `gr_group.als` (two audio tracks, grouped) and `tr_return.als` (one audio track, one return):

```xml
<LiveSet>
  ...
  <Tracks>
    <!--
      All tracks except the master, IN DISPLAY ORDER (document order = top to bottom in Live).
      Four kinds: AudioTrack, MidiTrack, GroupTrack, ReturnTrack. Return tracks are in the same
      list, always after the others.

      @Id  identifies the track for its whole life. Unlike most Ids it is a REFERENCE: routing
           targets ("AudioOut/Track.14/TrackIn"), sidechain inputs and TrackGroupId use it.
           Unique across all four kinds. Deleting a track does not renumber the others.
           It is not a position: here the group got Id 16 but sits first.
    -->
    <GroupTrack Id="16">...</GroupTrack>  <!-- a group track comes BEFORE its members -->
    <AudioTrack Id="14">...</AudioTrack>  <!-- member: its TrackGroupId is 16 -->
    <AudioTrack Id="15">...</AudioTrack>  <!-- member: its TrackGroupId is 16 -->
  </Tracks>
  <MasterTrack>...</MasterTrack>          <!-- the master: same shape as a track, plus the song's tempo,
                                               time signature and crossfader in its mixer (7.4) -->
  <PreHearTrack>...</PreHearTrack>        <!-- the cue / preview channel: only a mixer (7.4) -->
  ...
</LiveSet>
```

```xml
<!-- tr_return.als -->
<Tracks>
  <AudioTrack Id="14">...</AudioTrack>
  <ReturnTrack Id="15">...</ReturnTrack>  <!-- return A. Returns are lettered in list order:
                                               the first ReturnTrack is A, the next B, ... -->
</Tracks>
```

## 5.2 A track

From `gr_group.als`: the first audio track, a member of the group. MIDI, group, return and master tracks have
the same head; their differences are in 5.3.

```xml
<AudioTrack Id="14">
  <LomId Value="0" />                               <!-- ignore (API bookkeeping) -->
  <LomIdView Value="0" />                           <!-- ignore -->
  <IsContentSelectedInDocument Value="false" />     <!-- ignore: selection -->
  <PreferredContentViewMode Value="0" />            <!-- ignore: view -->
  <TrackDelay>
    <Value Value="0" />                 <!-- track delay. Milliseconds, or samples when IsValueSampleBased
                                             is true (tr_delay_smp: 100 samples). Positive = the
                                             track plays later; negative allowed (tr_delay_neg: -10).
                                             (tr_delay: 10 = 10 ms) -->
    <IsValueSampleBased Value="false" />
  </TrackDelay>
  <Name>
    <EffectiveName Value="2-Audio" />
    <!--
      EffectiveName  the name Live shows: READ THIS ONE.
                     If the user never named the track, Live makes a name "<position>-<kind>"
                     ("1-Audio", "2-MIDI", "A-Return") or uses the instrument or sample name
                     ("2-Operator"). Automatic names RENUMBER when tracks are added, deleted or
                     grouped: this track was "1-Audio" until the group was inserted above it.
      UserName       the name the user typed; "" = automatic name.
    -->
    <UserName Value="" />
    <Annotation Value="" />                     <!-- the track's info text -->
    <MemorizedFirstClipName Value="" />         <!-- not tested -->
  </Name>
  <Color Value="17" />                  <!-- index into Live's 70-colour palette (0..69); RGB in 2.7 -->
  <AutomationEnvelopes>...</AutomationEnvelopes>   <!-- the track's automation (chapter 9) -->
  <TrackGroupId Value="16" />           <!-- @Id of the group track this track belongs to; -1 = none -->
  <TrackUnfolded Value="true" />        <!-- ignore: view (on a group track: open or folded) -->
  <DevicesListWrapper LomId="0" />      <!-- ignore -->
  <ClipSlotsListWrapper LomId="0" />    <!-- ignore -->
  <ViewData Value="{}" />               <!-- ignore -->
  <TakeLanes>...</TakeLanes>            <!-- take lanes for comping (chapter 8) -->
  <LinkedTrackGroupId Value="-1" />     <!-- not tested -->
  <SavedPlayingSlot Value="-1" />       <!-- which Session clip the track plays: -1 none, -2 stopped,
                                             else the slot index. Chapter 8.2 -->
  <SavedPlayingOffset Value="0" />
  <Freeze Value="false" />              <!-- true = the track is frozen: it plays a rendered audio file
                                             instead of its clips and devices (chapter 8) -->
  <VelocityDetail Value="0" />          <!-- ignore: view -->
  <NeedArrangerRefreeze Value="true" /> <!-- freeze bookkeeping: true in every test set, frozen or
                                             not (8.5). Ignore -->
  <PostProcessFreezeClips Value="0" />  <!-- freeze bookkeeping: 2 after freezing, meaning not decoded -->

  <DeviceChain>
    <!--
      Everything that makes sound. The parts are not in signal order. What is where:
        routing (inputs, outputs)       -> chapter 7
        Mixer (volume, pan, sends, ...) -> chapter 7
        MainSequencer (clips, record)   -> below, and chapters 6 and 8
        FreezeSequencer (frozen render) -> chapter 8
        DeviceChain/Devices             -> chapter 10
    -->
    <AutomationLanes>...</AutomationLanes>                         <!-- ignore: which lanes are shown -->
    <ClipEnvelopeChooserViewState>...</ClipEnvelopeChooserViewState>   <!-- ignore: view -->
    <AudioInputRouting>...</AudioInputRouting>
    <MidiInputRouting>...</MidiInputRouting>
    <AudioOutputRouting>...</AudioOutputRouting>
    <MidiOutputRouting>...</MidiOutputRouting>
    <Mixer>...</Mixer>
    <MainSequencer>
      <!--
        The track's clips, plus record arm and monitoring. MainSequencer is stored like a device
        (On, Pointee, LastPresetRef, UserName, ...): those device fields mean nothing here, ignore.
      -->
      ...
      <ClipSlotList>...</ClipSlotList>  <!-- Session clip slots, one per scene (chapter 8) -->
      <MonitoringEnum Value="2" />      <!-- monitoring: 0 In, 1 Auto, 2 Off (In and Auto confirmed;
                                             the base template's tracks are set to Off) -->
      <Sample>...</Sample>              <!-- audio track: the arrangement clips (chapter 8) -->
      <VolumeModulationTarget Id="16140">...</VolumeModulationTarget>
                                        <!-- five *ModulationTarget elements (Volume, Transposition,
                                             GrainSize, Flux, SampleOffset): pointees that no test set
                                             ever referenced. Ignore when reading -->
      ...
      <PitchViewScrollPosition Value="-1073741824" />                 <!-- ignore: view -->
      <SampleOffsetModulationScrollPosition Value="-1073741824" />    <!-- ignore: view -->
      <Recorder>
        <IsArmed Value="false" />       <!-- record arm. Loading an instrument arms a MIDI track -->
        <TakeCounter Value="1" />       <!-- number of the last recorded take (chapter 8) -->
      </Recorder>
    </MainSequencer>
    <FreezeSequencer>...</FreezeSequencer>
    <DeviceChain>
      <Devices>...</Devices>            <!-- the devices, in signal order (chapter 10) -->
      <SignalModulations />             <!-- ignore (not tested) -->
    </DeviceChain>
  </DeviceChain>
</AudioTrack>
```

**Mute and solo** are in the mixer (7.1). Deactivating a track (the Track Activator button) is the same switch as
mute.

## 5.3 Other track kinds

Only the differences from the audio track in 5.2.

### MIDI track

From `tr_midi.als`:

```xml
<MidiTrack Id="15">
  ...
  <Name>
    <EffectiveName Value="2-MIDI" />
    ...
  </Name>
  ...
  <DeviceChain>
    <MidiInputRouting>
      <Target Value="MidiIn/External.All/-1" />   <!-- all MIDI inputs, all channels (7.2) -->
      ...
    </MidiInputRouting>
    ...
    <MainSequencer>
      ...
      <MonitoringEnum Value="1" />          <!-- Auto (this track was created through the API) -->
      <ClipTimeable>...</ClipTimeable>      <!-- MIDI track: the arrangement clips (in place of Sample) -->
      <Recorder>...</Recorder>
      <MidiControllers>
        <!--
          One pointee per MIDI controller the track's clips can send, for clip envelopes and
          automation (chapter 9): .0 pitch bend, .1 channel pressure, .(n+2) CC n.
          The list runs from .0 to .130.
        -->
        <ControllerTargets.0 Id="22169">...</ControllerTargets.0>
        <ControllerTargets.1 Id="22170">...</ControllerTargets.1>
        ...
      </MidiControllers>
    </MainSequencer>
    ...
  </DeviceChain>
  <ReWireSlaveMidiTargetId Value="0" />     <!-- ignore: legacy (ReWire) -->
  <PitchbendRange Value="96" />             <!-- not tested -->
</MidiTrack>
```

A MIDI track with an instrument outputs audio through `AudioOutputRouting`, like an audio track. Without one it
makes no sound; its notes still go to `MidiOutputRouting`.

### Group track

From `gr_group.als`:

```xml
<GroupTrack Id="16">
  ...                                   <!-- head as in 5.2, up to LinkedTrackGroupId -->
  <TrackGroupId Value="-1" />           <!-- groups nest: a group inside another group has that
                                             group's @Id here, and its output is AudioOut/GroupTrack
                                             (gr_nested; the outer group comes first in the list) -->
  <TrackUnfolded Value="true" />        <!-- ignore: open or folded in the view -->
  ...
  <Slots>
    <GroupTrackSlot Id="0">             <!-- one per scene: the group's scene-launch buttons.
                                             No content; ignore -->
      <LomId Value="0" />
    </GroupTrackSlot>
    ...
  </Slots>
  <DeviceChain>
    <!-- no MainSequencer: a group has no clips. Its members are routed to it
         (their AudioOutputRouting Target is "AudioOut/GroupTrack"), its mixer and devices apply
         to their sum, and it routes on like any track. -->
    ...
    <Mixer>...</Mixer>
    <DeviceChain>...</DeviceChain>
    <FreezeSequencer>...</FreezeSequencer>   <!-- empty in every test set -->
  </DeviceChain>
</GroupTrack>
```

The members of a group are the tracks whose `TrackGroupId` is the group's `@Id`.

### Return track

From `tr_return.als`:

```xml
<ReturnTrack Id="15">
  ...
  <Name>
    <EffectiveName Value="A-Return" />  <!-- automatic names: "<letter>-Return" -->
    ...
  </Name>
  ...                                   <!-- no SavedPlayingSlot/Offset, Freeze, VelocityDetail,
                                             NeedArrangerRefreeze, PostProcessFreezeClips -->
  <DeviceChain>
    ...                                 <!-- no MainSequencer: fed only by the other tracks' sends (7.3) -->
    <AudioOutputRouting>
      <Target Value="AudioOut/Master" />
      ...
    </AudioOutputRouting>
    <Mixer>...</Mixer>                  <!-- has sends to the returns too, off by default (7.3) -->
    ...
  </DeviceChain>
</ReturnTrack>
```

### Master and cue

`MasterTrack` has the same elements as a return track. Its mixer carries the song tempo, time signature, groove
amount and crossfader, and its output is the audio interface (7.4).

`PreHearTrack` (the cue / preview channel) has only a `DeviceChain` with routing, mixer and an empty device
list (7.4).

## 5.4 Evidence

| topic | test sets |
|---|---|
| track kinds and order | base, tr_midi, gr_group, tr_return, tr_return2 |
| track Ids are stable references | tr_delete, gr_group, rt_out_track |
| names, automatic renumbering | t_smoke, tr_delete, gr_group |
| colour | tr_color |
| delay | tr_delay, tr_delay_smp, tr_delay_neg |
| arm, monitoring | tr_arm, dv_operator, tr_monitor_in, tr_monitor_auto |
| groups, folding | gr_group, gr_fold, gr_nested |
| mute = deactivate | tr_mute, tr_off |
| freeze fields | fz_freeze, fz_flatten |
| take counter | tk_* |
