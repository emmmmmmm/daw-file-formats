# 2 Object model

How values, lists, ids and references are written. Every later chapter relies on this one; the chapters repeat
the short form of each rule where it is used, so this chapter is for reference and for writing a parser.

**Words used in the comments.** *song beats* = beats (quarter notes) from the start of the Arrangement.
*ignore* = carries no music. *not tested* = no test set changed it. *inferred* = a guess that fits the data.
*sampled* = seen in one test set. Everything still open is collected in [Appendix C](C-open.md).

## 2.1 Values

Almost every value is an element with a `Value` attribute. A few records keep their values in attributes
instead (notes, automation events, warp markers). Lines from several test sets:

```xml
<Manual Value="true" />                         <!-- booleans: true / false -->
<Color Value="17" />                            <!-- integers: no decimal point -->
<Manual Value="0.1995263398" />                 <!-- floats: the shortest text that reads back as the same
<CurrentEnd Value="4.5495416042291046" />            number. Read them as IEEE doubles -->
<UserName Value="My EQ" />                      <!-- text: XML-escaped UTF-8 -->
<UserName Value="" />                           <!-- "" = not set: the name Live shows is used (5.2, 10.2) -->

<FloatEvent Id="1" Time="4" Value="1" />        <!-- attribute records: automation events (9.1), notes (6.1),
<WarpMarker Id="2" SecTime="0" BeatTime="0" />       warp markers (6.2), note expressions (6.3) -->

<ProcessorState>
    464642530100000066010000000000000000803FDA731F4100000000000000000000803F0000803F
    ...
</ProcessorState>                               <!-- binary data (plugin state, 10.5): hex digit pairs as the
                                                     element's TEXT, broken into lines and indented with
                                                     tabs. Strip the white space before decoding -->
```

## 2.2 Three kinds of `Id`

From `dv_two.als` (EQ Eight, then Utility), `dv_move.als` (Utility moved in front) and `dv_delete.als` (EQ
Eight deleted):

```xml
<!-- dv_two -->
<Devices>
  <Eq8 Id="0">...</Eq8>
  <StereoGain Id="1">...</StereoGain>
</Devices>

<!-- dv_move: Utility moved in front of EQ Eight -->
<Devices>
  <StereoGain Id="2">...</StereoGain>   <!-- re-created with the next free Id, 2 -->
  <Eq8 Id="0">...</Eq8>
</Devices>

<!-- dv_delete: EQ Eight deleted -->
<Devices>
  <StereoGain Id="1">...</StereoGain>   <!-- keeps its Id: nothing is renumbered -->
</Devices>
<!--
  Three kinds of Id attribute:

  LIST Id     on items of a list: tracks, scenes, clip slots, clips, devices, chains, locators,
              key tracks, send holders, take lanes, envelopes. "Next free number" when the item was
              created. NOT a position: document order is the order (track order, signal order, ...).
              NOT an identity: moving, reversing or splitting re-creates the item with a new Id;
              note edits renumber a clip's KeyTrack Ids.
              Exceptions that ARE meaningful:
                track @Id           referenced by value (2.3, below)
                TrackSendHolder @Id, SendPreBool @Id    = the return's index, 0 = A (7.3)
                ClipSlot @Id        = the scene index (8.2)
  EVENT Id    on FloatEvent, EnumEvent, WarpMarker: a creation counter. Means nothing when
              reading; Live renumbers them when it touches the events.
  POINTEE Id  on AutomationTarget, ModulationTarget, *ModulationTarget, ControllerTargets.N,
              Pointee: a document-wide identity, referenced by PointeeId (2.3).

  When writing: list Ids unique within their list, event Ids unique within their envelope,
  pointee Ids unique in the document.
-->
```

**Track Ids are references.** From `rt_out_track.als`, the second track sends its output into the first one,
`AudioTrack Id="14"`:

```xml
<AudioOutputRouting>
  <Target Value="AudioOut/Track.14/TrackIn" />  <!-- "Track.<@Id of the target track>" -->
  <UpperDisplayString Value="1-Audio" />        <!-- display cache: the target's name (7.2) -->
  <LowerDisplayString Value="Track In" />
  ...
</AudioOutputRouting>
```

A track's `@Id` stays the same for the track's whole life: deleting another track does not renumber it. It is
used in routing targets (7.2), sidechain inputs (10.6) and `TrackGroupId` (5.2).

## 2.3 Pointee ids

From `tr_audio.als`: one audio track added to `base.als`.

