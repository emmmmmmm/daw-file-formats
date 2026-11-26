# Appendix D - Device parameters

Every parameter of the 77 built-in and Max for Live devices of Live 11.3 Suite: where it is stored, what Live
calls it, and how to read the stored number. Chapter 10.3 explains the parameter record; this appendix is the
lookup. The same table, with one row per parameter and more columns, is `data/device-parameters.csv`.

**How it was made.** For each device, a set with the device and every parameter moved (`dv_all_<device>`), and a
set with copies of the device where each copy moves a different subset of the stepped parameters
(`dv_code_<device>`: copy *k* moves the parameters whose number has bit *k* set, so each parameter changes a
unique combination of copies). The Live API (`DeviceParameter`) gave the names, ranges, value items and display
strings. A record and an API parameter belong together when

- the copies of `dv_code_*` identify it (all 582 stepped parameters), or
- the stored value equals the API value, which the sweep made unique per parameter (1254), or
- the stored value equals the number the API displays, possibly converted (446; the conversions below).

One API parameter has no record (Operator's "Le Init"); 191 records are not offered by the API and are listed
under each device.

**Columns.**

- *path under the device*: the record's path below the device element (`<Compressor2>` ...). Max for Live devices
  keep their parameters in `ParameterList/ParameterList/MxD*Parameter/Timeable`, in this order; the name in
  brackets is the record's own `Name`.
- *Live's name*: the name Live shows (the API name).
- *stored as*: how `Manual` (and every automation value of this parameter) relates to what Live shows:
  - *shown unit*: the number Live shows, in its unit (Hz, dB, ms, st, ...);
  - *Hz*, *ms*, *s*: Live shows kHz / s / ms, the file stores Hz / ms / s;
  - *fraction*: Live shows %, the file stores 0 .. 1;
  - *linear amplitude*: Live shows dB, the file stores 10^(dB / 20) (0 dB = 1);
  - *semitones*: Live shows cents, the file stores semitones;
  - *pan -1..1*: Live shows 50L .. 50R, the file stores -1 .. 1;
  - *on/off*: `true` / `false`;
  - *index into the items*: 0-based position in the *values* list;
  - *own scale*: none of the above. Read it with the range in the file and the display column; the mapping to
    the shown value is not decoded.
- *range in the file*: `MidiControllerRange Min .. Max` of the record (2.4), in the stored unit. This is also the
  range a rack macro maps over by default (10.4).
- *default*: the value Live shows for a freshly loaded device.
- *values*: for stepped parameters the items by index; for continuous ones what Live displays at the API's
  minimum, middle and maximum (the API middle is not always the middle of the stored range).

Sets: Live 11.3.43 Suite, Windows; each device loaded from the browser onto `base` (audio effects) or `tr_midi`
(instruments, MIDI effects). Display strings are copied from Live, with the degree sign written as
` deg` and the sharp sign as `#`. Devices change between Live versions; parameters Live adds later are not covered.

## Align Delay

`<MxDeviceAudioEffect>`, from `dv_all_align_delay.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Celsius) | Celsius | own scale | 0 .. 1 | 20.00 | -20.00 .. 0.00 .. 60.00 |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (DistanceUnit) | DistUnit | index into the items |  | m | 0 m, 1 ft |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Fahrenheit) | Fahrenheit | own scale | 0 .. 1 | 68.00 | -4.00 .. 32.00 .. 140.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Left Feet) | Left Feet | own scale | 0 .. 1 | 0.00 | 0.00 .. 82.02 .. 328.08 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Left meter) | Left meter | own scale | 0 .. 1 | 0.00 | 0.00 .. 25.00 .. 100.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Left ms) | Left ms | own scale | 0 .. 1 | 0.00 | 0.00 .. 25.00 .. 100.00 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Left samples) | Delay L Smp | shown unit | 0 .. 1 | 0 | 0 .. 100 .. 200 |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Link L/R) | Link L/R | index into the items |  | Off | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Right Feet) | Right Feet | own scale | 0 .. 1 | 0.00 | 0.00 .. 82.02 .. 328.08 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Right meter) | Right meter | own scale | 0 .. 1 | 0.00 | 0.00 .. 25.00 .. 100.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Right ms) | Right ms | own scale | 0 .. 1 | 0.00 | 0.00 .. 25.00 .. 100.00 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Right samples) | Delay R smp | shown unit | 0 .. 1 | 0 | 0 .. 100 .. 200 |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (TemperatureUnit) | TempUnit | index into the items |  | C | 0 C, 1 F |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Time Mode) | Mode | index into the items |  | Time | 0 Time, 1 Samples, 2 Distance |

## Amp

`<Amp>`, from `dv_all_amp.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `AmpType` | Amp Type | index into the items |  | Blues | 0 Clean, 1 Boost, 2 Blues, 3 Rock, 4 Lead, 5 Heavy, 6 Bass |
| `Bass` | Bass | shown unit | 0 .. 10 | 5.00 | 0.00 .. 5.00 .. 10.0 |
| `Middle` | Middle | shown unit | 0 .. 10 | 5.00 | 0.00 .. 5.00 .. 10.0 |
| `Treble` | Treble | shown unit | 0 .. 10 | 5.00 | 0.00 .. 5.00 .. 10.0 |
| `Presence` | Presence | shown unit | 0 .. 10 | 5.00 | 0.00 .. 5.00 .. 10.0 |
| `Gain` | Gain | shown unit | 0 .. 10 | 5.00 | 0.00 .. 5.00 .. 10.0 |
| `Volume` | Volume | shown unit | 0 .. 10 | 9.00 | 0.00 .. 5.00 .. 10.0 |
| `DualMono` | Dual Mono | on/off |  | Off | 0 Off, 1 On |
| `DryWet` | Dry/Wet | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |

## Analog

`<UltraAnalog>`, from `dv_all_analog.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Polyphony` | Voices | index into the items |  | 8 | 0 Mono, 1 2, 2 4, 3 8, 4 12, 5 16, 6 20, 7 24, 8 28, 9 32 |
| `PitchBendRange` | PB Range | own scale | 0 .. 1 | 2.00 | 0.00 .. 6.00 .. 12.00 |
| `Volume` | Volume | own scale | 0 .. 1 | 0.0 dB | -inf dB .. -6.0 dB .. 6.0 dB |
| `PerNotePitchBendRange` | Note PB Range | shown unit | 0 .. 48 | 48 st | 0 st .. 24 st .. 48 st |
| `ChannelPressureTarget1` | Press Dest A | index into the items |  | No Destination | 47 items: No Destination .. LFO 2 Rate |
| `ChannelPressureAmount1` | Press Amt A | fraction | -1 .. 1 | 50 % | -100 % .. 0.0 % .. 100 % |
| `ChannelPressureTarget2` | Press Dest B | index into the items |  | No Destination | 47 items: No Destination .. LFO 2 Rate |
| `ChannelPressureAmount2` | Press Amt B | fraction | -1 .. 1 | 50 % | -100 % .. 0.0 % .. 100 % |
| `MpeCC74Target1` | Slide Dest A | index into the items |  | No Destination | 47 items: No Destination .. LFO 2 Rate |
| `MpeCC74Amount1` | Slide Amt A | fraction | -1 .. 1 | 50 % | -100 % .. 0.0 % .. 100 % |
| `MpeCC74Target2` | Slide Dest B | index into the items |  | No Destination | 47 items: No Destination .. LFO 2 Rate |
| `MpeCC74Amount2` | Slide Amt B | fraction | -1 .. 1 | 50 % | -100 % .. 0.0 % .. 100 % |
| `Octave` | Octave | shown unit | -3 .. 3 | 0 | -3 .. 0 .. 3 |
| `Transpose` | Semitone | shown unit | -12 .. 12 | 0 st | -12 st .. 0 st .. 12 st |
| `KeyboardFineTune` | Detune | own scale | 0 .. 1 | 0.00 | -0.50 .. 0.00 .. 0.50 |
| `KeyboardUnisonToggle` | Unison On/Off | on/off |  | Off | 0 Off, 1 On |
| `KeyboardUnison` | Unison Voices | index into the items |  | 2 | 0 2, 1 4 |
| `KeyboardDetune` | Unison Detune | own scale | 0 .. 1 | 0.00 | 0.00 .. 50.00 .. 100.00 |
| `KeyboardUnisonDelay` | Unison Delay | own scale | 0 .. 1 | 0 ms | 0 ms .. 14 ms .. 100 ms |
| `KeyboardPriority` | Key Priority | index into the items |  | Last | 0 High, 1 Low, 2 Last |
| `KeyboardStretch` | Key Stretch | own scale | 0 .. 1 | 0 % | -100 % .. 0 % .. 100 % |
| `KeyboardError` | Key Error | fraction | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `VibratoToggle` | Vib On/Off | on/off |  | Off | 0 Off, 1 On |
| `VibratoSpeed` | Vib Speed | own scale | 0 .. 1 | 5.1 Hz | 0.2 Hz .. 5.1 Hz ..  10 Hz |
| `VibratoFadeIn` | Vib Fade-In | own scale | 0 .. 1 | 0 ms | 0 ms .. 509 ms .. 5.00 s |
| `VibratoAmount` | Vib Amount | fraction | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `VibratoError` | Vib Error | fraction | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `VibratoDelay` | Vib Delay | own scale | 0 .. 1 | 0 ms | 0 ms .. 509 ms .. 5.00 s |
| `VibratoModWheel` | Vib < ModWh | fraction | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `PortamentoToggle` | Glide On/Off | on/off |  | Off | 0 Off, 1 On |
| `PortamentoTime` | Glide Time | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `PortamentoMode` | Glide Mode | index into the items |  | Const | 0 Const, 1 Prop |
| `PortamentoLegato` | Glide Legato | on/off |  | Off | 0 Off, 1 On |
| `NoiseToggle` | Noise On/Off | on/off |  | Off | 0 Off, 1 On |
| `NoiseColor` | Noise Color | own scale | 0 .. 1 | 682 Hz |  20 Hz .. 682 Hz .. 22.0 kHz |
| `NoiseBalance` | Noise Balance | own scale | 0 .. 1 |  F1 |  F2 .. 50/50 ..  F1 |
| `NoiseLevel` | Noise Level | own scale | 0 .. 1 | 0.0 dB | -40 dB .. -15 dB .. 9.5 dB |
| `SignalChain1/OscillatorToggle` | OSC1 On/Off | on/off |  | On | 0 Off, 1 On |
| `SignalChain1/OscillatorWaveShape` | OSC1 Shape | index into the items |  | Saw | 0 Sine, 1 Saw, 2 Rect, 3 Noise |
| `SignalChain1/OscillatorOct` | OSC1 Octave | shown unit | -3 .. 3 | 0 | -3 .. 0 .. 3 |
| `SignalChain1/OscillatorSemi` | OSC1 Semi | shown unit | -12 .. 12 | 0 st | -12 st .. 0 st .. 12 st |
| `SignalChain1/OscillatorMode` | OSC1 Mode | index into the items |  | Sub | 0 Sub, 1 Sync |
| `SignalChain1/OscillatorEnvTime` | PEG1 Time | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `SignalChain1/OscillatorDetune` | OSC1 Detune | own scale | 0 .. 1 | 0.00 | -3.00 .. 0.00 .. 3.00 |
| `SignalChain1/OscillatorModulation1` | O1 Keytrack | own scale | 0 .. 1 | 100 % | 0 % .. 100 % .. 200 % |
| `SignalChain1/OscillatorPulseWidth` | OSC1 PW | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `SignalChain1/OscillatorSubAmount` | O1 Sub/Sync | fraction | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `SignalChain1/OscillatorBalance` | OSC1 Balance | own scale | 0 .. 1 |  F1 |  F2 .. 50/50 ..  F1 |
| `SignalChain1/OscillatorEnvAmount` | PEG1 Amount | fraction | -1 .. 1 | 0 % | -100 % .. 0 % .. 100 % |
| `SignalChain1/OscillatorLFOModPitch` | OSC1 < LFO | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `SignalChain1/OscillatorLFOModPW` | O1 PW < LFO | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `SignalChain1/OscillatorLevel` | OSC1 Level | own scale | 0 .. 1 | 0.0 dB | -40 dB .. -15 dB .. 9.5 dB |
| `SignalChain1/FilterToggle` | F1 On/Off | on/off |  | On | 0 Off, 1 On |
| `SignalChain1/FilterType` | F1 Type | index into the items |  | Low-pass 24dB/oct | 0 Low-pass 12dB/oct, 1 Low-pass 24dB/oct, 2 Band-pass 6dB/oct, 3 Band-pass 12dB/oct, 4 Notch 2-pole, 5 Notch 4-pole, 6 High-pass 12dB/oct, 7 High-pass 24dB/oct, 8 Formant 6dB/oct, 9 Formant 12dB/oct |
| `SignalChain1/FilterDrive` | F1 Drive | index into the items |  | Sym1 | 0 Off, 1 Sym1, 2 Sym2, 3 Sym3, 4 Asym1, 5 Asym2, 6 Asym3 |
| `SignalChain1/FilterKbdCutoffMod` | F1 Freq < Key | own scale | -1 .. 1 | 0.00 | -4.00 .. 0.00 .. 4.00 |
| `SignalChain1/FilterCutoffFrequency` | F1 Freq | own scale | 0 .. 1 | 22.0k |  30 .. 834 .. 22.0k |
| `SignalChain1/FilterKbdQMod` | F1 Reso < Key | own scale | -1 .. 1 | 0.00 | -4.00 .. 0.00 .. 4.00 |
| `SignalChain1/FilterQFactor` | F1 Resonance | fraction | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `SignalChain1/FilterLFOCutoffMod` | F1 Freq < LFO | own scale | -1 .. 1 | 0.00 | -4.00 .. 0.00 .. 4.00 |
| `SignalChain1/FilterEnvCutoffMod` | F1 Freq < Env | own scale | -1 .. 1 | 4.00 | -16.00 .. 0.00 .. 16.00 |
| `SignalChain1/FilterLFOQMod` | F1 Res < LFO | own scale | -1 .. 1 | 0.00 | -4.00 .. 0.00 .. 4.00 |
| `SignalChain1/FilterEnvQMod` | F1 Res < Env | own scale | -1 .. 1 | 0.00 | -4.00 .. 0.00 .. 4.00 |
| `SignalChain1/AmplifierToggle` | AMP1 On/Off | on/off |  | On | 0 Off, 1 On |
| `SignalChain1/AmplifierKbdAmpMod` | AMP1 < Key | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `SignalChain1/AmplifierLevel` | AMP1 Level | own scale | 0 .. 1 | -18 dB | -inf dB .. -17 dB .. 6.0 dB |
| `SignalChain1/AmplifierKbdPanMod` | A1 Pan < Key | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `SignalChain1/AmplifierPan` | AMP1 Pan | own scale | 0 .. 1 | C |  50L .. C ..  50R |
| `SignalChain1/AmplifierLFOAmpMod` | AMP1 < LFO | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `SignalChain1/AmplifierLFOPanMod` | A1 Pan < LFO | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `SignalChain1/AmplifierEnvPanMod` | A1 Pan < Env | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `SignalChain1/LFOToggle` | LFO1 On/Off | on/off |  | Off | 0 Off, 1 On |
| `SignalChain1/LFOWaveShape` | LFO1 Shape | index into the items |  | Sine | 0 Sine, 1 Tri, 2 Rect, 3 Noise1, 4 Noise2 |
| `SignalChain1/LFOSync` | LFO1 SncRate | own scale | 0 .. 23 | 1/4 | 4d .. 1/2t .. 1/32t |
| `SignalChain1/LFOSyncToggle` | LFO1 Sync | index into the items |  | Hertz | 0 Hertz, 1 Beat |
| `SignalChain1/LFOGateReset` | LFO1 Retrig | on/off |  | Off | 0 Off, 1 On |
| `SignalChain1/LFOPulseWidth` | LFO1 PW | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `SignalChain1/LFOSpeed` | LFO1 Speed | own scale | 0 .. 1 | 0.9 Hz | 0.1 Hz .. 0.9 Hz ..  17 Hz |
| `SignalChain1/LFOPhase` | LFO1 Phase | own scale | 0 .. 1 |   0 deg |   0 deg .. 180 deg .. 360 deg |
| `SignalChain1/LFODelay` | LFO1 Delay | own scale | 0 .. 1 | 0 ms | 0 ms .. 1.01 s .. 5.00 s |
| `SignalChain1/LFOFadeIn` | LFO1 Fade In | own scale | 0 .. 1 | 0 ms | 0 ms .. 1.01 s .. 5.00 s |
| `SignalChain1/Envelope.0/ExponentialSlope` | FEG1 Exp | on/off |  | On | 0 Off, 1 On |
| `SignalChain1/Envelope.0/Loop` | FEG1 Loop | index into the items |  | Off | 0 Off, 1 AD-R, 2 ADR-R, 3 ADS-AR |
| `SignalChain1/Envelope.0/FreeRun` | FEG1 Free | on/off |  | Off | 0 Off, 1 On |
| `SignalChain1/Envelope.0/Legato` | FEG1 Legato | on/off |  | Off | 0 Off, 1 On |
| `SignalChain1/Envelope.0/AttackMod` | FEG1 A < Vel | own scale | 0 .. 1 | 0.00 | 0.00 .. 4.00 .. 8.00 |
| `SignalChain1/Envelope.0/AttackTime` | FEG1 Attack | own scale | 0 .. 1 | 5 ms | 5 ms .. 283 ms .. 15.0 s |
| `SignalChain1/Envelope.0/DecayTime` | FEG1 Decay | own scale | 0 .. 1 | 626 ms | 5 ms .. 283 ms .. 15.0 s |
| `SignalChain1/Envelope.0/AmpMod` | FEG1 < Vel | own scale | 0 .. 1 | 0.00 | 0.00 .. 4.00 .. 8.00 |
| `SignalChain1/Envelope.0/SustainLevel` | FEG1 Sustain | shown unit | 0 .. 1 | 0.50 | 0.00 .. 0.50 .. 1.00 |
| `SignalChain1/Envelope.0/SustainTime` | FEG1 S Time | own scale | 0 .. 1 | inf s | 100 ms .. 10.4 s .. inf s |
| `SignalChain1/Envelope.0/ReleaseTime` | FEG1 Rel | own scale | 0 .. 1 | 250 ms | 5 ms .. 283 ms .. 15.0 s |
| `SignalChain1/Envelope.1/ExponentialSlope` | AEG1 Exp | on/off |  | On | 0 Off, 1 On |
| `SignalChain1/Envelope.1/Loop` | AEG1 Loop | index into the items |  | Off | 0 Off, 1 AD-R, 2 ADR-R, 3 ADS-AR |
| `SignalChain1/Envelope.1/FreeRun` | AEG1 Free | on/off |  | Off | 0 Off, 1 On |
| `SignalChain1/Envelope.1/Legato` | AEG1 Legato | on/off |  | Off | 0 Off, 1 On |
| `SignalChain1/Envelope.1/AttackMod` | AEG1 A < Vel | own scale | 0 .. 1 | 0.00 | 0.00 .. 4.00 .. 8.00 |
| `SignalChain1/Envelope.1/AttackTime` | AEG1 Attack | own scale | 0 .. 1 | 5 ms | 5 ms .. 283 ms .. 15.0 s |
| `SignalChain1/Envelope.1/DecayTime` | AEG1 Decay | own scale | 0 .. 1 | 626 ms | 5 ms .. 283 ms .. 15.0 s |
| `SignalChain1/Envelope.1/AmpMod` | AEG1 < Vel | own scale | 0 .. 1 | 4.00 | 0.00 .. 4.00 .. 8.00 |
| `SignalChain1/Envelope.1/SustainLevel` | AEG1 Sustain | shown unit | 0 .. 1 | 0.50 | 0.00 .. 0.50 .. 1.00 |
| `SignalChain1/Envelope.1/SustainTime` | AEG1 S Time | own scale | 0 .. 1 | inf s | 100 ms .. 10.4 s .. inf s |
| `SignalChain1/Envelope.1/ReleaseTime` | AEG1 Rel | own scale | 0 .. 1 | 500 ms | 5 ms .. 283 ms .. 15.0 s |
| `SignalChain1/FilterToFilter2` | F1 To F2 | fraction | 0 .. 1 | 100 % | 0 % .. 50 % .. 100 % |
| `SignalChain2/OscillatorToggle` | OSC2 On/Off | on/off |  | On | 0 Off, 1 On |
| `SignalChain2/OscillatorWaveShape` | OSC2 Shape | index into the items |  | Saw | 0 Sine, 1 Saw, 2 Rect, 3 Noise |
| `SignalChain2/OscillatorOct` | OSC2 Octave | shown unit | -3 .. 3 | 0 | -3 .. 0 .. 3 |
| `SignalChain2/OscillatorSemi` | OSC2 Semi | shown unit | -12 .. 12 | 0 st | -12 st .. 0 st .. 12 st |
| `SignalChain2/OscillatorMode` | OSC2 Mode | index into the items |  | Sub | 0 Sub, 1 Sync |
| `SignalChain2/OscillatorEnvTime` | PEG2 Time | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `SignalChain2/OscillatorDetune` | OSC2 Detune | own scale | 0 .. 1 | 0.00 | -3.00 .. 0.00 .. 3.00 |
| `SignalChain2/OscillatorModulation1` | O2 Keytrack | own scale | 0 .. 1 | 100 % | 0 % .. 100 % .. 200 % |
| `SignalChain2/OscillatorPulseWidth` | OSC2 PW | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `SignalChain2/OscillatorSubAmount` | O2 Sub/Sync | fraction | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `SignalChain2/OscillatorBalance` | OSC2 Balance | own scale | 0 .. 1 |  F1 |  F2 .. 50/50 ..  F1 |
| `SignalChain2/OscillatorEnvAmount` | PEG2 Amount | fraction | -1 .. 1 | 0 % | -100 % .. 0 % .. 100 % |
| `SignalChain2/OscillatorLFOModPitch` | OSC2 < LFO | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `SignalChain2/OscillatorLFOModPW` | O2 PW < LFO | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `SignalChain2/OscillatorLevel` | OSC2 Level | own scale | 0 .. 1 | 0.0 dB | -40 dB .. -15 dB .. 9.5 dB |
| `SignalChain2/FilterToggle` | F2 On/Off | on/off |  | Off | 0 Off, 1 On |
| `SignalChain2/FilterType` | F2 Type | index into the items |  | Low-pass 12dB/oct | 0 Low-pass 12dB/oct, 1 Low-pass 24dB/oct, 2 Band-pass 6dB/oct, 3 Band-pass 12dB/oct, 4 Notch 2-pole, 5 Notch 4-pole, 6 High-pass 12dB/oct, 7 High-pass 24dB/oct, 8 Formant 6dB/oct, 9 Formant 12dB/oct |
| `SignalChain2/FilterDrive` | F2 Drive | index into the items |  | Sym1 | 0 Off, 1 Sym1, 2 Sym2, 3 Sym3, 4 Asym1, 5 Asym2, 6 Asym3 |
| `SignalChain2/FilterKbdCutoffMod` | F2 Freq < Key | own scale | -1 .. 1 | 0.00 | -4.00 .. 0.00 .. 4.00 |
| `SignalChain2/FilterCutoffFrequency` | F2 Freq | own scale | 0 .. 1 | 22.0k |  30 .. 834 .. 22.0k |
| `SignalChain2/FilterKbdQMod` | F2 Reso < Key | own scale | -1 .. 1 | 0.00 | -4.00 .. 0.00 .. 4.00 |
| `SignalChain2/FilterQFactor` | F2 Resonance | fraction | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `SignalChain2/FilterLFOCutoffMod` | F2 Freq < LFO | own scale | -1 .. 1 | 0.00 | -4.00 .. 0.00 .. 4.00 |
| `SignalChain2/FilterEnvCutoffMod` | F2 Freq < Env | own scale | -1 .. 1 | 4.00 | -16.00 .. 0.00 .. 16.00 |
| `SignalChain2/FilterLFOQMod` | F2 Res < LFO | shown unit | -1 .. 1 | 0.00 | -4.00 .. 0.00 .. 4.00 |
| `SignalChain2/FilterEnvQMod` | F2 Res < Env | own scale | -1 .. 1 | 0.00 | -4.00 .. 0.00 .. 4.00 |
| `SignalChain2/AmplifierToggle` | AMP2 On/Off | on/off |  | Off | 0 Off, 1 On |
| `SignalChain2/AmplifierKbdAmpMod` | AMP2 < Key | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `SignalChain2/AmplifierLevel` | AMP2 Level | own scale | 0 .. 1 | -18 dB | -inf dB .. -17 dB .. 6.0 dB |
| `SignalChain2/AmplifierKbdPanMod` | A2 Pan < Key | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `SignalChain2/AmplifierPan` | AMP2 Pan | own scale | 0 .. 1 | C |  50L .. C ..  50R |
| `SignalChain2/AmplifierLFOAmpMod` | AMP2 < LFO | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `SignalChain2/AmplifierLFOPanMod` | A2 Pan < LFO | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `SignalChain2/AmplifierEnvPanMod` | A2 Pan < Env | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `SignalChain2/LFOToggle` | LFO2 On/Off | on/off |  | Off | 0 Off, 1 On |
| `SignalChain2/LFOWaveShape` | LFO2 Shape | index into the items |  | Sine | 0 Sine, 1 Tri, 2 Rect, 3 Noise1, 4 Noise2 |
| `SignalChain2/LFOSync` | LFO2 SncRate | own scale | 0 .. 23 | 1/4 | 4d .. 1/2t .. 1/32t |
| `SignalChain2/LFOSyncToggle` | LFO2 Sync | index into the items |  | Hertz | 0 Hertz, 1 Beat |
| `SignalChain2/LFOGateReset` | LFO2 Retrig | on/off |  | Off | 0 Off, 1 On |
| `SignalChain2/LFOPulseWidth` | LFO2 PW | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `SignalChain2/LFOSpeed` | LFO2 Speed | own scale | 0 .. 1 | 0.9 Hz | 0.1 Hz .. 0.9 Hz ..  17 Hz |
| `SignalChain2/LFOPhase` | LFO2 Phase | own scale | 0 .. 1 |   0 deg |   0 deg .. 180 deg .. 360 deg |
| `SignalChain2/LFODelay` | LFO2 Delay | own scale | 0 .. 1 | 0 ms | 0 ms .. 1.01 s .. 5.00 s |
| `SignalChain2/LFOFadeIn` | LFO2 Fade In | own scale | 0 .. 1 | 0 ms | 0 ms .. 1.01 s .. 5.00 s |
| `SignalChain2/Envelope.0/ExponentialSlope` | FEG2 Exp | on/off |  | On | 0 Off, 1 On |
| `SignalChain2/Envelope.0/Loop` | FEG2 Loop | index into the items |  | Off | 0 Off, 1 AD-R, 2 ADR-R, 3 ADS-AR |
| `SignalChain2/Envelope.0/FreeRun` | FEG2 Free | on/off |  | Off | 0 Off, 1 On |
| `SignalChain2/Envelope.0/Legato` | FEG2 Legato | on/off |  | Off | 0 Off, 1 On |
| `SignalChain2/Envelope.0/AttackMod` | FEG2 A < Vel | own scale | 0 .. 1 | 0.00 | 0.00 .. 4.00 .. 8.00 |
| `SignalChain2/Envelope.0/AttackTime` | FEG2 Attack | own scale | 0 .. 1 | 5 ms | 5 ms .. 283 ms .. 15.0 s |
| `SignalChain2/Envelope.0/DecayTime` | FEG2 Decay | own scale | 0 .. 1 | 626 ms | 5 ms .. 283 ms .. 15.0 s |
| `SignalChain2/Envelope.0/AmpMod` | FEG2 < Vel | own scale | 0 .. 1 | 0.00 | 0.00 .. 4.00 .. 8.00 |
| `SignalChain2/Envelope.0/SustainLevel` | FEG2 Sustain | shown unit | 0 .. 1 | 0.50 | 0.00 .. 0.50 .. 1.00 |
| `SignalChain2/Envelope.0/SustainTime` | FEG2 S Time | own scale | 0 .. 1 | inf s | 100 ms .. 10.4 s .. inf s |
| `SignalChain2/Envelope.0/ReleaseTime` | FEG2 Rel | own scale | 0 .. 1 | 250 ms | 5 ms .. 283 ms .. 15.0 s |
| `SignalChain2/Envelope.1/ExponentialSlope` | AEG2 Exp | on/off |  | On | 0 Off, 1 On |
| `SignalChain2/Envelope.1/Loop` | AEG2 Loop | index into the items |  | Off | 0 Off, 1 AD-R, 2 ADR-R, 3 ADS-AR |
| `SignalChain2/Envelope.1/FreeRun` | AEG2 Free | on/off |  | Off | 0 Off, 1 On |
| `SignalChain2/Envelope.1/Legato` | AEG2 Legato | on/off |  | Off | 0 Off, 1 On |
| `SignalChain2/Envelope.1/AttackMod` | AEG2 A < Vel | own scale | 0 .. 1 | 0.00 | 0.00 .. 4.00 .. 8.00 |
| `SignalChain2/Envelope.1/AttackTime` | AEG2 Attack | own scale | 0 .. 1 | 5 ms | 5 ms .. 283 ms .. 15.0 s |
| `SignalChain2/Envelope.1/DecayTime` | AEG2 Decay | own scale | 0 .. 1 | 626 ms | 5 ms .. 283 ms .. 15.0 s |
| `SignalChain2/Envelope.1/AmpMod` | AEG2 < Vel | own scale | 0 .. 1 | 4.00 | 0.00 .. 4.00 .. 8.00 |
| `SignalChain2/Envelope.1/SustainLevel` | AEG2 Sustain | shown unit | 0 .. 1 | 0.50 | 0.00 .. 0.50 .. 1.00 |
| `SignalChain2/Envelope.1/SustainTime` | AEG2 S Time | own scale | 0 .. 1 | inf s | 100 ms .. 10.4 s .. inf s |
| `SignalChain2/Envelope.1/ReleaseTime` | AEG2 Rel | own scale | 0 .. 1 | 500 ms | 5 ms .. 283 ms .. 15.0 s |
| `SignalChain2/FilterSlave` | F2 Slave | on/off |  | Off | 0 Off, 1 On |

## Arpeggiator

`<MidiArpeggiator>`, from `dv_all_midi_arpeggiator.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Mode` | Style | index into the items |  | Up | 18 items: Up .. Random Once |
| `PatternOffset` | Offset | shown unit | -8 .. 8 | 0 | -8 .. 0 .. 8 |
| `RepeatCount` | Repeats | shown unit | 0 .. 16 | inf | inf .. 8 .. 16 |
| `SyncState` | Sync On | on/off |  | On | 0 Off, 1 On |
| `SyncedRate` | Synced Rate | own scale | 0 .. 13 | 1/8 | 1/128 .. 1/16 .. 1/1 |
| `Groove` | Groove | index into the items |  | Straight | 0 Straight, 1 Swing 8, 2 Swing 16, 3 Swing 32 |
| `FreeRate` | Free Rate | shown unit | 10 .. 1000 | 20.0 ms | 10.0 ms .. 100 ms .. 1.00 s |
| `Gate` | Gate | shown unit | 1 .. 200 | 50 % | 1 % .. 100 % .. 200 % |
| `Retrigger` | Retrigger Mode | index into the items |  | Off | 0 Off, 1 Note, 2 Beat |
| `RetriggerInterval` | Ret. Interval | own scale | 0 .. 14 | 1 | 1/16 .. 7/8 .. 4 |
| `Hold` | Hold On | on/off |  | Off | 0 Off, 1 On |
| `TransposeMode` | Tranpose Mode | index into the items |  | Shift | 0 Shift, 1 Major, 2 Minor |
| `TransposeKey` | Tranpose Key | index into the items |  | C | 0 C, 1 C#, 2 D, 3 D#, 4 E, 5 F, 6 F#, 7 G, 8 G#, 9 A, 10 A#, 11 B |
| `TransposeSteps` | Transp. Steps | shown unit | 0 .. 8 | 0 | 0 .. 4 .. 8 |
| `TransposeDistance` | Transp. Dist. | shown unit | -24 .. 24 | +12 st | -24 st .. 0 st .. +24 st |
| `VelocitySwitch` | Velocity On | on/off |  | Off | 0 Off, 1 On |
| `RetriggerVelocity` | Vel. Retrigger | on/off |  | Off | 0 Off, 1 On |
| `VelocityDecay` | Velocity Decay | shown unit | 10 .. 60000 | 1.00 s | 10.0 ms .. 775 ms .. 60.0 s |
| `VelocityTarget` | Velocity Target | shown unit | 0 .. 127 | 64 | 0 .. 63 .. 127 |

## Auto Filter

`<AutoFilter>`, from `dv_all_auto_filter.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `FilterType` | Filter Type | index into the items |  | Lowpass | 0 Lowpass, 1 Highpass, 2 Bandpass, 3 Notch, 4 Morph |
| `CircuitLpHp` | Filter Circuit - LP/HP | index into the items |  | Clean | 0 Clean, 1 OSR, 2 MS2, 3 SMP, 4 PRD |
| `CircuitBpNoMo` | Filter Circuit - BP/NO/Morph | index into the items |  | Clean | 0 Clean, 1 OSR |
| `Slope` | Slope | on/off |  | 24 dB | 0 12 dB, 1 24 dB |
| `Cutoff` | Frequency | own scale | 20 .. 135 | 12.5 kHz | 26.0 Hz .. 719 Hz .. 19.9 kHz |
| `Resonance` | Resonance | fraction | 0 .. 1.25 | 14 % | 0.0 % .. 62 % .. 125 % |
| `Morph` | Morph | own scale | 0 .. 1 | 0 lp/bp | 0 lp/bp .. 0 hp/no .. 100 no/lp |
| `Drive` | Drive | shown unit | 0 .. 24 | 0.00 dB | 0.00 dB .. 12.0 dB .. 24.0 dB |
| `ModHub` | Env. Modulation | shown unit | -127 .. 127 | 0.00 | -127 .. 0.00 .. 127 |
| `Attack` | Env. Attack | shown unit | 0.1 .. 30 | 6.00 ms | 0.10 ms .. 15.1 ms .. 30.0 ms |
| `Release` | Env. Release | shown unit | 0.1 .. 400 | 200 ms | 0.10 ms .. 200 ms .. 400 ms |
| `LfoAmount` | LFO Amount | shown unit | 0 .. 30 | 0.00 | 0.00 .. 15.0 .. 30.0 |
| `Lfo/Type` | LFO Waveform | index into the items |  | Sine | 0 Sine, 1 Square, 2 Triangle, 3 SawUp, 4 SawDown, 5 S&H Stereo, 6 S&H Mono |
| `Lfo/Frequency` | LFO Frequency | shown unit | 0.01 .. 10 | 0.11 Hz | 0.01 Hz .. 0.32 Hz .. 10.0 Hz |
| `Lfo/RateType` | LFO Sync | index into the items |  | Free | 0 Free, 1 Sync |
| `Lfo/BeatRate` | LFO Sync Rate | own scale | 0 .. 21 | 1/16 | 1/64 .. 5/16 .. 8 |
| `Lfo/StereoMode` | LFO Stereo Mode | index into the items |  | Phase | 0 Phase, 1 Spin |
| `Lfo/Spin` | LFO Spin | fraction | 0 .. 0.5 | 0.0 % | 0.0 % .. 25 % .. 50 % |
| `Lfo/Phase` | LFO Phase | shown unit | 0 .. 360 | 0.00 deg | 0.00 deg .. 180 deg .. 360 deg |
| `Lfo/Offset` | LFO Offset | shown unit | 0 .. 360 | 0.00 deg | 0.00 deg .. 180 deg .. 360 deg |
| `Lfo/Quantize` | LFO Quantize On | on/off |  | Off | 0 Off, 1 On |
| `Lfo/BeatQuantize` | LFO Quantize Rate | index into the items |  | 2 | 0 0.5, 1 1, 2 2, 3 3, 4 4, 5 5, 6 6, 7 8, 8 12, 9 16 |
| `SideChain/OnOff` | S/C On | on/off |  | Off | 0 Off, 1 On |
| `SideChain/RoutedInput/Volume` | S/C Gain | linear amplitude | 0.000316228 .. 15.8489 | 0.00 dB | -inf dB .. 4.00 dB .. 24.0 dB |
| `SideChain/DryWet` | S/C Mix | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |

Records not offered by the Live API (4): `LegacyFilterType`, `LegacyQ`, `Lfo/IsOn`, `Lfo/NoiseWidth`.

## Auto Pan

`<AutoPan>`, from `dv_all_auto_pan.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Lfo/Type` | Waveform | index into the items |  | Sine | 0 Sine, 1 Triangle, 2 SawDown, 3 S&H Width |
| `Lfo/Frequency` | Frequency | shown unit | 0.05 .. 90 | 1.00 Hz | 0.05 Hz .. 2.12 Hz .. 90.0 Hz |
| `Lfo/RateType` | LFO Type | index into the items |  | Frequency | 0 Frequency, 1 Beats |
| `Lfo/BeatRate` | Sync Rate | own scale | 0 .. 21 | 1/16 | 1/64 .. 5/16 .. 8 |
| `Lfo/StereoMode` | Stereo Mode | index into the items |  | Phase | 0 Phase, 1 Spin |
| `Lfo/Spin` | Spin | fraction | 0 .. 0.5 | 0.0 % | 0.0 % .. 25 % .. 50 % |
| `Lfo/Phase` | Phase | shown unit | 0 .. 360 | 180 deg | 0.00 deg .. 180 deg .. 360 deg |
| `Lfo/Offset` | Offset | shown unit | 0 .. 360 | 0.00 deg | 0.00 deg .. 180 deg .. 360 deg |
| `Lfo/NoiseWidth` | Width (Random) | fraction | 0 .. 1 | 50.0 % | 0.00 % .. 50.0 % .. 100 % |
| `Lfo/LfoAmount` | Amount | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `Lfo/LfoInvert` | Invert | on/off |  | Normal | 0 Normal, 1 Inverted |
| `Lfo/LfoShape` | Shape | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |

Records not offered by the Live API (3): `Lfo/IsOn`, `Lfo/Quantize`, `Lfo/BeatQuantize`.

## Beat Repeat

`<BeatRepeat>`, from `dv_all_beat_repeat.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Chance` | Chance | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `Interval` | Interval | own scale | 0 .. 7 | 1 Bar | 1/32 .. 1/4 .. 4 Bar |
| `Offset` | Offset | shown unit | 0 .. 15 | 0 | 0 .. 7/16 .. 15/16 |
| `Grid` | Grid | own scale | 0 .. 15 | 1/16 | 1/256 .. 1/16 .. 1 Bar |
| `BlockTripplets` | Block Triplets | on/off |  | Off | 0 Off, 1 On |
| `GridChance` | Variation | shown unit | 0 .. 10 | 0 | 0 .. 5 .. 10 |
| `GridChanceType` | Variation Type | index into the items |  | Trigger | 0 Trigger, 1 1/4, 2 1/8, 3 1/16, 4 Auto |
| `Gate` | Gate | own scale | 0 .. 18 | 7/16 | 1/16 .. 10/16 .. 4 Bar |
| `DampVolume` | Decay | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `DampPitch` | Pitch Decay | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `BasePitch` | Pitch | own scale | 0 .. 12 | 0 st | 0 st .. -6 st .. -12 st |
| `MixType` | Mix Type | index into the items |  | Mix | 0 Mix, 1 Ins, 2 Gate |
| `WetLevel` | Volume | linear amplitude | 0.000316228 .. 1.99526 | 0.0 dB | -inf dB .. -14 dB .. 6.0 dB |
| `FilterOn` | Filter On | on/off |  | Off | 0 Off, 1 On |
| `MidFreq` | Filter Freq | shown unit | 50 .. 18000 | 1.00 kHz | 50.0 Hz .. 949 Hz .. 18.0 kHz |
| `BandWidth` | Filter Width | shown unit | 0.5 .. 9 | 4.00 | 0.50 .. 4.75 .. 9.00 |
| `InstantRepeat` | Repeat | on/off |  | Off | 0 Off, 1 On |

## Cabinet

`<Cabinet>`, from `dv_all_cabinet.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `CabinetType` | Cabinet Type | index into the items |  | 1x12 | 0 1x12, 1 2x12, 2 4x12, 3 4x10, 4 4x10 Bass |
| `MicrophoneTypeSwitch` | Microphone Type | on/off |  | Condenser | 0 Condenser, 1 Dynamic |
| `MicrophonePosition` | Microphone Position | index into the items |  | Near On-Axis | 0 Near On-Axis, 1 Near Off-Axis, 2 Far |
| `DualMono` | Dual Mono | on/off |  | Off | 0 Off, 1 On |
| `DryWet` | Dry/Wet | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |

## Channel EQ

`<ChannelEq>`, from `dv_all_channel_eq.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `HighpassOn` | Highpass On | on/off |  | Off | 0 Off, 1 On |
| `LowShelfGain` | Low Gain | linear amplitude | 0.18 .. 5.6 | 0.0 dB | -15 dB .. 0.0 dB .. 15 dB |
| `MidGain` | Mid Gain | linear amplitude | 0.25 .. 4 | 0.0 dB | -12 dB .. 0.0 dB .. 12 dB |
| `MidFrequency` | Mid Freq | shown unit | 120 .. 7500 | 1.50 kHz | 120 Hz .. 949 Hz .. 7.50 kHz |
| `HighShelfGain` | High Gain | linear amplitude | 0.18 .. 5.6 | 0.0 dB | -15 dB .. 0.0 dB .. 15 dB |
| `Gain` | Gain | linear amplitude | 0.25 .. 4 | 0.0 dB | -12 dB .. 0.0 dB .. 12 dB |

## Chord

`<MidiChord>`, from `dv_all_midi_chord.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Shift1` | Shift1 | shown unit | -36 .. 36 | 0 st | -36 st .. 0 st .. +36 st |
| `Velocity1` | Velocity1 | fraction | 0.01 .. 2 | 100 % | 1.0 % .. 100 % .. 200 % |
| `Shift2` | Shift2 | shown unit | -36 .. 36 | 0 st | -36 st .. 0 st .. +36 st |
| `Velocity2` | Velocity2 | fraction | 0.01 .. 2 | 100 % | 1.0 % .. 100 % .. 200 % |
| `Shift3` | Shift3 | shown unit | -36 .. 36 | 0 st | -36 st .. 0 st .. +36 st |
| `Velocity3` | Velocity3 | fraction | 0.01 .. 2 | 100 % | 1.0 % .. 100 % .. 200 % |
| `Shift4` | Shift4 | shown unit | -36 .. 36 | 0 st | -36 st .. 0 st .. +36 st |
| `Velocity4` | Velocity4 | fraction | 0.01 .. 2 | 100 % | 1.0 % .. 100 % .. 200 % |
| `Shift5` | Shift5 | shown unit | -36 .. 36 | 0 st | -36 st .. 0 st .. +36 st |
| `Velocity5` | Velocity5 | fraction | 0.01 .. 2 | 100 % | 1.0 % .. 100 % .. 200 % |
| `Shift6` | Shift6 | shown unit | -36 .. 36 | 0 st | -36 st .. 0 st .. +36 st |
| `Velocity6` | Velocity6 | fraction | 0.01 .. 2 | 100 % | 1.0 % .. 100 % .. 200 % |

## Chorus-Ensemble

`<Chorus2>`, from `dv_all_chorus_ensemble.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Mode` | Mode | index into the items |  | Classic | 0 Classic, 1 Ensemble, 2 Vibrato |
| `Shaping` | Shape | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Rate` | Rate | shown unit | 0.1 .. 15 | 0.90 Hz | 0.10 Hz .. 1.58 Hz .. 15.0 Hz |
| `Amount` | Amount | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Feedback` | Feedback | fraction | 0 .. 0.99 | 0.0 % | 0.0 % .. 50 % .. 99 % |
| `InvertFeedback` | FB Inv | on/off |  | Off | 0 Off, 1 On |
| `VibratoOffset` | Offset | shown unit | 0 .. 180 | 0.0 deg | 0.0 deg .. 90 deg .. 180 deg |
| `HighpassEnabled` | HPF Enabled | on/off |  | Off | 0 Off, 1 On |
| `HighpassFrequency` | HPF Freq | shown unit | 20 .. 2000 | 50.0 Hz | 20.0 Hz .. 217 Hz .. 2.00 kHz |
| `Width` | Width | fraction | 0 .. 2 | 100 % | 0.0 % .. 100 % .. 200 % |
| `Warmth` | Warmth | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 9.9 % .. 100 % |
| `OutputGain` | Gain | linear amplitude | 0 .. 2 | 0.0 dB | -inf dB .. -6.0 dB .. 6.0 dB |
| `DryWet` | Dry/Wet | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |

## Collision

`<Collision>`, from `dv_all_collision.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Mallet/OnOff` | Mallet On/Off | on/off |  | On | 0 Off, 1 On |
| `Mallet/Volume` | Mallet Volume | own scale | 0 .. 1 | -30 dB | -60 dB .. -30 dB .. 0.0 dB |
| `Mallet/VelToVolume` | Mallet Volume < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Mallet/KeyToVolume` | Mallet Volume < Key | fraction | -2 .. 2 | 0.0 % | -200 % .. 0.0 % .. 200 % |
| `Mallet/Stiffness` | Mallet Stiffness | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Mallet/VelToStiffness` | Mallet Stiffness < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Mallet/KeyToStiffness` | Mallet Stiffness < Key | fraction | -2 .. 2 | 0.0 % | -200 % .. 0.0 % .. 200 % |
| `Mallet/NoiseAmount` | Mallet Noise Amount | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Mallet/VelToNoiseAmount` | Mallet Noise Amount < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Mallet/KeyToNoiseAmount` | Mallet Noise Amount < Key | fraction | -2 .. 2 | 0.0 % | -200 % .. 0.0 % .. 200 % |
| `Mallet/NoiseColor` | Mallet Noise Color | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Noise/OnOff` | Noise On/Off | on/off |  | Off | 0 Off, 1 On |
| `Noise/Volume` | Noise Volume | own scale | 0 .. 1 | -30 dB | -60 dB .. -30 dB .. 0.0 dB |
| `Noise/VelToVolume` | Noise Volume < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Noise/KeyToVolume` | Noise Volume < Key | fraction | -2 .. 2 | 0.0 % | -200 % .. 0.0 % .. 200 % |
| `Noise/FilterType` | Noise Filter Type | index into the items |  | LP | 0 LP, 1 HP, 2 BP, 3 LP+HP |
| `Noise/Freq` | Noise Filter Freq | own scale | 0 .. 1 | 949 Hz |  50 Hz .. 949 Hz .. 18.0 kHz |
| `Noise/VelToFreq` | Noise Freq < Vel | own scale | -8 .. 8 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Noise/KeyToFreq` | Noise Freq < Key | fraction | -2 .. 2 | 0.0 % | -200 % .. 0.0 % .. 200 % |
| `Noise/EnvToFreq` | Noise Freq < Env | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Noise/Q` | Noise Filter Q | own scale | 0 .. 1 | 0.20 | 0.20 .. 0.77 .. 3.00 |
| `Noise/Attack` | Noise Attack | own scale | 0 .. 1 | 0 ms | 0 ms .. 100 ms .. 20.0 s |
| `Noise/Decay` | Noise Decay | own scale | 0 .. 1 | 16 ms | 2 ms .. 346 ms .. 60.0 s |
| `Noise/Sustain` | Noise Sustain | own scale | 0 .. 1 | 0.00 | 0.00 .. 50.00 .. 100.00 |
| `Noise/Release` | Noise Release | own scale | 0 .. 1 | 16 ms | 2 ms .. 346 ms .. 60.0 s |
| `Resonator1/OnOff` | Res 1 On/Off | on/off |  | On | 0 Off, 1 On |
| `Resonator1/Type` | Res 1 Type | index into the items |  | Beam | 0 Beam, 1 Marimba, 2 String, 3 Membrane, 4 Plate, 5 Pipe, 6 Tube |
| `Resonator1/Quality` | Res 1 Quality | index into the items |  | Med | 0 Eco, 1 Low, 2 Med, 3 High |
| `Resonator1/Transpose` | Res 1 Tune | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `Resonator1/FineTranspose` | Res 1 Fine Tune | shown unit | -50 .. 50 | 0 ct | -50 ct .. 0 ct .. 50 ct |
| `Resonator1/KeyToTranspose` | Res 1 Tune < Key | fraction | -2 .. 2 | 100 % | -200 % .. 0.0 % .. 200 % |
| `Resonator1/StartTranspose` | Res 1 Pitch Env. | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator1/VelToStartTranspose` | Res 1 Pitch Env. < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator1/StartTime` | Res 1 Pitch Env. Time | own scale | 0 .. 1 | 100 ms | 1 ms .. 100 ms .. 10.0 s |
| `Resonator1/Decay` | Res 1 Decay | own scale | 0 .. 1 | 1.32 s | 50 ms .. 1.32 s .. 35.0 s |
| `Resonator1/VelToDecay` | Res 1 Decay < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator1/KeyToDecay` | Res 1 Decay < Key | fraction | -2 .. 2 | 0.0 % | -200 % .. 0.0 % .. 200 % |
| `Resonator1/DecayOnNoteOff` | Res 1 Off Decay | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Resonator1/Damp` | Res 1 Material | own scale | -1 .. 1 | 0.00 | -100.00 .. 0.00 .. 100.00 |
| `Resonator1/VelToDamp` | Res 1 Material < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator1/KeyToDamp` | Res 1 Material < Key | fraction | -2 .. 2 | 0.0 % | -200 % .. 0.0 % .. 200 % |
| `Resonator1/Radius` | Res 1 Radius | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Resonator1/VelToRadius` | Res 1 Radius < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator1/KeyToRadius` | Res 1 Radius < Key | fraction | -2 .. 2 | 0.0 % | -200 % .. 0.0 % .. 200 % |
| `Resonator1/Ratio` | Res 1 Ratio | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Resonator1/AmpFreq` | Res 1 Brightness | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator1/Bleed` | Res 1 Bleed | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Resonator1/Inharmonics` | Res 1 Inharmonics | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator1/VelToInharmonics` | Res 1 Inharmonics < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator1/TubeOpening` | Res 1 Opening | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `Resonator1/VelToTubeOpening` | Res 1 Opening < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator1/HitX` | Res 1 Hit | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Resonator1/RandomToHitX` | Res 1 Hit < Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Resonator1/ListeningXL` | Res 1 Listening L | fraction | 0 .. 1 | 10 % | 0.0 % .. 50 % .. 100 % |
| `Resonator1/ListeningXR` | Res 1 Listening R | fraction | 0 .. 1 | 90 % | 0.0 % .. 50 % .. 100 % |
| `Resonator1/Pan` | Res 1 Pan | pan -1..1 | -1 .. 1 | C | 50L .. C .. 50R |
| `Resonator1/KeyToPan` | Res 1 Pan < Key | own scale | -1 .. 1 | 0.0 % | -500 % .. 0.0 % .. 500 % |
| `Resonator1/Volume` | Res 1 Volume | own scale | 0 .. 1 | -6.0 dB | -inf dB .. -6.0 dB .. 6.0 dB |
| `Resonator2/OnOff` | Res 2 On/Off | on/off |  | Off | 0 Off, 1 On |
| `Resonator2/Type` | Res 2 Type | index into the items |  | Beam | 0 Beam, 1 Marimba, 2 String, 3 Membrane, 4 Plate, 5 Pipe, 6 Tube |
| `Resonator2/Quality` | Res 2 Quality | index into the items |  | Med | 0 Eco, 1 Low, 2 Med, 3 High |
| `Resonator2/Transpose` | Res 2 Tune | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `Resonator2/FineTranspose` | Res 2 Fine Tune | shown unit | -50 .. 50 | 0 ct | -50 ct .. 0 ct .. 50 ct |
| `Resonator2/KeyToTranspose` | Res 2 Tune < Key | fraction | -2 .. 2 | 100 % | -200 % .. 0.0 % .. 200 % |
| `Resonator2/StartTranspose` | Res 2 Pitch Env. | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator2/VelToStartTranspose` | Res 2 Pitch Env. < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator2/StartTime` | Res 2 Pitch Env. Time | own scale | 0 .. 1 | 100 ms | 1 ms .. 100 ms .. 10.0 s |
| `Resonator2/Decay` | Res 2 Decay | own scale | 0 .. 1 | 1.32 s | 50 ms .. 1.32 s .. 35.0 s |
| `Resonator2/VelToDecay` | Res 2 Decay < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator2/KeyToDecay` | Res 2 Decay < Key | fraction | -2 .. 2 | 0.0 % | -200 % .. 0.0 % .. 200 % |
| `Resonator2/DecayOnNoteOff` | Res 2 Off Decay | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Resonator2/Damp` | Res 2 Material | own scale | -1 .. 1 | 0.00 | -100.00 .. 0.00 .. 100.00 |
| `Resonator2/VelToDamp` | Res 2 Material < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator2/KeyToDamp` | Res 2 Material < Key | fraction | -2 .. 2 | 0.0 % | -200 % .. 0.0 % .. 200 % |
| `Resonator2/Radius` | Res 2 Radius | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Resonator2/VelToRadius` | Res 2 Radius < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator2/KeyToRadius` | Res 2 Radius < Key | fraction | -2 .. 2 | 0.0 % | -200 % .. 0.0 % .. 200 % |
| `Resonator2/Ratio` | Res 2 Ratio | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Resonator2/AmpFreq` | Res 2 Brightness | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator2/Bleed` | Res 2 Bleed | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Resonator2/Inharmonics` | Res 2 Inharmonics | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator2/VelToInharmonics` | Res 2 Inharmonics < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator2/TubeOpening` | Res 2 Opening | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `Resonator2/VelToTubeOpening` | Res 2 Opening < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Resonator2/HitX` | Res 2 Hit | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Resonator2/RandomToHitX` | Res 2 Hit < Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Resonator2/ListeningXL` | Res 2 Listening L | fraction | 0 .. 1 | 10 % | 0.0 % .. 50 % .. 100 % |
| `Resonator2/ListeningXR` | Res 2 Listening R | fraction | 0 .. 1 | 90 % | 0.0 % .. 50 % .. 100 % |
| `Resonator2/Pan` | Res 2 Pan | pan -1..1 | -1 .. 1 | C | 50L .. C .. 50R |
| `Resonator2/KeyToPan` | Res 2 Pan < Key | own scale | -1 .. 1 | 0.0 % | -500 % .. 0.0 % .. 500 % |
| `Resonator2/Volume` | Res 2 Volume | own scale | 0 .. 1 | -6.0 dB | -inf dB .. -6.0 dB .. 6.0 dB |
| `ResonatorOrder` | Structure | index into the items |  | 1 > 2 | 0 1 > 2, 1 1 + 2 |
| `Lfo1/OnOff` | LFO 1 On/Off | on/off |  | Off | 0 Off, 1 On |
| `Lfo1/Type` | LFO 1 Shape | index into the items |  | Sine | 0 Sine, 1 Square, 2 Triangle, 3 SawUp, 4 SawDown, 5 Sample & Hold, 6 Random Ramp |
| `Lfo1/Retrigger` | LFO 1 Retrigger | on/off |  | On | 0 Off, 1 On |
| `Lfo1/Sync` | LFO 1 Sync | index into the items |  | Free | 0 Free, 1 Sync |
| `Lfo1/Rate` | LFO 1 Rate | own scale | 0 .. 1 | 0.3 Hz | 0.0 Hz .. 0.3 Hz ..  10 Hz |
| `Lfo1/SyncRate` | LFO 1 Sync Rate | own scale | 0 .. 21 | 2 | 8 .. 1/3 .. 1/64 |
| `Lfo1/KeyToRate` | LFO 1 Rate < Key | fraction | -2 .. 2 | 0.0 % | -200 % .. 0.0 % .. 200 % |
| `Lfo1/Phase` | LFO 1 Offset | shown unit | 0 .. 360 | 0.00 deg | 0.00 deg .. 180 deg .. 360 deg |
| `Lfo1/Amount` | LFO 1 Depth | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Lfo1/VelToAmount` | LFO 1 Depth < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Lfo1/Target1/Target` | LFO 1 Dest A | index into the items |  | No Destination | 17 items: No Destination .. LFO 2 Depth |
| `Lfo1/Target1/Amount` | LFO 1 Amt A | own scale | -5 .. 5 | 50 % | -100 % .. 0.0 % .. 100 % |
| `Lfo1/Target2/Target` | LFO 1 Dest B | index into the items |  | No Destination | 17 items: No Destination .. LFO 2 Depth |
| `Lfo1/Target2/Amount` | LFO 1 Amt B | own scale | -5 .. 5 | 50 % | -100 % .. 0.0 % .. 100 % |
| `Lfo2/OnOff` | LFO 2 On/Off | on/off |  | Off | 0 Off, 1 On |
| `Lfo2/Type` | LFO 2 Shape | index into the items |  | Sine | 0 Sine, 1 Square, 2 Triangle, 3 SawUp, 4 SawDown, 5 Sample & Hold, 6 Random Ramp |
| `Lfo2/Retrigger` | LFO 2 Retrigger | on/off |  | On | 0 Off, 1 On |
| `Lfo2/Sync` | LFO 2 Sync | index into the items |  | Free | 0 Free, 1 Sync |
| `Lfo2/Rate` | LFO 2 Rate | own scale | 0 .. 1 | 0.3 Hz | 0.0 Hz .. 0.3 Hz ..  10 Hz |
| `Lfo2/SyncRate` | LFO 2 Sync Rate | own scale | 0 .. 21 | 2 | 8 .. 1/3 .. 1/64 |
| `Lfo2/KeyToRate` | LFO 2 Rate < Key | fraction | -2 .. 2 | 0.0 % | -200 % .. 0.0 % .. 200 % |
| `Lfo2/Phase` | LFO 2 Offset | shown unit | 0 .. 360 | 0.00 deg | 0.00 deg .. 180 deg .. 360 deg |
| `Lfo2/Amount` | LFO 2 Depth | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Lfo2/VelToAmount` | LFO 2 Depth < Vel | own scale | -5 .. 5 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Lfo2/Target1/Target` | LFO 2 Dest A | index into the items |  | No Destination | 17 items: No Destination .. LFO 2 Rate |
| `Lfo2/Target1/Amount` | LFO 2 Amt A | own scale | -5 .. 5 | 50 % | -100 % .. 0.0 % .. 100 % |
| `Lfo2/Target2/Target` | LFO 2 Dest B | index into the items |  | No Destination | 17 items: No Destination .. LFO 2 Rate |
| `Lfo2/Target2/Amount` | LFO 2 Amt B | own scale | -5 .. 5 | 50 % | -100 % .. 0.0 % .. 100 % |
| `PitchBendRange` | PB Range | shown unit | 0 .. 24 | +5 st | 0 st .. +12 st .. +24 st |
| `PitchBendTarget1/Target` | PB Dest A | index into the items |  | No Destination | 18 items: No Destination .. LFO 2 Depth |
| `PitchBendTarget1/Amount` | PB Amt A | own scale | -5 .. 5 | 50 % | -100 % .. 0.0 % .. 100 % |
| `ModWheelTarget1/Target` | MW Dest A | index into the items |  | No Destination | 18 items: No Destination .. LFO 2 Depth |
| `ModWheelTarget1/Amount` | MW Amt A | own scale | -5 .. 5 | 50 % | -100 % .. 0.0 % .. 100 % |
| `ModWheelTarget2/Target` | MW Dest B | index into the items |  | No Destination | 18 items: No Destination .. LFO 2 Depth |
| `ModWheelTarget2/Amount` | MW Amt B | own scale | -5 .. 5 | 50 % | -100 % .. 0.0 % .. 100 % |
| `ChannelPressureTarget1/Target` | Press Dest A | index into the items |  | No Destination | 18 items: No Destination .. LFO 2 Depth |
| `ChannelPressureTarget1/Amount` | Press Amt A | own scale | -5 .. 5 | 50 % | -100 % .. 0.0 % .. 100 % |
| `ChannelPressureTarget2/Target` | Press Dest B | index into the items |  | No Destination | 18 items: No Destination .. LFO 2 Depth |
| `ChannelPressureTarget2/Amount` | Press Amt B | own scale | -5 .. 5 | 50 % | -100 % .. 0.0 % .. 100 % |
| `Polyphony` | Voices | index into the items |  | 4 | 0 Mono, 1 2, 2 4, 3 6, 4 8, 5 10, 6 12, 7 14, 8 16 |
| `Retrigger` | Retrigger | on/off |  | Off | 0 Off, 1 On |
| `Volume` | Volume | own scale | 0 .. 1 | -0.1 dB | -inf dB .. -6.0 dB .. 6.0 dB |
| `PerNotePitchBendRange` | Note PB Range | shown unit | 0 .. 48 | 48 st | 0 st .. 24 st .. 48 st |
| `MpeCC74Target1/Target` | Slide Dest A | index into the items |  | No Destination | 18 items: No Destination .. LFO 2 Depth |
| `MpeCC74Target1/Amount` | Slide Amt A | own scale | -5 .. 5 | 50 % | -100 % .. 0.0 % .. 100 % |
| `MpeCC74Target2/Target` | Slide Dest B | index into the items |  | No Destination | 18 items: No Destination .. LFO 2 Depth |
| `MpeCC74Target2/Amount` | Slide Amt B | own scale | -5 .. 5 | 50 % | -100 % .. 0.0 % .. 100 % |

## Compressor

`<Compressor2>`, from `dv_all_compressor.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Threshold` | Threshold | linear amplitude | 0.000316228 .. 1.99526 | 0.00 dB | -inf dB .. -14.0 dB .. 6.00 dB |
| `Ratio` | Ratio | shown unit | 1 .. inf (float max) | 4.00 : 1 | 1.00 : 1 .. 2.00 : 1 .. inf : 1 |
| `ExpansionRatio` | Expansion Ratio | own scale | 1 .. 2 | 1 : 1.15 | 1 : 1.00 .. 1 : 1.50 .. 1 : 2.00 |
| `Attack` | Attack | shown unit | 0.01 .. 1000 | 1.00 ms | 0.01 ms .. 3.16 ms .. 1.00 s |
| `Release` | Release | shown unit | 1 .. 3000 | 30.0 ms | 1.00 ms .. 459 ms .. 3.00 s |
| `AutoReleaseControlOnOff` | Auto Release On/Off | on/off |  | Off | 0 Off, 1 On |
| `Gain` | Output Gain | shown unit | -36 .. 36 | 0.00 dB | -36.0 dB .. 0.00 dB .. 36.0 dB |
| `GainCompensation` | Makeup | on/off |  | Off | 0 Off, 1 On |
| `DryWet` | Dry/Wet | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `Model` | Model | index into the items |  | RMS | 0 Peak, 1 RMS, 2 Expand |
| `LogEnvelope` | Env Mode | on/off |  | Log | 0 Lin, 1 Log |
| `Knee` | Knee | shown unit | 0 .. 18 | 6.0 dB | 0.0 dB .. 9.0 dB .. 18 dB |
| `LookAhead` | LookAhead | index into the items |  | 0 ms | 0 0 ms, 1 1 ms, 2 10 ms |
| `SideListen` | S/C Listen | on/off |  | Off | 0 Off, 1 On |
| `SideChain/OnOff` | S/C On | on/off |  | Off | 0 Off, 1 On |
| `SideChain/RoutedInput/Volume` | S/C Gain | linear amplitude | 0.000316228 .. 15.8489 | 0.00 dB | -inf dB .. 4.00 dB .. 24.0 dB |
| `SideChain/DryWet` | S/C Mix | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `SideChainEq/On` | S/C EQ On | on/off |  | On | 0 Off, 1 On |
| `SideChainEq/Mode` | S/C EQ Type | index into the items |  | High pass | 0 Low Shelf, 1 Bell, 2 High Shelf, 3 Low pass, 4 Peak, 5 High pass |
| `SideChainEq/Freq` | S/C EQ Freq | shown unit | 30 .. 15000 | 80.0 Hz | 30.0 Hz .. 671 Hz .. 15.0 kHz |
| `SideChainEq/Q` | S/C EQ Q | shown unit | 0.1 .. 12 | 0.71 | 0.10 .. 1.10 .. 12.0 |
| `SideChainEq/Gain` | S/C EQ Gain | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |

Records not offered by the Live API (2): `LegacyModel`, `LegacyEnvFollowerMode`.

## Corpus

`<Corpus>`, from `dv_all_corpus.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ResonanceType` | Resonance Type | index into the items |  | Beam | 0 Beam, 1 Marimba, 2 String, 3 Membrane, 4 Plate, 5 Pipe, 6 Tube |
| `ResonatorQuality` | Resonator Quality | index into the items |  | Med | 0 Eco, 1 Low, 2 Med, 3 High |
| `Frequency` | Tune | own scale | 0 .. 1 | 261.63 | 16.35 .. 261.63 .. 4186.00 |
| `Transpose` | Transpose | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `FineTranspose` | Fine | shown unit | -50 .. 50 | 0 ct | -50 ct .. 0 ct .. 50 ct |
| `Detune` | Spread | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Decay` | Decay | own scale | 0 .. 1 | 1.32 s | 50 ms .. 1.32 s .. 35.0 s |
| `FreqDamping` | Material | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Radius` | Radius | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `AmpFreq` | Brightness | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Inharmonics` | Inharmonics | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `TubeOpening` | Opening | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `Ratio` | Ratio | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `ExcitationX` | Hit | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `ListeningXL` | Listening L | fraction | 0 .. 1 | 10 % | 0.0 % .. 50 % .. 100 % |
| `ListeningXR` | Listening R | fraction | 0 .. 1 | 90 % | 0.0 % .. 50 % .. 100 % |
| `LfoOnOff` | LFO On/Off | on/off |  | Off | 0 Off, 1 On |
| `LfoType` | LFO Shape | index into the items |  | Sine | 0 Sine, 1 Square, 2 Triangle, 3 SawUp, 4 SawDown, 5 Sample & Hold, 6 Random Ramp |
| `LfoSync` | LFO Sync | index into the items |  | Free | 0 Free, 1 Sync |
| `LfoRate` | LFO Rate | own scale | 0 .. 1 | 0.32 | 0.01 .. 0.32 .. 10.00 |
| `LfoSyncRate` | LFO Sync Rate | own scale | 0 .. 21 | 2 | 8 .. 1/3 .. 1/64 |
| `LfoStereoMode` | LFO Stereo Mode | index into the items |  | Phase | 0 Phase, 1 Spin |
| `LfoSpin` | Spin | fraction | 0 .. 0.5 | 0.0 % | 0.0 % .. 25 % .. 50 % |
| `LfoPhase` | Phase | shown unit | 0 .. 360 | 180 deg | 0.00 deg .. 180 deg .. 360 deg |
| `LfoOffset` | Offset | shown unit | 0 .. 360 | 0.00 deg | 0.00 deg .. 180 deg .. 360 deg |
| `LfoAmount` | LFO Amount | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `FilterOn` | Filter On/Off | on/off |  | Off | 0 Off, 1 On |
| `FilterMidFreq` | Mid Freq | shown unit | 50 .. 18000 | 1.00 kHz | 50.0 Hz .. 949 Hz .. 18.0 kHz |
| `FilterBandWidth` | Width | shown unit | 0.5 .. 9 | 4.00 | 0.50 .. 4.75 .. 9.00 |
| `MidiPitch` | MIDI Frequency | on/off |  | Off | 0 Off, 1 On |
| `MidiMode` | MIDI Mode | index into the items |  | Last | 0 Last, 1 Low |
| `PitchBendRange` | PB Range | shown unit | 0 .. 24 | +5 st | 0 st .. +12 st .. +24 st |
| `MidiGate` | Note Off | on/off |  | Off | 0 Off, 1 On |
| `DecayOnNoteOff` | Off Decay | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Drive` | Gain | own scale | 0 .. 1 | 0.0 dB | -15 dB .. 0.0 dB .. 15 dB |
| `StereoWidth` | Width | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `Bleed` | Bleed | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `DryWet` | Dry Wet | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |

## Delay

`<Delay>`, from `dv_all_delay.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `DelayLine_SmoothingMode` | Delay Mode | index into the items |  | Repitch | 0 Repitch, 1 Fade, 2 Jump |
| `DelayLine_Link` | Link | on/off |  | On | 0 Off, 1 On |
| `DelayLine_PingPong` | Ping Pong | on/off |  | Off | 0 Off, 1 On |
| `DelayLine_SyncL` | L Sync | on/off |  | On | 0 Off, 1 On |
| `DelayLine_SyncR` | R Sync | on/off |  | On | 0 Off, 1 On |
| `DelayLine_TimeL` | L Time | s | 0.001 .. 5 | 375 ms | 1.00 ms .. 157 ms .. 5.00 s |
| `DelayLine_TimeR` | R Time | s | 0.001 .. 5 | 375 ms | 1.00 ms .. 157 ms .. 5.00 s |
| `DelayLine_SyncedSixteenthL` | L 16th | index into the items |  | 3 | 0 1, 1 2, 2 3, 3 4, 4 5, 5 6, 6 8, 7 16 |
| `DelayLine_SyncedSixteenthR` | R 16th | index into the items |  | 4 | 0 1, 1 2, 2 3, 3 4, 4 5, 5 6, 6 8, 7 16 |
| `DelayLine_OffsetL` | L Offset | fraction | -0.333 .. 0.333 | 0.0 % | -33 % .. 0.0 % .. 33 % |
| `DelayLine_OffsetR` | R Offset | fraction | -0.333 .. 0.333 | 0.0 % | -33 % .. 0.0 % .. 33 % |
| `Feedback` | Feedback | fraction | 0 .. 0.95 | 50 % | 0.0 % .. 48 % .. 95 % |
| `Freeze` | Freeze | on/off |  | Off | 0 Off, 1 On |
| `Filter_On` | Filter On | on/off |  | On | 0 Off, 1 On |
| `Filter_Frequency` | Filter Freq | shown unit | 50 .. 18000 | 1.00 kHz | 50.0 Hz .. 949 Hz .. 18.0 kHz |
| `Filter_Bandwidth` | Filter Width | shown unit | 0.5 .. 9 | 8.00  | 0.50  .. 4.75  .. 9.00  |
| `Modulation_Frequency` | Mod Freq | shown unit | 0.01 .. 40 | 0.50 Hz | 0.01 Hz .. 0.63 Hz .. 40.0 Hz |
| `Modulation_AmountTime` | Dly < Mod | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Modulation_AmountFilter` | Filter < Mod | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `DryWet` | Dry/Wet | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |

Records not offered by the Live API (4): `DelayLine_SimpleDelayTimeL`, `DelayLine_SimpleDelayTimeR`, `DelayLine_PingPongDelayTimeL`, `DelayLine_PingPongDelayTimeR`.

## Drift

`<Drift>`, from `dv_all_drift.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Filter_Frequency` | LP Freq | Hz | 20 .. 20000 | 20.0 kHz | 20.0 Hz .. 632 Hz .. 20.0 kHz |
| `Filter_Resonance` | LP Reso | shown unit | 0 .. 1.01 | 0.00  | 0.00  .. 0.50  .. 1.01  |
| `Filter_Type` | LP Type | index into the items |  | I | 0 I, 1 II |
| `Filter_HiPassFrequency` | HP Freq | shown unit | 10 .. 20480 | 10.0 Hz | 10.0 Hz .. 453 Hz .. 20.5 kHz |
| `Filter_Tracking` | Key > LPF | shown unit | 0 .. 1 | 0.00  | 0.00  .. 0.50  .. 1.00  |
| `Filter_ModAmount1` | LP Mod Amt 1 | fraction | -1 .. 1 | -15 % | -100 % .. 0.0 % .. 100 % |
| `Filter_ModAmount2` | LP Mod Amt 2 | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Filter_OscillatorThrough1` | Osc 1 Flt On | on/off |  | On | 0 Off, 1 On |
| `Filter_OscillatorThrough2` | Osc 2 Flt On | on/off |  | On | 0 Off, 1 On |
| `Filter_NoiseThrough` | Noise Flt On | on/off |  | On | 0 Off, 1 On |
| `Lfo_Mode` | LFO Time Mode | index into the items |  | Freq | 0 Freq, 1 Time, 2 Ratio, 3 Sync |
| `Lfo_Rate` | LFO Rate | shown unit | 0.17 .. 1700 | 0.40 Hz | 0.17 Hz .. 20.0 Hz .. 1.70 kHz |
| `Lfo_Ratio` | LFO Ratio | shown unit | 0.25 .. 16 | 1.00  | 0.25  .. 8.12  .. 16.00  |
| `Lfo_Time` | LFO Time | shown unit | 0.1 .. 60 | 1.00 s | 100 ms .. 5.58 s .. 60.0 s |
| `Lfo_SyncedRate` | LFO Synced | own scale | 0 .. 21 | 1/8 | 8 .. 5/16 .. 1/64 |
| `Lfo_Amount` | LFO Amt | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `Lfo_Shape` | LFO Wave | index into the items |  | Sine | 0 Sine, 1 Triangle, 2 Saw Up, 3 Saw Down, 4 Square, 5 Sample & Hold, 6 Wander, 7 Linear Env, 8 Exponential Env |
| `Lfo_ModAmount` | LFO Mod Amt | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Lfo_Retrigger` | LFO Retrig On | on/off |  | Off | 0 Off, 1 On |
| `Oscillator1_Type` | Osc 1 Wave | index into the items |  | Saw | 0 Sine, 1 Triangle, 2 Shark Tooth, 3 Saturated, 4 Saw, 5 Pulse, 6 Rectangle |
| `Oscillator1_Shape` | Osc 1 Shape | shown unit | 0 .. 1 | 0.00  | 0.00  .. 0.50  .. 1.00  |
| `Oscillator1_Transpose` | Osc 1 Oct | shown unit | -2 .. 3 | 0  | -2  .. 1  .. 3  |
| `Oscillator1_ShapeMod` | Osc 1 Shape Mod Amt | fraction | -1 .. 1 | 5.0 % | -100 % .. 0.0 % .. 100 % |
| `Oscillator2_Type` | Osc 2 Wave | index into the items |  | Sine | 0 Sine, 1 Triangle, 2 Saturated, 3 Saw, 4 Rectangle |
| `Oscillator2_Detune` | Osc 2 Detune | shown unit | -7 .. 7 | 0.00  | -7.00  .. 0.00  .. 7.00  |
| `Oscillator2_Transpose` | Osc 2 Oct | shown unit | -3 .. 2 | -1  | -3  .. -1  .. 2  |
| `PitchModulation_Amount1` | Pitch Mod Amt 1 | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `PitchModulation_Amount2` | Pitch Mod Amt 2 | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Mixer_OscillatorGain1` | Osc 1 Gain | linear amplitude | 0 .. 1.99527 | -6.0 dB | -inf dB .. -7.9 dB .. 6.0 dB |
| `Mixer_OscillatorGain2` | Osc 2 Gain | linear amplitude | 0 .. 1.99527 | -8.0 dB | -inf dB .. -7.9 dB .. 6.0 dB |
| `Mixer_OscillatorOn1` | Osc 1 On | on/off |  | On | 0 Off, 1 On |
| `Mixer_OscillatorOn2` | Osc 2 On | on/off |  | On | 0 Off, 1 On |
| `Mixer_NoiseLevel` | Noise Gain | linear amplitude | 0 .. 1.99527 | -inf dB | -inf dB .. -7.9 dB .. 6.0 dB |
| `Mixer_NoiseOn` | Noise On | on/off |  | On | 0 Off, 1 On |
| `Envelope1_Attack` | Env 1 Attack | shown unit | 0 .. 60 | 1.00 ms | 0.00 ms .. 1.88 s .. 60.0 s |
| `Envelope1_Decay` | Env 1 Decay | s | 0.005 .. 60 | 600 ms | 5.00 ms .. 1.88 s .. 60.0 s |
| `Envelope1_Release` | Env 1 Release | shown unit | 0.01 .. 60 | 600 ms | 10.0 ms .. 1.88 s .. 60.0 s |
| `Envelope1_Sustain` | Env 1 Sustain | fraction | 0 .. 1 | 70 % | 0.0 % .. 50 % .. 100 % |
| `Envelope2_Attack` | Env 2 Attack | s | 0 .. 60 | 1.00 ms | 0.00 ms .. 1.88 s .. 60.0 s |
| `Envelope2_Decay` | Env 2 Decay | shown unit | 0.005 .. 60 | 600 ms | 5.00 ms .. 1.88 s .. 60.0 s |
| `Envelope2_Release` | Env 2 Release | s | 0.01 .. 60 | 600 ms | 10.0 ms .. 1.88 s .. 60.0 s |
| `Envelope2_Sustain` | Env 2 Sustain | fraction | 0 .. 1 | 70 % | 0.0 % .. 50 % .. 100 % |
| `CyclingEnvelope_Mode` | Cyc Env Time Mode | index into the items |  | Freq | 0 Freq, 1 Time, 2 Ratio, 3 Sync |
| `CyclingEnvelope_Rate` | Cyc Env Rate | shown unit | 0.17 .. 1700 | 5.00 Hz | 0.17 Hz .. 20.0 Hz .. 1.70 kHz |
| `CyclingEnvelope_Ratio` | Cyc Env Ratio | shown unit | 0.25 .. 16 | 1.00  | 0.25  .. 8.12  .. 16.00  |
| `CyclingEnvelope_Time` | Cyc Env Time | shown unit | 0.1 .. 60 | 1.00 s | 100 ms .. 5.58 s .. 60.0 s |
| `CyclingEnvelope_SyncedRate` | Cyc Env Synced | shown unit | 0 .. 21 | 1/8 | 8 .. 5/16 .. 1/64 |
| `CyclingEnvelope_MidPoint` | Cyc Env Tilt | shown unit | 0 .. 1 | 0.50  | 0.00  .. 0.50  .. 1.00  |
| `CyclingEnvelope_Hold` | Cyc Env Hold | shown unit | 0 .. 1 | 0.00  | 0.00  .. 0.50  .. 1.00  |
| `ModulationMatrix_Amount1` | Mod Matrix Amt 1 | fraction | -1 .. 1 | 80 % | -100 % .. 0.0 % .. 100 % |
| `ModulationMatrix_Amount2` | Mod Matrix Amt 2 | shown unit | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `ModulationMatrix_Amount3` | Mod Matrix Amt 3 | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Global_VolVelMod` | Vel > Vol | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Global_ResetOscillatorPhase` | Osc Retrig On | on/off |  | Off | 0 Off, 1 On |
| `Global_Envelope2Mode` | Env 2 Cyc On | index into the items |  | Env | 0 Env, 1 Cyc |
| `Global_PolyVoiceDepth` | Poly Voice Depth | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Global_StereoVoiceDepth` | Spread | fraction | 0 .. 1 | 10 % | 0.0 % .. 50 % .. 100 % |
| `Global_UnisonVoiceDepth` | Strength | fraction | 0 .. 1 | 5.0 % | 0.0 % .. 50 % .. 100 % |
| `Global_MonoVoiceDepth` | Thickness | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Global_DriftDepth` | Drift | fraction | 0 .. 1 | 7.2 % | 0.0 % .. 50 % .. 100 % |
| `Global_Legato` | Legato On | on/off |  | Off | 0 Off, 1 On |
| `Global_NotePitchBend` | Note Pitch Bend On | on/off |  | On | 0 Off, 1 On |
| `Global_Glide` | Glide Time | shown unit | 0 .. 2 | 0.00 ms | 0.00 ms .. 125 ms .. 2.00 s |
| `Global_Volume` | Volume | linear amplitude | 0 .. 1 | -6.0 dB | -inf dB .. -6.0 dB .. 0.0 dB |
| `Global_Transpose` | Transpose | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. 48 st |

## Drum Buss

`<DrumBuss>`, from `dv_all_drum_buss.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `EnableCompression` | Compressor On | on/off |  | Off | 0 Off, 1 On |
| `DriveAmount` | Drive | fraction | 0 .. 1 | 20 % | 0.0 % .. 50 % .. 100 % |
| `DriveType` | Drive Type | index into the items |  | Soft | 0 Soft, 1 Medium, 2 Hard |
| `CrunchAmount` | Crunch | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `DampingFrequency` | Damping Freq | shown unit | 500 .. 20000 | 9.20 kHz | 500 Hz .. 3.16 kHz .. 20.0 kHz |
| `TransientShaping` | Transients | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `BoomFrequency` | Boom Freq | shown unit | 30 .. 90 | 50.0 Hz | 30.0 Hz .. 52.0 Hz .. 90.0 Hz |
| `BoomAmount` | Boom Amt | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `BoomDecay` | Boom Decay | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `BoomAudition` | Boom Audition | on/off |  | Off | 0 Off, 1 On |
| `InputTrim` | Trim | linear amplitude | 0.000316228 .. 1 | 0.00 dB | -inf dB .. -20.0 dB .. 0.00 dB |
| `OutputGain` | Output Gain | linear amplitude | 0.01 .. 1.41254 | 0.00 dB | -40.0 dB .. -17.0 dB .. 3.00 dB |
| `DryWet` | Dry/Wet | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |

## DS Clang

`<MxDeviceInstrument>`, from `dv_all_ds_clang.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (1st Tone) | 1st Tone | shown unit | 0 .. 1 | 74 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (2nd Tone) | 2nd Tone | shown unit | 0 .. 1 | 74 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (ClaveRepeat) | ClaveRepeat | shown unit | 0 .. 1 | 36 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Decay) | Decay | own scale | 0 .. 1 | 11.5 % | 0.00 % .. 25.0 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Filter) | Filter | shown unit | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Noise) | Noise | shown unit | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Pitch) | Pitch | shown unit | 0 .. 1 | 29.0 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Volume) | Volume | own scale | 0 .. 1 | -12 dB | -inf dB .. -26 dB .. 6.0 dB |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Clave) | Clave | index into the items |  | Off | 0 Off, 1 On |

## DS Clap

`<MxDeviceInstrument>`, from `dv_all_ds_clap.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Decay) | Decay | shown unit | 0 .. 1 | 30.0 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Sloppy) | Sloppy | shown unit | 0 .. 1 | 10 | 0 .. 50 .. 100 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Spread) | Spread | shown unit | 0 .. 1 | 76 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Tail) | Tail | shown unit | 0 .. 1 | 65 | 0 .. 50 .. 100 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Tone) | Tone | shown unit | 0 .. 1 | 32 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Tune) | Tune | own scale | 0 .. 1 | 18.0 % | 0.00 % .. 25.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Volume) | Volume | shown unit | 0 .. 1 | -6.0 dB | -inf dB .. -26 dB .. 18 dB |

