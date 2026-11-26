# 9 Automation

Automation = a parameter changing over song time, stored per track. Clip envelopes (changes over clip time,
inside a clip) use the same event format and are shown in 6.3. The song's tempo and signature maps are
automation on the master track (4.1).

**Words used in the comments.** *song beats* = beats (quarter notes) from the start of the Arrangement.
*ignore* = carries no music. *not tested* = no test set changed it. *inferred* = a guess that fits the data.
Everything still open is collected in [Appendix C](C-open.md).

## 9.1 A track's automation

From `at_vol.als`: track volume held at 0 dB until beat 4, then falling to -12 dB at beat 12.

```xml
<AudioTrack Id="14">
  ...
  <AutomationEnvelopes>
    <Envelopes>
      <!--
        One AutomationEnvelope per automated parameter. The envelope sits on the track that OWNS
        the parameter: mixer and device parameters on their own track, song tempo and signature
        on the master. (DeviceChain/AutomationLanes only lists which lanes are shown: ignore.)
      -->
      <AutomationEnvelope Id="0">        <!-- Id: list position, ignore -->
        <EnvelopeTarget>
          <PointeeId Value="16136" />
          <!--
            The parameter this envelope moves: find the element with Id="16136" among the set's
            AutomationTarget elements; its parent is the parameter. Here it is this track's
            mixer volume:   <Volume> <Manual Value="1" /> ... <AutomationTarget Id="16136">
            While an envelope exists, the parameter's Manual value is not used.
          -->
        </EnvelopeTarget>
        <Automation>
          <Events>
            <!--
              Time   song beats.  Value  in the parameter's stored unit (volume: linear, 1 = 0 dB).
              Id     creation counter, ignore (1 and 264 here). Use document order.
              Event kinds: FloatEvent (continuous values), EnumEvent (lists, e.g. the time
              signature: holds until the next event). BoolEvent for switches is expected but no
              test set has one.

              Value at song beat x:
                before the first real event: the default event's value; after the last: the last
                between e1 (t1, v1) and e2 (t2, v2):  v = v1 + (x - t1) / (t2 - t1) * (v2 - v1)
                  unless e1 has CurveControl attributes (a curve, 9.2)
                two events at the same Time = a jump: the first is the value arriving, the second
                  the value leaving
              Volume: whether Live draws the line in linear value or in dB is not decoded (it
              changes the shape of a fade, not its end points).
            -->
            <FloatEvent Id="0" Time="-63072000" Value="1" />       <!-- the "default event": its Time
                                                                         is a fixed far-past number. Value
                                                                         before the first point: 0 dB -->
            <FloatEvent Id="1" Time="4" Value="1" />               <!-- beat 4: 0 dB ... -->
            <FloatEvent Id="264" Time="12" Value="0.251188606" />  <!-- ... falling to -12 dB at beat 12,
                                                                         then staying there -->
          </Events>
          <AutomationTransformViewState>...</AutomationTransformViewState>   <!-- ignore -->
        </Automation>
      </AutomationEnvelope>
    </Envelopes>
  </AutomationEnvelopes>
```

## 9.2 Curves

From `at_curve.als`: the same envelope, with the segment from beat 4 to 12 bent into a curve.

```xml
<Events>
  <FloatEvent Id="0" Time="-63072000" Value="1" />
  <FloatEvent Id="318" Time="4" Value="1"
              CurveControl1X="0.0390625" CurveControl1Y="0.8828125"
              CurveControl2X="0.1171875" CurveControl2Y="0.9609375" />
  <!--
    The curve attributes sit on the event that STARTS the segment (here beat 4; the segment is
    4 .. 12). The segment is a cubic Bezier from (t1, v1) to (t2, v2) with two control points
    in coordinates normalised to the segment:
      x: 0 = t1, 1 = t2             (here control x 0.039 and 0.117: both near the start)
      y: inferred 0 = v1, 1 = v2    (here 0.883 and 0.961: close to the END value -12 dB, so the
                                     volume would drop fast at first, then level out)
    The y direction and whether y is in linear value or dB are not decoded (one sample only).
    Without these attributes the segment is a straight line.
  -->
  <FloatEvent Id="264" Time="12" Value="0.251188606" />
</Events>
```

## 9.3 Device parameters

From `at_dev.als`: the gain of band 1 of an EQ Eight on the track, automated to +6 dB.