```xml
<LiveSet>
  <NextPointeeId Value="22181" />
  <!--
    The allocator. A new object takes consecutive ids starting at NextPointeeId, which then moves
    on by exactly the number taken. Here: base.als had 22155; the new track took 22155 .. 22180
    (26 ids), so the next is 22181. Other sizes seen: return track 23, MIDI track 152 (131 of them
    ControllerTargets, 9.4), EQ Eight 137, Utility 21, Operator 380.
    Ids are never renumbered. Low ids (1 .. 27 on the master and cue tracks) come from the
    template the set was made from. Ids below NextPointeeId need not all be in use.
  -->
  ...
  <AudioTrack Id="15">
    ...
        <Volume>
          ...
          <AutomationTarget Id="22164">   <!-- a pointee: what automation of this track's volume points
            <LockEnvelope Value="0" />         at. LockEnvelope: meaning not decoded, ignore (9.5) -->
          </AutomationTarget>
          <ModulationTarget Id="22165">   <!-- a second pointee on the same parameter (2.4) -->
            <LockEnvelope Value="0" />
          </ModulationTarget>
        </Volume>
```

**Resolving a `PointeeId`.** Automation envelopes (9.1) and clip envelopes (6.3) name the parameter they move
with `<EnvelopeTarget><PointeeId Value="..." /></EnvelopeTarget>`:

```
1. Index every element with an Id attribute whose tag is AutomationTarget, ModulationTarget,
   *ModulationTarget, ControllerTargets.<n> or Pointee.
2. Look up the PointeeId. The PARENT of the element found is the parameter record (2.4); its tag
   is the parameter (Volume, Pan, Tempo, Gain, ...), its ancestors say which device and track.
3. What the envelopes in the corpus point at:
     AutomationTarget      track automation (9.1) and Session clip envelopes (6.3)
     ControllerTargets.N   envelopes that send MIDI controllers (9.4)
     ModulationTarget      the one Arrangement clip envelope (ce_arr, track pan). Sampled: it
                           suggests Arrangement clip envelopes MODULATE the parameter (relative
                           to its automation) instead of setting it. Value range and how the two
                           combine: not decoded, App. C
4. An id that is not found: Live drops such an envelope when it loads the set. Skip it.
```

**Never hard-code ids.** The song tempo is pointee 8 in this corpus only because of the template: look up
`MasterTrack/DeviceChain/Mixer/Tempo/AutomationTarget/@Id` first. The `Pointee` element that every device
(and `Mixer`, `MainSequencer`) carries is a pointee too; nothing in the corpus refers to it.

## 2.4 Parameter record

Every value that can be automated is stored as a small record of the same shape. From `rk_map.als`: the gain of
EQ Eight band 1, mapped to Macro 1 of the rack around it (the full rack is in 10.4).

```xml
<Gain>
  <LomId Value="0" />                   <!-- ignore -->
  <KeyMidi>                             <!-- present only when the parameter is MAPPED: to a MIDI
                                             controller, or to a rack macro as here -->
    <PersistentKeyString Value="" />
    <IsNote Value="false" />
    <Channel Value="16" />              <!-- 16 = a rack macro, not a MIDI channel (sampled; MIDI
                                             mappings are not tested) -->
    <NoteOrController Value="0" />      <!-- macro index: 0 = Macro 1 -->
    <LowerRangeNote Value="-1" />
    <UpperRangeNote Value="-1" />
    <ControllerMapMode Value="0" />     <!-- not tested -->
  </KeyMidi>
  <Manual Value="0" />                  <!-- THE VALUE, in the unit Live shows (2.5): 0 dB.
                                             Here the macro drives it (10.4) -->
  <MidiControllerRange>                 <!-- the parameter's full range, same unit as Manual: -15 .. +15 dB -->
    <Min Value="-15" />
    <Max Value="15" />
  </MidiControllerRange>
  <AutomationTarget Id="22165">         <!-- pointee for automation and Session clip envelopes (2.3) -->
    <LockEnvelope Value="0" />
  </AutomationTarget>
  <ModulationTarget Id="22166">         <!-- pointee for modulation, e.g. Arrangement clip envelopes
    <LockEnvelope Value="0" />               (2.3, sampled) -->
  </ModulationTarget>
</Gain>
<!--
  WHICH VALUE IS CURRENT: if an automation envelope (chapter 9) targets the AutomationTarget,
  the envelope wins and Manual is only the last static value. Otherwise Manual.
  Variants: on / off parameters (On, Speaker, IsOn, ...) have MidiCCOnOffThresholds instead of a
  range and no ModulationTarget. Some enum parameters (EQ band Mode) have neither. Values that
  cannot be automated are plain elements: <SoloSink Value="false" />, <PanMode Value="0" />.
-->
```

