# 7 Mixer and routing

Every track has a mixer at `<track>/DeviceChain/Mixer` and four routing elements next to it: audio, MIDI,
group, return and master tracks, and the cue channel (`PreHearTrack`).

**Words used in the comments.** *ignore* = carries no music: skip it when reading, copy it from a template when
writing. *not tested* = no test set changed it. *inferred* = a guess that fits the data. Everything still open is collected in [Appendix C](C-open.md).

## 7.1 A track's mixer

From `mx_send.als`: an audio track whose send A (to the set's only return track) is at -20 dB. Everything else is
at its default.

```xml
<Mixer>
  <!--
    PARAMETER RECORDS. Every value you can automate (On, Send, Speaker, Pan, Volume, ...) is stored
    as a small record of the same shape:

      <Volume>
        <LomId Value="0" />                 ignore
        <Manual Value="1" />                THE VALUE, when the parameter is not automated
        <MidiControllerRange>               the parameter's full range, same unit as Manual
          <Min Value="0.0003162277571" />   (used when it is mapped to a MIDI controller)
          <Max Value="1.99526238" />
        </MidiControllerRange>
        <AutomationTarget Id="16136">       the parameter's id for automation and clip envelopes:
          <LockEnvelope Value="0" />        an envelope with <PointeeId Value="16136" /> moves it.
        </AutomationTarget>                 LockEnvelope: meaning not decoded, ignore
        <ModulationTarget Id="16137">...    a second id, for modulation: an Arrangement clip
                                            envelope pointed here (2.3, sampled)
      </Volume>

    If an automation envelope targets the record, the ENVELOPE wins and Manual is only the last
    static value (chapter 9). On/off parameters (On, Speaker, CrossFadeState) have no range and
    no ModulationTarget. Values that cannot be automated (SoloSink, PanMode) are plain elements.
  -->
  <LomId Value="0" />                   <!-- ignore -->
  <LomIdView Value="0" />               <!-- ignore -->
  <IsExpanded Value="true" />           <!-- ignore: view -->
  <On>                                  <!-- the mixer is stored like a device and has an on switch.
                                             Always true (not tested) -->
    <LomId Value="0" />
    <Manual Value="true" />
    <AutomationTarget Id="16128">...</AutomationTarget>
    <MidiCCOnOffThresholds>...</MidiCCOnOffThresholds>    <!-- ignore: MIDI mapping thresholds -->
  </On>
  <ModulationSourceCount Value="0" />   <!-- ignore: from ModulationSourceCount down to SourceContext, -->
  <ParametersListWrapper LomId="0" />   <!-- the usual device fields mean nothing on a mixer -->
  <Pointee Id="19721" />
  <LastSelectedTimeableIndex Value="2" />
  <LastSelectedClipEnvelopeIndex Value="0" />
  <LastPresetRef>...</LastPresetRef>
  <LockedScripts />
  <IsFolded Value="false" />
  <ShouldShowPresetName Value="false" />
  <UserName Value="" />
  <Annotation Value="" />
  <SourceContext>...</SourceContext>

  <Sends>
    <!--
      One TrackSendHolder per return track, in return order. @Id = the return's index:
      0 = return A (the first ReturnTrack in LiveSet/Tracks), 1 = B, ...
      Adding a return adds a holder to every track; deleting it removes them.
      Pre / post fader is set per return for all tracks at once: 7.3.
    -->
    <TrackSendHolder Id="0">
      <Send>
        <LomId Value="0" />
        <Manual Value="0.1000001132" />   <!-- send level, LINEAR amplitude like volume:
                                               0.1 = -20 dB. Default 0.0003162277571 = -inf -->
        <MidiControllerRange>
          <Min Value="0.0003162277571" /> <!-- -70 dB, shown as -inf -->
          <Max Value="1" />               <!-- 0 dB: sends cannot boost -->
        </MidiControllerRange>
        <AutomationTarget Id="22174">...</AutomationTarget>
        <ModulationTarget Id="22175">...</ModulationTarget>
      </Send>
      <Active Value="true" />             <!-- true on normal tracks. On a RETURN track's own sends
                                               (return -> return) false by default: 7.3 -->
    </TrackSendHolder>
  </Sends>

  <Speaker>                             <!-- the Track Activator button: TRUE = the track PLAYS,
                                             false = muted. (Note: a clip's mute flag "Disabled" has
                                             the opposite sense.) Deactivating a track = this switch -->
    <LomId Value="0" />
    <Manual Value="true" />
    <AutomationTarget Id="16133">...</AutomationTarget>
    <MidiCCOnOffThresholds>...</MidiCCOnOffThresholds>
  </Speaker>
  <SoloSink Value="false" />            <!-- solo. Not automatable, so a plain value -->

  <PanMode Value="0" />                 <!-- 0 = one pan knob (Pan applies), 1 = split stereo
                                             (SplitStereoPanL / R apply). The unused ones keep
                                             their old values: read only the ones for PanMode -->
  <Pan>
    <LomId Value="0" />
    <Manual Value="0" />                <!-- -1 = left, 0 = centre, 1 = right.
                                             PAN LAW (measured, mono and stereo sources alike):
                                               left gain  = sqrt(2) * cos(pi/4 * (p + 1))
                                               right gain = sqrt(2) * sin(pi/4 * (p + 1))
                                             equal power; each channel 0 dB at the centre, +3 dB
                                             at its own side, silent at the other. Automation
                                             moves p linearly (9.2) -->
    <MidiControllerRange>...</MidiControllerRange>         <!-- -1 .. 1 -->
    <AutomationTarget Id="16134">...</AutomationTarget>
    <ModulationTarget Id="16135">...</ModulationTarget>
  </Pan>
  <SplitStereoPanL>                     <!-- split stereo: where the LEFT input channel goes, -1 .. 1 -->
    <LomId Value="0" />
    <Manual Value="-1" />               <!-- default: hard left (mx_split set -0.25) -->
    ...
  </SplitStereoPanL>
  <SplitStereoPanR>                     <!-- split stereo: where the RIGHT input channel goes -->
    <LomId Value="0" />
    <Manual Value="1" />                <!-- default: hard right (mx_split set 0.75) -->
    ...
  </SplitStereoPanR>

  <Volume>
    <LomId Value="0" />
    <Manual Value="1" />
    <!--
      The fader, as LINEAR amplitude: 1 = 0 dB. dB = 20 * log10(value).
        0.0003162277571 = -70 dB = the bottom of the fader, shown as -inf
        0.1995263398    = -14 dB
        1.99526238      = +6 dB, the top
      The fader POSITION p (0..1, as the Live API reports it) is not stored, but automation
      interpolates in it (9.2), so a reader needs the curve (from the API's display strings):
        p >= 0.4:          dB = 40 * p - 34                      exact (0.85 = 0 dB, 1 = +6 dB)
        0.03 <= p < 0.4:   dB = -200 * p^2 + 202 * p - 66.8      within 0.05 dB (exact at 0.01 steps)
        p < 0.03:          table below the excerpt; p = 0 is -inf
      API 0.5 was saved as 0.1995263398 (-14 dB), API 0.85 as 1 (0 dB).
    -->
    <MidiControllerRange>
      <Min Value="0.0003162277571" />
      <Max Value="1.99526238" />
    </MidiControllerRange>
    <AutomationTarget Id="16136">...</AutomationTarget>
    <ModulationTarget Id="16137">...</ModulationTarget>
  </Volume>

  <ViewStateSesstionTrackWidth Value="93" />   <!-- ignore: view (the typo is Live's) -->

  <CrossFadeState>                      <!-- crossfader assign: 0 = A, 1 = none (default), 2 = B.
                                             The crossfader itself is on the master: 7.4 -->
    <LomId Value="0" />
    <Manual Value="1" />
    <AutomationTarget Id="16138">...</AutomationTarget>
  </CrossFadeState>
  <SendsListWrapper LomId="0" />        <!-- ignore -->
</Mixer>
```

The fader curve below position 0.03, as Live displays it:

| fader position | 0.000 | 0.003 | 0.006 | 0.009 | 0.012 | 0.015 | 0.018 | 0.021 | 0.024 | 0.027 | 0.030 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dB | -inf | -68.755 | -67.667 | -66.7 | -65.704 | -64.755 | -63.9 | -63.094 | -62.308 | -61.586 | -60.92 |

## 7.2 Routing

Each track has four routing elements in its `DeviceChain`, next to the mixer. From `base.als`, the input of the
audio track:

```xml
<AudioInputRouting>
  <Target Value="AudioIn/External/M1" />    <!-- WHERE FROM / TO: read this one. See the lists below -->
  <UpperDisplayString Value="Ext. In" />    <!-- the two lines Live shows in the routing chooser:   -->
  <LowerDisplayString Value="2" />          <!-- a display cache, may be stale. Ignore              -->
  <MpeSettings>                             <!-- MPE zone of a MIDI input; not tested -->
    <ZoneType Value="0" />
    <FirstNoteChannel Value="1" />
    <LastNoteChannel Value="15" />
  </MpeSettings>
</AudioInputRouting>
<MidiInputRouting>...</MidiInputRouting>    <!-- same shape -->
<AudioOutputRouting>...</AudioOutputRouting>
<MidiOutputRouting>...</MidiOutputRouting>
```

The `Target` strings seen in the test sets:

```
AudioOutputRouting/Target
  AudioOut/Master                  the master (default)
  AudioOut/GroupTrack              the track's group (when it is in one)
  AudioOut/None                    "Sends Only": the track is heard only through its sends
  AudioOut/External/S<n>           audio interface output pair n, 0-based: S0 = outputs 1/2
  AudioOut/Track.<id>/TrackIn      the input of another track, by the track's @Id
                                   (Live does not offer return tracks as targets)

AudioInputRouting/Target
  AudioIn/External/M<n>            audio interface input n (mono), 0-based: M0 = input 1, M1 = input 2
  AudioIn/External/S<n>            audio interface input pair n: S0 = inputs 1/2
  AudioIn/Master                   "Resampling": the master output
  AudioIn/None                     "No Input"
  AudioIn/Track.<id>/<tap>         another track, by @Id. <tap>: PreFxOut, PostFxOut, and
                                   (inferred) PostMixerOut. Also used by sidechains (chapter 10)

MidiInputRouting/Target
  MidiIn/External.All/-1           all MIDI inputs, all channels (default)
  MidiIn/External.Dev:<port>/<ch>  one input port by its name; <ch> = channel, 0-based (2 = Ch. 3),
                                   -1 = all channels. The computer keyboard is a port too:
                                   MidiIn/External.Dev:Computer Keyboard/-1
  MidiIn/Track.<id>/TrackOut       the MIDI output of another track (Live shows "Post Mixer")
MidiOutputRouting/Target
  MidiOut/None                     no MIDI output (default)
  MidiOut/External.Dev:<port>/<ch> an output port by name; <ch> 0-based (1 = Ch. 2)
  MidiOut/Track.<id>/TrackIn       the input of another MIDI track
```

Port names and interface channel numbers depend on the computer that saved the set: keep them as labels.

## 7.3 Pre / post fader sends, return tracks

From `mx_send_pre.als`: return A switched to pre-fader.

```xml
<LiveSet>
  ...
  <SendsPre>
    <SendPreBool Id="0" Value="true" />   <!-- one per return; @Id = return index (0 = A).
                                               true = every track's send to this return is taken
                                               BEFORE the fader; false (default) = after it -->
  </SendsPre>
```

A return track has sends too, one per return including itself. From `tr_return.als`, return A:

```xml
<ReturnTrack Id="15">
  ...
  <Mixer>
    <Sends>
      <TrackSendHolder Id="0">
        <Send>
          <Manual Value="0.0003162277571" />   <!-- -inf: the default -->
          ...
        </Send>
        <Active Value="false" />               <!-- false on returns by default. Setting the send from
                                                    return A to B through the API (mx_return_send)
                                                    changed Send/Manual but left Active false: what
                                                    Active switches is open (App. C) -->
      </TrackSendHolder>
    </Sends>
```

## 7.4 Master and cue

The master's mixer is a track mixer (7.1) plus the song settings. From `mx_crossfader.als` (crossfader moved to
0.5):