```xml
<AutomationEnvelope Id="0">
  <EnvelopeTarget>
    <PointeeId Value="22165" />         <!-- resolves to the AutomationTarget of the EQ Eight's
                                             ParameterA/Gain (band 1 gain) in this track's devices -->
  </EnvelopeTarget>
  <Automation>
    <Events>
      <FloatEvent Id="133" Time="-63072000" Value="6" />   <!-- device parameters are stored as shown
                                                                in Live: 6 = +6 dB (chapter 10) -->
      <FloatEvent Id="132" Time="4" Value="6" />           <!-- ONE real point: Live makes the envelope
                                                                constant by setting the default event
                                                                to the same value. +6 dB everywhere.
                                                                A change needs at least two points -->
    </Events>
    ...
```

## 9.4 MIDI controllers

On a MIDI track, automation and clip envelopes can also send MIDI controllers. Every MIDI track has one
pointee per controller, from `tr_midi.als`:

```xml
<MidiTrack Id="15">
  ...
      <MainSequencer>
        ...
        <MidiControllers>
          <!--
            ControllerTargets.N: an envelope whose PointeeId is this Id sends:
              .0              pitch bend          Value -8192 .. 8191 (0 = centre)
              .1              channel pressure    0 .. 127
              .3 .. .33       CC 1 .. 31          0 .. 127
              .35 .. .121     CC 33 .. 119        0 .. 127
            So CC n = .(n + 2) for every usable CC.
            Not usable, Live drops envelopes on them when loading the set:
              .2 (CC 0, bank MSB), .34 (CC 32, bank LSB), .122 .. .129 (CC 120 .. 127, channel
              mode messages), .130 (unknown). Bank and program are clip fields instead (6.1).
            Tested with clip envelopes, played into a virtual MIDI port. Track automation on
            these targets: not tested.
          -->
          <ControllerTargets.0 Id="22169">
            <LockEnvelope Value="0" />    <!-- meaning not decoded; ignore (9.5) -->
          </ControllerTargets.0>
          <ControllerTargets.1 Id="22170">
            <LockEnvelope Value="1" />    <!-- 1 by default only on .1, .11 (CC 9) and .66 (CC 64) -->
          </ControllerTargets.1>
          ...
          <ControllerTargets.130 Id="22299">
            <LockEnvelope Value="0" />
          </ControllerTargets.130>
        </MidiControllers>
```

A clip envelope on pitch bend is shown in 6.3. Whether a clip envelope and track automation on the same parameter
add up, scale or replace each other is not tested (Appendix C).

## 9.5 Lock Envelopes

Options > Lock Envelopes decides whether automation stays put when clips are moved. It is an application
preference, not stored in the set. The set just stores where the points ended up. From `lk_locked.als` and
`lk_free.als`: the same clip moved by 2 beats, with Lock Envelopes on and off:

```xml
<!-- lk_locked: Lock Envelopes ON. The points stayed where they were drawn (beats 0 and 1). -->
<Events>
  <FloatEvent Id="0" Time="-63072000" Value="1" />
  <FloatEvent Id="30" Time="0" Value="1" />
  <FloatEvent Id="178" Time="1" Value="0.251188606" />
</Events>

<!-- lk_free: Lock Envelopes OFF. The points moved with the clip (to beats 2 and 3); Live added a
     point at 0 to hold the value before them. -->
<Events>
  <FloatEvent Id="0" Time="-63072000" Value="1" />
  <FloatEvent Id="98" Time="0" Value="1" />
  <FloatEvent Id="104" Time="2" Value="1" />
  <FloatEvent Id="105" Time="3" Value="0.0003162277571" />
</Events>
```

A reader needs nothing more: read the points as stored. The `LockEnvelope` value inside every
`AutomationTarget` did not change in either case.

## 9.6 Evidence

| topic | test sets |
|---|---|
| envelopes, value at a beat | at_vol, at_dev, at_tempo, sa_env |
| curves | at_curve |
| one point = constant | at_tempo, at_dev, ce_cc |
| target resolution | at_vol (track volume), at_dev (EQ Eight gain) |
| MIDI controller mapping | ce_cc, cc_sweep, cc_smoke (playback probes) |
| Lock Envelopes | lk_lock (not stored), lk_locked, lk_free |