## 2.5 Units

Lines from several test sets, each changed to a known value. Each chapter repeats the unit where the value is.

```xml
<!-- so_tempo_frac: song tempo, BPM -->
<Manual Value="95.5" />
<!-- mx_vol: track volume, LINEAR amplitude, 1 = 0 dB, dB = 20 * log10(v). Same for sends, clip
     gain, rack chain volume. 0.0003162277571 (-70 dB) is the bottom = shown as -inf -->
<Manual Value="0.1995263398" />                  <!-- -14 dB -->
<!-- mx_pan: pan, -1 = left .. 1 = right -->
<Manual Value="-0.5" />
<!-- dv_eq8_gain: device parameters, the value as Live shows it (dB, Hz, %, ...) -->
<Manual Value="6" />                             <!-- EQ Eight gain +6 dB -->
<Manual Value="12000" />                         <!-- ce_dev: Operator filter frequency, 12 kHz -->
<!-- so_groove: song percentages, 0 .. 100 (the API's 0 .. 1 times 100) -->
<Manual Value="50" />                            <!-- global groove amount 50 % -->
<!-- tr_delay: track delay, ms (or samples, 5.2) -->
<Value Value="10" />
<!-- so_cue2: positions on the Arrangement, SONG BEATS (quarter notes, whatever the signature) -->
<Time Value="16.5" />                            <!-- a locator at beat 16.5 = bar 5 + 1/2 beat in 4/4 -->
<!-- au_pitch: clip transpose in semitones, detune in cents -->
<PitchCoarse Value="3" />
<PitchFine Value="20" />
```

Inside a clip, times are **clip time**: beats when the clip is warped, seconds of the audio file when it is not
(6.1). Song beats -> seconds needs the tempo map (4.1, 3.4).

## 2.6 The default event

From `at_vol.als`, the start of a volume envelope (the full envelope is 9.1):

```xml
<Events>
  <FloatEvent Id="0" Time="-63072000" Value="1" />
  <!--
    Every envelope (automation 9, clip envelope 6.3, tempo and signature maps 4.1) starts with an
    event at Time -63072000: the DEFAULT EVENT. It holds the value before the first real point,
    and the value for all time when there is no other point.
    With exactly one real point Live makes the envelope constant: it sets the default event to the
    same value (at_tempo: 140 / 140). A change needs at least two real points.
    -63072000 = 2 * 365 * 86400, two years in seconds, although it sits in a beat field. Why this
    number: not decoded. Read it as "before the start".
  -->
  <FloatEvent Id="1" Time="4" Value="1" />
  ...
```

## 2.7 Colours

From `tr_color.als` (track colour set to 5) and `sc_color.als` (scene 3 set to 10):

```xml
<AudioTrack Id="14">
  ...
  <Color Value="5" />                   <!-- index into Live's colour palette: the API's color_index,
                                             stored as is. Tracks, clips, scenes and rack chains -->
...
<Scene Id="2">
  ...
  <Color Value="10" />                  <!-- -1 = no colour (scenes only) -->
<!--
  The palette has 70 entries, 0 .. 69 (inferred from Live 11's colour chooser; the highest index
  in the corpus is 40). The RGB values are not stored in the set and not decoded yet.
-->
```

## 2.8 Evidence

| topic | test sets |
|---|---|
| list Ids are not positions or identities | dv_move, dv_delete, tr_delete, au_move, au_reverse, au_split |
| track Ids are references | rt_out_track, sd_route, gr_group, tr_delete |
| event Ids are a counter | so_tempo_sig, at_vol, at_dev, at_curve, sa_env2, au_warp_off |
| pointee allocation | tr_audio, tr_return, tr_midi, tr_dup, dv_eq8, dv_two, dv_operator |
| envelope targets | at_vol, at_dev, sa_env, ce_dev, ce_cc (AutomationTarget, ControllerTargets); ce_arr (ModulationTarget) |
| unknown targets dropped | cc_sweep (128 envelopes written, 118 kept), cc_smoke (6, 4) |
| parameter record, macro mapping | dv_eq8_gain, rk_map |
| units | so_tempo_frac, mx_vol, mx_pan, dv_eq8_gain, ce_dev, so_groove, tr_delay, so_cue2, au_pitch |
| default event, one point = constant | at_vol, at_tempo, at_dev, ce_cc |
| colours | tr_color, md_clip_color, sc_color |