```xml
<MasterTrack>
  ...
  <DeviceChain>
    <AudioOutputRouting>
      <Target Value="AudioOut/External/S0" />   <!-- the master goes to the audio interface, outputs 1/2 -->
      ...
    </AudioOutputRouting>
    <Mixer>
      ...                               <!-- Speaker, Pan, Volume, ... as in 7.1. Sends is always
                                             empty on the master -->
      <Tempo>
        <Manual Value="120" />          <!-- song tempo, BPM. The master's automation envelope for
                                             AutomationTarget 8 wins if present: that is the tempo
                                             map (chapter 4) -->
        <MidiControllerRange>           <!-- 60 .. 200: the MIDI-mapping range, not a tempo limit -->
          <Min Value="60" />
          <Max Value="200" />
        </MidiControllerRange>
        <AutomationTarget Id="8">...</AutomationTarget>
        <ModulationTarget Id="9">...</ModulationTarget>
      </Tempo>
      <TimeSignature>
        <Manual Value="201" />
        <!--
          Song time signature, ENCODED as one number v:
            numerator   = (v mod 99) + 1        201 mod 99 = 3  -> 4
            denominator = 2 ^ (v div 99)        201 div 99 = 2  -> 4      so 201 = 4/4
          As with Tempo, the envelope for AutomationTarget 10 wins; Manual stayed 201 in every
          test set that changed the signature (chapter 4).
        -->
        <AutomationTarget Id="10">...</AutomationTarget>
      </TimeSignature>
      <GlobalGrooveAmount>
        <Manual Value="100" />          <!-- groove amount for the whole set, percent (0 .. 131.25) -->
        ...
      </GlobalGrooveAmount>
      <CrossFade>
        <Manual Value="0.5" />          <!-- crossfader position. -1 = all A, 1 = all B (inferred from
                                             the range); default 0 -->
        <MidiControllerRange>
          <Min Value="-1" />
          <Max Value="1" />
        </MidiControllerRange>
        ...
      </CrossFade>
      <TempoAutomationViewBottom Value="60" />   <!-- ignore: view -->
      <TempoAutomationViewTop Value="200" />     <!-- ignore: view -->
    </Mixer>
```