## DS Cymbal

`<MxDeviceInstrument>`, from `dv_all_ds_cymbal.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Decay) | Decay | shown unit | 0 .. 1 | 35.0 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Pitch) | Pitch | shown unit | 0 .. 1 | 33.0 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Tone) | Tone | shown unit | 0 .. 1 | 30 | 0 .. 50 .. 100 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Volume) | Volume | own scale | 0 .. 1 | -6.0 dB | -inf dB .. -26 dB .. 6.0 dB |

## DS FM

`<MxDeviceInstrument>`, from `dv_all_ds_fm.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Amount) | Amount | shown unit | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Decay) | Decay | shown unit | 0 .. 1 | 24.4 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Feedback) | Feedb. | shown unit | 0 .. 1 | 40 | 0 .. 50 .. 100 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Modulation) | Mod | shown unit | 0 .. 1 | 92 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Pitch) | Pitch | shown unit | 12 .. 12 | 74 | 12 .. 70 .. 127 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Tone) | Tone | shown unit | 0 .. 1 | 28 | 0 .. 50 .. 100 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Volume) | Volume | own scale | 0 .. 1 | -6.0 dB | -inf dB .. -26 dB .. 6.0 dB |

## DS HH

`<MxDeviceInstrument>`, from `dv_all_ds_hh.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Attack) | Attack | shown unit | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Decay) | Decay | own scale | 0 .. 1 | 12.6 % | 0.00 % .. 9.92 % .. 100 % |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Filter Slope) | Slope | index into the items |  | 12 | 0 12, 1 24 |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Noise Color) | Noise | index into the items |  | White | 0 White, 1 Pink |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Pitch) | Pitch | shown unit | 0 .. 1 | 40.9 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Tone) | Tone | shown unit | 0 .. 1 | 91 | 0 .. 50 .. 100 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Volume) | Volume | own scale | 0 .. 1 | -6.0 dB | -inf dB .. -19 dB .. 18 dB |

## DS Kick

`<MxDeviceInstrument>`, from `dv_all_ds_kick.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Attack) | Attack | shown unit | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Decay) | Decay | own scale | 0 .. 1 | 48.2 % | 0.00 % .. 57.4 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Envelope) | Env | own scale | 0 .. 1 | 47.4 % | 0.00 % .. 57.4 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Overdrive) | overdrive | shown unit | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Overtone) | Overtone | shown unit | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (PhaseReset) | PhaseReset | index into the items |  | val1 | 0 val1, 1 val2 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Pitch) | Pitch | own scale | 30 .. 30 | 43.31 | 30.00 .. 46.87 .. 200.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Volume) | Volume | own scale | 0 .. 1 | -6.0 dB | -inf dB .. -9.5 dB .. 6.0 dB |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Click) | Click | index into the items |  | Off | 0 Off, 1 On |

