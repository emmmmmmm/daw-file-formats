# 4 Song

Set-wide values: tempo, time signature, the arrangement loop, grooves, key and quantisation. Tempo and
signature are parameters of the master track's mixer, and their changes over time are the master track's
automation.

**Words used in the comments.** *beat* = quarter note, whatever the time signature. *song beats* = beats from
the start of the Arrangement. *ignore* = carries no music. *not tested* = no test set changed it. *inferred* =
a guess that fits the data. Everything still open is collected in [Appendix C](C-open.md).

## 4.1 Tempo and time signature

From `at_sig_change_b.als`: 120 BPM throughout, 4/4 changing to 3/4 at bar 3 and back to 4/4 at bar 6. Both
live in the master track's automation:

```xml
<MasterTrack>
  ...
  <AutomationEnvelopes>
    <Envelopes>
      <!--
        Every set has these two envelopes on the master, even when nothing changes. They ARE the
        song's tempo and signature. The values in the master mixer (Tempo/Manual,
        TimeSignature/Manual, see 7.4) are only copies that drawing automation does not update:
        always read the envelopes.
        Which is which: PointeeId = the AutomationTarget Id of the master mixer's Tempo (here 8)
        or TimeSignature (here 10). 8 and 10 in every test set, but look them up.
      -->
      <AutomationEnvelope Id="0">                <!-- Id: list position, ignore -->
        <EnvelopeTarget>
          <PointeeId Value="10" />               <!-- TimeSignature -->
        </EnvelopeTarget>
        <Automation>
          <Events>
            <!--
              THE SIGNATURE MAP. Time = song beats, Value = signature, ENCODED as one number:
                numerator   = (Value mod 99) + 1
                denominator = 2 ^ (Value div 99)
                Value       = (numerator - 1) + 99 * log2(denominator)
              Examples: 0 = 1/1, 101 = 3/2, 200 = 3/4, 201 = 4/4, 302 = 6/8, 303 = 7/8,
                        308 = 12/8, 400 = 5/16, 494 = 99/16.
              Numerators 1..99, denominators 1..16 (powers of two).
              A signature holds until the next event (no ramps). Time is the song beat where the
              bar starts; bars are counted with the signature in force: here bars 1..2 in 4/4 (beats
              0..8), bars 3..5 in 3/4 (3 beats each: 8, 11, 14), bar 6 at beat 17.
            -->
            <EnumEvent Id="0" Time="-63072000" Value="201" />   <!-- the "default event": its Time is a
                                                                      fixed far-past number. It holds the
                                                                      value from the start: 4/4 -->
            <EnumEvent Id="2" Time="8" Value="200" />           <!-- bar 3 = beat 8: 3/4 -->
            <EnumEvent Id="4" Time="17" Value="201" />          <!-- bar 6 = beat 17: 4/4 again -->
          </Events>
          <AutomationTransformViewState>...</AutomationTransformViewState>   <!-- ignore -->
        </Automation>
      </AutomationEnvelope>
      <AutomationEnvelope Id="1">
        <EnvelopeTarget>
          <PointeeId Value="8" />                <!-- Tempo -->
        </EnvelopeTarget>
        <Automation>
          <Events>
            <FloatEvent Id="0" Time="-63072000" Value="120" />  <!-- default event: 120 BPM from the
                                                                      start, and no other point: 120
                                                                      for the whole song -->
          </Events>
          <AutomationTransformViewState>...</AutomationTransformViewState>
        </Automation>
      </AutomationEnvelope>
    </Envelopes>
  </AutomationEnvelopes>
```

### Tempo changes

From `at_tempo.als`: one tempo point (140 BPM) drawn at beat 8.

```xml
<AutomationEnvelope Id="1">
  <EnvelopeTarget>
    <PointeeId Value="8" />
  </EnvelopeTarget>
  <Automation>
    <Events>
      <!--
        THE TEMPO MAP. Time = song beats, Value = BPM. Between points the tempo ramps; two points
        at the same Time are a jump. Value before the first point = the default event.
        With a single real point, Live makes the envelope constant: it set the default event to
        140 too, so this whole song runs at 140 (and Tempo/Manual still says 120).

        Song beat x -> seconds: add up the segments from beat 0 to x.
          constant segment (v1 = v2):   seconds = (b2 - b1) * 60 / v1
          example: constant 140 BPM, beat 8 is at 8 * 60 / 140 = 3.43 s
        Ramps: see the next example.
      -->
      <FloatEvent Id="79" Time="-63072000" Value="140" />
      <FloatEvent Id="78" Time="8" Value="140" />
    </Events>
    ...
```