The crossfader curve is `LiveSet/CrossfadeCurve` (2 in every test set; not tested).

The **cue** (preview) channel, from `mx_cue_vol.als`:

```xml
<PreHearTrack>
  <DeviceChain>
    ...
    <AudioOutputRouting>
      <Target Value="AudioOut/External/S0" />   <!-- where the cue goes (headphones) -->
      ...
    </AudioOutputRouting>
    <Mixer>
      ...
      <Volume>
        <Manual Value="0.1995263398" /> <!-- cue volume, linear (-14 dB). Does not affect the mix -->
        ...
      </Volume>
```

## 7.5 Evidence

| topic | test sets |
|---|---|
| volume | mx_vol, mx_master_vol, mx_return_vol |
| pan, split stereo | mx_pan, mx_return_vol, mx_split |
| fader curve | the Live API's display strings (`DeviceParameter.str_for_value`) |
| volume and pan as heard (audio probes) | pv_ref, pv_vol_down, pv_vol_up, pv_vol_zero, pv_pan, pv_pan_mono |
| mute, solo | tr_mute, tr_off, tr_solo |
| audio outputs | base, gr_group, rt_out_sends, rt_out_ext, rt_out_track, rt_out_return (refused by Live: no file) |
| audio inputs | base, rt_in_ch, rt_in_resample, rt_in_none, sd_route |
| MIDI inputs and outputs | rt_midi_in_port, rt_midi_in_kbd, rt_midi_in_track, rt_midi_out_port, rt_midi_track |
| sends, returns, pre / post | mx_send, mx_send_pre, tr_return, tr_return2, tr_del_return, mx_return_send |
| crossfader | mx_xfade_a, mx_crossfader |
| master, cue | mx_master_vol, mx_cue_vol |