## DS Sampler

`<MxDeviceInstrument>`, from `dv_all_ds_sampler.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Decay) | Decay | own scale | 1 .. 1 | 506 ms | 1.00 ms .. 497 ms .. 10.0 s |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Length) | Length | shown unit | 0 .. 1 | 100 | 0 .. 50 .. 100 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Pitch) | Pitch | shown unit | 0 .. 1 | 0 st | -48 st .. 0 st .. +48 st |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Sample Start) | Start | shown unit | 0 .. 1 | 0 | 0 .. 50 .. 100 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Shaper) | Shaper | shown unit | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Volume) | Volume | own scale | 0 .. 1 | -12 dB | -inf dB .. -19 dB .. 18 dB |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Loop) | Loop | index into the items |  | Off | 0 Off, 1 On |

## DS Snare

`<MxDeviceInstrument>`, from `dv_all_ds_snare.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Color) | Color | shown unit | 0 .. 1 | 81 | 0 .. 50 .. 100 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Decay) | Decay | shown unit | 0 .. 1 | 25.0 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Filter Type) | Filter | index into the items |  | HP | 0 LP, 1 HP, 2 BP |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Tone) | Tone | shown unit | 0 .. 1 | 51 | 0 .. 50 .. 100 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Tune) | Tune | shown unit | 0 .. 1 | 41.0 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Volume) | Volume | own scale | 0 .. 1 | -6.0 dB | -inf dB .. -23 dB .. 12 dB |

## DS Tom

`<MxDeviceInstrument>`, from `dv_all_ds_tom.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Color) | Color | shown unit | 0 .. 1 | 43 | 0 .. 50 .. 100 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Decay) | Decay | shown unit | 0 .. 1 | 56.0 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Pitch) | Pitch | shown unit | 0 .. 1 | 29 | 0 .. 50 .. 100 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Pitch Bend) | Bend | shown unit | 0 .. 1 | 31.0 % | 0.00 % .. 63.5 % .. 127 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Tone) | Tone | shown unit | 0 .. 1 | 100 | 0 .. 50 .. 100 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Volume) | Volume | own scale | 0 .. 1 | -6.0 dB | -inf dB .. -12 dB .. 6.0 dB |

## Dynamic Tube

`<Tube>`, from `dv_all_dynamic_tube.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `DryWet` | Dry/Wet | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `PreDrive` | Drive | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `PostDrive` | Output | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `Bias` | Bias | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `AutoBias` | Envelope | fraction | -3 .. 3 | 0.0 % | -300 % .. 0.0 % .. 300 % |
| `AutoBiasAttack` | Attack | shown unit | 1 .. 400 | 5.00 ms | 1.00 ms .. 20.0 ms .. 400 ms |
| `AutoBiasRelease` | Release | shown unit | 1 .. 1500 | 35.0 ms | 1.00 ms .. 38.7 ms .. 1.50 s |
| `Tone` | Tone | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `Type` | Tube Type | index into the items |  | A | 0 A, 1 B, 2 C |

## Echo

`<Echo>`, from `dv_all_echo.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Delay_SyncL` | L Sync | on/off |  | On | 0 Off, 1 On |
| `Delay_TimeL` | L Time | s | 0.001 .. 2.5 | 375 ms | 1.00 ms .. 250 ms .. 2.50 s |
| `Delay_SyncedDivisionL` | L Division | own scale | -6 .. 0 | 1/8 | 1/64 .. 1/8 .. 1 |
| `Delay_SyncedSixteenthL` | L 16th | shown unit | 1 .. 16 | 3  | 1  .. 9  .. 16  |
| `Delay_SyncModeL` | L Sync Mode | index into the items |  | Dotted | 0 Notes, 1 Triplet, 2 Dotted, 3 16th |
| `Delay_OffsetL` | L Offset | fraction | -0.33 .. 0.33 | 0.0 % | -33 % .. 0.0 % .. 33 % |
| `Delay_TimeR` | R Time | s | 0.001 .. 2.5 | 375 ms | 1.00 ms .. 250 ms .. 2.50 s |
| `Delay_SyncR` | R Sync | on/off |  | On | 0 Off, 1 On |
| `Delay_SyncedDivisionR` | R Division | own scale | -6 .. 0 | 1/8 | 1/64 .. 1/8 .. 1 |
| `Delay_SyncedSixteenthR` | R 16th | shown unit | 1 .. 16 | 3  | 1  .. 9  .. 16  |
| `Delay_SyncModeR` | R Sync Mode | index into the items |  | Dotted | 0 Notes, 1 Triplet, 2 Dotted, 3 16th |
| `Delay_OffsetR` | R Offset | fraction | -0.33 .. 0.33 | 0.0 % | -33 % .. 0.0 % .. 33 % |
| `Delay_TimeLink` | Link | on/off |  | On | 0 Off, 1 On |
| `Delay_Repitch` | Repitch | on/off |  | On | 0 Off, 1 On |
| `Feedback` | Feedback | fraction | 0 .. 1.5 | 50 % | 0.0 % .. 75 % .. 150 % |
| `FeedbackInvert` | Feedback Inv | on/off |  | Off | 0 Off, 1 On |
| `ChannelMode` | Channel Mode | index into the items |  | Stereo | 0 Stereo, 1 Ping Pong, 2 Mid/Side |
| `InputGain` | Input Gain | shown unit | -40 .. 40 | 0.0 dB | -40 dB .. 0.0 dB .. 40 dB |
| `OutputGain` | Output Gain | linear amplitude | 0 .. 4 | 0.0 dB | -inf dB .. 0.0 dB .. 12 dB |
| `Clipper_Dry` | Clip Dry | on/off |  | Off | 0 Off, 1 On |
| `Gate_On` | Gate On | on/off |  | Off | 0 Off, 1 On |
| `Gate_Threshold` | Gate Thr | shown unit | -60 .. 0 | 0.0 dB | -60 dB .. -30 dB .. 0.0 dB |
| `Gate_Release` | Gate Release | s | 0.0001 .. 3 | 50.0 ms | 0.10 ms .. 17.3 ms .. 3.00 s |
| `Ducking_On` | Duck On | on/off |  | Off | 0 Off, 1 On |
| `Ducking_Threshold` | Duck Thr | shown unit | -60 .. 0 | 0.0 dB | -60 dB .. -30 dB .. 0.0 dB |
| `Ducking_Release` | Duck Release | s | 0.02 .. 1.5 | 100 ms | 20.0 ms .. 173 ms .. 1.50 s |
| `Filter_On` | Filter On | on/off |  | On | 0 Off, 1 On |
| `Filter_HighPassFrequency` | HP Freq | shown unit | 20 .. 20000 | 50.0 Hz | 20.0 Hz .. 632 Hz .. 20.0 kHz |
| `Filter_HighPassResonance` | HP Res | shown unit | 0 .. 0.3 | 0.00  | 0.00  .. 0.15  .. 0.30  |
| `Filter_LowPassFrequency` | LP Freq | shown unit | 20 .. 20000 | 5.00 kHz | 20.0 Hz .. 632 Hz .. 20.0 kHz |
| `Filter_LowPassResonance` | LP Res | shown unit | 0 .. 0.3 | 0.00  | 0.00  .. 0.15  .. 0.30  |
| `Modulation_Waveform` | Mod Wave | index into the items |  | Sine | 0 Sine, 1 Triangle, 2 Saw Up, 3 Saw Down, 4 Square, 5 Random |
| `Modulation_Frequency` | Mod Freq | shown unit | 0.01 .. 40 | 2.00 Hz | 0.01 Hz .. 0.63 Hz .. 40.0 Hz |
| `Modulation_Sync` | Mod Sync | on/off |  | On | 0 Off, 1 On |
| `Modulation_SyncedRate` | Mod Rate | own scale | 0 .. 21 | 1/4 | 8 .. 5/16 .. 1/64 |
| `Modulation_PhaseOffset` | Mod Phase | shown unit | 0 .. 180 | 90 deg | 0.0 deg .. 90 deg .. 180 deg |
| `Modulation_EnvelopeMix` | Env Mix | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Modulation_AmountDelay` | Dly < Mod | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Modulation_AmountFilter` | Flt < Mod | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Modulation_AmountDelayTimesFour` | Mod 4x | on/off |  | Off | 0 Off, 1 On |
| `Reverb_Level` | Reverb Level | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Reverb_Decay` | Reverb Decay | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Reverb_Location` | Reverb Loc | index into the items |  | Post | 0 Pre, 1 Post, 2 Feedback |
| `Noise_On` | Noise On | on/off |  | Off | 0 Off, 1 On |
| `Noise_Amount` | Noise Amt | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Noise_Type` | Noise Mrph | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Wobble_On` | Wobble On | on/off |  | Off | 0 Off, 1 On |
| `Wobble_Amount` | Wobble Amt | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Wobble_Type` | Wobble Mrph | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `StereoWidth` | Stereo Width | fraction | 0 .. 2 | 100 % | 0.0 % .. 100 % .. 200 % |
| `DryWet` | Dry Wet | fraction | 0 .. 1 | 70 % | 0.0 % .. 50 % .. 100 % |

## Electric

`<LoungeLizard>`, from `dv_all_electric.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Polyphony` | Voices | index into the items |  | 32 | 31 items: 2 .. 32 |
| `PitchBendRange` | PB Range | own scale | 0 .. 1 | 12.00 | 0.00 .. 6.00 .. 12.00 |
| `PerNotePitchBendRange` | Note PB Range | shown unit | 0 .. 48 | 0 st | 0 st .. 24 st .. 48 st |
| `Volume` | Volume | own scale | 0 .. 1 | 0.0 dB | -inf dB .. -6.0 dB .. 6.0 dB |
| `KeyboardTranspose` | Semitone | own scale | 0 .. 24 | 0 st | -12 st .. 0 st .. 12 st |
| `KeyboardFineTune` | Detune | own scale | 0 .. 1 | 0.00 | -0.50 .. 0.00 .. 0.50 |
| `KeyboardStretch` | KB Stretch | own scale | 0 .. 1 | 0 % | -100 % .. 0 % .. 100 % |
| `MalletStiffness` | M Stiffness | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `MalletStiffnessKeyboard` | M Stiff < Key | own scale | 0 .. 1 | 50 | 0.0 .. 50 .. 100 |
| `MalletStiffnessVelocity` | M Stiff < Vel | own scale | 0 .. 1 | 50 | 0.0 .. 50 .. 100 |
| `MalletForceStrength` | M Force | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `MalletForceKeyboard` | M Force < Key | own scale | 0 .. 1 | 50 | 0.0 .. 50 .. 100 |
| `MalletForceVelocity` | M Force < Vel | own scale | 0 .. 1 | 50 | 0.0 .. 50 .. 100 |
| `MalletNoisePitch` | Noise Pitch | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `MalletNoiseDecay` | Noise Decay | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `MalletNoiseAmount` | Noise Amount | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `MalletNoiseKeyboardScaling` | Noise < Key | own scale | 0 .. 1 | 50 | 0.0 .. 50 .. 100 |
| `ForkReleaseTime` | F Release | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `ForkTineDecay` | F Tine Decay | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `ForkTineVolume` | F Tine Vol | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `ForkTineKeyboardScaling` | F Tine < Key | own scale | 0 .. 1 | 50 | 0.0 .. 50 .. 100 |
| `ForkTineColor` | F Tine Color | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `ForkToneBarDecay` | F Tone Decay | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `ForkToneBarVolume` | F Tone Vol | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `PickupSymmetry` | P Symmetry | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `PickupDistance` | P Distance | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `PickupModel` | Pickup Model | index into the items |  | R | 0 R, 1 W |
| `PickupAmpIn` | P Amp In | fraction | 0 .. 1 | 42 % | 0 % .. 50 % .. 100 % |
| `PickupAmpOut` | P Amp Out | fraction | 0 .. 1 | 42 % | 0 % .. 50 % .. 100 % |
| `PickupAmpKeyboardScaling` | P Amp < Key | own scale | 0 .. 1 | 50 | 0.0 .. 50 .. 100 |
| `DamperTone` | Damp Tone | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `DamperAmount` | Damp Amount | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `DamperBalance` | Damp Balance | own scale | 0 .. 1 | 0 % | -100 % .. 0 % .. 100 % |

## Envelope Follower

`<MxDeviceAudioEffect>`, from `dv_all_envelope_follower.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Delay) | Delay | shown unit | 0 .. 1 | 0.00 ms | 0.00 ms .. 250 ms .. 500 ms |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Delay Synced) | Delay | index into the items |  | 0 | 0 0, 1 1/32, 2 1/16, 3 1/8, 4 1/4, 5 1/2, 6 1 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Fall) | Fall | shown unit | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Gain) | Gain | own scale | 0 .. 1 | 0.0 dB | -inf dB .. -0.0 dB .. 30 dB |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Rise) | Rise | shown unit | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Delay Mode) | Delay Mode | index into the items |  | Free | 0 Free, 1 Sync |

## Envelope MIDI

`<MxDeviceMidiEffect>`, from `dv_all_midi_envelope_midi.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Env Echo Time) | Echo Time | shown unit | 0 .. 1 | 0.00 ms | 0.00 ms .. 500 ms .. 1.00 s |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Env.Feedback) | Env Feedback | shown unit | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Amount) | Amount | shown unit | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Attack) | Attack | own scale | 0.1 .. 1 | 5.00 ms | 0.10 ms .. 1.25 s .. 20.0 s |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Attack Slope) | ASlope | shown unit | 0 .. 1 | 0 % | -100 % .. 0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Decay) | Decay | own scale | 1 .. 1 | 333 ms | 1.00 ms .. 1.25 s .. 20.0 s |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Decay Slope) | DSlope | shown unit | 0 .. 1 | 0 % | -100 % .. 0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Sustain) | Sustain | own scale | 0 .. 0 | -6.0 dB | -inf dB .. -7.3 dB .. 0.0 dB |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Sustain Mode) | SustainMode | index into the items |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Velocity) | Velocity | index into the items |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Release) | Release | own scale | 1 .. 1 | 333 ms | 1.00 ms .. 1.25 s .. 20.0 s |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Release Slope) | Slope | shown unit | 0 .. 1 | 0 % | -100 % .. 0 % .. 100 % |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Loop Mode) | LoopMode | index into the items |  | Free | 0 Free, 1 Sync, 2 Loop, 3 Echo |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Sync Rate) | SyncRate | index into the items |  | 1/2 1/48 1/32 1/24 1/16 1/12 1/8 1/6 1/4 1/3 1/2 1 2 3 4 6 8 | 16 items: 1/48 1/48 1/32 1/24 1/16 1/12 1/8 1/6 1/4 1/3 1/2 1 2 3 4 6 8 .. 8 1/48 1/32 1/24 1/16 1/12 1/8 1/6 1/4 1/3 1/2 1 2 3 4 6 8 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Global Time) | Time | own scale | 0.01 .. 1 | 1.00 x | 0.01 x .. 0.92 x .. 4.00 x |

## EQ Eight

`<Eq8>`, from `dv_all_eq_eight.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `GlobalGain` | Output Gain | shown unit | -12 .. 12 | 0.00 dB | -12.0 dB .. 0.00 dB .. 12.0 dB |
| `Scale` | Scale | fraction | -2 .. 2 | 100 % | -200 % .. 0.0 % .. 200 % |
| `Bands.0/ParameterA/IsOn` | 1 Filter On A | on/off |  | On | 0 Off, 1 On |
| `Bands.0/ParameterA/Mode` | 1 Filter Type A | index into the items |  | Low Shelf | 0 High Pass 48dB, 1 High Pass 12dB, 2 Low Shelf, 3 Bell, 4 Notch, 5 High Shelf, 6 Low Pass 12dB, 7 Low Pass 48dB |
| `Bands.0/ParameterA/Freq` | 1 Frequency A | Hz | 10 .. 22000 | 30.0 Hz | 10.0 Hz .. 469 Hz .. 22.0 kHz |
| `Bands.0/ParameterA/Gain` | 1 Gain A | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `Bands.0/ParameterA/Q` | 1 Resonance A | shown unit | 0.1 .. 18 | 0.71 | 0.10 .. 1.34 .. 18.0 |
| `Bands.0/ParameterB/IsOn` | 1 Filter On B | on/off |  | Off | 0 Off, 1 On |
| `Bands.0/ParameterB/Mode` | 1 Filter Type B | index into the items |  | High Pass 12dB | 0 High Pass 48dB, 1 High Pass 12dB, 2 Low Shelf, 3 Bell, 4 Notch, 5 High Shelf, 6 Low Pass 12dB, 7 Low Pass 48dB |
| `Bands.0/ParameterB/Freq` | 1 Frequency B | Hz | 10 .. 22000 | 40.0 Hz | 10.0 Hz .. 469 Hz .. 22.0 kHz |
| `Bands.0/ParameterB/Gain` | 1 Gain B | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `Bands.0/ParameterB/Q` | 1 Resonance B | shown unit | 0.1 .. 18 | 0.71 | 0.10 .. 1.34 .. 18.0 |
| `Bands.1/ParameterA/IsOn` | 2 Filter On A | on/off |  | On | 0 Off, 1 On |
| `Bands.1/ParameterA/Mode` | 2 Filter Type A | index into the items |  | Bell | 0 High Pass 48dB, 1 High Pass 12dB, 2 Low Shelf, 3 Bell, 4 Notch, 5 High Shelf, 6 Low Pass 12dB, 7 Low Pass 48dB |
| `Bands.1/ParameterA/Freq` | 2 Frequency A | Hz | 10 .. 22000 | 200 Hz | 10.0 Hz .. 469 Hz .. 22.0 kHz |
| `Bands.1/ParameterA/Gain` | 2 Gain A | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `Bands.1/ParameterA/Q` | 2 Resonance A | shown unit | 0.1 .. 18 | 0.71 | 0.10 .. 1.34 .. 18.0 |
| `Bands.1/ParameterB/IsOn` | 2 Filter On B | on/off |  | Off | 0 Off, 1 On |
| `Bands.1/ParameterB/Mode` | 2 Filter Type B | index into the items |  | Low Shelf | 0 High Pass 48dB, 1 High Pass 12dB, 2 Low Shelf, 3 Bell, 4 Notch, 5 High Shelf, 6 Low Pass 12dB, 7 Low Pass 48dB |
| `Bands.1/ParameterB/Freq` | 2 Frequency B | Hz | 10 .. 22000 | 200 Hz | 10.0 Hz .. 469 Hz .. 22.0 kHz |
| `Bands.1/ParameterB/Gain` | 2 Gain B | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `Bands.1/ParameterB/Q` | 2 Resonance B | shown unit | 0.1 .. 18 | 0.71 | 0.10 .. 1.34 .. 18.0 |
| `Bands.2/ParameterA/IsOn` | 3 Filter On A | on/off |  | On | 0 Off, 1 On |
| `Bands.2/ParameterA/Mode` | 3 Filter Type A | index into the items |  | Bell | 0 High Pass 48dB, 1 High Pass 12dB, 2 Low Shelf, 3 Bell, 4 Notch, 5 High Shelf, 6 Low Pass 12dB, 7 Low Pass 48dB |
| `Bands.2/ParameterA/Freq` | 3 Frequency A | shown unit | 10 .. 22000 | 1000 Hz | 10.0 Hz .. 469 Hz .. 22.0 kHz |
| `Bands.2/ParameterA/Gain` | 3 Gain A | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `Bands.2/ParameterA/Q` | 3 Resonance A | shown unit | 0.1 .. 18 | 0.71 | 0.10 .. 1.34 .. 18.0 |
| `Bands.2/ParameterB/IsOn` | 3 Filter On B | on/off |  | On | 0 Off, 1 On |
| `Bands.2/ParameterB/Mode` | 3 Filter Type B | index into the items |  | Bell | 0 High Pass 48dB, 1 High Pass 12dB, 2 Low Shelf, 3 Bell, 4 Notch, 5 High Shelf, 6 Low Pass 12dB, 7 Low Pass 48dB |
| `Bands.2/ParameterB/Freq` | 3 Frequency B | shown unit | 10 .. 22000 | 100.0 Hz | 10.0 Hz .. 469 Hz .. 22.0 kHz |
| `Bands.2/ParameterB/Gain` | 3 Gain B | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `Bands.2/ParameterB/Q` | 3 Resonance B | shown unit | 0.1 .. 18 | 0.71 | 0.10 .. 1.34 .. 18.0 |
| `Bands.3/ParameterA/IsOn` | 4 Filter On A | on/off |  | On | 0 Off, 1 On |
| `Bands.3/ParameterA/Mode` | 4 Filter Type A | index into the items |  | High Shelf | 0 High Pass 48dB, 1 High Pass 12dB, 2 Low Shelf, 3 Bell, 4 Notch, 5 High Shelf, 6 Low Pass 12dB, 7 Low Pass 48dB |
| `Bands.3/ParameterA/Freq` | 4 Frequency A | shown unit | 10 .. 22000 | 5.00 kHz | 10.0 Hz .. 469 Hz .. 22.0 kHz |
| `Bands.3/ParameterA/Gain` | 4 Gain A | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `Bands.3/ParameterA/Q` | 4 Resonance A | shown unit | 0.1 .. 18 | 0.71 | 0.10 .. 1.34 .. 18.0 |
| `Bands.3/ParameterB/IsOn` | 4 Filter On B | on/off |  | On | 0 Off, 1 On |
| `Bands.3/ParameterB/Mode` | 4 Filter Type B | index into the items |  | Bell | 0 High Pass 48dB, 1 High Pass 12dB, 2 Low Shelf, 3 Bell, 4 Notch, 5 High Shelf, 6 Low Pass 12dB, 7 Low Pass 48dB |
| `Bands.3/ParameterB/Freq` | 4 Frequency B | shown unit | 10 .. 22000 | 500 Hz | 10.0 Hz .. 469 Hz .. 22.0 kHz |
| `Bands.3/ParameterB/Gain` | 4 Gain B | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `Bands.3/ParameterB/Q` | 4 Resonance B | shown unit | 0.1 .. 18 | 0.71 | 0.10 .. 1.34 .. 18.0 |
| `Bands.4/ParameterA/IsOn` | 5 Filter On A | on/off |  | Off | 0 Off, 1 On |
| `Bands.4/ParameterA/Mode` | 5 Filter Type A | index into the items |  | Bell | 0 High Pass 48dB, 1 High Pass 12dB, 2 Low Shelf, 3 Bell, 4 Notch, 5 High Shelf, 6 Low Pass 12dB, 7 Low Pass 48dB |
| `Bands.4/ParameterA/Freq` | 5 Frequency A | shown unit | 10 .. 22000 | 100.0 Hz | 10.0 Hz .. 469 Hz .. 22.0 kHz |
| `Bands.4/ParameterA/Gain` | 5 Gain A | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `Bands.4/ParameterA/Q` | 5 Resonance A | shown unit | 0.1 .. 18 | 0.71 | 0.10 .. 1.34 .. 18.0 |
| `Bands.4/ParameterB/IsOn` | 5 Filter On B | on/off |  | On | 0 Off, 1 On |
| `Bands.4/ParameterB/Mode` | 5 Filter Type B | index into the items |  | Bell | 0 High Pass 48dB, 1 High Pass 12dB, 2 Low Shelf, 3 Bell, 4 Notch, 5 High Shelf, 6 Low Pass 12dB, 7 Low Pass 48dB |
| `Bands.4/ParameterB/Freq` | 5 Frequency B | shown unit | 10 .. 22000 | 2.00 kHz | 10.0 Hz .. 469 Hz .. 22.0 kHz |
| `Bands.4/ParameterB/Gain` | 5 Gain B | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `Bands.4/ParameterB/Q` | 5 Resonance B | shown unit | 0.1 .. 18 | 0.71 | 0.10 .. 1.34 .. 18.0 |
| `Bands.5/ParameterA/IsOn` | 6 Filter On A | on/off |  | Off | 0 Off, 1 On |
| `Bands.5/ParameterA/Mode` | 6 Filter Type A | index into the items |  | Bell | 0 High Pass 48dB, 1 High Pass 12dB, 2 Low Shelf, 3 Bell, 4 Notch, 5 High Shelf, 6 Low Pass 12dB, 7 Low Pass 48dB |
| `Bands.5/ParameterA/Freq` | 6 Frequency A | shown unit | 10 .. 22000 | 10.0 kHz | 10.0 Hz .. 469 Hz .. 22.0 kHz |
| `Bands.5/ParameterA/Gain` | 6 Gain A | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `Bands.5/ParameterA/Q` | 6 Resonance A | shown unit | 0.1 .. 18 | 0.71 | 0.10 .. 1.34 .. 18.0 |
| `Bands.5/ParameterB/IsOn` | 6 Filter On B | on/off |  | On | 0 Off, 1 On |
| `Bands.5/ParameterB/Mode` | 6 Filter Type B | index into the items |  | Bell | 0 High Pass 48dB, 1 High Pass 12dB, 2 Low Shelf, 3 Bell, 4 Notch, 5 High Shelf, 6 Low Pass 12dB, 7 Low Pass 48dB |
| `Bands.5/ParameterB/Freq` | 6 Frequency B | Hz | 10 .. 22000 | 10.0 kHz | 10.0 Hz .. 469 Hz .. 22.0 kHz |
| `Bands.5/ParameterB/Gain` | 6 Gain B | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `Bands.5/ParameterB/Q` | 6 Resonance B | shown unit | 0.1 .. 18 | 0.71 | 0.10 .. 1.34 .. 18.0 |
| `Bands.6/ParameterA/IsOn` | 7 Filter On A | on/off |  | Off | 0 Off, 1 On |
| `Bands.6/ParameterA/Mode` | 7 Filter Type A | index into the items |  | Bell | 0 High Pass 48dB, 1 High Pass 12dB, 2 Low Shelf, 3 Bell, 4 Notch, 5 High Shelf, 6 Low Pass 12dB, 7 Low Pass 48dB |
| `Bands.6/ParameterA/Freq` | 7 Frequency A | Hz | 10 .. 22000 | 5.00 kHz | 10.0 Hz .. 469 Hz .. 22.0 kHz |
| `Bands.6/ParameterA/Gain` | 7 Gain A | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `Bands.6/ParameterA/Q` | 7 Resonance A | shown unit | 0.1 .. 18 | 0.71 | 0.10 .. 1.34 .. 18.0 |
| `Bands.6/ParameterB/IsOn` | 7 Filter On B | on/off |  | Off | 0 Off, 1 On |
| `Bands.6/ParameterB/Mode` | 7 Filter Type B | index into the items |  | High Shelf | 0 High Pass 48dB, 1 High Pass 12dB, 2 Low Shelf, 3 Bell, 4 Notch, 5 High Shelf, 6 Low Pass 12dB, 7 Low Pass 48dB |
| `Bands.6/ParameterB/Freq` | 7 Frequency B | Hz | 10 .. 22000 | 5.00 kHz | 10.0 Hz .. 469 Hz .. 22.0 kHz |
| `Bands.6/ParameterB/Gain` | 7 Gain B | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `Bands.6/ParameterB/Q` | 7 Resonance B | shown unit | 0.1 .. 18 | 0.71 | 0.10 .. 1.34 .. 18.0 |
| `Bands.7/ParameterA/IsOn` | 8 Filter On A | on/off |  | Off | 0 Off, 1 On |
| `Bands.7/ParameterA/Mode` | 8 Filter Type A | index into the items |  | Low Pass 12dB | 0 High Pass 48dB, 1 High Pass 12dB, 2 Low Shelf, 3 Bell, 4 Notch, 5 High Shelf, 6 Low Pass 12dB, 7 Low Pass 48dB |
| `Bands.7/ParameterA/Freq` | 8 Frequency A | Hz | 10 .. 22000 | 18.0 kHz | 10.0 Hz .. 469 Hz .. 22.0 kHz |
| `Bands.7/ParameterA/Gain` | 8 Gain A | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `Bands.7/ParameterA/Q` | 8 Resonance A | shown unit | 0.1 .. 18 | 0.71 | 0.10 .. 1.34 .. 18.0 |
| `Bands.7/ParameterB/IsOn` | 8 Filter On B | on/off |  | Off | 0 Off, 1 On |
| `Bands.7/ParameterB/Mode` | 8 Filter Type B | index into the items |  | Low Pass 12dB | 0 High Pass 48dB, 1 High Pass 12dB, 2 Low Shelf, 3 Bell, 4 Notch, 5 High Shelf, 6 Low Pass 12dB, 7 Low Pass 48dB |
| `Bands.7/ParameterB/Freq` | 8 Frequency B | shown unit | 10 .. 22000 | 18.0 kHz | 10.0 Hz .. 469 Hz .. 22.0 kHz |
| `Bands.7/ParameterB/Gain` | 8 Gain B | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `Bands.7/ParameterB/Q` | 8 Resonance B | shown unit | 0.1 .. 18 | 0.71 | 0.10 .. 1.34 .. 18.0 |
| `AdaptiveQ` | Adaptive Q | on/off |  | On | 0 Off, 1 On |

Records not offered by the Live API (1): `SpectrumAnalyzer/On`.

## EQ Three

`<FilterEQ3>`, from `dv_all_eq_three.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `GainLo` | GainLo | linear amplitude | 0.000316228 .. 1.99526 | 0.00 dB | -inf dB .. -14.0 dB .. 6.00 dB |
| `GainMid` | GainMid | linear amplitude | 0.000316228 .. 1.99526 | 0.00 dB | -inf dB .. -14.0 dB .. 6.00 dB |
| `GainHi` | GainHi | linear amplitude | 0.000316228 .. 1.99526 | 0.00 dB | -inf dB .. -14.0 dB .. 6.00 dB |
| `FreqLo` | FreqLo | shown unit | 50 .. 5000 | 250 Hz | 50.0 Hz .. 500 Hz .. 5.00 kHz |
| `FreqHi` | FreqHi | shown unit | 200 .. 18000 | 2.50 kHz | 200 Hz .. 1.90 kHz .. 18.0 kHz |
| `LowOn` | LowOn | on/off |  | On | 0 Off, 1 On |
| `MidOn` | MidOn | on/off |  | On | 0 Off, 1 On |
| `HighOn` | HighOn | on/off |  | On | 0 Off, 1 On |
| `Slope` | Slope | index into the items |  | 48 | 0 24, 1 48 |