### Tempo ramps

From `pv_tempo_up.als`: a ramp from 120 BPM at beat 4 to 180 BPM at beat 12, written into the file by hand and
measured by recording what Live played (an audio probe, chapter 0). Live kept the hand-written event Ids.

```xml
<AutomationEnvelope Id="1">
  <EnvelopeTarget>
    <PointeeId Value="8" />
  </EnvelopeTarget>
  <Automation>
    <Events>
      <!--
        A RAMP PLAYS AS A STAIRCASE OF 16TH NOTES: the tempo is constant within each quarter of a
        beat (song beats n/4 .. (n+1)/4) and has the envelope's value at the START of that quarter.
          tempo(x) = envelope value at floor(4x) / 4
          seconds  = sum over the quarters q from beat 0 to x of 0.25 * 60 / tempo(q)
        The envelope value between two points is a straight line in BPM over song beats, or the
        segment's curve (9.2) when the first point has CurveControl attributes (pv_tempo_curve).
        Measured with ramps 120 -> 180, 120 -> 60 and a curved one: every beat lands within 1.6 ms
        of this rule (a smooth linear-in-beats ramp is 20 to 60 ms off after 8 beats). 4/4 only.
        A jump (two points at the same Time) is exact (pv_tempo_step).
        Unwarped audio clips do not follow the tempo at all (6.2).
      -->
      <FloatEvent Id="900022" Time="-63072000" Value="120" />   <!-- default event: 120 before beat 4 -->
      <FloatEvent Id="900023" Time="4" Value="120" />           <!-- ramp start -->
      <FloatEvent Id="900024" Time="12" Value="180" />          <!-- ramp end, 180 from here on -->
    </Events>
    <AutomationTransformViewState>...</AutomationTransformViewState>
  </Automation>
</AutomationEnvelope>
```

Other ways the tempo changes:
- Loading an audio clip into an empty set can set the song tempo to the clip's (sa_clip: 120 -> 90; also
  96 for the constant test files of pr_mono and pr_xf).
- Changing the tempo while recording the Arrangement writes a step: two points at the same Time, old and new
  value, and `Tempo/Manual` takes the last value (at_tempo_rec).
- Scenes can carry a tempo and a signature, applied when the scene is launched in the Session (8.3).
- A clip has its own time signature (6.1), but it only affects that clip's editor grid.

## 4.2 Arrangement loop

From `so_loop.als`: loop on, from beat 4, 12 beats long.

```xml
<Transport>
  <PhaseNudgeTempo Value="10" />        <!-- ignore: tempo nudge sensitivity, a preference -->
  <LoopOn Value="true" />               <!-- the arrangement loop switch -->
  <LoopStart Value="4" />               <!-- song beats: loop start -->
  <LoopLength Value="12" />             <!-- beats: the loop's LENGTH, not its end. Ends at 4 + 12 = 16 -->
  <LoopIsSongStart Value="false" />     <!-- not tested -->
  <CurrentTime Value="0" />             <!-- ignore: playhead position, song beats -->
  <PunchIn Value="false" />             <!-- punch-in switch; not tested -->
  <PunchOut Value="false" />            <!-- punch-out switch; not tested -->
  <MetronomeTickDuration Value="0" />   <!-- ignore -->
  <DrawMode Value="false" />            <!-- ignore: editor draw mode -->
</Transport>
```

## 4.3 Grooves

From `gv_groove.als`: one groove from the Core Library in the groove pool, used by a MIDI clip.

```xml
<GroovePool>
  <LomId Value="0" />
  <Grooves>
    <Groove Id="0">                     <!-- Id: what clips refer to: a clip with
                                             <GrooveSettings><GrooveId Value="0" /> uses this groove -->
      <LomId Value="0" />
      <Name Value="2 Step Shuffled 16ths" />   <!-- name, from the .agr file -->
      <Clip>
        <Value>
          <MidiClip Id="0" Time="0">...</MidiClip>   <!-- the groove's timing template: an ordinary
                                                          MIDI clip (6.1) whose notes give the feel -->
        </Value>
      </Clip>
      <!-- The Groove Pool controls. How a groove moves notes is Live's algorithm, not stored in the
           set and not described here. A converter that cannot apply grooves should report them. -->
      <Grid Value="3" />                <!-- "Base": the note value the groove is applied to.
                                             3 = 1/16 (inferred from the groove name) -->
      <QuantizationAmount Value="0" />  <!-- "Quantize", percent -->
      <TimingAmount Value="100" />      <!-- "Timing", percent -->
      <RandomAmount Value="0" />        <!-- "Random", percent -->
      <VelocityAmount Value="100" />    <!-- "Velocity", percent -->
      <Annotation Value="" />
      <Selection Value="true" />        <!-- ignore: selected in the pool -->
      <SourceContext>
        <SourceContext Id="1">
          <OriginalFileRef>
            <FileRef Id="0">            <!-- the .agr file. Same fields as a clip's audio file (6.2);
                                             5 = inside a Live Pack, here the Core Library -->
              <RelativePathType Value="5" />
              <RelativePath Value="Grooves/Style/2 Step Shuffled 16ths.agr" />
              ...
            </FileRef>
          </OriginalFileRef>
          <BrowserContentPath Value="query:Grooves#FileId_2880" />   <!-- ignore -->
        </SourceContext>
      </SourceContext>
    </Groove>
  </Grooves>
</GroovePool>
```

