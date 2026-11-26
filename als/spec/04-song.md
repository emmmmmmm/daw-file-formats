# 4 Song

Set-wide values: tempo, time signature, arrangement loop, grooves and a few switches. Most live on the
**master track**: tempo, signature and groove amount are parameters of `MasterTrack/DeviceChain/Mixer`, and their
automation is in `MasterTrack/AutomationEnvelopes`.

**Questions this chapter answers**

| question | section |
|---|---|
| what is the tempo, and where does it change? | 4.1, 4.2 |
| what is the time signature, and where does it change? | 4.3 |
| where is the arrangement loop? | 4.4 |
| which grooves exist, how strong are they? | 4.5 |
| key / scale, quantisation, other switches | 4.6 |

## 4.1 Tempo

| field | meaning | evidence |
|---|---|---|
| `MasterTrack/DeviceChain/Mixer/Tempo/Manual` | static tempo, BPM (range 60..200 in `MidiControllerRange`; the real limits are wider, *not tested*) | so_tempo_frac (95.5) |
| the envelope on `Tempo/AutomationTarget@Id` | **the tempo**: default event = tempo before the first point | so_tempo_frac, at_tempo |

Live writes both. A tempo change through the API (or the tempo field) updates both; drawing automation changes
only the envelope (at_tempo: `Manual` 120, envelope 140). **Read the envelope.** Every set in the corpus has
both envelopes (tempo and signature) on the master track.

Loading a clip into an empty set can change the song tempo to the clip's (sa_clip 120 -> 90, ext_sample
-> 105.5). Scenes can carry a tempo too (8.4), applied when the scene is launched; that is Session-only.

## 4.2 Tempo map

The tempo envelope is a list of `FloatEvent Time Value`: `Time` in song beats, `Value` in BPM. Between two points
the tempo ramps; a step is two events at the same time (as in all envelopes, 9.2).

### Recipe: song beats -> seconds

```
events = tempo envelope, sorted by Time, the default event first (time -inf)
seconds(x) = sum over the segments up to x of  segment length in beats * 60 / bpm
```

- Constant segment (`v1 = v2`): `dt = (b2 - b1) * 60 / v1`.
- Ramp segment: *not decoded*. If Live ramps the tempo linearly in **beats**, then
  `dt = 60 * (b2 - b1) / (v2 - v1) * ln(v2 / v1)`; if linearly in **time**, the formula differs. No case in the
  corpus has a ramp (at_tempo ended up as a constant: one point, 2.6). Curved segments (9.2) on tempo: *not tested*.

## 4.3 Time signature

The signature is an enum parameter, `MasterTrack/DeviceChain/Mixer/TimeSignature`, with **no** `Manual` that
matters (it stayed 201 in all 8 signature cases). The truth is the `EnumEvent` list of its envelope.

**Encoding** (so_sig*, confirmed over the whole range):

```
value = (numerator - 1) + 99 * log2(denominator)
numerator   = value mod 99 + 1
denominator = 2 ^ (value div 99)
```

| value | signature | case |
|---|---|---|
| 0 | 1/1 | so_sig_11 |
| 101 | 3/2 | so_sig_32 |
| 200 | 3/4 | so_tempo_sig |
| 201 | 4/4 (default) | base |
| 302 | 6/8 | so_sig_68 |
| 303 | 7/8 | so_sig |
| 308 | 12/8 | so_sig_128 |
| 400 | 5/16 | so_sig_516 |
| 494 | 99/16 | so_sig_9916 |

Numerators 1..99, denominators 1..16 (powers of two).

**Signature changes** are further `EnumEvent Time Value` in the same envelope, `Time` in song beats
(at_sig_change: `EnumEvent Time="28" Value="200"` = 3/4 from beat 28). Bars are counted from the signature in
force: with 4/4 up to beat 28, the change starts bar 8.

> **Open** (at_sig_change): the case asked for the change at bar 5 (beat 16 in 4/4), the file says beat 28.
> Either the change landed elsewhere, or signature-event times are not plain song beats. Needs a re-check.

A **clip** has its own signature (6.10), stored as plain numerator / denominator.

## 4.4 Arrangement loop and punch

| field | meaning | evidence |
|---|---|---|
| `Transport/LoopOn` | loop switch | so_loop |
| `Transport/LoopStart` | loop start, song beats | so_loop (4) |
| `Transport/LoopLength` | loop length, beats (not the end) | so_loop (12) |
| `Transport/LoopIsSongStart` | *not tested* | |
| `Transport/PunchIn`, `PunchOut` | punch switches; *not tested* | |
| `Transport/CurrentTime` | playhead position; view state (B) | |

## 4.5 Grooves

| field | meaning | evidence |
|---|---|---|
| `MasterTrack/DeviceChain/Mixer/GlobalGrooveAmount/Manual` | global groove amount, percent (default 100) | so_groove (50) |
| `GroovePool/Grooves/Groove@Id` | one groove of the pool; clips refer to it by this Id (`GrooveSettings/GrooveId`, 6.10) | gv_groove |
| `Groove/Name` | name (from the `.agr` file) | gv_groove |
| `Groove/Clip` | the groove's timing template, a MIDI clip (6.7) | gv_groove |
| `Groove/Grid`, `QuantizationAmount`, `TimingAmount`, `RandomAmount`, `VelocityAmount` | the Groove Pool controls | gv_groove (defaults only) |
| `Groove/FileRef` | the `.agr` file (a Core Library reference, `RelativePathType` 5, 6.5) | gv_groove |

How a groove shifts notes (the groove algorithm) is not part of the file and *not described here*. A converter
that cannot apply grooves should report them.

## 4.6 Other song settings

| field | meaning | evidence |
|---|---|---|
| `ScaleInformation/RootNote` | key: 0 = C .. 11 = B | so_scale (A = 9) |
| `ScaleInformation/Name` | scale name as text (`Major`, `Minor`, ...) | so_scale |
| `InKey` | the "Scale" switch in the MIDI editor; *not tested* | |
| `GlobalQuantisation` | launch quantisation; default 4 = 1 Bar. *Inferred* (API order): 0 None, 1 8 Bars, 2 4 Bars, 3 2 Bars, 4 1 Bar, 5 1/2, 6 1/2T, 7 1/4, 8 1/4T, 9 1/8, 10 1/8T, 11 1/16, 12 1/16T, 13 1/32 | so_ctq (7) |
| `AutoQuantisation` | MIDI record quantisation. *Inferred*: 0 None, 1 1/4, 2 1/8, 3 1/8T, 4 1/8 + 1/8T, 5 1/16, 6 1/16T, 7 1/16 + 1/16T, 8 1/32 | so_mrq (5) |
| `ArrangementOverdub` | MIDI arrangement overdub | so_overdub |
| `AutomationMode` | the automation view switch (A); set by drawing automation; view state for a reader | at_vol |
| `SmpteFormat` | time display format; *not tested* | |
| `Annotation` | the set's info text | |
| `MasterTrack/DeviceChain/Mixer/CrossFade/Manual` | crossfader position (7.5) | mx_crossfader |

## 4.7 Open

- Tempo ramps: interpolation (beats or time), curved tempo segments.
- Signature change time unit (at_sig_change: 28 vs the expected 16).
- Quantisation enum values beyond the two set (inferred from the API order).
- `LoopIsSongStart`, punch, `InKey`, `SmpteFormat`.