## Erosion

`<Erosion>`, from `dv_all_erosion.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Mode` | Mode | index into the items |  | Sine | 0 Noise, 1 Wide Noise, 2 Sine |
| `Freq` | Frequency | shown unit | 300 .. 18000 | 5.45 kHz | 300 Hz .. 2.32 kHz .. 18.0 kHz |
| `Amplitude` | Amount | shown unit | 0 .. 200 | 0.00 | 0.00 .. 50.0 .. 200 |
| `BandQ` | Width | shown unit | 0.1 .. 2.5 | 0.30 | 0.10 .. 0.50 .. 2.50 |

## Expression Control

`<MxDeviceMidiEffect>`, from `dv_all_midi_expression_control.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Curve1[1]) | Curve 1 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Curve1[2]) | Curve 1 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Curve1[3]) | Curve 1 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Curve1[4]) | Curve 1 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Curve1[5]) | Curve 1 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Curve1[6]) | Curve 1 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Curve2[1]) | Curve 2 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Curve2[2]) | Curve 2 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Curve2[3]) | Curve 2 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Curve2[4]) | Curve 2 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Curve2[5]) | Curve 2 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Curve2[6]) | Curve 2 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (CurveType[1]) | Curve Type | shown unit | 0 .. 1 | 0 | 0 .. 1 .. 1 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (CurveType[2]) | Curve Type | shown unit | 0 .. 1 | 0 | 0 .. 1 .. 1 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (CurveType[3]) | Curve Type | shown unit | 0 .. 1 | 0 | 0 .. 1 .. 1 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (CurveType[4]) | Curve Type | shown unit | 0 .. 1 | 0 | 0 .. 1 .. 1 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (CurveType[5]) | Curve Type | shown unit | 0 .. 1 | 0 | 0 .. 1 .. 1 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (CurveType[6]) | Curve Type | shown unit | 0 .. 1 | 0 | 0 .. 1 .. 1 |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Curve_link) | Link | index into the items |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Curve_link[1]) | Link | index into the items |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Curve_link[2]) | Link | index into the items |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Curve_link[3]) | Link | index into the items |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Curve_link[4]) | Link | index into the items |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Curve_link[5]) | Link | index into the items |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Fall1) | Fall 3 | shown unit | 0 .. 1 | 0.00 ms | 0.00 ms .. 500 ms .. 1.00 s |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Fall2) | Fall 2 | shown unit | 0 .. 1 | 0.00 ms | 0.00 ms .. 500 ms .. 1.00 s |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Fall3) | Fall 3 | shown unit | 0 .. 1 | 0.00 ms | 0.00 ms .. 500 ms .. 1.00 s |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Fall4) | Fall 4 | shown unit | 0 .. 1 | 0.00 ms | 0.00 ms .. 500 ms .. 1.00 s |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Fall5) | Fall 5 | shown unit | 0 .. 1 | 0.00 ms | 0.00 ms .. 500 ms .. 1.00 s |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Fall6) | Fall 6 | shown unit | 0 .. 1 | 0.00 ms | 0.00 ms .. 500 ms .. 1.00 s |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Increment) | Increment | shown unit | 1 .. 1 | 1 | 1 .. 64 .. 127 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Increment[2]) | Increment | shown unit | 1 .. 1 | 1 | 1 .. 64 .. 127 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Increment[3]) | Increment | shown unit | 1 .. 1 | 1 | 1 .. 64 .. 127 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Increment[4]) | Increment | shown unit | 1 .. 1 | 1 | 1 .. 64 .. 127 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Increment[5]) | Increment | shown unit | 1 .. 1 | 1 | 1 .. 64 .. 127 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Increment[6]) | Increment | shown unit | 1 .. 1 | 1 | 1 .. 64 .. 127 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Max1) | Max 1 | shown unit | 0 .. 1 | 100 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Max2) | Max 2 | shown unit | 0 .. 1 | 100 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Max3) | Max 3 | shown unit | 0 .. 1 | 100 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Max4) | Max 4 | shown unit | 0 .. 1 | 100 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Max5) | Max 5 | shown unit | 0 .. 1 | 100 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Max6) | Max 6 | shown unit | 0 .. 1 | 100 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Mid X) | X | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Mid X[1]) | X | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Mid X[2]) | X | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Mid X[3]) | X | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Mid X[4]) | X | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Mid X[5]) | X | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Mid Y) | Y | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Mid Y[1]) | Y | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Mid Y[2]) | Y | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Mid Y[3]) | Y | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Mid Y[4]) | Y | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Mid Y[5]) | Y | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Min1) | Min 1 | shown unit | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Min2) | Min 2 | shown unit | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Min3) | Min 3 | shown unit | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Min4) | Min 4 | shown unit | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Min5) | Min 5 | shown unit | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Min6) | Min 6 | shown unit | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (RND distance[1]) | Distance | shown unit | 1 .. 1 | 50 % | 1 % .. 51 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (RND distance[2]) | Distance | shown unit | 1 .. 1 | 50 % | 1 % .. 51 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (RND distance[3]) | Distance | shown unit | 1 .. 1 | 50 % | 1 % .. 51 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (RND distance[4]) | Distance | shown unit | 1 .. 1 | 50 % | 1 % .. 51 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (RND distance[5]) | Distance | shown unit | 1 .. 1 | 50 % | 1 % .. 51 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (RND distance[6]) | Distance | shown unit | 1 .. 1 | 50 % | 1 % .. 51 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Rise1) | Rise 3 | shown unit | 0 .. 1 | 0.00 ms | 0.00 ms .. 500 ms .. 1.00 s |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Rise2) | Rise 2 | shown unit | 0 .. 1 | 0.00 ms | 0.00 ms .. 500 ms .. 1.00 s |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Rise3) | Rise 3 | shown unit | 0 .. 1 | 0.00 ms | 0.00 ms .. 500 ms .. 1.00 s |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Rise4) | Rise 4 | shown unit | 0 .. 1 | 0.00 ms | 0.00 ms .. 500 ms .. 1.00 s |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Rise5) | Rise 5 | shown unit | 0 .. 1 | 0.00 ms | 0.00 ms .. 500 ms .. 1.00 s |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Rise6) | Rise 6 | shown unit | 0 .. 1 | 0.00 ms | 0.00 ms .. 500 ms .. 1.00 s |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Select) | Select | index into the items |  | 1 | 0 1, 1 2, 2 3, 3 4, 4 5, 5 6 |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Shape1) | Shape 3 | index into the items |  | Log | 0 Log, 1 Lin |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Shape2) | Shape 2 | index into the items |  | Log | 0 Log, 1 Lin |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Shape3) | Shape 3 | index into the items |  | Log | 0 Log, 1 Lin |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Shape4) | Shape 4 | index into the items |  | Log | 0 Log, 1 Lin |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Shape5) | Shape 5 | index into the items |  | Log | 0 Log, 1 Lin |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Shape6) | Shape 6 | index into the items |  | Log | 0 Log, 1 Lin |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Source1) | Source 1 | index into the items |  | Velocity | 0 Velocity, 1 Modwheel, 2 Pitchbend, 3 Aftertouch, 4 Keytrack, 5 Expression, 6 Random, 7 Incremental, 8 Slide, 9 Sustain |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Source2) | Source 2 | index into the items |  | Modwheel | 0 Velocity, 1 Modwheel, 2 Pitchbend, 3 Aftertouch, 4 Keytrack, 5 Expression, 6 Random, 7 Incremental, 8 Slide, 9 Sustain |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Source3) | Source 3 | index into the items |  | Pitchbend | 0 Velocity, 1 Modwheel, 2 Pitchbend, 3 Aftertouch, 4 Keytrack, 5 Expression, 6 Random, 7 Incremental, 8 Slide, 9 Sustain |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Source4) | Source 4 | index into the items |  | Aftertouch | 0 Velocity, 1 Modwheel, 2 Pitchbend, 3 Aftertouch, 4 Keytrack, 5 Expression, 6 Random, 7 Incremental, 8 Slide, 9 Sustain |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Source5) | Source 5 | index into the items |  | Random | 0 Velocity, 1 Modwheel, 2 Pitchbend, 3 Aftertouch, 4 Keytrack, 5 Expression, 6 Random, 7 Incremental, 8 Slide, 9 Sustain |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Source6) | Source 6 | index into the items |  | Incremental | 0 Velocity, 1 Modwheel, 2 Pitchbend, 3 Aftertouch, 4 Keytrack, 5 Expression, 6 Random, 7 Incremental, 8 Slide, 9 Sustain |

## Ext. Audio Effect

`<ProxyAudioEffectDevice>`, from `dv_all_external_audio_effect.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `OutputHelper/Volume` | Output Gain | linear amplitude | 0.000316228 .. 15.8489 | 0.00 dB | -inf dB .. 4.00 dB .. 24.0 dB |
| `InputHelper/Volume` | Input Gain | linear amplitude | 0.000316228 .. 15.8489 | 0.00 dB | -inf dB .. 4.00 dB .. 24.0 dB |
| `DryWet` | Dry/Wet | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |

## Ext. Instrument

`<ProxyInstrumentDevice>`, from `dv_all_external_instrument.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `InputHelper/Volume` | Input Gain | linear amplitude | 0.000316228 .. 15.8489 | 0.00 dB | -inf dB .. 4.00 dB .. 24.0 dB |

## Filter Delay

`<FilterDelay>`, from `dv_all_filter_delay.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `On1` | 1 Input On | on/off |  | On | 0 Off, 1 On |
| `FilterOn1` | 1 Filter On | on/off |  | On | 0 Off, 1 On |
| `MidFreq1` | 1 Filter Freq | Hz | 50 .. 18000 | 704 Hz | 50.0 Hz .. 949 Hz .. 18.0 kHz |
| `BandWidth1` | 1 Filter Width | shown unit | 0.5 .. 9 | 4.00 | 0.50 .. 4.75 .. 9.00 |
| `DelayTimeSwitch1` | 1 Delay Mode | on/off |  | On | 0 Off, 1 On |
| `BeatDelayEnum1` | 1 Beat Delay | index into the items |  | 3 | 0 1, 1 2, 2 3, 3 4, 4 5, 5 6, 6 8, 7 16 |
| `BeatDelayOffset1` | 1 Beat Swing | fraction | -0.333 .. 0.333 | 0.00 % | -33.3 % .. 0.00 % .. 33.3 % |
| `DelayTime1` | 1 Time Delay | shown unit | 1 .. 999 | 10.0 ms | 1.00 ms .. 500 ms .. 999 ms |
| `Feedback1` | 1 Feedback | fraction | 0 .. 1 | 21 % | 0.0 % .. 50 % .. 100 % |
| `Pan1` | 1 Pan | pan -1..1 | -1 .. 1 | 50L | 50L .. C .. 50R |
| `Volume1` | 1 Volume | linear amplitude | 0.000316228 .. 1.99526 | 4.0 dB | -inf dB .. -14 dB .. 6.0 dB |
| `On2` | 2 Input On | on/off |  | On | 0 Off, 1 On |
| `FilterOn2` | 2 Filter On | on/off |  | On | 0 Off, 1 On |
| `MidFreq2` | 2 Filter Freq | Hz | 50 .. 18000 | 449 Hz | 50.0 Hz .. 949 Hz .. 18.0 kHz |
| `BandWidth2` | 2 Filter Width | shown unit | 0.5 .. 9 | 4.00 | 0.50 .. 4.75 .. 9.00 |
| `DelayTimeSwitch2` | 2 Delay Mode | on/off |  | On | 0 Off, 1 On |
| `BeatDelayEnum2` | 2 Beat Delay | index into the items |  | 1 | 0 1, 1 2, 2 3, 3 4, 4 5, 5 6, 6 8, 7 16 |
| `BeatDelayOffset2` | 2 Beat Swing | fraction | -0.333 .. 0.333 | 0.00 % | -33.3 % .. 0.00 % .. 33.3 % |
| `DelayTime2` | 2 Time Delay | shown unit | 1 .. 999 | 10.0 ms | 1.00 ms .. 500 ms .. 999 ms |
| `Feedback2` | 2 Feedback | fraction | 0 .. 1 | 46 % | 0.0 % .. 50 % .. 100 % |
| `Pan2` | 2 Pan | pan -1..1 | -1 .. 1 | C | 50L .. C .. 50R |
| `Volume2` | 2 Volume | linear amplitude | 0.000316228 .. 1.99526 | -4.0 dB | -inf dB .. -14 dB .. 6.0 dB |
| `On3` | 3 Input On | on/off |  | On | 0 Off, 1 On |
| `FilterOn3` | 3 Filter On | on/off |  | On | 0 Off, 1 On |
| `MidFreq3` | 3 Filter Freq | shown unit | 50 .. 18000 | 918 Hz | 50.0 Hz .. 949 Hz .. 18.0 kHz |
| `BandWidth3` | 3 Filter Width | shown unit | 0.5 .. 9 | 4.00 | 0.50 .. 4.75 .. 9.00 |
| `DelayTimeSwitch3` | 3 Delay Mode | on/off |  | On | 0 Off, 1 On |
| `BeatDelayEnum3` | 3 Beat Delay | index into the items |  | 5 | 0 1, 1 2, 2 3, 3 4, 4 5, 5 6, 6 8, 7 16 |
| `BeatDelayOffset3` | 3 Beat Swing | fraction | -0.333 .. 0.333 | 0.00 % | -33.3 % .. 0.00 % .. 33.3 % |
| `DelayTime3` | 3 Time Delay | shown unit | 1 .. 999 | 10.0 ms | 1.00 ms .. 500 ms .. 999 ms |
| `Feedback3` | 3 Feedback | fraction | 0 .. 1 | 24 % | 0.0 % .. 50 % .. 100 % |
| `Pan3` | 3 Pan | pan -1..1 | -1 .. 1 | 50R | 50L .. C .. 50R |
| `Volume3` | 3 Volume | linear amplitude | 0.000316228 .. 1.99526 | 6.0 dB | -inf dB .. -14 dB .. 6.0 dB |
| `DryVolume` | Dry | linear amplitude | 0.000316228 .. 1 | -5.0 dB | -inf dB .. -20 dB .. 0.0 dB |

## Gate

`<Gate>`, from `dv_all_gate.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Threshold` | Threshold | linear amplitude | 0.000316228 .. 1.99526 | -12.0 dB | -inf dB .. -14.0 dB .. 6.00 dB |
| `Attack` | Attack | shown unit | 0.02 .. 150 | 3.50 ms | 0.02 ms .. 75.0 ms .. 150 ms |
| `Hold` | Hold | shown unit | 1 .. 1500 | 10.0 ms | 1.00 ms .. 38.7 ms .. 1.50 s |
| `Release` | Release | shown unit | 0.1 .. 3000 | 15.0 ms | 0.10 ms .. 17.3 ms .. 3.00 s |
| `Return` | Return | shown unit | 0 .. 24 | 3.00 dB | 0.00 dB .. 12.0 dB .. 24.0 dB |
| `Gain` | Floor | shown unit | -75 .. 0 | -40.0 dB | -inf dB .. -37.5 dB .. 0.00 dB |
| `SideChain/OnOff` | S/C On | on/off |  | Off | 0 Off, 1 On |
| `SideChain/RoutedInput/Volume` | S/C Gain | linear amplitude | 0.000316228 .. 15.8489 | 0.00 dB | -inf dB .. 4.00 dB .. 24.0 dB |
| `SideChain/DryWet` | S/C Mix | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `SideListen` | S/C Listen | on/off |  | Off | 0 Off, 1 On |
| `SideChainEq/On` | S/C EQ On | on/off |  | Off | 0 Off, 1 On |
| `SideChainEq/Mode` | S/C EQ Type | index into the items |  | High pass | 0 Low Shelf, 1 Bell, 2 High Shelf, 3 Low pass, 4 Peak, 5 High pass |
| `SideChainEq/Freq` | S/C EQ Freq | shown unit | 30 .. 15000 | 200 Hz | 30.0 Hz .. 671 Hz .. 15.0 kHz |
| `SideChainEq/Q` | S/C EQ Q | shown unit | 0.1 .. 12 | 0.71 | 0.10 .. 1.10 .. 12.0 |
| `SideChainEq/Gain` | S/C EQ Gain | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `FlipMode` | FlipMode | index into the items |  | Normal | 0 Normal, 1 Flip |
| `LookAhead` | LookAhead | index into the items |  | 1.5 ms | 0 0 ms, 1 1.5 ms, 2 10 ms |

## Glue Compressor

`<GlueCompressor>`, from `dv_all_glue_compressor.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Threshold` | Threshold | shown unit | -40 .. 0 | 0.00 dB | -40.0 dB .. -20.0 dB .. 0.00 dB |
| `Range` | Range | shown unit | 0 .. 70 | 70.0 dB | 0.00 dB .. 9.99 dB .. 70.0 dB |
| `Makeup` | Makeup | shown unit | 0 .. 20 | 0.00 dB | 0.00 dB .. 10.0 dB .. 20.0 dB |
| `Attack` | Attack | own scale | 0 .. 6 | 1 | .01 .. 1 .. 30 |
| `Ratio` | Ratio | own scale | 0 .. 2 | 4 | 2 .. 4 .. 10 |
| `Release` | Release | own scale | 0 .. 6 | .6 | .1 .. .6 .. A |
| `DryWet` | Dry/Wet | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `PeakClipIn` | Peak Clip In | on/off |  | Off | 0 Off, 1 On |
| `SideChain/OnOff` | S/C On | on/off |  | Off | 0 Off, 1 On |
| `SideChain/RoutedInput/Volume` | S/C Gain | linear amplitude | 0.000316228 .. 15.8489 | 0.00 dB | -inf dB .. 4.00 dB .. 24.0 dB |
| `SideChain/DryWet` | S/C Mix | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `SideChainEq/On` | S/C EQ On | on/off |  | Off | 0 Off, 1 On |
| `SideChainEq/Mode` | S/C EQ Type | index into the items |  | High pass | 0 Low Shelf, 1 Bell, 2 High Shelf, 3 Low pass, 4 Peak, 5 High pass |
| `SideChainEq/Freq` | S/C EQ Freq | Hz | 30 .. 15000 | 200 Hz | 30.0 Hz .. 671 Hz .. 15.0 kHz |
| `SideChainEq/Q` | S/C EQ Q | shown unit | 0.1 .. 12 | 0.71 | 0.10 .. 1.10 .. 12.0 |
| `SideChainEq/Gain` | S/C EQ Gain | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |

## Grain Delay

`<GrainDelay>`, from `dv_all_grain_delay.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Spray` | Spray | shown unit | 0 .. 500 | 0.00 ms | 0.00 ms .. 125 ms .. 500 ms |
| `Freq` | Frequency | shown unit | 1 .. 150 | 60.0 Hz | 1.00 Hz .. 12.2 Hz .. 150 Hz |
| `Pitch` | Pitch | shown unit | -36 .. 12 | 0.00 | -36.0 .. -12.0 .. 12.0 |
| `RandomPitch` | Random | shown unit | 0 .. 161.2 | 0.00 | 0.00 .. 40.3 .. 161 |
| `Feedback` | Feedback | fraction | 0 .. 0.95 | 0.0 % | 0.0 % .. 47 % .. 95 % |
| `NewDryWet` | DryWet | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `SyncMode` | Delay Mode | on/off |  | On | 0 Off, 1 On |
| `BeatDelayEnum` | Beat Delay | index into the items |  | 2 | 0 1, 1 2, 2 3, 3 4, 4 5, 5 6, 6 8, 7 16 |
| `BarDelayOffset` | Beat Swing | fraction | -0.333 .. 0.333 | 0.00 % | -33.3 % .. 0.00 % .. 33.3 % |
| `MsDelay` | Time Delay | shown unit | 1 .. 128 | 40.0 ms | 1.00 ms .. 64.5 ms .. 128 ms |

## Hybrid Reverb