The overall strength is the master mixer's `GlobalGrooveAmount`, in percent (7.4).

## 4.4 Key, quantisation and other settings

Direct children of `LiveSet`, in document order. From `so_scale.als` (key set to A minor); the other values are
defaults:

```xml
<LiveSet>
  ...
  <GlobalQuantisation Value="4" />      <!-- Session launch quantisation. 4 = 1 Bar (default).
                                             The Live API's values, stored unchanged (0, 4, 7, 13
                                             tested): 0 None, 1 8 Bars, 2 4 Bars, 3 2 Bars, 4 1 Bar,
                                             5 1/2, 6 1/2T, 7 1/4, 8 1/4T, 9 1/8, 10 1/8T, 11 1/16,
                                             12 1/16T, 13 1/32 -->
  <AutoQuantisation Value="0" />        <!-- MIDI record quantisation. 0 = None; API values, stored
                                             unchanged (0, 5, 8 tested): 1 1/4, 2 1/8, 3 1/8T,
                                             4 1/8 + 1/8T, 5 1/16, 6 1/16T, 7 1/16 + 1/16T, 8 1/32 -->
  <Grid>...</Grid>                      <!-- ignore: arrangement grid -->
  <ScaleInformation>                    <!-- the set's key -->
    <RootNote Value="9" />              <!-- 0 = C, 1 = C#, ... 9 = A, ... 11 = B -->
    <Name Value="Minor" />              <!-- scale name as text: "Major", "Minor", ... -->
  </ScaleInformation>
  <InKey Value="false" />               <!-- the "Scale" switch of the MIDI editor; not tested -->
  <SmpteFormat Value="0" />             <!-- time display format; not tested -->
  ...
  <Annotation Value="" />               <!-- the set's info text -->
  <SoloOrPflSavedValue Value="true" />  <!-- solo / cue mode switch; not tested -->
  <SoloInPlace Value="true" />          <!-- Options > Solo in Place (so_solo_in_place: false) -->
  <CrossfadeCurve Value="2" />          <!-- crossfader curve; 2 in every test set, not tested -->
  ...
  <AutomationMode Value="false" />      <!-- ignore: whether the Arrangement shows automation (the A
                                             key). Drawing automation turns it on -->
  <SnapAutomationToGrid Value="true" />   <!-- ignore: editor snapping -->
  <ArrangementOverdub Value="false" />  <!-- MIDI arrangement overdub switch -->
  ...
</LiveSet>
```

## 4.5 Evidence

| topic | test sets |
|---|---|
| tempo: envelope wins over `Manual` | so_tempo_frac (95.5: both updated), at_tempo (only the envelope) |
| tempo from a loaded clip | sa_clip, ext_sample |
| signature encoding | so_sig, so_sig_11, so_sig_32, so_tempo_sig, so_sig_68, so_sig_128, so_sig_516, so_sig_9916, base |
| signature change | at_sig_change_b (typed positions), at_sig_menu (Create > Add Time Signature Change at the playhead, beat 8), at_sig_change |
| tempo ramps, curves, jumps (audio probes) | pv_tempo_up, pv_tempo_down, pv_tempo_curve, pv_tempo_step, pv_tempo_unw |
| tempo change while recording | at_tempo_rec |
| arrangement loop | so_loop |
| grooves | gv_groove, so_groove |
| key, quantisation, overdub | so_scale, so_ctq, so_ctq_0, so_ctq_13, so_mrq, so_mrq_8, so_overdub |
| solo in place | so_solo_in_place |
| automation mode | at_vol, at_tempo |