`<Hybrid>`, from `dv_all_hybrid_reverb.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `PreDelay_Sync` | P.Dly Sync | on/off |  | Off | 0 Off, 1 On |
| `PreDelay_Time` | P.Dly Time | s | 0 .. 4 | 10.0 ms | 0.00 ms .. 398 ms .. 4.00 s |
| `PreDelay_Sixteenth` | P.Dly 16th | shown unit | 0 .. 16 | 2  / 16 | 0  / 16 .. 8  / 16 .. 16  / 16 |
| `PreDelay_FeedbackTime` | P.Dly Fb Time | fraction | 0 .. 0.95 | 0.0 % | 0.0 % .. 48 % .. 95 % |
| `PreDelay_FeedbackSixteenth` | P.Dly Fb 16th | fraction | 0 .. 0.95 | 0.0 % | 0.0 % .. 48 % .. 95 % |
| `Algorithm_Type` | Algo Type | index into the items |  | Dark Hall | 0 Dark Hall, 1 Quartz, 2 Shimmer, 3 Tides, 4 Prism |
| `Algorithm_Delay` | Algo Delay | s | 0 .. 1 | 0.00 ms | 0.00 ms .. 99.4 ms .. 1.00 s |
| `Algorithm_Freeze` | Freeze | on/off |  | Off | 0 Off, 1 On |
| `Algorithm_FreezeIn` | Freeze In | on/off |  | Off | 0 Off, 1 On |
| `Algorithm_Decay` | Decay | s | 0.1 .. 60 | 3.50 s | 100 ms .. 3.50 s .. 60.0 s |
| `Algorithm_Size` | Size | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Algorithm_Damping` | Damping | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Algorithm_Diffusion` | Diffusion | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `Algorithm_Modulation` | Modulation | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Algorithm_Shape` | DH Shape | own scale | 0 .. 1 | 50.0  | 0.00  .. 50.0  .. 100  |
| `Algorithm_BassMultiplier` | DH BassMult | fraction | 0.25 .. 4 | 100 % | 25 % .. 100 % .. 400 % |
| `Algorithm_BassCrossover` | DH Bass X | shown unit | 80 .. 1000 | 440 Hz | 80.0 Hz .. 283 Hz .. 1.00 kHz |
| `Algorithm_Shimmer` | Sh Shimmer | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Algorithm_PitchShift` | Sh Pitch Shift | shown unit | -12 .. 12 | 12.00 st | -12.00 st .. 0.00 st .. 12.00 st |
| `Algorithm_TidesAmount` | Ti Tide | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Algorithm_TidesRate` | Ti Rate | own scale | 0 .. 29 | 1 | 1/128 T .. 1/8 D .. 4 D |
| `Algorithm_TidesWaveform` | Ti Waveform | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Algorithm_TidesPhaseOffset` | Ti Phase | shown unit | 0 .. 180 | 90 deg | 0.0 deg .. 90 deg .. 180 deg |
| `Algorithm_Quartz_LowDamping` | Qz Low Damp | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Algorithm_Quartz_Distance` | Qz Distance | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Algorithm_Prism_HighMultiplier` | Pr High Mult | fraction | 0.1 .. 5 | 100 % | 10 % .. 71 % .. 500 % |
| `Algorithm_Prism_LowMultiplier` | Pr Low Mult | fraction | 0.1 .. 5 | 100 % | 10 % .. 71 % .. 500 % |
| `Algorithm_Prism_CrossoverFrequency` | Pr X Over | shown unit | 400 .. 5500 | 800 Hz | 400 Hz .. 1.48 kHz .. 5.50 kHz |
| `Algorithm_Prism_Sixth` | Pr Sixth | shown unit | 0 .. 1 | 0.00  | 0.00  .. 0.50  .. 1.00  |
| `Algorithm_Prism_Seventh` | Pr Seventh | shown unit | 0 .. 1 | 0.00  | 0.00  .. 0.50  .. 1.00  |
| `Eq_On` | EQ On | on/off |  | On | 0 Off, 1 On |
| `Eq_PreAlgo` | EQ Pre Algo | on/off |  | Off | 0 Off, 1 On |
| `Eq_LowBandType` | EQ Low Type | index into the items |  | Cut | 0 Cut, 1 Shelf |
| `Eq_LowBandFrequency` | EQ Low Freq | shown unit | 20 .. 20000 | 80.0 Hz | 20.0 Hz .. 632 Hz .. 20.0 kHz |
| `Eq_LowBandGain` | EQ Low Gain | linear amplitude | 0.25 .. 4 | 0.0 dB | -12 dB .. 0.0 dB .. 12 dB |
| `Eq_LowBandSlope` | EQ Low Slope | own scale | 0 .. 9 | 12 dB | 6 dB .. 48 dB .. 96 dB |
| `Eq_Peak1Frequency` | EQ P1 Freq | Hz | 20 .. 20000 | 700 Hz | 20.0 Hz .. 632 Hz .. 20.0 kHz |
| `Eq_Peak1Gain` | EQ P1 Gain | linear amplitude | 0.25 .. 4 | 0.0 dB | -12 dB .. 0.0 dB .. 12 dB |
| `Eq_Peak1Q` | EQ P1 Q | shown unit | 0.1 .. 4 | 0.71  | 0.10  .. 2.05  .. 4.00  |
| `Eq_Peak2Frequency` | EQ P2 Freq | Hz | 20 .. 20000 | 1.50 kHz | 20.0 Hz .. 632 Hz .. 20.0 kHz |
| `Eq_Peak2Gain` | EQ P2 Gain | linear amplitude | 0.25 .. 4 | 0.0 dB | -12 dB .. 0.0 dB .. 12 dB |
| `Eq_Peak2Q` | EQ P2 Q | shown unit | 0.1 .. 4 | 0.71  | 0.10  .. 2.05  .. 4.00  |
| `Eq_HighBandType` | EQ High Type | index into the items |  | Shelf | 0 Cut, 1 Shelf |
| `Eq_HighBandFrequency` | EQ High Freq | shown unit | 20 .. 20000 | 5.00 kHz | 20.0 Hz .. 632 Hz .. 20.0 kHz |
| `Eq_HighBandGain` | EQ High Gain | linear amplitude | 0.25 .. 4 | 0.0 dB | -12 dB .. 0.0 dB .. 12 dB |
| `Eq_HighBandSlope` | EQ High Slope | own scale | 0 .. 9 | 36 dB | 6 dB .. 48 dB .. 96 dB |
| `Send` | Send Gain | linear amplitude | 0 .. 1 | 0.0 dB | -inf dB .. -6.0 dB .. 0.0 dB |
| `Routing` | Routing | index into the items |  | Parallel | 0 Serial, 1 Parallel, 2 Algorithm, 3 Convolution |
| `ConvoAlgoBlend` | Blend | own scale | 0 .. 1 | 50/50 | 100/0 .. 50/50 .. 0/100 |
| `Vintage` | Vintage | own scale | 0 .. 4 | Off | Off .. Old .. Extreme |
| `StereoWidth` | Width | fraction | 0 .. 2 | 100 % | 0.0 % .. 100 % .. 200 % |
| `BassMono` | Bass Mono | on/off |  | Off | 0 Off, 1 On |
| `DryWet` | Dry/Wet | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |

## Impulse

`<InstrumentImpulse>`, from `dv_all_impulse.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `GlobalVolume` | Global Volume | shown unit | -36 .. 36 | 0.00 dB | -36.0 dB .. 0.00 dB .. 36.0 dB |
| `GlobalTime` | Global Time | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `GlobalPitch` | Global Transpose | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `StartStart.0` | 1 Start | shown unit | 0 .. 100 | 0.00 ms | 0.00 ms .. 50.0 ms .. 100 ms |
| `StartTune.0` | 1 Transpose | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `StartVelocity.0` | 1 Transpose <- Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `StartRandom.0` | 1 Transpose <- Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `StartStretchType.0` | 1 Stretch Mode | on/off |  | Stretch Mode A | 0 Stretch Mode A, 1 Stretch Mode B |
| `StartStretch.0` | 1 Stretch Factor | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `StartStretchVel.0` | 1 Stretch <- Vel | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `DecayDrive.0` | 1 Saturator Drive | shown unit | 0 .. 36 | 0.00 | 0.00 .. 18.0 .. 36.0 |
| `FilterType.0` | 1 Filter Type | index into the items |  | LP 1 | 0 LP 1, 1 LP 2, 2 BP 1, 3 BP 2, 4 HP 1, 5 HP 2, 6 Notch |
| `FilterFreq.0` | 1 Filter Freq | shown unit | 30 .. 18500 | 18.5 kHz | 30.0 Hz .. 745 Hz .. 18.5 kHz |
| `FilterQ.0` | 1 Filter Res | shown unit | 0.3 .. 10 | 0.70 | 0.30 .. 1.73 .. 10.0 |
| `FilterVelocity.0` | 1 Filter <- Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `FilterRandom.0` | 1 Filter <- Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `DecayDecayType.0` | 1 Envelope Type | on/off |  | Trigger | 0 Trigger, 1 Gate |
| `DecayDecay.0` | 1 Envelope Decay | shown unit | 5 .. 10000 | 2.00 s | 5.00 ms .. 224 ms .. 10.0 s |
| `VolumePan.0` | 1 Pan | pan -1..1 | -1 .. 1 | C | 50L .. C .. 50R |
| `VolumePanVel.0` | 1 Pan <- Vel | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumePanRand.0` | 1 Pan <- Random | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumeVolume.0` | 1 Volume | shown unit | -36 .. 36 | 0.00 dB | -36.0 dB .. 0.00 dB .. 36.0 dB |
| `VolumeVolumeVel.0` | 1 Volume <- Vel | fraction | 0 .. 1 | 70.0 % | 0.00 % .. 50.0 % .. 100 % |
| `StartStart.1` | 2 Start | shown unit | 0 .. 100 | 0.00 ms | 0.00 ms .. 50.0 ms .. 100 ms |
| `StartTune.1` | 2 Transpose | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `StartVelocity.1` | 2 Transpose <- Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `StartRandom.1` | 2 Transpose <- Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `StartStretchType.1` | 2 Stretch Mode | on/off |  | Stretch Mode A | 0 Stretch Mode A, 1 Stretch Mode B |
| `StartStretch.1` | 2 Stretch Factor | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `StartStretchVel.1` | 2 Stretch <- Vel | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `DecayDrive.1` | 2 Saturator Drive | shown unit | 0 .. 36 | 0.00 | 0.00 .. 18.0 .. 36.0 |
| `FilterType.1` | 2 Filter Type | index into the items |  | LP 1 | 0 LP 1, 1 LP 2, 2 BP 1, 3 BP 2, 4 HP 1, 5 HP 2, 6 Notch |
| `FilterFreq.1` | 2 Filter Freq | shown unit | 30 .. 18500 | 18.5 kHz | 30.0 Hz .. 745 Hz .. 18.5 kHz |
| `FilterQ.1` | 2 Filter Res | shown unit | 0.3 .. 10 | 0.70 | 0.30 .. 1.73 .. 10.0 |
| `FilterVelocity.1` | 2 Filter <- Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `FilterRandom.1` | 2 Filter <- Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `DecayDecayType.1` | 2 Envelope Type | on/off |  | Trigger | 0 Trigger, 1 Gate |
| `DecayDecay.1` | 2 Envelope Decay | shown unit | 5 .. 10000 | 2.00 s | 5.00 ms .. 224 ms .. 10.0 s |
| `VolumePan.1` | 2 Pan | pan -1..1 | -1 .. 1 | C | 50L .. C .. 50R |
| `VolumePanVel.1` | 2 Pan <- Vel | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumePanRand.1` | 2 Pan <- Random | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumeVolume.1` | 2 Volume | shown unit | -36 .. 36 | 0.00 dB | -36.0 dB .. 0.00 dB .. 36.0 dB |
| `VolumeVolumeVel.1` | 2 Volume <- Vel | fraction | 0 .. 1 | 70.0 % | 0.00 % .. 50.0 % .. 100 % |
| `StartStart.2` | 3 Start | shown unit | 0 .. 100 | 0.00 ms | 0.00 ms .. 50.0 ms .. 100 ms |
| `StartTune.2` | 3 Transpose | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `StartVelocity.2` | 3 Transpose <- Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `StartRandom.2` | 3 Transpose <- Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `StartStretchType.2` | 3 Stretch Mode | on/off |  | Stretch Mode A | 0 Stretch Mode A, 1 Stretch Mode B |
| `StartStretch.2` | 3 Stretch Factor | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `StartStretchVel.2` | 3 Stretch <- Vel | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `DecayDrive.2` | 3 Saturator Drive | shown unit | 0 .. 36 | 0.00 | 0.00 .. 18.0 .. 36.0 |
| `FilterType.2` | 3 Filter Type | index into the items |  | LP 1 | 0 LP 1, 1 LP 2, 2 BP 1, 3 BP 2, 4 HP 1, 5 HP 2, 6 Notch |
| `FilterFreq.2` | 3 Filter Freq | Hz | 30 .. 18500 | 18.5 kHz | 30.0 Hz .. 745 Hz .. 18.5 kHz |
| `FilterQ.2` | 3 Filter Res | shown unit | 0.3 .. 10 | 0.70 | 0.30 .. 1.73 .. 10.0 |
| `FilterVelocity.2` | 3 Filter <- Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `FilterRandom.2` | 3 Filter <- Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `DecayDecayType.2` | 3 Envelope Type | on/off |  | Trigger | 0 Trigger, 1 Gate |
| `DecayDecay.2` | 3 Envelope Decay | ms | 5 .. 10000 | 2.00 s | 5.00 ms .. 224 ms .. 10.0 s |
| `VolumePan.2` | 3 Pan | pan -1..1 | -1 .. 1 | C | 50L .. C .. 50R |
| `VolumePanVel.2` | 3 Pan <- Vel | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumePanRand.2` | 3 Pan <- Random | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumeVolume.2` | 3 Volume | shown unit | -36 .. 36 | 0.00 dB | -36.0 dB .. 0.00 dB .. 36.0 dB |
| `VolumeVolumeVel.2` | 3 Volume <- Vel | fraction | 0 .. 1 | 70.0 % | 0.00 % .. 50.0 % .. 100 % |
| `StartStart.3` | 4 Start | shown unit | 0 .. 100 | 0.00 ms | 0.00 ms .. 50.0 ms .. 100 ms |
| `StartTune.3` | 4 Transpose | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `StartVelocity.3` | 4 Transpose <- Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `StartRandom.3` | 4 Transpose <- Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `StartStretchType.3` | 4 Stretch Mode | on/off |  | Stretch Mode A | 0 Stretch Mode A, 1 Stretch Mode B |
| `StartStretch.3` | 4 Stretch Factor | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `StartStretchVel.3` | 4 Stretch <- Vel | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `DecayDrive.3` | 4 Saturator Drive | shown unit | 0 .. 36 | 0.00 | 0.00 .. 18.0 .. 36.0 |
| `FilterType.3` | 4 Filter Type | index into the items |  | LP 1 | 0 LP 1, 1 LP 2, 2 BP 1, 3 BP 2, 4 HP 1, 5 HP 2, 6 Notch |
| `FilterFreq.3` | 4 Filter Freq | shown unit | 30 .. 18500 | 18.5 kHz | 30.0 Hz .. 745 Hz .. 18.5 kHz |
| `FilterQ.3` | 4 Filter Res | shown unit | 0.3 .. 10 | 0.70 | 0.30 .. 1.73 .. 10.0 |
| `FilterVelocity.3` | 4 Filter <- Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `FilterRandom.3` | 4 Filter <- Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `DecayDecayType.3` | 4 Envelope Type | on/off |  | Trigger | 0 Trigger, 1 Gate |
| `DecayDecay.3` | 4 Envelope Decay | shown unit | 5 .. 10000 | 2.00 s | 5.00 ms .. 224 ms .. 10.0 s |
| `VolumePan.3` | 4 Pan | pan -1..1 | -1 .. 1 | C | 50L .. C .. 50R |
| `VolumePanVel.3` | 4 Pan <- Vel | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumePanRand.3` | 4 Pan <- Random | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumeVolume.3` | 4 Volume | shown unit | -36 .. 36 | 0.00 dB | -36.0 dB .. 0.00 dB .. 36.0 dB |
| `VolumeVolumeVel.3` | 4 Volume <- Vel | fraction | 0 .. 1 | 70.0 % | 0.00 % .. 50.0 % .. 100 % |
| `StartStart.4` | 5 Start | shown unit | 0 .. 100 | 0.00 ms | 0.00 ms .. 50.0 ms .. 100 ms |
| `StartTune.4` | 5 Transpose | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `StartVelocity.4` | 5 Transpose <- Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `StartRandom.4` | 5 Transpose <- Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `StartStretchType.4` | 5 Stretch Mode | on/off |  | Stretch Mode A | 0 Stretch Mode A, 1 Stretch Mode B |
| `StartStretch.4` | 5 Stretch Factor | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `StartStretchVel.4` | 5 Stretch <- Vel | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `DecayDrive.4` | 5 Saturator Drive | shown unit | 0 .. 36 | 0.00 | 0.00 .. 18.0 .. 36.0 |
| `FilterType.4` | 5 Filter Type | index into the items |  | LP 1 | 0 LP 1, 1 LP 2, 2 BP 1, 3 BP 2, 4 HP 1, 5 HP 2, 6 Notch |
| `FilterFreq.4` | 5 Filter Freq | shown unit | 30 .. 18500 | 18.5 kHz | 30.0 Hz .. 745 Hz .. 18.5 kHz |
| `FilterQ.4` | 5 Filter Res | shown unit | 0.3 .. 10 | 0.70 | 0.30 .. 1.73 .. 10.0 |
| `FilterVelocity.4` | 5 Filter <- Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `FilterRandom.4` | 5 Filter <- Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `DecayDecayType.4` | 5 Envelope Type | on/off |  | Trigger | 0 Trigger, 1 Gate |
| `DecayDecay.4` | 5 Envelope Decay | shown unit | 5 .. 10000 | 2.00 s | 5.00 ms .. 224 ms .. 10.0 s |
| `VolumePan.4` | 5 Pan | pan -1..1 | -1 .. 1 | C | 50L .. C .. 50R |
| `VolumePanVel.4` | 5 Pan <- Vel | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumePanRand.4` | 5 Pan <- Random | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumeVolume.4` | 5 Volume | shown unit | -36 .. 36 | 0.00 dB | -36.0 dB .. 0.00 dB .. 36.0 dB |
| `VolumeVolumeVel.4` | 5 Volume <- Vel | fraction | 0 .. 1 | 70.0 % | 0.00 % .. 50.0 % .. 100 % |
| `StartStart.5` | 6 Start | shown unit | 0 .. 100 | 0.00 ms | 0.00 ms .. 50.0 ms .. 100 ms |
| `StartTune.5` | 6 Transpose | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `StartVelocity.5` | 6 Transpose <- Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `StartRandom.5` | 6 Transpose <- Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `StartStretchType.5` | 6 Stretch Mode | on/off |  | Stretch Mode A | 0 Stretch Mode A, 1 Stretch Mode B |
| `StartStretch.5` | 6 Stretch Factor | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `StartStretchVel.5` | 6 Stretch <- Vel | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `DecayDrive.5` | 6 Saturator Drive | shown unit | 0 .. 36 | 0.00 | 0.00 .. 18.0 .. 36.0 |
| `FilterType.5` | 6 Filter Type | index into the items |  | LP 1 | 0 LP 1, 1 LP 2, 2 BP 1, 3 BP 2, 4 HP 1, 5 HP 2, 6 Notch |
| `FilterFreq.5` | 6 Filter Freq | Hz | 30 .. 18500 | 18.5 kHz | 30.0 Hz .. 745 Hz .. 18.5 kHz |
| `FilterQ.5` | 6 Filter Res | shown unit | 0.3 .. 10 | 0.70 | 0.30 .. 1.73 .. 10.0 |
| `FilterVelocity.5` | 6 Filter <- Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `FilterRandom.5` | 6 Filter <- Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `DecayDecayType.5` | 6 Envelope Type | on/off |  | Trigger | 0 Trigger, 1 Gate |
| `DecayDecay.5` | 6 Envelope Decay | ms | 5 .. 10000 | 2.00 s | 5.00 ms .. 224 ms .. 10.0 s |
| `VolumePan.5` | 6 Pan | pan -1..1 | -1 .. 1 | C | 50L .. C .. 50R |
| `VolumePanVel.5` | 6 Pan <- Vel | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumePanRand.5` | 6 Pan <- Random | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumeVolume.5` | 6 Volume | shown unit | -36 .. 36 | 0.00 dB | -36.0 dB .. 0.00 dB .. 36.0 dB |
| `VolumeVolumeVel.5` | 6 Volume <- Vel | fraction | 0 .. 1 | 70.0 % | 0.00 % .. 50.0 % .. 100 % |
| `StartStart.6` | 7 Start | shown unit | 0 .. 100 | 0.00 ms | 0.00 ms .. 50.0 ms .. 100 ms |
| `StartTune.6` | 7 Transpose | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `StartVelocity.6` | 7 Transpose <- Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `StartRandom.6` | 7 Transpose <- Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `StartStretchType.6` | 7 Stretch Mode | on/off |  | Stretch Mode A | 0 Stretch Mode A, 1 Stretch Mode B |
| `StartStretch.6` | 7 Stretch Factor | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `StartStretchVel.6` | 7 Stretch <- Vel | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `DecayDrive.6` | 7 Saturator Drive | shown unit | 0 .. 36 | 0.00 | 0.00 .. 18.0 .. 36.0 |
| `FilterType.6` | 7 Filter Type | index into the items |  | LP 1 | 0 LP 1, 1 LP 2, 2 BP 1, 3 BP 2, 4 HP 1, 5 HP 2, 6 Notch |
| `FilterFreq.6` | 7 Filter Freq | shown unit | 30 .. 18500 | 18.5 kHz | 30.0 Hz .. 745 Hz .. 18.5 kHz |
| `FilterQ.6` | 7 Filter Res | shown unit | 0.3 .. 10 | 0.70 | 0.30 .. 1.73 .. 10.0 |
| `FilterVelocity.6` | 7 Filter <- Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `FilterRandom.6` | 7 Filter <- Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `DecayDecayType.6` | 7 Envelope Type | on/off |  | Trigger | 0 Trigger, 1 Gate |
| `DecayDecay.6` | 7 Envelope Decay | shown unit | 5 .. 10000 | 2.00 s | 5.00 ms .. 224 ms .. 10.0 s |
| `VolumePan.6` | 7 Pan | pan -1..1 | -1 .. 1 | C | 50L .. C .. 50R |
| `VolumePanVel.6` | 7 Pan <- Vel | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumePanRand.6` | 7 Pan <- Random | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumeVolume.6` | 7 Volume | shown unit | -36 .. 36 | 0.00 dB | -36.0 dB .. 0.00 dB .. 36.0 dB |
| `VolumeVolumeVel.6` | 7 Volume <- Vel | fraction | 0 .. 1 | 70.0 % | 0.00 % .. 50.0 % .. 100 % |
| `StartStart.7` | 8 Start | shown unit | 0 .. 100 | 0.00 ms | 0.00 ms .. 50.0 ms .. 100 ms |
| `StartTune.7` | 8 Transpose | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `StartVelocity.7` | 8 Transpose <- Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `StartRandom.7` | 8 Transpose <- Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `StartStretchType.7` | 8 Stretch Mode | on/off |  | Stretch Mode A | 0 Stretch Mode A, 1 Stretch Mode B |
| `StartStretch.7` | 8 Stretch Factor | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `StartStretchVel.7` | 8 Stretch <- Vel | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `DecayDrive.7` | 8 Saturator Drive | shown unit | 0 .. 36 | 0.00 | 0.00 .. 18.0 .. 36.0 |
| `FilterType.7` | 8 Filter Type | index into the items |  | LP 1 | 0 LP 1, 1 LP 2, 2 BP 1, 3 BP 2, 4 HP 1, 5 HP 2, 6 Notch |
| `FilterFreq.7` | 8 Filter Freq | Hz | 30 .. 18500 | 18.5 kHz | 30.0 Hz .. 745 Hz .. 18.5 kHz |
| `FilterQ.7` | 8 Filter Res | shown unit | 0.3 .. 10 | 0.70 | 0.30 .. 1.73 .. 10.0 |
| `FilterVelocity.7` | 8 Filter <- Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `FilterRandom.7` | 8 Filter <- Random | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `DecayDecayType.7` | 8 Envelope Type | on/off |  | Trigger | 0 Trigger, 1 Gate |
| `DecayDecay.7` | 8 Envelope Decay | shown unit | 5 .. 10000 | 2.00 s | 5.00 ms .. 224 ms .. 10.0 s |
| `VolumePan.7` | 8 Pan | pan -1..1 | -1 .. 1 | C | 50L .. C .. 50R |
| `VolumePanVel.7` | 8 Pan <- Vel | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumePanRand.7` | 8 Pan <- Random | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumeVolume.7` | 8 Volume | shown unit | -36 .. 36 | 0.00 dB | -36.0 dB .. 0.00 dB .. 36.0 dB |
| `VolumeVolumeVel.7` | 8 Volume <- Vel | fraction | 0 .. 1 | 70.0 % | 0.00 % .. 50.0 % .. 100 % |

## LFO

`<MxDeviceAudioEffect>`, from `dv_all_lfo.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Depth) | Depth | shown unit | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Freq Rate) | Rate | own scale | 0 .. 1 | 1.00 Hz | 0.00 Hz .. 6.30 Hz .. 40.0 Hz |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Hold) | Hold | index into the items |  | Off | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Jitter) | Jitter | shown unit | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Offset) | Offset | shown unit | 0 .. 1 | 0 % | -100 % .. 0 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Phase) | Phase | shown unit | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Re-Trigger) | Re-Trigger | index into the items |  | Off | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Shape) | Shape | index into the items |  | Sine | 0 Sine, 1 Up, 2 Down, 3 Triangle, 4 Square, 5 Random, 6 Bin |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Smooth) | Smooth | shown unit | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Sync Rate) | Rate | index into the items |  | 1 | 24 items: 1/64 .. 32 |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Time Mode) | Time Mode | index into the items |  | Free | 0 Free, 1 Sync |

## Limiter

`<Limiter>`, from `dv_all_limiter.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Gain` | Gain | shown unit | -24 .. 24 | 0.00 dB | -24.0 dB .. 0.00 dB .. 24.0 dB |
| `Ceiling` | Ceiling | shown unit | -24 .. 0 | -0.30 dB | -24.0 dB .. -12.0 dB .. 0.00 dB |
| `Release` | Release time | shown unit | 0.01 .. 3000 | 300 ms | 0.01 ms .. 5.48 ms .. 3.00 s |
| `AutoRelease` | Auto | on/off |  | On | 0 Off, 1 On |
| `LinkChannels` | Link Channels | on/off |  | On | 0 Off, 1 On |
| `Lookahead` | Lookahead | index into the items |  | 3 ms | 0 1.5 ms, 1 3 ms, 2 6 ms |

## Looper

`<Looper>`, from `dv_all_looper.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `State` | State | index into the items |  | Stop | 0 Stop, 1 Record, 2 Play, 3 Overdub |
| `Feedback` | Feedback | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `Reverse` | Reverse | on/off |  | Off | 0 Off, 1 On |
| `Monitor` | Monitor | index into the items |  | Always | 0 Always, 1 Never, 2 Rec/OVR, 3 Rec/OVR/Stop |
| `Pitch` | Speed | shown unit | -36 .. 36 | 0.00 | -36.0 .. 0.00 .. 36.0 |
| `LocalQuantization` | Quantization | index into the items |  | Global | 15 items: Global .. 1/32 |
| `SongControl` | Song Control | index into the items |  | Start Song | 0 None, 1 Start Song, 2 Start & Stop Song |
| `TempoControl` | Tempo Control | index into the items |  | Set & Follow song tempo | 0 None, 1 Follow song tempo, 2 Set & Follow song tempo |

## MIDI Monitor

`<MxDeviceMidiEffect>`, from `dv_all_midi_midi_monitor.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |

## MPE Control

`<MxDeviceMidiEffect>`, from `dv_all_midi_mpe_control.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Pitch Bend On) | Note PB On | index into the items |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Press Default) | Press Default | shown unit | 0 .. 1 | 0 | 0 .. 64 .. 127 |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Pressure On) | Press On | index into the items |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Slide Default) | Slide Default | shown unit | 0 .. 1 | 0 | 0 .. 64 .. 127 |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Slide On) | Slide On | index into the items |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (pitch_Curve1) | Pitch 1 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (pitch_Curve2) | Pitch 2 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (pitch_CurveType) | Pitch Curve | index into the items |  | S Shaped | 0 Straight, 1 S Shaped |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (pitch_Curve_link) | Pitch Link | index into the items |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (pitch_Max) | Pitch Max | shown unit | 0 .. 1 | 127 | 0 .. 64 .. 127 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (pitch_Mid X) | Pitch X | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (pitch_Mid Y) | Pitch Y | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (pitch_Min) | Pitch Min | shown unit | 0 .. 1 | 0 | 0 .. 64 .. 127 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (press_Curve1) | Press 1 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (press_Curve2) | Press 2 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (press_CurveType) | Press Curve | index into the items |  | Straight | 0 Straight, 1 S Shaped |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (press_Curve_link) | Press Link | index into the items |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (press_Max) | Press Max | shown unit | 0 .. 1 | 127 | 0 .. 64 .. 127 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (press_Mid X) | Press X | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (press_Mid Y) | Press Y | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (press_Min) | Press Min | shown unit | 0 .. 1 | 0 | 0 .. 64 .. 127 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (slide_Curve1) | Slide 1 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (slide_Curve2) | Slide 2 | shown unit | 0 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (slide_CurveType) | Slide Curve | index into the items |  | Straight | 0 Straight, 1 S Shaped |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (slide_Curve_link) | Slide Link | index into the items |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (slide_Max) | Slide Max | shown unit | 0 .. 1 | 127 | 0 .. 64 .. 127 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (slide_Mid X) | Slide X | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (slide_Mid Y) | Slide Y | shown unit | 1 .. 1 | 64 | 1 .. 64 .. 126 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (slide_Min) | Slide Min | shown unit | 0 .. 1 | 0 | 0 .. 64 .. 127 |

## Multiband Dynamics

`<MultibandDynamics>`, from `dv_all_multiband_dynamics.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `SplitLowMid` | Low-Mid Crossover | shown unit | 30 .. 3000 | 120 Hz | 30.0 Hz .. 300 Hz .. 3.00 kHz |
| `SplitMidHigh` | Mid-High Crossover | shown unit | 300 .. 15000 | 2.50 kHz | 300 Hz .. 2.12 kHz .. 15.0 kHz |
| `SoftKnee` | Soft Knee On/Off | on/off |  | On | 0 Off, 1 On |
| `EnvelopeIsPeak` | Peak/RMS Mode | on/off |  | RMS | 0 RMS, 1 Peak |
| `OutputGain` | Master Output | shown unit | -24 .. 24 | 0.00 dB | -24.0 dB .. 0.00 dB .. 24.0 dB |
| `GlobalAmount` | Amount | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `GlobalTime` | Time Scaling | fraction | 0.1 .. 10 | 100 % | 10 % .. 100 % .. 1000 % |
| `GainLow` | Output Gain (Low) | shown unit | -24 .. 24 | 0.00 dB | -24.0 dB .. 0.00 dB .. 24.0 dB |
| `GainMid` | Output Gain (Mid) | shown unit | -24 .. 24 | 0.00 dB | -24.0 dB .. 0.00 dB .. 24.0 dB |
| `GainHigh` | Output Gain (High) | shown unit | -24 .. 24 | 0.00 dB | -24.0 dB .. 0.00 dB .. 24.0 dB |
| `InputGainLow` | Input Gain (Low) | shown unit | -24 .. 24 | 0.00 dB | -24.0 dB .. 0.00 dB .. 24.0 dB |
| `InputGainMid` | Input Gain (Mid) | shown unit | -24 .. 24 | 0.00 dB | -24.0 dB .. 0.00 dB .. 24.0 dB |
| `InputGainHigh` | Input Gain (High) | shown unit | -24 .. 24 | 0.00 dB | -24.0 dB .. 0.00 dB .. 24.0 dB |
| `ActiveLow` | Band Activator (Low) | on/off |  | On | 0 Off, 1 On |
| `ActiveMid` | Band Activator (Mid) | on/off |  | On | 0 Off, 1 On |
| `ActiveHigh` | Band Activator (High) | on/off |  | On | 0 Off, 1 On |
| `AboveThresholdLow` | Above Threshold (Low) | shown unit | -80 .. 0 | -20.0 dB | -80.0 dB .. -40.0 dB .. 0.00 dB |
| `AboveThresholdMid` | Above Threshold (Mid) | shown unit | -80 .. 0 | -20.0 dB | -80.0 dB .. -40.0 dB .. 0.00 dB |
| `AboveThresholdHigh` | Above Threshold (High) | shown unit | -80 .. 0 | -20.0 dB | -80.0 dB .. -40.0 dB .. 0.00 dB |
| `BelowThresholdLow` | Below Threshold (Low) | shown unit | -80 .. 0 | -60.0 dB | -80.0 dB .. -40.0 dB .. 0.00 dB |
| `BelowThresholdMid` | Below Threshold (Mid) | shown unit | -80 .. 0 | -60.0 dB | -80.0 dB .. -40.0 dB .. 0.00 dB |
| `BelowThresholdHigh` | Below Threshold (High) | shown unit | -80 .. 0 | -60.0 dB | -80.0 dB .. -40.0 dB .. 0.00 dB |
| `AboveRatioLow` | Above Ratio (Low) | own scale | -1 .. 1 | 1 : 1.00 | 1 : Inf .. 1 : 1.00 .. 1 : 0.50 |
| `AboveRatioMid` | Above Ratio (Mid) | shown unit | -1 .. 1 | 1 : 1.00 | 1 : Inf .. 1 : 1.00 .. 1 : 0.50 |
| `AboveRatioHigh` | Above Ratio (High) | own scale | -1 .. 1 | 1 : 1.00 | 1 : Inf .. 1 : 1.00 .. 1 : 0.50 |
| `BelowRatioLow` | Below Ratio (Low) | own scale | -3 .. 1 | 1 : 1.00 | 1 : 0.25 .. 1 : 0.50 .. 1 : Inf |
| `BelowRatioMid` | Below Ratio (Mid) | own scale | -3 .. 1 | 1 : 1.00 | 1 : 0.25 .. 1 : 0.50 .. 1 : Inf |
| `BelowRatioHigh` | Below Ratio (High) | own scale | -3 .. 1 | 1 : 1.00 | 1 : 0.25 .. 1 : 0.50 .. 1 : Inf |
| `AttackLow` | Attack Time (Low) | shown unit | 0.1 .. 5000 | 50.0 ms | 0.10 ms .. 22.4 ms .. 5.00 s |
| `AttackMid` | Attack Time (Mid) | shown unit | 0.1 .. 5000 | 10.0 ms | 0.10 ms .. 22.4 ms .. 5.00 s |
| `AttackHigh` | Attack Time (High) | shown unit | 0.1 .. 5000 | 5.00 ms | 0.10 ms .. 22.4 ms .. 5.00 s |
| `ReleaseLow` | Release Time (Low) | shown unit | 0.1 .. 5000 | 300 ms | 0.10 ms .. 22.4 ms .. 5.00 s |
| `ReleaseMid` | Release Time (Mid) | shown unit | 0.1 .. 5000 | 200 ms | 0.10 ms .. 22.4 ms .. 5.00 s |
| `ReleaseHigh` | Release Time (High) | shown unit | 0.1 .. 5000 | 100 ms | 0.10 ms .. 22.4 ms .. 5.00 s |
| `SideChain/OnOff` | S/C On | on/off |  | Off | 0 Off, 1 On |
| `SideChain/RoutedInput/Volume` | S/C Gain | linear amplitude | 0.000316228 .. 15.8489 | 0.00 dB | -inf dB .. 4.00 dB .. 24.0 dB |
| `SideChain/DryWet` | S/C Mix | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |

## Note Echo

`<MxDeviceMidiEffect>`, from `dv_all_midi_note_echo.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Beat Division) | Beat Division | index into the items |  | 2 | 0 1, 1 2, 2 3, 3 4, 4 5, 5 6, 6 8, 7 16 |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Beat Offset Percentage) | Beat Offset Percentage | shown unit | 0 .. 1 | 0.00 % | -33.3 % .. 0.00 % .. 33.3 % |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Delay Mode) | Delay Mode | index into the items |  | Sync | 0 Time, 1 Sync |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Feed Delay) | Delay | shown unit | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Feedback) | Fback | shown unit | 0 .. 1 | 50.0 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (MPE On) | MPE On | index into the items |  | Off | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Ms Delay) | Ms Delay | shown unit | 1 .. 1 | 500 ms | 1.00 ms .. 1.00 s .. 2.00 s |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Note PB Feedback) | Note PB Fback | shown unit | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Pitch) | Pitch | shown unit | 0 .. 1 | 0 st | -12 st .. 0 st .. +12 st |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Pressure Feedback) | Press Fback | shown unit | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Slide Feedback) | Slide Fback | shown unit | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Thru/Mute) | Thru/Mute | index into the items |  | Thru | 0 Thru, 1 Mute |

## Note Length

`<MidiNoteLength>`, from `dv_all_midi_note_length.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Mode` | Trigger Mode | on/off |  | Off | 0 Off, 1 On |
| `SyncState` | Sync On | on/off |  | Off | 0 Off, 1 On |
| `SyncedLength` | Synced Length | own scale | 0 .. 9 | 1/24 | 0 .. 1/24 .. 1/4 |
| `TimeLength` | Time Length | shown unit | 10 .. 60000 | 100 ms | 10.0 ms .. 775 ms .. 60.0 s |
| `Gate` | Gate | shown unit | 1 .. 200 | 100 % | 1 % .. 100 % .. 200 % |
| `Balance` | On/Off-Balance | shown unit | 0 .. 100 | 0 % | 0 % .. 50 % .. 100 % |
| `DecayTime` | Decay Time | shown unit | 10 .. 60000 | 60.0 s | 10.0 ms .. 775 ms .. 60.0 s |
| `DecayKeyScale` | Decay Key Scale | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |

## Operator

`<Operator>`, from `dv_all_operator.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `Operator.0/Envelope/AttackTime` | Ae Attack | ms | 0.1 .. 20000 | 0.00 ms | 0.00 ms .. 44.7 ms .. 20.0 s |
| `Operator.0/Envelope/AttackLevel` | Ae Init | linear amplitude | 0.000316228 .. 1 | -inf dB | -inf dB .. -20 dB .. 0.0 dB |
| `Operator.0/Envelope/DecayTime` | Ae Decay | shown unit | 1 .. 60000 | 1.00 s | 1.00 ms .. 245 ms .. 60.0 s |
| `Operator.0/Envelope/DecayLevel` | Ae Peak | linear amplitude | 0.000316228 .. 1 | 0.0 dB | -inf dB .. -20 dB .. 0.0 dB |
| `Operator.0/Envelope/DecaySlope` | Device On | index into the items | -1 .. 1 | On | 0 Off, 1 On |
| `Operator.0/Envelope/SustainLevel` | Ae Sustain | linear amplitude | 0.000316228 .. 1 | 0.0 dB | -inf dB .. -20 dB .. 0.0 dB |
| `Operator.0/Envelope/ReleaseTime` | Ae Release | shown unit | 1 .. 60000 | 400 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `Operator.0/Envelope/LoopMode` | Ae Mode | index into the items |  | None | 0 None, 1 Loop, 2 Beat, 3 Sync, 4 Trigger |
| `Operator.0/Envelope/LoopTime` | Ae Loop | shown unit | 0.2 .. 20000 | 100 ms | 0.20 ms .. 63.2 ms .. 20.0 s |
| `Operator.0/Envelope/RepeatTime` | Ae Retrig | own scale | 0 .. 14 | 1/16 | 1/48 .. 1/4 .. 4 |
| `Operator.0/Envelope/TimeVelScale` | Ae R < Vel | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `Operator.0/Tune/Coarse` | A Coarse | shown unit | 0 .. 48 | 1 | 0.5 .. 24 .. 48 |
| `Operator.0/Tune/Fine` | A Fine | shown unit | 0 .. 1000 | 0 | 0 .. 500 .. 1000 |
| `Operator.0/Tune/VelCoarseScale` | A Freq<Vel | shown unit | -100 .. 100 | 0 | -100 .. 0 .. 100 |
| `Operator.0/Tune/VelCoarseScaleQuantized` | A Quantize | on/off |  | On | 0 Off, 1 On |
| `Operator.0/Tune/FixedFrequencyOn` | A Fix On  | on/off |  | Off | 0 Off, 1 On |
| `Operator.0/Tune/FixedFrequency` | A Fix Freq | shown unit | 10 .. 2000 | 100 Hz | 10.0 Hz .. 141 Hz .. 2.00 kHz |
| `Operator.0/Tune/FixedFrequencyMulti` | A Fix Freq Mul | own scale | 0 .. 5 | 1 | 0 .. 0.01 .. 10 |
| `Operator.0/Volume` | Osc-A Level | linear amplitude | 0.000316228 .. 1 | 0.0 dB | -inf dB .. -20 dB .. 0.0 dB |
| `Operator.0/IsOn` | Osc-A On | on/off |  | On | 0 Off, 1 On |
| `Operator.0/Retrigger` | Osc-A Retrig | on/off |  | On | 0 Off, 1 On |
| `Operator.0/Phase` | Osc-A Phase | shown unit | 0 .. 100 | 0 % | 0 % .. 50 % .. 100 % |
| `Operator.0/LfoOn` | Osc-A < LFO | on/off |  | On | 0 Off, 1 On |
| `Operator.0/PitchEnvOn` | Osc-A < Pe | on/off |  | On | 0 Off, 1 On |
| `Operator.0/VelScale` | Osc-A Lev < Vel | shown unit | -100 .. 100 | 50 % | -100 % .. 0 % .. 100 % |
| `Operator.0/KeyScale` | Osc-A Lev < Key | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `Operator.0/WaveForm` | Osc-A Wave | index into the items |  | Sine | 23 items: Sine .. User |
| `Operator.0/Feedback` | Osc-A Feedb | shown unit | 0 .. 100 | 0 % | 0 % .. 50 % .. 100 % |
| `Operator.1/Envelope/AttackTime` | Be Attack | shown unit | 0.1 .. 20000 | 0.00 ms | 0.00 ms .. 44.7 ms .. 20.0 s |
| `Operator.1/Envelope/AttackLevel` | Be Init | linear amplitude | 0.000316228 .. 1 | -inf dB | -inf dB .. -20 dB .. 0.0 dB |
| `Operator.1/Envelope/DecayTime` | Be Decay | ms | 1 .. 60000 | 400 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `Operator.1/Envelope/DecayLevel` | Be Peak | linear amplitude | 0.000316228 .. 1 | 0.0 dB | -inf dB .. -20 dB .. 0.0 dB |
| `Operator.1/Envelope/SustainLevel` | Be Sustain | linear amplitude | 0.000316228 .. 1 | -24 dB | -inf dB .. -20 dB .. 0.0 dB |
| `Operator.1/Envelope/ReleaseTime` | Be Release | ms | 1 .. 60000 | 400 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `Operator.1/Envelope/LoopMode` | Be Mode | index into the items |  | None | 0 None, 1 Loop, 2 Beat, 3 Sync, 4 Trigger |
| `Operator.1/Envelope/LoopTime` | Be Loop | ms | 0.2 .. 20000 | 100 ms | 0.20 ms .. 63.2 ms .. 20.0 s |
| `Operator.1/Envelope/RepeatTime` | Be Retrig | own scale | 0 .. 14 | 1/16 | 1/48 .. 1/4 .. 4 |
| `Operator.1/Envelope/TimeVelScale` | Be R < Vel | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `Operator.1/Tune/Coarse` | B Coarse | shown unit | 0 .. 48 | 1 | 0.5 .. 24 .. 48 |
| `Operator.1/Tune/Fine` | B Fine | shown unit | 0 .. 1000 | 0 | 0 .. 500 .. 1000 |
| `Operator.1/Tune/VelCoarseScale` | B Freq<Vel | shown unit | -100 .. 100 | 0 | -100 .. 0 .. 100 |
| `Operator.1/Tune/VelCoarseScaleQuantized` | B Quantize | on/off |  | On | 0 Off, 1 On |
| `Operator.1/Tune/FixedFrequencyOn` | B Fix On  | on/off |  | Off | 0 Off, 1 On |
| `Operator.1/Tune/FixedFrequency` | B Fix Freq | shown unit | 10 .. 2000 | 100 Hz | 10.0 Hz .. 141 Hz .. 2.00 kHz |
| `Operator.1/Tune/FixedFrequencyMulti` | B Fix Freq Mul | own scale | 0 .. 5 | 1 | 0 .. 0.01 .. 10 |
| `Operator.1/Volume` | Osc-B Level | linear amplitude | 0.000316228 .. 1 | -inf dB | -inf dB .. -20 dB .. 0.0 dB |
| `Operator.1/IsOn` | Osc-B On | on/off |  | On | 0 Off, 1 On |
| `Operator.1/Retrigger` | Osc-B Retrig | on/off |  | On | 0 Off, 1 On |
| `Operator.1/Phase` | Osc-B Phase | shown unit | 0 .. 100 | 0 % | 0 % .. 50 % .. 100 % |
| `Operator.1/LfoOn` | Osc-B < LFO | on/off |  | On | 0 Off, 1 On |
| `Operator.1/PitchEnvOn` | Osc-B < Pe | on/off |  | On | 0 Off, 1 On |
| `Operator.1/VelScale` | Osc-B Lev < Vel | shown unit | -100 .. 100 | 50 % | -100 % .. 0 % .. 100 % |
| `Operator.1/KeyScale` | Osc-B Lev < Key | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `Operator.1/WaveForm` | Osc-B Wave | index into the items |  | Sine | 23 items: Sine .. User |
| `Operator.1/Feedback` | Osc-B Feedb | shown unit | 0 .. 100 | 0 % | 0 % .. 50 % .. 100 % |
| `Operator.2/Envelope/AttackTime` | Ce Attack | shown unit | 0.1 .. 20000 | 0.00 ms | 0.00 ms .. 44.7 ms .. 20.0 s |
| `Operator.2/Envelope/AttackLevel` | Ce Init | linear amplitude | 0.000316228 .. 1 | -inf dB | -inf dB .. -20 dB .. 0.0 dB |
| `Operator.2/Envelope/DecayTime` | Ce Decay | shown unit | 1 .. 60000 | 400 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `Operator.2/Envelope/DecayLevel` | Ce Peak | linear amplitude | 0.000316228 .. 1 | 0.0 dB | -inf dB .. -20 dB .. 0.0 dB |
| `Operator.2/Envelope/SustainLevel` | Osc-C Level | linear amplitude | 0.000316228 .. 1 | -inf dB | -inf dB .. -20 dB .. 0.0 dB |
| `Operator.2/Envelope/ReleaseTime` | Ce Release | shown unit | 1 .. 60000 | 400 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `Operator.2/Envelope/LoopMode` | Ce Mode | index into the items |  | None | 0 None, 1 Loop, 2 Beat, 3 Sync, 4 Trigger |
| `Operator.2/Envelope/LoopTime` | Ce Loop | shown unit | 0.2 .. 20000 | 100 ms | 0.20 ms .. 63.2 ms .. 20.0 s |
| `Operator.2/Envelope/RepeatTime` | Ce Retrig | own scale | 0 .. 14 | 1/16 | 1/48 .. 1/4 .. 4 |
| `Operator.2/Envelope/TimeVelScale` | Ce R < Vel | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `Operator.2/Tune/Coarse` | C Coarse | shown unit | 0 .. 48 | 1 | 0.5 .. 24 .. 48 |
| `Operator.2/Tune/Fine` | C Fine | shown unit | 0 .. 1000 | 0 | 0 .. 500 .. 1000 |
| `Operator.2/Tune/VelCoarseScale` | C Freq<Vel | shown unit | -100 .. 100 | 0 | -100 .. 0 .. 100 |
| `Operator.2/Tune/VelCoarseScaleQuantized` | C Quantize | on/off |  | On | 0 Off, 1 On |
| `Operator.2/Tune/FixedFrequencyOn` | C Fix On  | on/off |  | Off | 0 Off, 1 On |
| `Operator.2/Tune/FixedFrequency` | C Fix Freq | shown unit | 10 .. 2000 | 100 Hz | 10.0 Hz .. 141 Hz .. 2.00 kHz |
| `Operator.2/Tune/FixedFrequencyMulti` | C Fix Freq Mul | shown unit | 0 .. 5 | 1 | 0 .. 0.01 .. 10 |
| `Operator.2/IsOn` | Osc-C On | on/off |  | On | 0 Off, 1 On |
| `Operator.2/Retrigger` | Osc-C Retrig | on/off |  | On | 0 Off, 1 On |
| `Operator.2/Phase` | Osc-C Phase | shown unit | 0 .. 100 | 0 % | 0 % .. 50 % .. 100 % |
| `Operator.2/LfoOn` | Osc-C < LFO | on/off |  | On | 0 Off, 1 On |
| `Operator.2/PitchEnvOn` | Osc-C < Pe | on/off |  | On | 0 Off, 1 On |
| `Operator.2/VelScale` | Osc-C Lev < Vel | shown unit | -100 .. 100 | 50 % | -100 % .. 0 % .. 100 % |
| `Operator.2/KeyScale` | Osc-C Lev < Key | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `Operator.2/WaveForm` | Osc-C Wave | index into the items |  | Sine | 23 items: Sine .. User |
| `Operator.2/Feedback` | Osc-C Feedb | shown unit | 0 .. 100 | 0 % | 0 % .. 50 % .. 100 % |
| `Operator.3/Envelope/AttackTime` | De Attack | ms | 0.1 .. 20000 | 0.00 ms | 0.00 ms .. 44.7 ms .. 20.0 s |
| `Operator.3/Envelope/AttackLevel` | De Init | linear amplitude | 0.000316228 .. 1 | -inf dB | -inf dB .. -20 dB .. 0.0 dB |
| `Operator.3/Envelope/DecayTime` | De Decay | shown unit | 1 .. 60000 | 400 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `Operator.3/Envelope/DecayLevel` | De Peak | linear amplitude | 0.000316228 .. 1 | 0.0 dB | -inf dB .. -20 dB .. 0.0 dB |
| `Operator.3/Envelope/SustainLevel` | De Sustain | linear amplitude | 0.000316228 .. 1 | -24 dB | -inf dB .. -20 dB .. 0.0 dB |
| `Operator.3/Envelope/ReleaseTime` | De Release | shown unit | 1 .. 60000 | 400 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `Operator.3/Envelope/LoopMode` | De Mode | index into the items |  | None | 0 None, 1 Loop, 2 Beat, 3 Sync, 4 Trigger |
| `Operator.3/Envelope/LoopTime` | De Loop | shown unit | 0.2 .. 20000 | 100 ms | 0.20 ms .. 63.2 ms .. 20.0 s |
| `Operator.3/Envelope/RepeatTime` | De Retrig | own scale | 0 .. 14 | 1/16 | 1/48 .. 1/4 .. 4 |
| `Operator.3/Envelope/TimeVelScale` | De R < Vel | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `Operator.3/Tune/Coarse` | D Coarse | shown unit | 0 .. 48 | 1 | 0.5 .. 24 .. 48 |
| `Operator.3/Tune/Fine` | D Fine | shown unit | 0 .. 1000 | 0 | 0 .. 500 .. 1000 |
| `Operator.3/Tune/VelCoarseScale` | D Freq<Vel | shown unit | -100 .. 100 | 0 | -100 .. 0 .. 100 |
| `Operator.3/Tune/VelCoarseScaleQuantized` | D Quantize | on/off |  | On | 0 Off, 1 On |
| `Operator.3/Tune/FixedFrequencyOn` | D Fix On  | on/off |  | Off | 0 Off, 1 On |
| `Operator.3/Tune/FixedFrequency` | D Fix Freq | shown unit | 10 .. 2000 | 100 Hz | 10.0 Hz .. 141 Hz .. 2.00 kHz |
| `Operator.3/Tune/FixedFrequencyMulti` | D Fix Freq Mul | own scale | 0 .. 5 | 1 | 0 .. 0.01 .. 10 |
| `Operator.3/Volume` | Osc-D Level | linear amplitude | 0.000316228 .. 1 | -inf dB | -inf dB .. -20 dB .. 0.0 dB |
| `Operator.3/IsOn` | Osc-D On | on/off |  | On | 0 Off, 1 On |
| `Operator.3/Retrigger` | Osc-D Retrig | on/off |  | On | 0 Off, 1 On |
| `Operator.3/Phase` | Osc-D Phase | shown unit | 0 .. 100 | 0 % | 0 % .. 50 % .. 100 % |
| `Operator.3/LfoOn` | Osc-D < LFO | on/off |  | On | 0 Off, 1 On |
| `Operator.3/PitchEnvOn` | Osc-D < Pe | on/off |  | On | 0 Off, 1 On |
| `Operator.3/VelScale` | Osc-D Lev < Vel | shown unit | -100 .. 100 | 50 % | -100 % .. 0 % .. 100 % |
| `Operator.3/KeyScale` | Osc-D Lev < Key | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `Operator.3/WaveForm` | Osc-D Wave | index into the items |  | Sine | 23 items: Sine .. User |
| `Operator.3/Feedback` | Osc-D Feedb | shown unit | 0 .. 100 | 0 % | 0 % .. 50 % .. 100 % |
| `Globals/Algorithm` | Algorithm | index into the items |  | Alg. 1 | 0 Alg. 1, 1 Alg. 2, 2 Alg. 3, 3 Alg. 4, 4 Alg. 5, 5 Alg. 6, 6 Alg. 7, 7 Alg. 8, 8 Alg. 9, 9 Alg. 10, 10 Alg. 11 |
| `Globals/Transpose` | Transpose | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `Globals/PitchBendRange` | PB Range | shown unit | 0 .. 24 | +5 st | 0 st .. +12 st .. +24 st |
| `Globals/Volume` | Volume | linear amplitude | 0.000316228 .. 1.99526 | -18 dB | -inf dB .. -14 dB .. 6.0 dB |
| `Globals/Panorama` | Panorama | pan -1..1 | -1 .. 1 | C | 50L .. C .. 50R |
| `Globals/PanoramaKeyScale` | Pan < Key | shown unit | 0 .. 100 | 0 | 0 .. 50 .. 100 |
| `Globals/PanoramaRndScale` | Pan < Rnd | shown unit | 0 .. 100 | 0 | 0 .. 50 .. 100 |
| `Globals/Tone` | Tone | fraction | 0 .. 1 | 70 % | 0.0 % .. 50 % .. 100 % |
| `Globals/SpreadAmount` | Spread | shown unit | 0 .. 100 | 0 % | 0 % .. 50 % .. 100 % |
| `Globals/PortamentoOn` | Glide On | on/off |  | Off | 0 Off, 1 On |
| `Globals/PortamentoTime` | Glide Time | shown unit | 0.1 .. 10000 | 50.0 ms | 0.10 ms .. 31.6 ms .. 10.0 s |
| `Lfo/LfoOn` | LFO On | on/off |  | Off | 0 Off, 1 On |
| `Lfo/LfoType` | LFO Type | index into the items |  | Sine | 0 Sine, 1 Square, 2 Triangle, 3 SwUp, 4 SwDown, 5 S&H, 6 Noise |
| `Lfo/LfoRange` | LFO Range | index into the items |  | Low | 0 Low, 1 High, 2 Sync |
| `Lfo/LfoRate` | LFO Rate | shown unit | 0 .. 127 | 100.00 | 0.00 .. 63.50 .. 127.00 |
| `Lfo/LfoRateSynced` | LFO Sync | own scale | 0 .. 14 | 1/16 | 1/48 .. 1/4 .. 4 |
| `Lfo/LfoRateKeyScale` | LFO R < K | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Lfo/LfoRetrigger` | LFO Retrigger | on/off |  | On | 0 Off, 1 On |
| `Lfo/LfoAmount` | LFO Amt | fraction | 0 .. 1 | 10 % | 0.0 % .. 50 % .. 100 % |
| `Lfo/LfoAmountA` | LFO Amt A | shown unit | -100 .. 100 | 100 % | -100 % .. 0 % .. 100 % |
| `Lfo/LfoAmountVelScale` | LFO < Vel | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Lfo/LfoEnv/AttackTime` | Le Attack | shown unit | 0.1 .. 20000 | 0.00 ms | 0.00 ms .. 44.7 ms .. 20.0 s |
| `Lfo/LfoEnv/AttackLevel` | Ce Sustain | linear amplitude | 0.000316228 .. 1 | -24 dB | -inf dB .. -20 dB .. 0.0 dB |
| `Lfo/LfoEnv/DecayTime` | Le Decay | shown unit | 1 .. 60000 | 600 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `Lfo/LfoEnv/DecayLevel` | Le Peak | linear amplitude | 0.000316228 .. 1 | 0.0 dB | -inf dB .. -20 dB .. 0.0 dB |
| `Lfo/LfoEnv/SustainLevel` | Le Sustain | linear amplitude | 0.000316228 .. 1 | 0.0 dB | -inf dB .. -20 dB .. 0.0 dB |
| `Lfo/LfoEnv/ReleaseTime` | Le Release | shown unit | 1 .. 60000 | 50.0 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `Lfo/LfoEnv/ReleaseLevel` | Le End | linear amplitude | 0.000316228 .. 1 | -inf dB | -inf dB .. -20 dB .. 0.0 dB |
| `Lfo/LfoEnv/LoopMode` | Le Mode | index into the items |  | None | 0 None, 1 Loop, 2 Beat, 3 Sync, 4 Trigger |
| `Lfo/LfoEnv/LoopTime` | Le Loop | shown unit | 0.2 .. 20000 | 100 ms | 0.20 ms .. 63.2 ms .. 20.0 s |
| `Lfo/LfoEnv/RepeatTime` | Le Retrig | own scale | 0 .. 14 | 1/16 | 1/48 .. 1/4 .. 4 |
| `Lfo/LfoEnv/TimeVelScale` | Le R < Vel | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `Lfo/LfoPitchEnvOn` | LFO < Pe | on/off |  | On | 0 Off, 1 On |
| `Lfo/ModDst/Amount` | LFO Amt B | shown unit | -100 .. 100 | 100 % | -100 % .. 0 % .. 100 % |
| `Lfo/ModDst/Connection` | LFO Dst B | index into the items |  | Off | 24 items: Off .. Time |
| `PitchEnv/PitchEnvOn` | Pe On | on/off |  | Off | 0 Off, 1 On |
| `PitchEnv/PitchEnv/AttackTime` | Pe Attack | shown unit | 0.1 .. 20000 | 0.00 ms | 0.00 ms .. 44.7 ms .. 20.0 s |
| `PitchEnv/PitchEnv/AttackLevel` | Pe Init | shown unit | -48 .. 48 | +12 st | -48 st .. 0 st .. +48 st |
| `PitchEnv/PitchEnv/AttackSlope` | Pe A Slope | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `PitchEnv/PitchEnv/DecayTime` | Pe Decay | ms | 1 .. 60000 | 400 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `PitchEnv/PitchEnv/DecayLevel` | Pe Peak | shown unit | -48 .. 48 | +12 st | -48 st .. 0 st .. +48 st |
| `PitchEnv/PitchEnv/DecaySlope` | Pe D Slope | fraction | -1 .. 1 | 100 % | -100 % .. 0.0 % .. 100 % |
| `PitchEnv/PitchEnv/SustainLevel` | Pe Sustain | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `PitchEnv/PitchEnv/ReleaseTime` | Pe Release | shown unit | 1 .. 60000 | 50.0 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `PitchEnv/PitchEnv/ReleaseLevel` | Pe End | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `PitchEnv/PitchEnv/ReleaseSlope` | Pe R Slope | fraction | -1 .. 1 | 100 % | -100 % .. 0.0 % .. 100 % |
| `PitchEnv/PitchEnv/LoopMode` | Pe Mode | index into the items |  | None | 0 None, 1 Loop, 2 Beat, 3 Sync, 4 Trigger |
| `PitchEnv/PitchEnv/LoopTime` | Pe Loop | ms | 0.2 .. 20000 | 100 ms | 0.20 ms .. 63.2 ms .. 20.0 s |
| `PitchEnv/PitchEnv/RepeatTime` | Pe Retrig | own scale | 0 .. 14 | 1/16 | 1/48 .. 1/4 .. 4 |
| `PitchEnv/PitchEnv/TimeVelScale` | Pe R < Vel | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `PitchEnv/PitchEnv/EnvelopeAmount` | Pe Amount | fraction | -1 .. 1 | 100 % | -100 % .. 0.0 % .. 100 % |
| `PitchEnv/PitchEnvAmountA` | Pe Amt A | shown unit | -100 .. 100 | 100 % | -100 % .. 0 % .. 100 % |
| `PitchEnv/ModDst/Amount` | Pe Amt B | shown unit | -100 .. 100 | 100 % | -100 % .. 0 % .. 100 % |
| `PitchEnv/ModDst/Connection` | Pe Dst B | index into the items |  | Off | 24 items: Off .. Time |
| `EnvScale/EnvTime` | Time | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `EnvScale/EnvTimeKeyScale` | Time < Key | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `Filter/OnOff` | Filter On | on/off |  | On | 0 Off, 1 On |
| `Filter/Type` | Filter Type | index into the items |  | Lowpass | 0 Lowpass, 1 Highpass, 2 Bandpass, 3 Notch, 4 Morph |
| `Filter/CircuitLpHp` | Filter Circuit - LP/HP | index into the items |  | Clean | 0 Clean, 1 OSR, 2 MS2, 3 SMP, 4 PRD |
| `Filter/CircuitBpNoMo` | Filter Circuit - BP/NO/Morph | index into the items |  | Clean | 0 Clean, 1 OSR |
| `Filter/Slope` | Filter Slope | on/off |  | 24 dB | 0 12 dB, 1 24 dB |
| `Filter/Frequency` | Filter Freq | shown unit | 30 .. 18500 | 12.0 kHz | 30.0 Hz .. 745 Hz .. 18.5 kHz |
| `Filter/Resonance` | Filter Res | fraction | 0 .. 1.25 | 28 % | 0.0 % .. 62 % .. 125 % |
| `Filter/Morph` | Filter Morph | own scale | 0 .. 1 | 0 lp/bp | 0 lp/bp .. 0 hp/no .. 100 no/lp |
| `Filter/Drive` | Filter Drive | shown unit | 0 .. 24 | 0.00 dB | 0.00 dB .. 12.0 dB .. 24.0 dB |
| `Filter/FrequencyVelScale` | Filt < Vel | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `Filter/FrequencyKeyScale` | Filt < Key | shown unit | -200 .. 200 | 100 % | -200 % .. 0 % .. 200 % |
| `Filter/EnvelopeAmount` | Fe Amount | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `Filter/Envelope/AttackTime` | Fe Attack | shown unit | 0.1 .. 20000 | 0.00 ms | 0.00 ms .. 44.7 ms .. 20.0 s |
| `Filter/Envelope/AttackLevel` | Fe Init | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Filter/Envelope/AttackSlope` | Fe A Slope | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Filter/Envelope/DecayTime` | Fe Decay | ms | 1 .. 60000 | 600 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `Filter/Envelope/DecayLevel` | Fe Peak | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `Filter/Envelope/DecaySlope` | Fe D Slope | fraction | -1 .. 1 | 100 % | -100 % .. 0.0 % .. 100 % |
| `Filter/Envelope/SustainLevel` | Fe Sustain | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Filter/Envelope/ReleaseTime` | Fe Release | shown unit | 1 .. 60000 | 50.0 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `Filter/Envelope/ReleaseLevel` | Fe End | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Filter/Envelope/ReleaseSlope` | Fe R Slope | fraction | -1 .. 1 | 100 % | -100 % .. 0.0 % .. 100 % |
| `Filter/Envelope/LoopMode` | Fe Mode | index into the items |  | None | 0 None, 1 Loop, 2 Beat, 3 Sync, 4 Trigger |
| `Filter/Envelope/LoopTime` | Fe Loop | ms | 0.2 .. 20000 | 100 ms | 0.20 ms .. 63.2 ms .. 20.0 s |
| `Filter/Envelope/RepeatTime` | Fe Retrig | own scale | 0 .. 14 | 1/16 | 1/48 .. 1/4 .. 4 |
| `Filter/Envelope/TimeVelScale` | Fe R < Vel | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `Filter/LfoOn` | Filt < LFO | on/off |  | Off | 0 Off, 1 On |
| `Shaper/Type` | Shaper Type | index into the items |  | Off | 0 Off, 1 Soft, 2 Hard, 3 Sine, 4 4Bit |
| `Shaper/DryWet` | Shaper Mix | shown unit | 0 .. 100 | 100 % | 0 % .. 50 % .. 100 % |
| `Shaper/Drive` | Shaper Drive | shown unit | -12 .. 12 | 0.00 dB | -12.0 dB .. 0.00 dB .. 12.0 dB |
| (no record) | Le Init | | | -inf dB | |

Records not offered by the Live API (23): `On`, `Operator.0/Envelope/AttackSlope`, `Operator.0/Envelope/ReleaseLevel`, `Operator.0/Envelope/ReleaseSlope`, `Operator.1/Envelope/AttackSlope`, `Operator.1/Envelope/DecaySlope`, `Operator.1/Envelope/ReleaseLevel`, `Operator.1/Envelope/ReleaseSlope`, `Operator.2/Envelope/AttackSlope`, `Operator.2/Envelope/DecaySlope`, `Operator.2/Envelope/ReleaseLevel`, `Operator.2/Envelope/ReleaseSlope`, `Operator.2/Volume`, `Operator.3/Envelope/AttackSlope`, `Operator.3/Envelope/DecaySlope`, `Operator.3/Envelope/ReleaseLevel`, `Operator.3/Envelope/ReleaseSlope`, `Lfo/LfoEnv/AttackSlope`, `Lfo/LfoEnv/DecaySlope`, `Lfo/LfoEnv/ReleaseSlope`, `EnvScale/EnvTimeIncludeAttack`, `Filter/LegacyType`, `Filter/LegacyQ`.

## Overdrive

`<Overdrive>`, from `dv_all_overdrive.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `MidFreq` | Filter Freq | Hz | 50 .. 20000 | 1.25 kHz | 50.0 Hz .. 1.00 kHz .. 20.0 kHz |
| `BandWidth` | Filter Width | shown unit | 0.5 .. 9 | 6.50 | 0.50 .. 4.75 .. 9.00 |
| `Drive` | Drive | shown unit | 0 .. 100 | 50 % | 0 % .. 50 % .. 100 % |
| `DryWet` | Dry/Wet | shown unit | 0 .. 100 | 50 % | 0 % .. 50 % .. 100 % |
| `Tone` | Tone | shown unit | 0 .. 100 | 50 % | 0 % .. 50 % .. 100 % |
| `PreserveDynamics` | Preserve Dynamics | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |

## Pedal

`<Pedal>`, from `dv_all_pedal.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Type` | Type | index into the items |  | Overdrive | 0 Overdrive, 1 Distortion, 2 Fuzz |
| `Gain` | Gain | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Output` | Output | shown unit | -20 .. 20 | 0.00 dB | -20.0 dB .. 0.00 dB .. 20.0 dB |
| `Bass` | Bass | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Mid` | Mid | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Treble` | Treble | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `MidFreq` | Mid Freq | index into the items |  | Mid | 0 Low, 1 Mid, 2 High |
| `Sub` | Sub | on/off |  | Off | 0 Off, 1 On |
| `DryWet` | Dry/Wet | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |

## Phaser-Flanger

`<PhaserNew>`, from `dv_all_phaser_flanger.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Modulation_Amount` | Amount | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `Modulation_Waveform` | Mod Wave | index into the items |  | Triangle | 0 Sine, 1 Triangle, 2 Triangle Analog, 3 Triangle 8, 4 Triangle 16, 5 Saw Up, 6 Saw Down, 7 Rectangle, 8 Random, 9 Random S&H |
| `Modulation_Frequency` | Mod Freq | shown unit | 0.01 .. 40 | 0.20 Hz | 0.01 Hz .. 0.63 Hz .. 40.0 Hz |
| `Modulation_Frequency2` | Mod Freq 2 | shown unit | 0.01 .. 40 | 0.20 Hz | 0.01 Hz .. 0.63 Hz .. 40.0 Hz |
| `Modulation_Sync` | Mod Sync | on/off |  | On | 0 Off, 1 On |
| `Modulation_Sync2` | Mod Sync 2 | on/off |  | On | 0 Off, 1 On |
| `Modulation_SyncedRate` | Mod Rate | own scale | 0 .. 21 | 2 | 8 .. 5/16 .. 1/64 |
| `Modulation_SyncedRate2` | Mod Rate 2 | own scale | 0 .. 21 | 2 | 8 .. 5/16 .. 1/64 |
| `Modulation_PhaseOffset` | Mod Phase | shown unit | 0 .. 360 | 180 deg | 0.0 deg .. 180 deg .. 360 deg |
| `Modulation_SpinEnabled` | Spin Enabled | on/off |  | Off | 0 Off, 1 On |
| `Modulation_Spin` | Spin | fraction | 0 .. 0.5 | 0.0 % | 0.0 % .. 25 % .. 50 % |
| `Modulation_DutyCycle` | Duty Cycle | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Modulation_LfoBlend` | Lfo Blend | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Modulation_EnvelopeEnabled` | Env Enabled | on/off |  | On | 0 Off, 1 On |
| `Modulation_EnvelopeAmount` | Env Amount | shown unit | -1 .. 1 | 0.00  | -1.00  .. 0.00  .. 1.00  |
| `Modulation_EnvelopeAttack` | Env Attack | s | 0.0001 .. 0.03 | 6.00 ms | 0.10 ms .. 15.0 ms .. 30.0 ms |
| `Modulation_EnvelopeRelease` | Env Release | s | 0.0001 .. 0.4 | 200 ms | 0.10 ms .. 200 ms .. 400 ms |
| `Mode` | Mode | index into the items |  | Phaser | 0 Phaser, 1 Flanger, 2 Doubler |
| `Notches` | Notches | shown unit | 1 .. 42 | 4  | 1  .. 22  .. 42  |
| `FlangerDelayTime` | Flange Time | s | 0.0001 .. 0.02 | 2.50 ms | 0.10 ms .. 1.41 ms .. 20.0 ms |
| `DoublerDelayTime` | Doubler Time | s | 0.02 .. 0.15 | 80.0 ms | 20.0 ms .. 54.8 ms .. 150 ms |
| `ModulationBlend` | Mod Blend | shown unit | 0 .. 1 | 0.00  | 0.00  .. 0.50  .. 1.00  |
| `CenterFrequency` | Center Freq | shown unit | 70 .. 18500 | 1.00 kHz | 70.0 Hz .. 1.14 kHz .. 18.5 kHz |
| `Spread` | Spread | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Feedback` | Feedback | fraction | 0 .. 0.99 | 0.0 % | 0.0 % .. 50 % .. 99 % |
| `Warmth` | Warmth | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `SafeBassFrequency` | Safe Freq | shown unit | 5 .. 3000 | 100 Hz | 5.00 Hz .. 122 Hz .. 3.00 kHz |
| `InvertWet` | FB Inv | on/off |  | Off | 0 Off, 1 On |
| `OutputGain` | Output Gain | linear amplitude | 0 .. 2 | 0.0 dB | -inf dB .. -6.0 dB .. 6.0 dB |
| `DryWet` | Dry/Wet | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |

## Pitch

`<MidiPitcher>`, from `dv_all_midi_pitch.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Pitch` | Pitch | shown unit | -128 .. 128 | 0 st | -128 st .. 0 st .. +128 st |
| `Lowest` | Lowest | own scale | 0 .. 127 | C-2 | C-2 .. D#3 .. G8 |
| `Range` | Range | shown unit | 0 .. 127 | +127 st | 0 st .. +63 st .. +127 st |

## Random

`<MidiRandom>`, from `dv_all_midi_random.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Chance` | Chance | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Choices` | Choices | shown unit | 1 .. 24 | 12 | 1 .. 12 .. 24 |
| `Scale` | Scale | shown unit | 1 .. 24 | 1 | 1 .. 12 .. 24 |
| `Sign` | Sign | index into the items |  | Add | 0 Add, 1 Sub, 2 Bi |
| `Alternate` | Mode | on/off |  | Rnd | 0 Rnd, 1 Alt |

## Redux

`<Redux2>`, from `dv_all_redux.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `SampleRate` | Sample Rate | Hz | 20 .. 40000 | 40.0 kHz | 20.0 Hz .. 3.99 kHz .. 40.0 kHz |
| `Jitter` | Jitter | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 25 % .. 100 % |
| `BitDepth` | Bit Depth | shown unit | 1 .. 16 | 16  | 1  .. 9  .. 16  |
| `QuantizerShape` | Quantizer Shape | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `QuantizerDcShift` | DC Shift | on/off |  | Off | 0 Off, 1 On |
| `EnablePreFilter` | Pre-Filter On | on/off |  | Off | 0 Off, 1 On |
| `EnablePostFilter` | Post-Filter On | on/off |  | Off | 0 Off, 1 On |
| `PostFilterValue` | Post-Filter | shown unit | -4 .. 4 | 0.00  | -4.00  .. 0.00  .. 4.00  |
| `DryWet` | Dry/Wet | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |

## Resonators

`<Resonator>`, from `dv_all_resonators.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `InFilterOn` | Filter On | on/off |  | On | 0 Off, 1 On |
| `InFilterFreq` | Frequency | shown unit | 50 .. 8000 | 500 Hz | 50.0 Hz .. 632 Hz .. 8.00 kHz |
| `InFilterMode` | Filter Type | index into the items |  | band pass | 0 low pass, 1 high pass, 2 band pass, 3 notch |
| `ResMode` | Mode | on/off |  | Mode A | 0 Mode B, 1 Mode A |
| `ResDecay` | Decay | shown unit | 0 .. 100 | 50.0 | 0.00 .. 50.0 .. 100 |
| `ResConst` | Const | on/off |  | On | 0 Off, 1 On |
| `ResColor` | Color | shown unit | 0 .. 100 | 90.0 | 0.00 .. 50.0 .. 100 |
| `Width` | Width | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `DryWet` | Dry/Wet | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `GlobalGain` | Global Gain | shown unit | -15 .. 15 | 0.00 dB | -15.0 dB .. 0.00 dB .. 15.0 dB |
| `ResOn1` | I On | on/off |  | On | 0 Off, 1 On |
| `ResNote` | I Note | own scale | 12 .. 84 | C2 | C-1 .. C2 .. C5 |
| `ResTune1` | I Tune | shown unit | -50 .. 50 | 0 | -50 .. 0 .. 50 |
| `ResGain1` | I Gain | linear amplitude | 0.000316228 .. 1.99526 | 0.00 dB | -inf dB .. -14.0 dB .. 6.00 dB |
| `ResOn2` | II On | on/off |  | On | 0 Off, 1 On |
| `ResPitch2` | II Pitch | shown unit | -24 .. 24 | 0 st | -24 st .. 0 st .. +24 st |
| `ResTune2` | II Tune | shown unit | -50 .. 50 | 0 | -50 .. 0 .. 50 |
| `ResGain2` | II Gain | linear amplitude | 0.000316228 .. 1.99526 | 0.00 dB | -inf dB .. -14.0 dB .. 6.00 dB |
| `ResOn3` | III On | on/off |  | On | 0 Off, 1 On |
| `ResPitch3` | III Pitch | shown unit | -24 .. 24 | 0 st | -24 st .. 0 st .. +24 st |
| `ResTune3` | III Tune | shown unit | -50 .. 50 | 0 | -50 .. 0 .. 50 |
| `ResGain3` | III Gain | linear amplitude | 0.000316228 .. 1.99526 | 0.00 dB | -inf dB .. -14.0 dB .. 6.00 dB |
| `ResOn4` | IV On | on/off |  | On | 0 Off, 1 On |
| `ResPitch4` | IV Pitch | shown unit | -24 .. 24 | 0 st | -24 st .. 0 st .. +24 st |
| `ResTune4` | IV Tune | own scale | -50 .. 50 | 0 | -50 .. 0 .. 50 |
| `ResGain4` | IV Gain | linear amplitude | 0.000316228 .. 1.99526 | 0.00 dB | -inf dB .. -14.0 dB .. 6.00 dB |
| `ResOn5` | V On | on/off |  | On | 0 Off, 1 On |
| `ResPitch5` | V Pitch | shown unit | -24 .. 24 | 0 st | -24 st .. 0 st .. +24 st |
| `ResTune5` | V Tune | own scale | -50 .. 50 | 0 | -50 .. 0 .. 50 |
| `ResGain5` | V Gain | linear amplitude | 0.000316228 .. 1.99526 | 0.00 dB | -inf dB .. -14.0 dB .. 6.00 dB |

## Reverb

`<Reverb>`, from `dv_all_reverb.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `PreDelay` | Predelay | shown unit | 0.5 .. 250 | 2.50 ms | 0.50 ms .. 11.2 ms .. 250 ms |
| `BandHighOn` | In LowCut On | on/off |  | Off | 0 Off, 1 On |
| `BandLowOn` | In HighCut On | on/off |  | On | 0 Off, 1 On |
| `BandFreq` | In Filter Freq | shown unit | 50 .. 18000 | 830 Hz | 50.0 Hz .. 949 Hz .. 18.0 kHz |
| `BandWidth` | In Filter Width | shown unit | 0.5 .. 9 | 5.85  | 0.50  .. 4.75  .. 9.00  |
| `SpinOn` | ER Spin On | on/off |  | On | 0 Off, 1 On |
| `EarlyReflectModFreq` | ER Spin Rate | shown unit | 0.074 .. 1.3 | 0.30 Hz | 0.07 Hz .. 0.31 Hz .. 1.30 Hz |
| `EarlyReflectModDepth` | ER Spin Amount | shown unit | 2 .. 55 | 17.50  | 2.00  .. 10.49  .. 55.00  |
| `DiffuseDelay` | ER Shape | shown unit | 0 .. 1 | 0.50  | 0.00  .. 0.50  .. 1.00  |
| `ShelfHighOn` | HiFilter On | on/off |  | On | 0 Off, 1 On |
| `HighFilterType` | HiFilter Type | index into the items |  | Shelf | 0 Shelf, 1 Lowpass |
| `ShelfHiFreq` | HiFilter Freq | shown unit | 20 .. 16000 | 4.50 kHz | 20.0 Hz .. 566 Hz .. 16.0 kHz |
| `ShelfHiGain` | HiShelf Gain | shown unit | 0.2 .. 1 | 0.70  | 0.20  .. 0.60  .. 1.00  |
| `ShelfLowOn` | LowShelf On | on/off |  | Off | 0 Off, 1 On |
| `ShelfLoFreq` | LowShelf Freq | shown unit | 20 .. 15000 | 90.0 Hz | 20.0 Hz .. 548 Hz .. 15.0 kHz |
| `ShelfLoGain` | LowShelf Gain | shown unit | 0.2 .. 1 | 0.75  | 0.20  .. 0.60  .. 1.00  |
| `ChorusOn` | Chorus On | on/off |  | On | 0 Off, 1 On |
| `SizeModFreq` | Chorus Rate | shown unit | 0.01 .. 8 | 0.02 Hz | 0.01 Hz .. 0.28 Hz .. 8.00 Hz |
| `SizeModDepth` | Chorus Amount | shown unit | 0.01 .. 4 | 0.02  | 0.01  .. 2.01  .. 4.00  |
| `DecayTime` | Decay Time | ms | 200 .. 60000 | 1.20 s | 200 ms .. 3.46 s .. 60.0 s |
| `AllPassGain` | Diffusion | fraction | 0.001 .. 0.96 | 60 % | 0.1 % .. 48 % .. 96 % |
| `AllPassSize` | Scale | fraction | 0.05 .. 1 | 40 % | 5.0 % .. 52 % .. 100 % |
| `FreezeOn` | Freeze On | on/off |  | Off | 0 Off, 1 On |
| `FlatOn` | Flat On | on/off |  | On | 0 Off, 1 On |
| `CutOn` | Cut On | on/off |  | On | 0 Off, 1 On |
| `RoomSize` | Room Size | shown unit | 0.222 .. 500 | 100.00  | 0.22  .. 10.54  .. 500.00  |
| `SizeSmoothing` | Size Smoothing | index into the items |  | Fast | 0 None, 1 Slow, 2 Fast |
| `StereoSeparation` | Stereo Image | shown unit | 0 .. 120 | 100.00  | 0.00  .. 60.00  .. 120.00  |
| `RoomType` | Density | index into the items |  | Low | 0 Sparse, 1 Low, 2 Mid, 3 High |
| `MixReflect` | Reflect Level | linear amplitude | 0.03 .. 1.9953 | 0.0 dB | -30 dB .. 0.1 dB .. 6.0 dB |
| `MixDiffuse` | Diffuse Level | linear amplitude | 0.03 .. 1.9953 | 0.0 dB | -30 dB .. 0.1 dB .. 6.0 dB |
| `MixDirect` | Dry/Wet | fraction | 0 .. 1 | 55 % | 0.0 % .. 50 % .. 100 % |

## Sampler

`<MultiSampler>`, from `dv_all_sampler.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Player/Reverse` | Reverse | on/off |  | Off | 0 Off, 1 On |
| `Player/Snap` | Snap | on/off |  | Off | 0 Off, 1 On |
| `Player/SampleSelector` | Sample Selector | shown unit | 0 .. 127 | 00 | 00 .. 63 .. 127 |
| `Player/SubOsc/IsOn` | Osc On | on/off |  | Off | 0 Off, 1 On |
| `Pitch/TransposeKey` | Transpose | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `Pitch/TransposeFine` | Detune | shown unit | -50 .. 50 | 0 ct | -50 ct .. 0 ct .. +50 ct |
| `Pitch/PitchLfoAmount` | Pitch < LFO | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 25.0 % .. 100 % |
| `Pitch/Envelope/IsOn` | Pe On | on/off |  | Off | 0 Off, 1 On |
| `Filter/IsOn` | F On | on/off |  | On | 0 Off, 1 On |
| `Filter/Slot/Value/SimplerFilter/Type` | Filter Type | index into the items |  | Lowpass | 0 Lowpass, 1 Highpass, 2 Bandpass, 3 Notch, 4 Morph |
| `Filter/Slot/Value/SimplerFilter/CircuitLpHp` | Filter Circuit - LP/HP | index into the items |  | Clean | 0 Clean, 1 OSR, 2 MS2, 3 SMP, 4 PRD |
| `Filter/Slot/Value/SimplerFilter/CircuitBpNoMo` | Filter Circuit - BP/NO/Morph | index into the items |  | Clean | 0 Clean, 1 OSR |
| `Filter/Slot/Value/SimplerFilter/Slope` | Filter Slope | on/off |  | 24 dB | 0 12 dB, 1 24 dB |
| `Filter/Slot/Value/SimplerFilter/Freq` | Filter Freq | Hz | 30 .. 22000 | 22.0 kHz | 30.0 Hz .. 812 Hz .. 22.0 kHz |
| `Filter/Slot/Value/SimplerFilter/Res` | Filter Res | fraction | 0 .. 1.25 | 9.1 % | 0.0 % .. 62 % .. 125 % |
| `Filter/Slot/Value/SimplerFilter/X` | Filter Morph | shown unit | 0 .. 1 | 0 lp/bp | 0 lp/bp .. 0 hp/no .. 100 no/lp |
| `Filter/Slot/Value/SimplerFilter/Drive` | Filter Drive | shown unit | 0 .. 24 | 0.00 dB | 0.00 dB .. 12.0 dB .. 24.0 dB |
| `Filter/Slot/Value/SimplerFilter/Envelope/AttackTime` | Fe Attack | shown unit | 0.1 .. 20000 | 0.00 ms | 0.00 ms .. 44.7 ms .. 20.0 s |
| `Filter/Slot/Value/SimplerFilter/Envelope/AttackLevel` | Fe Init | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Filter/Slot/Value/SimplerFilter/Envelope/AttackSlope` | Fe A Slope | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Filter/Slot/Value/SimplerFilter/Envelope/DecayTime` | Fe Decay | shown unit | 1 .. 60000 | 600 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `Filter/Slot/Value/SimplerFilter/Envelope/DecayLevel` | Fe Peak | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `Filter/Slot/Value/SimplerFilter/Envelope/DecaySlope` | Fe D Slope | fraction | -1 .. 1 | 100 % | -100 % .. 0.0 % .. 100 % |
| `Filter/Slot/Value/SimplerFilter/Envelope/SustainLevel` | Fe Sustain | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Filter/Slot/Value/SimplerFilter/Envelope/ReleaseTime` | Fe Release | ms | 1 .. 60000 | 50.0 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `Filter/Slot/Value/SimplerFilter/Envelope/ReleaseLevel` | Fe End | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Filter/Slot/Value/SimplerFilter/Envelope/ReleaseSlope` | Fe R Slope | fraction | -1 .. 1 | 100 % | -100 % .. 0.0 % .. 100 % |
| `Filter/Slot/Value/SimplerFilter/Envelope/LoopMode` | Fe Mode | index into the items |  | None | 0 None, 1 Loop, 2 Beat, 3 Sync, 4 Trigger |
| `Filter/Slot/Value/SimplerFilter/Envelope/LoopTime` | Fe Loop | shown unit | 0.2 .. 20000 | 100 ms | 0.20 ms .. 63.2 ms .. 20.0 s |
| `Filter/Slot/Value/SimplerFilter/Envelope/RepeatTime` | Fe Retrig | own scale | 0 .. 14 | 1/16 | 1/48 .. 1/4 .. 4 |
| `Filter/Slot/Value/SimplerFilter/Envelope/TimeVelScale` | Fe R < Vel | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `Filter/Slot/Value/SimplerFilter/Envelope/IsOn` | Fe On | on/off |  | On | 0 Off, 1 On |
| `Filter/Slot/Value/SimplerFilter/Envelope/Amount` | Fe < Env | shown unit | -72 .. 72 | 0 | -72 .. 0 .. 72 |
| `Filter/Slot/Value/SimplerFilter/ModByPitch` | Filt < Key | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `Filter/Slot/Value/SimplerFilter/ModByVelocity` | Filt < Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Filter/Slot/Value/SimplerFilter/ModByLfo` | Filt < LFO | shown unit | 0 .. 24 | 0.00 | 0.00 .. 12.0 .. 24.0 |
| `Shaper/IsOn` | Shaper On | on/off |  | Off | 0 Off, 1 On |
| `VolumeAndPan/Volume` | Volume | shown unit | -36 .. 36 | -12.0 dB | -36.0 dB .. 0.00 dB .. 36.0 dB |
| `VolumeAndPan/VolumeVelScale` | Vol < Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `VolumeAndPan/VolumeLfoAmount` | Vol < LFO | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumeAndPan/Panorama` | Pan | pan -1..1 | -1 .. 1 | C | 50L .. C .. 50R |
| `VolumeAndPan/PanoramaRnd` | Pan < Rnd | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `VolumeAndPan/PanoramaLfoAmount` | Pan < LFO | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumeAndPan/Envelope/AttackTime` | Ve Attack | ms | 0.1 .. 20000 | 0.00 ms | 0.00 ms .. 44.7 ms .. 20.0 s |
| `VolumeAndPan/Envelope/AttackLevel` | Ve Init | linear amplitude | 0.000316228 .. 1 | -inf dB | -inf dB .. -20 dB .. 0.0 dB |
| `VolumeAndPan/Envelope/AttackSlope` | Ve A Slope | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `VolumeAndPan/Envelope/DecayTime` | Ve Decay | ms | 1 .. 60000 | 600 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `VolumeAndPan/Envelope/DecayLevel` | Ve Peak | linear amplitude | 0.000316228 .. 1 | 0.0 dB | -inf dB .. -20 dB .. 0.0 dB |
| `VolumeAndPan/Envelope/DecaySlope` | Ve D Slope | fraction | -1 .. 1 | 100 % | -100 % .. 0.0 % .. 100 % |
| `VolumeAndPan/Envelope/SustainLevel` | Ve Sustain | linear amplitude | 0.000316228 .. 1 | 0.0 dB | -inf dB .. -20 dB .. 0.0 dB |
| `VolumeAndPan/Envelope/ReleaseTime` | Ve Release | shown unit | 1 .. 60000 | 50.0 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `VolumeAndPan/Envelope/ReleaseSlope` | Ve R Slope | fraction | -1 .. 1 | 100 % | -100 % .. 0.0 % .. 100 % |
| `VolumeAndPan/Envelope/LoopMode` | Ve Mode | index into the items |  | None | 0 None, 1 Loop, 2 Beat, 3 Sync, 4 Trigger |
| `VolumeAndPan/Envelope/LoopTime` | Ve Loop | shown unit | 0.2 .. 20000 | 100 ms | 0.20 ms .. 63.2 ms .. 20.0 s |
| `VolumeAndPan/Envelope/RepeatTime` | Ve Retrig | own scale | 0 .. 14 | 1/16 | 1/48 .. 1/4 .. 4 |
| `VolumeAndPan/Envelope/TimeVelScale` | Ve R < Vel | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `VolumeAndPan/OneShotEnvelope/FadeInTime` | Fade In | shown unit | 0 .. 2000 | 0.10 ms | 0.00 ms .. 250 ms .. 2.00 s |
| `VolumeAndPan/OneShotEnvelope/SustainMode` | Trigger Mode | index into the items |  | Trigger | 0 Trigger, 1 Gate |
| `VolumeAndPan/OneShotEnvelope/FadeOutTime` | Fade Out | shown unit | 0 .. 2000 | 0.10 ms | 0.00 ms .. 250 ms .. 2.00 s |
| `AuxEnv/IsOn` | Ae On | on/off |  | Off | 0 Off, 1 On |
| `Lfo/IsOn` | L 1 On | on/off |  | Off | 0 Off, 1 On |
| `AuxLfos.0/IsOn` | L 2 On | on/off |  | Off | 0 Off, 1 On |
| `AuxLfos.1/IsOn` | L 3 On | on/off |  | Off | 0 Off, 1 On |
| `Globals/SpreadAmount` | Spread | shown unit | 0 .. 100 | 0 % | 0 % .. 50 % .. 100 % |
| `Globals/KeyZoneShift` | Key Zone Shift | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `Globals/PortamentoMode` | Glide Mode | index into the items |  | Off | 0 Off, 1 Portamento, 2 Glide |
| `Globals/PortamentoTime` | Glide Time | ms | 0.1 .. 10000 | 50.0 ms | 0.10 ms .. 31.6 ms .. 10.0 s |
| `Globals/EnvScale/EnvTime` | Time | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |
| `Globals/EnvScale/EnvTimeKeyScale` | Time < Key | shown unit | -100 .. 100 | 0 % | -100 % .. 0 % .. 100 % |

Records not offered by the Live API (105): `Player/LoopModulators/SampleStart`, `Player/LoopModulators/SampleLength`, `Player/LoopModulators/LoopOn`, `Player/LoopModulators/LoopLength`, `Player/LoopModulators/LoopFade`, `Player/SubOsc/Slot/Value/SimplerSubOsc/Mode`, `Player/SubOsc/Slot/Value/SimplerSubOsc/Type`, `Player/SubOsc/Slot/Value/SimplerSubOsc/Volume`, `Player/SubOsc/Slot/Value/SimplerSubOsc/VolumeVelScale`, `Player/SubOsc/Slot/Value/SimplerSubOsc/IsFixedFreq`, `Player/SubOsc/Slot/Value/SimplerSubOsc/TuneCoarse`, `Player/SubOsc/Slot/Value/SimplerSubOsc/TuneFine`, `Player/SubOsc/Slot/Value/SimplerSubOsc/FreqFixed`, `Player/SubOsc/Slot/Value/SimplerSubOsc/FreqFixedMul`, `Player/SubOsc/Slot/Value/SimplerSubOsc/Envelope/AttackTime`, `Player/SubOsc/Slot/Value/SimplerSubOsc/Envelope/AttackLevel`, `Player/SubOsc/Slot/Value/SimplerSubOsc/Envelope/AttackSlope`, `Player/SubOsc/Slot/Value/SimplerSubOsc/Envelope/DecayTime`, `Player/SubOsc/Slot/Value/SimplerSubOsc/Envelope/DecayLevel`, `Player/SubOsc/Slot/Value/SimplerSubOsc/Envelope/DecaySlope`, `Player/SubOsc/Slot/Value/SimplerSubOsc/Envelope/SustainLevel`, `Player/SubOsc/Slot/Value/SimplerSubOsc/Envelope/ReleaseTime`, `Player/SubOsc/Slot/Value/SimplerSubOsc/Envelope/ReleaseLevel`, `Player/SubOsc/Slot/Value/SimplerSubOsc/Envelope/ReleaseSlope`, `Player/SubOsc/Slot/Value/SimplerSubOsc/Envelope/LoopMode`, `Player/SubOsc/Slot/Value/SimplerSubOsc/Envelope/LoopTime`, `Player/SubOsc/Slot/Value/SimplerSubOsc/Envelope/RepeatTime`, `Player/SubOsc/Slot/Value/SimplerSubOsc/Envelope/TimeVelScale`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/AttackTime`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/AttackLevel`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/AttackSlope`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/DecayTime`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/DecayLevel`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/DecaySlope`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/SustainLevel`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/ReleaseTime`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/ReleaseLevel`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/ReleaseSlope`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/LoopMode`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/LoopTime`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/RepeatTime`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/TimeVelScale`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/Amount`, `Filter/Slot/Value/SimplerFilter/LegacyType`, `Filter/Slot/Value/SimplerFilter/LegacyQ`, `Shaper/Slot/Value/SimplerShaper/Type`, `Shaper/Slot/Value/SimplerShaper/Amount`, `Shaper/Slot/Value/SimplerShaper/Structure`, `VolumeAndPan/VolumeKeyScale`, `VolumeAndPan/PanoramaKeyScale`, `VolumeAndPan/Envelope/ReleaseLevel`, `AuxEnv/Slot/Value/SimplerAuxEnvelope/AttackTime`, `AuxEnv/Slot/Value/SimplerAuxEnvelope/AttackLevel`, `AuxEnv/Slot/Value/SimplerAuxEnvelope/AttackSlope`, `AuxEnv/Slot/Value/SimplerAuxEnvelope/DecayTime`, `AuxEnv/Slot/Value/SimplerAuxEnvelope/DecayLevel`, `AuxEnv/Slot/Value/SimplerAuxEnvelope/DecaySlope`, `AuxEnv/Slot/Value/SimplerAuxEnvelope/SustainLevel`, `AuxEnv/Slot/Value/SimplerAuxEnvelope/ReleaseTime`, `AuxEnv/Slot/Value/SimplerAuxEnvelope/ReleaseLevel`, `AuxEnv/Slot/Value/SimplerAuxEnvelope/ReleaseSlope`, `AuxEnv/Slot/Value/SimplerAuxEnvelope/LoopMode`, `AuxEnv/Slot/Value/SimplerAuxEnvelope/LoopTime`, `AuxEnv/Slot/Value/SimplerAuxEnvelope/RepeatTime`, `AuxEnv/Slot/Value/SimplerAuxEnvelope/TimeVelScale`, `Lfo/Slot/Value/SimplerLfo/Type`, `Lfo/Slot/Value/SimplerLfo/Frequency`, `Lfo/Slot/Value/SimplerLfo/RateType`, `Lfo/Slot/Value/SimplerLfo/BeatRate`, `Lfo/Slot/Value/SimplerLfo/StereoMode`, `Lfo/Slot/Value/SimplerLfo/Spin`, `Lfo/Slot/Value/SimplerLfo/Phase`, `Lfo/Slot/Value/SimplerLfo/Offset`, `Lfo/Slot/Value/SimplerLfo/FrequencyKeyScale`, `Lfo/Slot/Value/SimplerLfo/Smooth`, `Lfo/Slot/Value/SimplerLfo/Attack`, `Lfo/Slot/Value/SimplerLfo/Retrigger`, `Lfo/Slot/Value/SimplerLfo/Width`, `AuxLfos.0/Slot/Value/SimplerAuxLfo/Type`, `AuxLfos.0/Slot/Value/SimplerAuxLfo/Frequency`, `AuxLfos.0/Slot/Value/SimplerAuxLfo/RateType`, `AuxLfos.0/Slot/Value/SimplerAuxLfo/BeatRate`, `AuxLfos.0/Slot/Value/SimplerAuxLfo/StereoMode`, `AuxLfos.0/Slot/Value/SimplerAuxLfo/Spin`, `AuxLfos.0/Slot/Value/SimplerAuxLfo/Phase`, `AuxLfos.0/Slot/Value/SimplerAuxLfo/Offset`, `AuxLfos.0/Slot/Value/SimplerAuxLfo/FrequencyKeyScale`, `AuxLfos.0/Slot/Value/SimplerAuxLfo/Smooth`, `AuxLfos.0/Slot/Value/SimplerAuxLfo/Attack`, `AuxLfos.0/Slot/Value/SimplerAuxLfo/Retrigger`, `AuxLfos.0/Slot/Value/SimplerAuxLfo/Width`, `AuxLfos.1/Slot/Value/SimplerAuxLfo/Type`, `AuxLfos.1/Slot/Value/SimplerAuxLfo/Frequency`, `AuxLfos.1/Slot/Value/SimplerAuxLfo/RateType`, `AuxLfos.1/Slot/Value/SimplerAuxLfo/BeatRate`, `AuxLfos.1/Slot/Value/SimplerAuxLfo/StereoMode`, `AuxLfos.1/Slot/Value/SimplerAuxLfo/Spin`, `AuxLfos.1/Slot/Value/SimplerAuxLfo/Phase`, `AuxLfos.1/Slot/Value/SimplerAuxLfo/Offset`, `AuxLfos.1/Slot/Value/SimplerAuxLfo/FrequencyKeyScale`, `AuxLfos.1/Slot/Value/SimplerAuxLfo/Smooth`, `AuxLfos.1/Slot/Value/SimplerAuxLfo/Attack`, `AuxLfos.1/Slot/Value/SimplerAuxLfo/Retrigger`, `AuxLfos.1/Slot/Value/SimplerAuxLfo/Width`, `Globals/EnvScale/EnvTimeIncludeAttack`.

## Saturator

`<Saturator>`, from `dv_all_saturator.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `DryWet` | Dry/Wet | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `PreDrive` | Drive | shown unit | -36 .. 36 | 0.00 dB | -36.0 dB .. 0.00 dB .. 36.0 dB |
| `PostDrive` | Output | shown unit | -36 .. 0 | 0.00 dB | -36.0 dB .. -18.0 dB .. 0.00 dB |
| `Type` | Type | index into the items |  | Analog Clip | 0 Analog Clip, 1 Soft Sine, 2 Medium Curve, 3 Hard Curve, 4 Sinoid Fold, 5 Digital Clip, 6 Waveshaper |
| `BaseDrive` | Base | shown unit | -36 .. 36 | 0.00 | -36.0 .. 0.00 .. 36.0 |
| `ColorOn` | Color | on/off |  | On | 0 Off, 1 On |
| `ColorFrequency` | Frequency | shown unit | 30 .. 18500 | 1.00 kHz | 30.0 Hz .. 745 Hz .. 18.5 kHz |
| `ColorWidth` | Width | fraction | 0 .. 1 | 30 % | 0.0 % .. 50 % .. 100 % |
| `ColorDepth` | Depth | shown unit | -24 .. 24 | 0.00 | -24.0 .. 0.00 .. 24.0 |
| `PostClip` | Soft Clip | on/off |  | Off | 0 Off, 1 On |
| `WaveShaper/Drive` | WS Drive | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `WaveShaper/Lin` | WS Lin | fraction | 0 .. 1 | 50.0 % | 0.00 % .. 50.0 % .. 100 % |
| `WaveShaper/Curve` | WS Curve | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `WaveShaper/Damp` | WS Damp | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `WaveShaper/Period` | WS Period | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `WaveShaper/Depth` | WS Depth | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |

## Scale

`<MidiScale>`, from `dv_all_midi_scale.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Base` | Base | own scale | 0 .. 11 | C | C .. F .. B |
| `Transpose` | Transpose | shown unit | -36 .. 36 | 0 st | -36 st .. 0 st .. +36 st |
| `Fold` | Fold | on/off |  | Off | 0 Off, 1 On |
| `Lowest` | Lowest | own scale | 0 .. 127 | C-2 | C-2 .. D#3 .. G8 |
| `Range` | Range | shown unit | 0 .. 128 | +128 st | 0 st .. +64 st .. +128 st |
| `Mapping.0` | Map 0 | shown unit | -1 .. 12 | 0 | -1 .. 5 .. 12 |
| `Mapping.1` | Map 1 | shown unit | -1 .. 12 | 1 | -1 .. 5 .. 12 |
| `Mapping.2` | Map 2 | shown unit | -1 .. 12 | 2 | -1 .. 5 .. 12 |
| `Mapping.3` | Map 3 | shown unit | -1 .. 12 | 3 | -1 .. 5 .. 12 |
| `Mapping.4` | Map 4 | shown unit | -1 .. 12 | 4 | -1 .. 5 .. 12 |
| `Mapping.5` | Map 5 | shown unit | -1 .. 12 | 5 | -1 .. 5 .. 12 |
| `Mapping.6` | Map 6 | shown unit | -1 .. 12 | 6 | -1 .. 5 .. 12 |
| `Mapping.7` | Map 7 | shown unit | -1 .. 12 | 7 | -1 .. 5 .. 12 |
| `Mapping.8` | Map 8 | shown unit | -1 .. 12 | 8 | -1 .. 5 .. 12 |
| `Mapping.9` | Map 9 | shown unit | -1 .. 12 | 9 | -1 .. 5 .. 12 |
| `Mapping.10` | Map 10 | shown unit | -1 .. 12 | 10 | -1 .. 5 .. 12 |
| `Mapping.11` | Map 11 | shown unit | -1 .. 12 | 11 | -1 .. 5 .. 12 |

## Shaper

`<MxDeviceAudioEffect>`, from `dv_all_shaper.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Depth) | Depth | shown unit | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Freq Rate) | Rate | own scale | 0.01 .. 1 | 0.74 Hz | 0.01 Hz .. 1.58 Hz .. 10.0 Hz |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Grid Size) | GridSize | shown unit | 1 .. 1 | 4 | 1 .. 9 .. 16 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Jitter) | Jitter | shown unit | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Offset) | Offset | shown unit | 0 .. 1 | 0 % | -100 % .. 0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Phase) | Phase | shown unit | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Re-Trigger) | Re-Trigger | index into the items |  | val1 | 0 val1, 1 val2 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Smooth) | Smooth | shown unit | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Sync Rate) | Rate | index into the items |  | 1/4 | 24 items: 1/64 .. 32 |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Snap) | Snap | index into the items |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Time Mode) | Time Mode | index into the items |  | Sync | 0 Freq, 1 Sync |

## Shaper MIDI

`<MxDeviceMidiEffect>`, from `dv_all_midi_shaper_midi.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Depth) | Depth | shown unit | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Echoamount) | Echoamount | shown unit | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Echotime) | Echotime | shown unit | 100 .. 100 | 100 ms | 100 ms .. 550 ms .. 1.00 s |
| `ParameterList/ParameterList/MxDFloatParameter/Timeable` (Freq Rate) | Rate | own scale | 100 .. 100 | 100 ms | 100 ms .. 3.23 s .. 20.0 s |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Grid Size) | GridSize | shown unit | 1 .. 1 | 4 | 1 .. 9 .. 16 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Jitter) | Jitter | shown unit | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Loop) | Loop | index into the items |  | Off | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Offset) | Offset | shown unit | 0 .. 1 | 0 % | -100 % .. 0 % .. 100 % |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Rand) | Rand | index into the items |  | Off | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Re-Trigger) | Re-Trigger | index into the items |  | val1 | 0 val1, 1 val2 |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Smooth) | Smooth | shown unit | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Sync Rate) | Rate | index into the items |  | 1/4 | 22 items: 1/64 .. 8 |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Trigger) | Trigger | index into the items |  | off | 0 off, 1 on |
| `ParameterList/ParameterList/MxDIntParameter/Timeable` (Velocity) | Velocity | shown unit | 0 .. 1 | 100 % | 0 % .. 50 % .. 100 % |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Snap) | Snap | index into the items |  | On | 0 Off, 1 On |
| `ParameterList/ParameterList/MxDEnumParameter/Timeable` (Time Mode) | Time Mode | index into the items |  | Sync | 0 ms2, 1 Sync |

## Shifter

`<Shifter>`, from `dv_all_shifter.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Lfo_Amount` | Lfo Amount Hz | shown unit | 0 .. 5000 | 0.00 Hz | 0.00 Hz .. 312 Hz .. 5.00 kHz |
| `Lfo_AmountPitch` | Lfo Amount St | shown unit | 0 .. 24 | 0.00 st | 0.00 st .. 3.00 st .. 24.00 st |
| `Lfo_Waveform` | Lfo Waveform | index into the items |  | Triangle | 0 Sine, 1 Triangle, 2 Triangle Analog, 3 Triangle 8, 4 Triangle 16, 5 Saw Up, 6 Saw Down, 7 Rectangle, 8 Random, 9 Random S&H |
| `Lfo_SyncOn` | Lfo Sync | on/off |  | Off | 0 Off, 1 On |
| `Lfo_RateHz` | Lfo Rate Hz | shown unit | 0.01 .. 50 | 0.50 Hz | 0.01 Hz .. 0.71 Hz .. 50.0 Hz |
| `Lfo_SyncedRate` | Lfo S. Rate | own scale | 0 .. 21 | 1/4 | 8 .. 5/16 .. 1/64 |
| `Lfo_SpinOn` | Lfo Spin | on/off |  | On | 0 Off, 1 On |
| `Lfo_PhaseOffset` | Lfo Phase | shown unit | 0 .. 360 | 180 deg | 0.0 deg .. 180 deg .. 360 deg |
| `Lfo_SpinAmount` | Lfo Spin Amount | fraction | 0 .. 0.5 | 0.0 % | 0.0 % .. 25 % .. 50 % |
| `Lfo_Offset` | Lfo Offset | shown unit | 0 .. 360 | 0.0 deg | 0.0 deg .. 180 deg .. 360 deg |
| `Lfo_SHWidth` | Lfo Width | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Lfo_DutyCycle` | Lfo Duty Cycle | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Pitch_Coarse` | Pitch Coarse | shown unit | -24 .. 24 | 0 st | -24 st .. 0 st .. 24 st |
| `Pitch_Fine` | Pitch Fine | semitones | -1 .. 1 | 0 ct | -100 ct .. 0 ct .. 100 ct |
| `Pitch_WindowSize` | Pitch Window | s | 0.01 .. 0.35 | 80.0 ms | 10.0 ms .. 52.5 ms .. 350 ms |
| `ModBasedShifting_Fine` | Mod Fine | shown unit | -500 .. 500 | 0.00 Hz | -500 Hz .. 0.00 Hz .. 500 Hz |
| `ModBasedShifting_FShift_Coarse` | FShift Coarse | shown unit | -10000 .. 10000 | 0.00 Hz | -10.0 kHz .. 0.00 Hz .. 10.0 kHz |
| `ModBasedShifting_RingMod_Coarse` | RM Coarse | shown unit | 1 .. 10000 | 1.00 kHz | 1.00 Hz .. 100 Hz .. 10.0 kHz |
| `ModBasedShifting_RingMod_Drive` | RM Drive | on/off |  | Off | 0 Off, 1 On |
| `ModBasedShifting_RingMod_DriveAmount` | RM Drive Gain | shown unit | 0 .. 24 | 0.0 dB | 0.0 dB .. 12 dB .. 24 dB |
| `MidiPitch_Glide` | MidiPitch Glide | shown unit | 0 .. 20 | 0.00 ms | 0.00 ms .. 1.25 s .. 20.0 s |
| `EnvelopeFollower_On` | Env On | on/off |  | Off | 0 Off, 1 On |
| `EnvelopeFollower_Attack` | Env Attack | s | 0.0001 .. 0.03 | 6.00 ms | 0.10 ms .. 15.0 ms .. 30.0 ms |
| `EnvelopeFollower_Release` | Env Release | s | 0.0001 .. 0.4 | 200 ms | 0.10 ms .. 200 ms .. 400 ms |
| `EnvelopeFollower_AmountHz` | Env Amount Hz | shown unit | -5000 .. 5000 | 0.00 Hz | -5.00 kHz .. 0.00 Hz .. 5.00 kHz |
| `EnvelopeFollower_AmountPitch` | Env Amount St | shown unit | -24 .. 24 | 0.00 st | -24.00 st .. 0.00 st .. 24.00 st |
| `Delay_On` | Delay On | on/off |  | Off | 0 Off, 1 On |
| `Delay_SyncOn` | Delay Sync | on/off |  | On | 0 Off, 1 On |
| `Delay_TimeSeconds` | Delay Time | shown unit | 0.01 .. 8 | 250 ms | 10.0 ms .. 805 ms .. 8.00 s |
| `Delay_SyncedTime` | Delay S. Time | own scale | 0 .. 17 | 1/4 | 1/64 .. 1/4 .. 2 |
| `Delay_Feedback` | Delay Feedback | fraction | 0 .. 1.5 | 0.0 % | 0.0 % .. 43 % .. 150 % |
| `Global_ShifterMode` | Mode | index into the items |  | Pitch | 0 Pitch, 1 Freq, 2 Ring |
| `Global_Tone` | Tone | Hz | 300 .. 22000 | 22.0 kHz | 300 Hz .. 3.01 kHz .. 22.0 kHz |
| `Global_Wide` | Wide | on/off |  | Off | 0 Off, 1 On |
| `Global_DryWet` | Dry/Wet | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |

## Simpler

`<OriginalSimpler>`, from `dv_all_simpler.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Player/LoopModulators/SampleStart` | S Start | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `Player/LoopModulators/SampleLength` | S Length | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `Player/LoopModulators/LoopOn` | S Loop On | on/off |  | On | 0 Off, 1 On |
| `Player/LoopModulators/LoopLength` | S Loop Length | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `Player/LoopModulators/LoopFade` | S Loop Fade | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `Player/Snap` | Snap | on/off |  | On | 0 Off, 1 On |
| `Player/SampleSelector` | Sample Selector | shown unit | 0 .. 127 | 00 | 00 .. 63 .. 127 |
| `Pitch/TransposeKey` | Transpose | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `Pitch/TransposeFine` | Detune | shown unit | -50 .. 50 | 0 ct | -50 ct .. 0 ct .. +50 ct |
| `Pitch/PitchLfoAmount` | Pitch < LFO | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 25.0 % .. 100 % |
| `Pitch/Envelope/IsOn` | Pe On | on/off |  | On | 0 Off, 1 On |
| `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/AttackTime` | Pe Attack | ms | 0.1 .. 20000 | 0.00 ms | 0.00 ms .. 44.7 ms .. 20.0 s |
| `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/DecayTime` | Pe Decay | shown unit | 1 .. 60000 | 600 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/SustainLevel` | Pe Sustain | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/ReleaseTime` | Pe Release | ms | 1 .. 60000 | 50.0 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/Amount` | Pe < Env | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. +48 st |
| `Filter/IsOn` | F On | on/off |  | On | 0 Off, 1 On |
| `Filter/Slot/Value/SimplerFilter/Type` | Filter Type | index into the items |  | Lowpass | 0 Lowpass, 1 Highpass, 2 Bandpass, 3 Notch, 4 Morph |
| `Filter/Slot/Value/SimplerFilter/CircuitLpHp` | Filter Circuit - LP/HP | index into the items |  | Clean | 0 Clean, 1 OSR, 2 MS2, 3 SMP, 4 PRD |
| `Filter/Slot/Value/SimplerFilter/CircuitBpNoMo` | Filter Circuit - BP/NO/Morph | index into the items |  | Clean | 0 Clean, 1 OSR |
| `Filter/Slot/Value/SimplerFilter/Slope` | Filter Slope | on/off |  | 24 dB | 0 12 dB, 1 24 dB |
| `Filter/Slot/Value/SimplerFilter/Freq` | Filter Freq | shown unit | 30 .. 22000 | 22.0 kHz | 30.0 Hz .. 812 Hz .. 22.0 kHz |
| `Filter/Slot/Value/SimplerFilter/Res` | Filter Res | fraction | 0 .. 1.25 | 0.0 % | 0.0 % .. 62 % .. 125 % |
| `Filter/Slot/Value/SimplerFilter/X` | Filter Morph | own scale | 0 .. 1 | 0 lp/bp | 0 lp/bp .. 0 hp/no .. 100 no/lp |
| `Filter/Slot/Value/SimplerFilter/Drive` | Filter Drive | shown unit | 0 .. 24 | 0.00 dB | 0.00 dB .. 12.0 dB .. 24.0 dB |
| `Filter/Slot/Value/SimplerFilter/Envelope/AttackTime` | Fe Attack | shown unit | 0.1 .. 20000 | 0.00 ms | 0.00 ms .. 44.7 ms .. 20.0 s |
| `Filter/Slot/Value/SimplerFilter/Envelope/DecayTime` | Fe Decay | ms | 1 .. 60000 | 600 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `Filter/Slot/Value/SimplerFilter/Envelope/SustainLevel` | Fe Sustain | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Filter/Slot/Value/SimplerFilter/Envelope/ReleaseTime` | Fe Release | ms | 1 .. 60000 | 50.0 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `Filter/Slot/Value/SimplerFilter/Envelope/IsOn` | Fe On | on/off |  | On | 0 Off, 1 On |
| `Filter/Slot/Value/SimplerFilter/Envelope/Amount` | Fe < Env | shown unit | -72 .. 72 | 0 | -72 .. 0 .. 72 |
| `Filter/Slot/Value/SimplerFilter/ModByPitch` | Filt < Key | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `Filter/Slot/Value/SimplerFilter/ModByVelocity` | Filt < Vel | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Filter/Slot/Value/SimplerFilter/ModByLfo` | Filt < LFO | shown unit | 0 .. 24 | 0.00 | 0.00 .. 12.0 .. 24.0 |
| `VolumeAndPan/Volume` | Volume | shown unit | -36 .. 36 | -12.0 dB | -36.0 dB .. 0.00 dB .. 36.0 dB |
| `VolumeAndPan/VolumeVelScale` | Vol < Vel | fraction | 0 .. 1 | 35 % | 0.0 % .. 50 % .. 100 % |
| `VolumeAndPan/VolumeLfoAmount` | Vol < LFO | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumeAndPan/Panorama` | Pan | pan -1..1 | -1 .. 1 | C | 50L .. C .. 50R |
| `VolumeAndPan/PanoramaRnd` | Pan < Rnd | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `VolumeAndPan/PanoramaLfoAmount` | Pan < LFO | fraction | 0 .. 1 | 0.00 % | 0.00 % .. 50.0 % .. 100 % |
| `VolumeAndPan/Envelope/AttackTime` | Ve Attack | shown unit | 0.1 .. 20000 | 0.00 ms | 0.00 ms .. 44.7 ms .. 20.0 s |
| `VolumeAndPan/Envelope/DecayTime` | Ve Decay | ms | 1 .. 60000 | 600 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `VolumeAndPan/Envelope/SustainLevel` | Ve Sustain | linear amplitude | 0.000316228 .. 1 | 0.0 dB | -inf dB .. -20 dB .. 0.0 dB |
| `VolumeAndPan/Envelope/ReleaseTime` | Ve Release | ms | 1 .. 60000 | 50.0 ms | 1.00 ms .. 245 ms .. 60.0 s |
| `VolumeAndPan/Envelope/LoopMode` | Ve Mode | index into the items |  | None | 0 None, 1 Loop, 2 Beat, 3 Sync, 4 Trigger |
| `VolumeAndPan/Envelope/LoopTime` | Ve Loop | shown unit | 0.2 .. 20000 | 100 ms | 0.20 ms .. 63.2 ms .. 20.0 s |
| `VolumeAndPan/Envelope/RepeatTime` | Ve Retrig | own scale | 0 .. 14 | 1/16 | 1/48 .. 1/4 .. 4 |
| `VolumeAndPan/OneShotEnvelope/FadeInTime` | Fade In | shown unit | 0 .. 2000 | 0.10 ms | 0.00 ms .. 250 ms .. 2.00 s |
| `VolumeAndPan/OneShotEnvelope/SustainMode` | Trigger Mode | index into the items |  | Trigger | 0 Trigger, 1 Gate |
| `VolumeAndPan/OneShotEnvelope/FadeOutTime` | Fade Out | shown unit | 0 .. 2000 | 0.10 ms | 0.00 ms .. 250 ms .. 2.00 s |
| `Lfo/IsOn` | L On | on/off |  | On | 0 Off, 1 On |
| `Lfo/Slot/Value/SimplerLfo/Type` | L Wave | index into the items |  | Sine | 0 Sine, 1 Square, 2 Triangle, 3 Saw Down, 4 Saw Up, 5 Random |
| `Lfo/Slot/Value/SimplerLfo/Frequency` | L Rate | shown unit | 0.01 .. 30 | 1.00 Hz | 0.01 Hz .. 0.55 Hz .. 30.0 Hz |
| `Lfo/Slot/Value/SimplerLfo/RateType` | L Sync | index into the items |  | Free | 0 Free, 1 Sync |
| `Lfo/Slot/Value/SimplerLfo/BeatRate` | L Sync Rate | own scale | 0 .. 21 | 1/16 | 1/64 .. 5/16 .. 8 |
| `Lfo/Slot/Value/SimplerLfo/Offset` | L Offset | shown unit | 0 .. 360 | 0.00 deg | 0.00 deg .. 180 deg .. 360 deg |
| `Lfo/Slot/Value/SimplerLfo/FrequencyKeyScale` | L R < Key | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Lfo/Slot/Value/SimplerLfo/Attack` | L Attack | shown unit | 0.1 .. 20000 | 0.10 ms | 0.10 ms .. 44.7 ms .. 20.0 s |
| `Lfo/Slot/Value/SimplerLfo/Retrigger` | L Retrig | on/off |  | On | 0 Off, 1 On |
| `Globals/SpreadAmount` | Spread | shown unit | 0 .. 100 | 0 % | 0 % .. 50 % .. 100 % |
| `Globals/PortamentoMode` | Glide Mode | index into the items |  | Off | 0 Off, 1 Portamento, 2 Glide |
| `Globals/PortamentoTime` | Glide Time | shown unit | 0.1 .. 10000 | 50.0 ms | 0.10 ms .. 31.6 ms .. 10.0 s |

Records not offered by the Live API (46): `Player/Reverse`, `Player/SubOsc/IsOn`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/AttackLevel`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/AttackSlope`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/DecayLevel`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/DecaySlope`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/ReleaseLevel`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/ReleaseSlope`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/LoopMode`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/LoopTime`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/RepeatTime`, `Pitch/Envelope/Slot/Value/SimplerPitchEnvelope/TimeVelScale`, `Filter/Slot/Value/SimplerFilter/LegacyType`, `Filter/Slot/Value/SimplerFilter/LegacyQ`, `Filter/Slot/Value/SimplerFilter/Envelope/AttackLevel`, `Filter/Slot/Value/SimplerFilter/Envelope/AttackSlope`, `Filter/Slot/Value/SimplerFilter/Envelope/DecayLevel`, `Filter/Slot/Value/SimplerFilter/Envelope/DecaySlope`, `Filter/Slot/Value/SimplerFilter/Envelope/ReleaseLevel`, `Filter/Slot/Value/SimplerFilter/Envelope/ReleaseSlope`, `Filter/Slot/Value/SimplerFilter/Envelope/LoopMode`, `Filter/Slot/Value/SimplerFilter/Envelope/LoopTime`, `Filter/Slot/Value/SimplerFilter/Envelope/RepeatTime`, `Filter/Slot/Value/SimplerFilter/Envelope/TimeVelScale`, `Shaper/IsOn`, `VolumeAndPan/VolumeKeyScale`, `VolumeAndPan/PanoramaKeyScale`, `VolumeAndPan/Envelope/AttackLevel`, `VolumeAndPan/Envelope/AttackSlope`, `VolumeAndPan/Envelope/DecayLevel`, `VolumeAndPan/Envelope/DecaySlope`, `VolumeAndPan/Envelope/ReleaseLevel`, `VolumeAndPan/Envelope/ReleaseSlope`, `VolumeAndPan/Envelope/TimeVelScale`, `AuxEnv/IsOn`, `Lfo/Slot/Value/SimplerLfo/StereoMode`, `Lfo/Slot/Value/SimplerLfo/Spin`, `Lfo/Slot/Value/SimplerLfo/Phase`, `Lfo/Slot/Value/SimplerLfo/Smooth`, `Lfo/Slot/Value/SimplerLfo/Width`, `AuxLfos.0/IsOn`, `AuxLfos.1/IsOn`, `Globals/KeyZoneShift`, `Globals/EnvScale/EnvTime`, `Globals/EnvScale/EnvTimeKeyScale`, `Globals/EnvScale/EnvTimeIncludeAttack`.

## Spectral Resonator

`<Transmute>`, from `dv_all_spectral_resonator.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `MidiPitch_Transpose` | Transpose | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. 48 st |
| `MidiPitch_Glide` | Glide | s | 0 .. 20 | 0.00 ms | 0.00 ms .. 1.25 s .. 20.0 s |
| `PartialFrequencies_FrequencyHz` | Freq. Hz | shown unit | 8.2 .. 2000 | 110 Hz | 8.20 Hz .. 128 Hz .. 2.00 kHz |
| `PartialFrequencies_FrequencyNote` | Note | own scale | 0 .. 96 | A1 | C-2 .. C2 .. C6 |
| `PartialFrequencies_Shift` | Shift | shown unit | -48 .. 48 | 0.0 st | -48.0 st .. 0.0 st .. 48.0 st |
| `PartialFrequencies_PartialStretch` | Stretch | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `DecayDamping_DecayTime` | Decay | s | 0.001 .. 20 | 222 ms | 1.00 ms .. 2.50 s .. 20.0 s |
| `DecayDamping_HighFreqDamp` | HF Damp | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `DecayDamping_LowFreqDamp` | LF Damp | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Modulation_ModRate` | Mod Rate | fraction | 0 .. 1 | 10 % | 0.0 % .. 9.9 % .. 100 % |
| `Modulation_PitchModAmount` | Pitch Mod | shown unit | 0 .. 4 | 0.00 st | 0.00 st .. 0.40 st .. 4.00 st |
| `Global_NumHarmonics` | Harmonics | shown unit | 1 .. 256 | 256  | 1  .. 16  .. 256  |
| `Global_Unison` | Unison | own scale | 0 .. 3 | 1  | 1  .. 4  .. 8  |
| `Global_UnisonAmount` | Unison Amount | fraction | 0 .. 1 | 10 % | 0.0 % .. 6.2 % .. 100 % |
| `Global_InputSend` | Input Send Gain | shown unit | -24 .. 24 | 0.00 dB | -24.00 dB .. 0.00 dB .. 24.00 dB |
| `Global_DryWet` | Dry Wet | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |

## Spectral Time

`<Spectral>`, from `dv_all_spectral_time.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Freezer_On` | On | on/off |  | On | 0 Off, 1 On |
| `Freezer_FreezeOn` | Frozen | on/off |  | Off | 0 Off, 1 On |
| `Freezer_SyncIntervalUnits` | Unit | index into the items |  | Milliseconds | 0 Milliseconds, 1 ModulationBeat |
| `Freezer_SyncIntervalBeats` | Sync Interval | own scale | 0 .. 21 | 1/8 | 1/64 .. 1/3 .. 8 |
| `Freezer_SyncIntervalSeconds` | S.Rate ms | s | 0.02 .. 10 | 500 ms | 20.0 ms .. 1.27 s .. 10.0 s |
| `Freezer_MainMode` | Mode | index into the items |  | Manual | 0 Manual, 1 Retrigger |
| `Freezer_RetriggerMode` | Retrigger Mode | index into the items |  | Onsets | 0 Onsets, 1 Sync |
| `Freezer_FadeType` | Fade Type | index into the items |  | Crossfade | 0 Crossfade, 1 Envelope |
| `Freezer_FadeIn` | Fade In | shown unit | 0.002 .. 10 | 2.00 ms | 2.00 ms .. 1.25 s .. 10.0 s |
| `Freezer_CrossfadePercent` | XFade % | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Freezer_FadeOut` | Fade Out | shown unit | 0.02 .. 10 | 40.0 ms | 20.0 ms .. 1.27 s .. 10.0 s |
| `Freezer_Sensitivity` | Sensitivity | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Delay_On` | Delay On | on/off |  | On | 0 Off, 1 On |
| `Delay_TimeSeconds` | Delay Time Seconds | s | 0.01 .. 3 | 250 ms | 10.0 ms .. 307 ms .. 3.00 s |
| `Delay_TimeUnit` | Delay Dly. Unit | index into the items |  | Time | 0 Time, 1 Notes, 2 16th, 3 16th Triplet, 4 16th Dotted |
| `Delay_TimeSixteenths` | Delay Time Sixteenths | shown unit | 1 .. 16 | 3  | 1  .. 9  .. 16  |
| `Delay_TimeDivisions` | Delay Time Divisions | own scale | 0 .. 21 | 1 | 1/64 .. 1/3 .. 8 |
| `Delay_Feedback` | Delay Feedback | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Delay_Tilt` | Delay Tilt | s | -2 .. 2 | 0.00 ms | -2.00 s .. 0.00 ms .. 2.00 s |
| `Delay_Spray` | Delay Spray | s | 0 .. 0.4 | 0.00 ms | 0.00 ms .. 100 ms .. 400 ms |
| `Delay_Mask` | Delay Mask | shown unit | -1 .. 1 | 0.00  | -1.00  .. 0.00  .. 1.00  |
| `Delay_StereoSpread` | Delay Stereo Spread | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Delay_FrequencyShift` | Delay Frequency Shift | shown unit | -400 .. 400 | 0.00 Hz | -400 Hz .. 0.00 Hz .. 400 Hz |
| `Delay_DryWet` | Delay Mix | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `InputSendGain` | Input Send Gain | linear amplitude | 0 .. 1 | 0.0 dB | -inf dB .. -6.0 dB .. 0.0 dB |
| `DryWet` | Dry Wet | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |

## Spectrum

`<SpectrumAnalyzer>`, from `dv_all_spectrum.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |

## Tension

`<StringStudio>`, from `dv_all_tension.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Polyphony` | Voices | index into the items |  | 12 | 0 Mono, 1 2, 2 4, 3 8, 4 12, 5 16, 6 20, 7 24, 8 28, 9 32 |
| `PitchBendRange` | PB Range | shown unit | 0 .. 12 | 2  | 0  .. 6  .. 12  |
| `Octave` | Octave | shown unit | -3 .. 3 | 0 | -3 .. 0 .. 3 |
| `Transpose` | Semitone | shown unit | -12 .. 12 | 0 st | -12 st .. 0 st .. 12 st |
| `KeyboardFineTune` | Fine Tune | own scale | 0 .. 1 | 0.00 | -0.50 .. 0.00 .. 0.50 |
| `KeyboardPriority` | Key Priority | index into the items |  | High | 0 High, 1 Low, 2 Last |
| `KeyboardUnisonToggle` | Unison On/Off | on/off |  | Off | 0 Off, 1 On |
| `KeyboardUnison` | Unison Voices | index into the items |  | 2 | 0 2, 1 4 |
| `KeyboardDetune` | Uni Detune | fraction | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `KeyboardUnisonDelay` | Uni Delay | own scale | 0 .. 1 | 14 ms | 0 ms .. 14 ms .. 100 ms |
| `KeyboardStretch` | Stretch | own scale | 0 .. 1 | 0 % | -100 % .. 0 % .. 100 % |
| `KeyboardError` | Error | fraction | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `VibratoToggle` | Vibrato On/Off | on/off |  | Off | 0 Off, 1 On |
| `VibratoSpeed` | Vib Speed | own scale | 0 .. 1 | 5.1 Hz | 0.2 Hz .. 5.1 Hz ..  10 Hz |
| `VibratoFadeIn` | Vib Fade-In | own scale | 0 .. 1 | 509 ms | 0 ms .. 509 ms .. 5.00 s |
| `VibratoAmount` | Vib Amount | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `VibratoError` | Vib Error | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `VibratoDelay` | Vib Delay | own scale | 0 .. 1 | 509 ms | 0 ms .. 509 ms .. 5.00 s |
| `VibratoModWheel` | Vib < ModWh | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `PortamentoToggle` | Porta On/Off | on/off |  | Off | 0 Off, 1 On |
| `PortamentoTime` | Porta Time | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `PortamentoProportional` | Porta Prop | on/off |  | Off | 0 Off, 1 On |
| `PortamentoLegato` | Porta Legato | on/off |  | Off | 0 Off, 1 On |
| `GeoExcitatorPosition` | E Pos | own scale | 0 .. 1 | 25 % | 0 % .. 25 % .. 50 % |
| `GeoExcitatorAbsolute` | E Pos Abs | on/off |  | Off | 0 Off, 1 On |
| `GeoExcitatorKbdModulation` | E Pos < Key | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `GeoExcitatorVelModulation` | E Pos < Vel | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `GeoDamperPosition` | Damp Pos | own scale | 0 .. 1 | 25 % | 0 % .. 25 % .. 50 % |
| `GeoDamperAbsolute` | D Pos Abs | on/off |  | Off | 0 Off, 1 On |
| `GeoDamperKbdModulation` | D Pos < Key | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `GeoDamperVelModulation` | D Pos < Vel | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `ExcitatorToggle` | Exc On/Off | on/off |  | On | 0 Off, 1 On |
| `ExcitatorType` | Exciter Type | index into the items |  | Plectrum | 0 Bow, 1 Hammer, 2 Hammer (bouncing), 3 Plectrum |
| `ExcitatorParameterX` | Exc Protrusion | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `ExcitatorParameterXKbdMod` | Exc Prot < Key | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `ExcitatorParameterXVelMod` | Exc Prot < Vel | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `ExcitatorStiffness` | Exc Stiffness | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `ExcitatorStiffnessKbdMod` | Exc Stiff < Key | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `ExcitatorStiffnessVelMod` | Exc Stiff < Vel | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `ExcitatorVelocity` | Exc Velocity | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `ExcitatorVelocityKbdMod` | Exc Vel < Key | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `ExcitatorVelocityVelMod` | Exc Vel < Vel | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `ExcitatorDamping` | Exc Damping | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `PickupToggle` | Pickup On/Off | on/off |  | Off | 0 Off, 1 On |
| `PickupPosition` | Pickup Pos | own scale | 0 .. 1 | 25 % | 0 % .. 25 % .. 50 % |
| `DamperToggle` | Damper On | on/off |  | Off | 0 Off, 1 On |
| `DamperMass` | Damper Mass | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `DamperMassKbdMod` | D Mass < Key | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `DamperStiffness` | D Stiffness | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `DamperStiffnessKbdMod` | D Stiff < Key | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `DamperVelocity` | D Velocity | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `DamperVelocityKbdMod` | D Velo < Key | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `DamperDamping` | D Damping | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `DamperGated` | Damper Gated | on/off |  | Off | 0 Off, 1 On |
| `StringDamping` | Str Damping | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `StringDampingKbdMod` | S Damp < Key | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `StringDecay` | String Decay | fraction | 0 .. 1 | 100 % | 0 % .. 50 % .. 100 % |
| `StringDecayKbdMod` | S Decay < Key | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `StringDecayRatio` | S Decay Ratio | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `StringInharmonicity` | Str Inharmon | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `TerminationToggle` | Term On/Off | on/off |  | Off | 0 Off, 1 On |
| `TerminationFingerStiffness` | Term Fng Stiff | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `TerminationFingerForce` | Term Mass | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `TerminationFingerForceKbdMod` | T Mass < Key | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `TerminationFingerForceVelMod` | T Mass < Vel | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `TerminationFretStiffness` | Term Fret Stiff | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `LFOToggle` | LFO On/Off | on/off |  | Off | 0 Off, 1 On |
| `LFOWaveShape` | LFO Shape | index into the items |  | Sine | 0 Sine, 1 Tri, 2 Rect, 3 Random 1, 4 Random 2 |
| `LFOSync` | LFO SyncRate | own scale | 0 .. 23 | 1/4 | 4d .. 1/2t .. 1/32t |
| `LFOSyncToggle` | LFO Sync On | index into the items |  | Hertz | 0 Hertz, 1 Beat |
| `LFODelay` | LFO Delay | own scale | 0 .. 1 | 1.01 s | 0 ms .. 1.01 s .. 5.00 s |
| `LFOSpeed` | LFO Speed | own scale | 0 .. 1 | 0.9 Hz | 0.1 Hz .. 0.9 Hz ..  17 Hz |
| `LFOFadeIn` | LFO Fade In | own scale | 0 .. 1 | 1.01 s | 0 ms .. 1.01 s .. 5.00 s |
| `FilterToggle` | Filter On/Off | on/off |  | On | 0 Off, 1 On |
| `FilterType` | Filter Type | index into the items |  | Low-pass 24dB/oct | 0 Low-pass 12dB/oct, 1 Low-pass 24dB/oct, 2 Band-pass 6dB/oct, 3 Band-pass 12dB/oct, 4 Notch 2-pole, 5 Notch 4-pole, 6 High-pass 12dB/oct, 7 High-pass 24dB/oct, 8 Formant 6dB/oct, 9 Formant 12dB/oct |
| `FilterCutoffFrequency` | Filter Freq | own scale | 0 .. 1 | 22.0 kHz |  30 Hz .. 834 Hz .. 22.0 kHz |
| `FilterCutoffFrequencyKbdMod` | Freq < Key | own scale | -1 .. 1 | 0.00 | -4.00 .. 0.00 .. 4.00 |
| `FilterCutoffFrequencyLFOMod` | Freq < LFO | own scale | -1 .. 1 | 0.00 | -4.00 .. 0.00 .. 4.00 |
| `FilterCutoffFrequencyEnvMod` | Freq < Env | own scale | -1 .. 1 | 0.00 | -16.00 .. 0.00 .. 16.00 |
| `FilterQFactor` | Filter Reso | fraction | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `FilterQFactorKbdMod` | Reso < Key | own scale | -1 .. 1 | 0.00 | -4.00 .. 0.00 .. 4.00 |
| `FilterQFactorLFOMod` | Reso < LFO | own scale | -1 .. 1 | 0.00 | -4.00 .. 0.00 .. 4.00 |
| `FilterQFactorEnvMod` | Reso < Env | own scale | -1 .. 1 | 0.00 | -4.00 .. 0.00 .. 4.00 |
| `FilterEnvelopeToggle` | FEG On/Off | on/off |  | Off | 0 Off, 1 On |
| `FilterEnvelopeAttack` | FEG Attack | own scale | 0 .. 1 | 5 ms | 5 ms .. 283 ms .. 15.0 s |
| `FilterEnvelopeDecay` | FEG Decay | own scale | 0 .. 1 | 283 ms | 5 ms .. 283 ms .. 15.0 s |
| `FilterEnvelopeSustain` | FEG Sustain | fraction | 0 .. 1 | 50 % | 0 % .. 50 % .. 100 % |
| `FilterEnvelopeRelease` | FEG Release | own scale | 0 .. 1 | 283 ms | 5 ms .. 283 ms .. 15.0 s |
| `FilterEnvelopeAttackMod` | FEG Att < Vel | own scale | 0 .. 1 | 0.00 | 0.00 .. 4.00 .. 8.00 |
| `FilterEnvelopeAmpMod` | FEG < Vel | own scale | 0 .. 1 | 0.00 | 0.00 .. 4.00 .. 8.00 |
| `BodyToggle` | Body On/Off | on/off |  | Off | 0 Off, 1 On |
| `BodyType` | Body Type | index into the items |  | Piano | 0 Piano, 1 Guitar, 2 Violin, 3 Generic |
| `BodySize` | Body Size | index into the items |  | M | 0 XS, 1 S, 2 M, 3 L, 4 XL |
| `BodyDecay` | Body Decay | fraction | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `BodyLowCut` | Body Low-Cut | fraction | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `BodyHighCut` | Body High-Cut | fraction | 0 .. 1 | 0 % | 0 % .. 50 % .. 100 % |
| `BodyLevel` | Volume | own scale | 0 .. 1 | 0.0 dB | -inf dB .. -6.0 dB .. 6.0 dB |
| `BodyMix` | Body Mix | own scale | 0 .. 1 | 0 % | -100 % .. 0 % .. 100 % |
| `PerNotePitchBendRange` | Note PB Range | shown unit | 0 .. 48 | 48 st | 0 st .. 24 st .. 48 st |
| `ChannelPressureTarget1` | Press Dest A | index into the items |  | String Inharmon. | 13 items: None .. F. Q Env Depth |
| `ChannelPressureRange1` | Press Amt A | fraction | -1 .. 1 | 25 % | -100 % .. 0.0 % .. 100 % |
| `ChannelPressureTarget2` | Press Dest B | index into the items |  | None | 13 items: None .. F. Q Env Depth |
| `ChannelPressureRange2` | Press Amt B | fraction | -1 .. 1 | 50 % | -100 % .. 0.0 % .. 100 % |
| `SlideTarget1` | Slide Dest A | index into the items |  | None | 13 items: None .. F. Q Env Depth |
| `SlideRange1` | Slide Amt A | fraction | -1 .. 1 | 50 % | -100 % .. 0.0 % .. 100 % |
| `SlideTarget2` | Slide Dest B | index into the items |  | None | 13 items: None .. F. Q Env Depth |
| `SlideRange2` | Slide Amt B | fraction | -1 .. 1 | 50 % | -100 % .. 0.0 % .. 100 % |

## Tuner

`<Tuner>`, from `dv_all_tuner.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |

Records not offered by the Live API (1): `TuningFreq`.

## Utility

`<StereoGain>`, from `dv_all_utility.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `PhaseInvertL` | Left Inv | on/off |  | Off | 0 Off, 1 On |
| `PhaseInvertR` | Right Inv | on/off |  | Off | 0 Off, 1 On |
| `ChannelMode` | Channel Mode | index into the items |  | Stereo | 0 Left, 1 Stereo, 2 Right, 3 Swap |
| `StereoWidth` | Stereo Width | fraction | 0 .. 4 | 100 % | 0.0 % .. 100 % .. 400 % |
| `Mono` | Mono | on/off |  | Off | 0 Off, 1 On |
| `BassMono` | Bass Mono | on/off |  | Off | 0 Off, 1 On |
| `BassMonoFrequency` | Bass Freq | shown unit | 50 .. 500 | 120 Hz | 50.0 Hz .. 158 Hz .. 500 Hz |
| `Balance` | Balance | pan -1..1 | -1 .. 1 | C | 50L .. C .. 50R |
| `Gain` | Gain | linear amplitude | 0 .. 56.2341 | 0.00 dB | -inf dB .. 0.00 dB .. 35.0 dB |
| `Mute` | Mute | on/off |  | Off | 0 Off, 1 On |
| `DcFilter` | DC Filter | on/off |  | Off | 0 Off, 1 On |

Records not offered by the Live API (2): `MidSideBalance`, `LegacyGain`.

## Velocity

`<MidiVelocity>`, from `dv_all_midi_velocity.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Drive` | Drive | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `Compand` | Compand | shown unit | -1 .. 1 | 0.00 | -1.00 .. 0.00 .. 1.00 |
| `Random` | Random | shown unit | 0 .. 64 | 0 | 0 .. 32 .. 64 |
| `Mode` | Mode | index into the items |  | Clip | 0 Clip, 1 Gate, 2 Fixed |
| `Operation` | Operation | index into the items |  | Both | 0 Velocity, 1 Rel. Vel., 2 Both |
| `MaxOut` | Out Hi | shown unit | 0 .. 127 | 127 | 0 .. 63 .. 127 |
| `MinOut` | Out Low | shown unit | 0 .. 127 | 1 | 0 .. 63 .. 127 |
| `Range` | Range | shown unit | 0 .. 127 | 127 | 0 .. 63 .. 127 |
| `Lowest` | Lowest | shown unit | 0 .. 127 | 1 | 0 .. 63 .. 127 |

## Vinyl Distortion

`<Vinyl>`, from `dv_all_vinyl_distortion.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Band2On` | Tracing On | on/off |  | On | 0 Off, 1 On |
| `Gain2` | Tracing Drive | shown unit | 0 .. 1 | 0.00 | 0.00 .. 0.50 .. 1.00 |
| `BandFreq2` | Tracing Freq. | Hz | 50 .. 18000 | 684 Hz | 50.0 Hz .. 949 Hz .. 18.0 kHz |
| `BandQ2` | Tracing Width | shown unit | 0.1 .. 3 | 0.32 | 0.10 .. 0.55 .. 3.00 |
| `Band1On` | Pinch On | on/off |  | On | 0 Off, 1 On |
| `Gain1` | Pinch Drive | shown unit | 0 .. 1 | 0.00 | 0.00 .. 0.50 .. 1.00 |
| `BandFreq1` | Pinch Freq. | shown unit | 50 .. 18000 | 7.50 kHz | 50.0 Hz .. 949 Hz .. 18.0 kHz |
| `BandQ1` | Pinch Width | shown unit | 0.1 .. 3 | 3.00 | 0.10 .. 0.55 .. 3.00 |
| `Drive` | Global Drive | shown unit | 0 .. 1 | 1.00 | 0.00 .. 0.50 .. 1.00 |
| `SoftHard` | Pinch Soft On | index into the items |  | Soft | 0 Soft, 1 Hard |
| `NormalMono` | Pinch Mono On | index into the items |  | Stereo | 0 Stereo, 1 Mono |
| `CracleDensity` | Crackle Density | shown unit | 0 .. 50 | 10.0 | 0.00 .. 25.0 .. 50.0 |
| `CracleVolume` | Crackle Volume | shown unit | 0 .. 1 | 0.00 | 0.00 .. 0.50 .. 1.00 |

## Vocoder

`<Vocoder>`, from `dv_all_vocoder.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `LowFrequency` | Lower Filter Band | shown unit | 20 .. 2000 | 80.0 Hz | 20.0 Hz .. 200 Hz .. 2.00 kHz |
| `HighFrequency` | Upper Pitch Detection | shown unit | 200 .. 18000 | 500 Hz | 300 Hz .. 949 Hz .. 3.00 kHz |
| `FormantShift` | Formant Shift | shown unit | -36 .. 36 | 0.00 | -36.0 .. 0.00 .. 36.0 |
| `FilterBandWidth` | Filter Bandwidth | fraction | 0.1 .. 2 | 100 % | 10.0 % .. 105 % .. 200 % |
| `Retro` | Precise/Retro | on/off |  | Off | 0 Off, 1 On |
| `LevelGate` | Gate Threshold | shown unit | -60 .. 12 | -inf dB | -inf dB .. -24 dB .. 12 dB |
| `OutputGain` | Output Level | shown unit | -24 .. 24 | 0.0 dB | -24 dB .. 0.0 dB .. 24 dB |
| `EnvelopeRate` | Attack Time | shown unit | 1 .. 1000 | 1.00 ms | 1.00 ms .. 31.6 ms .. 1.00 s |
| `EnvelopeRelease` | Release Time | shown unit | 10 .. 30000 | 150 ms | 10.0 ms .. 548 ms .. 30.0 s |
| `UvdThreshold` | Unvoiced Sensitivity | fraction | 0 .. 1 | 50.0 % | 0.00 % .. 50.0 % .. 100 % |
| `UvdSlow` | Unvoiced Speed | on/off |  | Fast | 0 Fast, 1 Slow |
| `UvdLevel` | Unvoiced Level | linear amplitude | 0.000316228 .. 1 | -inf dB | -inf dB .. -20 dB .. 0.0 dB |
| `CarrierSource/NoiseRate` | Noise Rate | Hz | 100 .. 20000 | 20.0 kHz | 100 Hz .. 1.41 kHz .. 20.0 kHz |
| `CarrierSource/NoiseCrackle` | Noise Crackle | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `CarrierSource/RoutedInput/Volume` | Ext. In Gain | linear amplitude | 0.000316228 .. 15.8489 | 0.00 dB | -inf dB .. 4.00 dB .. 24.0 dB |
| `CarrierSource/DetectionLowerBound` | Lower Pitch Detection | shown unit | 30 .. 300 | 80.0 Hz | 30.0 Hz .. 94.9 Hz .. 300 Hz |
| `CarrierSource/DetectionUpperBound` | Upper Filter Band | shown unit | 300 .. 3000 | 12.0 kHz | 200 Hz .. 1.90 kHz .. 18.0 kHz |
| `CarrierSource/OscillatorPitch` | Oscillator Pitch | shown unit | -36 .. 36 | 0.00 | -36.0 .. 0.00 .. 36.0 |
| `CarrierSource/OscillatorWaveform` | Oscillator Waveform | index into the items |  | Saw | 0 Saw, 1 Pulse10, 2 Pulse25, 3 Pulse48 |
| `CarrierFlatten` | Enhance | on/off |  | Off | 0 Off, 1 On |
| `MonoStereo` | Mono/Stereo | index into the items |  | Stereo | 0 Mono, 1 Stereo, 2 L/R |
| `DryWet` | Dry/Wet | fraction | 0 .. 1 | 100 % | 0.00 % .. 50.0 % .. 100 % |
| `ModulatorAmount` | Envelope Depth | fraction | 0 .. 2 | 100 % | 0.00 % .. 100 % .. 200 % |

## Wavetable

`<InstrumentVector>`, from `dv_all_wavetable.als`.

| path under the device | Live's name | stored as | range in the file | default | values / display at API min .. mid .. max |
|---|---|---|---|---|---|
| `On` | Device On | on/off |  | On | 0 Off, 1 On |
| `Voice_Oscillator1_On` | Osc 1 On | on/off |  | On | 0 Off, 1 On |
| `Voice_Oscillator1_Pitch_Transpose` | Osc 1 Transp | shown unit | -24 .. 24 | 0 st | -24 st .. 0 st .. 24 st |
| `Voice_Oscillator1_Pitch_Detune` | Osc 1 Detune | semitones | -0.5 .. 0.5 | 0 ct | -50 ct .. 0 ct .. 50 ct |
| `Voice_Oscillator1_Wavetables_WavePosition` | Osc 1 Pos | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Voice_Oscillator1_Effects_Effect1` | Osc 1 Effect 1 | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Voice_Oscillator1_Effects_Effect2` | Osc 1 Effect 2 | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Voice_Oscillator1_Pan` | Osc 1 Pan | pan -1..1 | -1 .. 1 | C | 50L .. C .. 50R |
| `Voice_Oscillator1_Gain` | Osc 1 Gain | linear amplitude | 0 .. 1 | 0.0 dB | -inf dB .. -6.0 dB .. 0.0 dB |
| `Voice_Oscillator2_On` | Osc 2 On | on/off |  | Off | 0 Off, 1 On |
| `Voice_Oscillator2_Pitch_Transpose` | Osc 2 Transp | shown unit | -24 .. 24 | 0 st | -24 st .. 0 st .. 24 st |
| `Voice_Oscillator2_Pitch_Detune` | Osc 2 Detune | semitones | -0.5 .. 0.5 | 0 ct | -50 ct .. 0 ct .. 50 ct |
| `Voice_Oscillator2_Wavetables_WavePosition` | Osc 2 Pos | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Voice_Oscillator2_Effects_Effect1` | Osc 2 Effect 1 | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Voice_Oscillator2_Effects_Effect2` | Osc 2 Effect 2 | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Voice_Oscillator2_Pan` | Osc 2 Pan | pan -1..1 | -1 .. 1 | C | 50L .. C .. 50R |
| `Voice_Oscillator2_Gain` | Osc 2 Gain | linear amplitude | 0 .. 1 | 0.0 dB | -inf dB .. -6.0 dB .. 0.0 dB |
| `Voice_SubOscillator_On` | Sub On | on/off |  | Off | 0 Off, 1 On |
| `Voice_SubOscillator_Tone` | Sub Tone | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Voice_SubOscillator_Gain` | Sub Gain | linear amplitude | 0 .. 1 | -6.0 dB | -inf dB .. -6.0 dB .. 0.0 dB |
| `Voice_SubOscillator_Transpose` | Sub Transpose | index into the items |  | -1 | 0 0, 1 -1, 2 -2 |
| `Voice_Filter1_On` | Filter 1 On | on/off |  | On | 0 Off, 1 On |
| `Voice_Filter1_Type` | Filter 1 Type | index into the items |  | Lowpass | 0 Lowpass, 1 Highpass, 2 Bandpass, 3 Notch, 4 Morph |
| `Voice_Filter1_CircuitLpHp` | Filter 1 LP/HP | index into the items |  | Clean | 0 Clean, 1 OSR, 2 MS2, 3 SMP, 4 PRD |
| `Voice_Filter1_CircuitBpNoMo` | Filter 1 BP/NO/Morph | index into the items |  | Clean | 0 Clean, 1 OSR |
| `Voice_Filter1_Slope` | Filter 1 Slope | index into the items |  | 12 | 0 12, 1 24 |
| `Voice_Filter1_Frequency` | Filter 1 Freq | shown unit | 20 .. 20480 | 20.5 kHz | 20.0 Hz .. 640 Hz .. 20.5 kHz |
| `Voice_Filter1_Resonance` | Filter 1 Res | fraction | 0 .. 1.25 | 0.0 % | 0.0 % .. 62 % .. 125 % |
| `Voice_Filter1_Drive` | Filter 1 Drive | shown unit | 0 .. 24 | 0.00 dB | 0.00 dB .. 12.0 dB .. 24.0 dB |
| `Voice_Filter1_Morph` | Filter 1 Morph | own scale | 0 .. 1 | 0 lp/bp | 0 lp/bp .. 0 hp/no .. 100 no/lp |
| `Voice_Filter2_On` | Filter 2 On | on/off |  | Off | 0 Off, 1 On |
| `Voice_Filter2_Type` | Filter 2 Type | index into the items |  | Highpass | 0 Lowpass, 1 Highpass, 2 Bandpass, 3 Notch, 4 Morph |
| `Voice_Filter2_CircuitLpHp` | Filter 2 LP/HP | index into the items |  | Clean | 0 Clean, 1 OSR, 2 MS2, 3 SMP, 4 PRD |
| `Voice_Filter2_CircuitBpNoMo` | Filter 2 BP/NO/Morph | index into the items |  | Clean | 0 Clean, 1 OSR |
| `Voice_Filter2_Slope` | Filter 2 Slope | index into the items |  | 12 | 0 12, 1 24 |
| `Voice_Filter2_Frequency` | Filter 2 Freq | Hz | 20 .. 20480 | 20.0 Hz | 20.0 Hz .. 640 Hz .. 20.5 kHz |
| `Voice_Filter2_Resonance` | Filter 2 Res | fraction | 0 .. 1.25 | 0.0 % | 0.0 % .. 62 % .. 125 % |
| `Voice_Filter2_Drive` | Filter 2 Drive | shown unit | 0 .. 24 | 0.00 dB | 0.00 dB .. 12.0 dB .. 24.0 dB |
| `Voice_Filter2_Morph` | Filter 2 Morph | own scale | 0 .. 1 | 0 lp/bp | 0 lp/bp .. 0 hp/no .. 100 no/lp |
| `Voice_Modulators_AmpEnvelope_Times_Attack` | Amp Attack | s | 0 .. 20 | 1.00 ms | 0.00 ms .. 1.25 s .. 20.0 s |
| `Voice_Modulators_AmpEnvelope_Times_Decay` | Amp Decay | shown unit | 0.0015 .. 20 | 600 ms | 1.50 ms .. 1.25 s .. 20.0 s |
| `Voice_Modulators_AmpEnvelope_Times_Release` | Amp Release | s | 0.0015 .. 20 | 600 ms | 1.50 ms .. 1.25 s .. 20.0 s |
| `Voice_Modulators_AmpEnvelope_Slopes_Attack` | Amp A Slope | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Voice_Modulators_AmpEnvelope_Slopes_Decay` | Amp D Slope | fraction | -1 .. 1 | 50 % | -100 % .. 0.0 % .. 100 % |
| `Voice_Modulators_AmpEnvelope_Slopes_Release` | Amp R Slope | fraction | -1 .. 1 | 50 % | -100 % .. 0.0 % .. 100 % |
| `Voice_Modulators_AmpEnvelope_Sustain` | Amp Sustain | linear amplitude | 0 .. 1 | -6.0 dB | -inf dB .. -12 dB .. 0.0 dB |
| `Voice_Modulators_AmpEnvelope_LoopMode` | Amp Loop Mode | index into the items |  | None | 0 None, 1 Trigger, 2 Loop |
| `Voice_Modulators_Envelope2_Times_Attack` | Env 2 Attack | s | 0 .. 20 | 1.00 ms | 0.00 ms .. 1.25 s .. 20.0 s |
| `Voice_Modulators_Envelope2_Times_Decay` | Env 2 Decay | shown unit | 0.0015 .. 20 | 600 ms | 1.50 ms .. 1.25 s .. 20.0 s |
| `Voice_Modulators_Envelope2_Times_Release` | Env 2 Release | s | 0.0015 .. 20 | 600 ms | 1.50 ms .. 1.25 s .. 20.0 s |
| `Voice_Modulators_Envelope2_Slopes_Attack` | Env 2 A Slope | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Voice_Modulators_Envelope2_Slopes_Decay` | Env 2 D Slope | fraction | -1 .. 1 | 50 % | -100 % .. 0.0 % .. 100 % |
| `Voice_Modulators_Envelope2_Slopes_Release` | Env 2 R Slope | fraction | -1 .. 1 | 50 % | -100 % .. 0.0 % .. 100 % |
| `Voice_Modulators_Envelope2_Values_Initial` | Env 2 Initial | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Voice_Modulators_Envelope2_Values_Peak` | Env 2 Peak | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `Voice_Modulators_Envelope2_Values_Sustain` | Env 2 Sustain | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Voice_Modulators_Envelope2_Values_Final` | Env 2 Final | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Voice_Modulators_Envelope2_LoopMode` | Env 2 Loop Mode | index into the items |  | None | 0 None, 1 Trigger, 2 Loop |
| `Voice_Modulators_Envelope3_Times_Attack` | Env 3 Attack | shown unit | 0 .. 20 | 1.00 ms | 0.00 ms .. 1.25 s .. 20.0 s |
| `Voice_Modulators_Envelope3_Times_Decay` | Env 3 Decay | s | 0.0015 .. 20 | 600 ms | 1.50 ms .. 1.25 s .. 20.0 s |
| `Voice_Modulators_Envelope3_Times_Release` | Env 3 Release | s | 0.0015 .. 20 | 600 ms | 1.50 ms .. 1.25 s .. 20.0 s |
| `Voice_Modulators_Envelope3_Slopes_Attack` | Env 3 A Slope | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Voice_Modulators_Envelope3_Slopes_Decay` | Env 3 D Slope | fraction | -1 .. 1 | 50 % | -100 % .. 0.0 % .. 100 % |
| `Voice_Modulators_Envelope3_Slopes_Release` | Env 3 R Slope | fraction | -1 .. 1 | 50 % | -100 % .. 0.0 % .. 100 % |
| `Voice_Modulators_Envelope3_Values_Initial` | Env 3 Initial | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Voice_Modulators_Envelope3_Values_Peak` | Env 3 Peak | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `Voice_Modulators_Envelope3_Values_Sustain` | Env 3 Sustain | fraction | 0 .. 1 | 50 % | 0.0 % .. 50 % .. 100 % |
| `Voice_Modulators_Envelope3_Values_Final` | Env 3 Final | fraction | 0 .. 1 | 0.0 % | 0.0 % .. 50 % .. 100 % |
| `Voice_Modulators_Envelope3_LoopMode` | Env 3 Loop Mode | index into the items |  | None | 0 None, 1 Trigger, 2 Loop |
| `Voice_Modulators_Lfo1_Retrigger` | LFO 1 Retrigger | on/off |  | On | 0 Off, 1 On |
| `Voice_Modulators_Lfo1_Shape_Type` | LFO 1 Shape | index into the items |  | Sine | 0 Sine, 1 Triangle, 2 Sawtooth, 3 Rectangle, 4 Noise |
| `Voice_Modulators_Lfo1_Shape_Amount` | LFO 1 Amount | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `Voice_Modulators_Lfo1_Shape_Shaping` | LFO 1 Shaping | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Voice_Modulators_Lfo1_Shape_PhaseOffset` | LFO 1 Phase Offset | shown unit | 0 .. 360 | 0.0 deg | 0.0 deg .. 180 deg .. 360 deg |
| `Voice_Modulators_Lfo1_Time_Sync` | LFO 1 Sync | index into the items |  | Free | 0 Free, 1 Tempo |
| `Voice_Modulators_Lfo1_Time_Rate` | LFO 1 Rate | shown unit | 0.01 .. 30 | 1.00 Hz | 0.01 Hz .. 3.76 Hz .. 30.00 Hz |
| `Voice_Modulators_Lfo1_Time_SyncedRate` | LFO 1 S. Rate | own scale | 0 .. 21 | 1/8 | 8 .. 5/16 .. 1/64 |
| `Voice_Modulators_Lfo1_Time_AttackTime` | LFO 1 Attack Time | shown unit | 0 .. 20 | 0.00 ms | 0.00 ms .. 1.25 s .. 20.0 s |
| `Voice_Modulators_Lfo2_Retrigger` | LFO 2 Retrigger | on/off |  | On | 0 Off, 1 On |
| `Voice_Modulators_Lfo2_Shape_Type` | LFO 2 Shape | index into the items |  | Sine | 0 Sine, 1 Triangle, 2 Sawtooth, 3 Rectangle, 4 Noise |
| `Voice_Modulators_Lfo2_Shape_Amount` | LFO 2 Amount | fraction | 0 .. 1 | 100 % | 0.0 % .. 50 % .. 100 % |
| `Voice_Modulators_Lfo2_Shape_Shaping` | LFO 2 Shaping | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Voice_Modulators_Lfo2_Shape_PhaseOffset` | LFO 2 Phase Offset | shown unit | 0 .. 360 | 0.0 deg | 0.0 deg .. 180 deg .. 360 deg |
| `Voice_Modulators_Lfo2_Time_Sync` | LFO 2 Sync | index into the items |  | Free | 0 Free, 1 Tempo |
| `Voice_Modulators_Lfo2_Time_Rate` | LFO 2 Rate | shown unit | 0.01 .. 30 | 1.00 Hz | 0.01 Hz .. 3.76 Hz .. 30.00 Hz |
| `Voice_Modulators_Lfo2_Time_SyncedRate` | LFO 2 S. Rate | own scale | 0 .. 21 | 1/8 | 8 .. 5/16 .. 1/64 |
| `Voice_Modulators_Lfo2_Time_AttackTime` | LFO 2 Attack Time | s | 0 .. 20 | 0.00 ms | 0.00 ms .. 1.25 s .. 20.0 s |
| `Voice_Modulators_TimeScale` | Time | fraction | -1 .. 1 | 0.0 % | -100 % .. 0.0 % .. 100 % |
| `Voice_Modulators_Amount` | Global Mod Amount | fraction | 0 .. 2 | 100 % | 0.0 % .. 100 % .. 200 % |
| `Voice_Unison_Amount` | Unison Amount | fraction | 0 .. 1 | 30 % | 0.0 % .. 50 % .. 100 % |
| `Voice_Global_Transpose` | Transpose | shown unit | -48 .. 48 | 0 st | -48 st .. 0 st .. 48 st |
| `Voice_Global_Glide` | Glide | s | 0 .. 20 | 0.00 ms | 0.00 ms .. 1.25 s .. 20.0 s |
| `Volume` | Volume | linear amplitude | 0 .. 1 | -9.0 dB | -inf dB .. -12 dB .. 0.0 dB |
