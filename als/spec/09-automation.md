# 9 Automation

Parameter changes over song time, stored per track. Clip envelopes (changes over clip time, inside a clip) share
the event format and are covered in 6.8; their interaction with automation is 9.3.

**Questions this chapter answers**

| question | section |
|---|---|
| where is a track's automation, which parameter does it move? | 9.1 |
| what value does a parameter have at song beat x? | 9.2 |
| clip envelopes vs track automation | 9.3 |
| MIDI controller envelopes (pitch bend, CCs) | 9.4 |
| `LockEnvelope`, Lock Envelopes | 9.5 |

## 9.1 Envelopes

`<Track>/AutomationEnvelopes/Envelopes/AutomationEnvelope@Id` (list Id), one per automated parameter:

| field | meaning | evidence |
|---|---|---|
| `EnvelopeTarget/PointeeId` | the parameter's `AutomationTarget@Id` (resolve as in 2.3) | at_vol (16136 = track volume), at_dev (EQ Eight gain) |
| `Automation/Events` | the events, below | at_vol |
| `Automation/AutomationTransformViewState` | editor state; ignore | |

The envelope sits on the track that **owns the parameter**: mixer and device parameters on their track, song
tempo and signature on the master (4.1, 4.3). The `<Track>/DeviceChain/AutomationLanes` element only lists
which lanes are shown (view state).

**Events** (attributes, not `Value` elements):

| element | used for | attributes |
|---|---|---|
| `FloatEvent` | continuous parameters | `Id`, `Time` (song beats), `Value` (the parameter's stored unit, 2.5), optional `CurveControl1X/1Y/2X/2Y` |
| `EnumEvent` | enum parameters (time signature) | `Id`, `Time`, `Value` |
| `BoolEvent` | switches (mute, device on) | *expected by analogy; not in the corpus* |

The first event is the **default event** at -63072000 (2.6). Event `Id`s are a creation counter: unique within
the list, otherwise meaningless (au_warp_off, at_vol: 1, 264; at_curve 1 -> 318).

## 9.2 Recipe: value at song beat x

1. Sort the events by `Time`, keeping document order for equal times (a **step** is two events at the same time:
   the first is the value arriving, the second the value leaving).
2. Before the first real event: the default event's value. After the last: the last value.
3. Between events `e1` (time `t1`, value `v1`) and `e2` (`t2`, `v2`):
   - `EnumEvent` / switches: `v1` holds until `t2`.
   - `FloatEvent`, no curve: linear, `v = v1 + (x - t1) / (t2 - t1) * (v2 - v1)`.
   - `FloatEvent` with `CurveControl*` on **`e1`** (the event that *starts* the segment; at_curve curved the
     segment 4..12 and the attributes appeared on the event at 4): a cubic Bezier from `(t1, v1)` to `(t2, v2)`
     with control points `(CurveControl1X, CurveControl1Y)` and `(CurveControl2X, CurveControl2Y)` in coordinates
     normalised to the segment (x: 0 = `t1`, 1 = `t2`). *Inferred*: y 0 = `v1`, 1 = `v2`; at_curve (1 -> 0.2512,
     controls (0.039, 0.883), (0.117, 0.961)) would then drop fast at first. One sample; the y orientation and
     whether interpolation happens on the stored value or on the fader position (dB) are *open*.
4. Linear interpolation of **volume** happens on the stored linear value or in dB: *open* (affects the shape of a
   fade, not its end points).

With automation present, the parameter's `Manual` is not used (2.4).

## 9.3 Clip envelopes and track automation

A clip envelope (6.8) targets the same `AutomationTarget@Id` as track automation. How the two combine (does a
clip envelope on volume scale the automated value, or replace it?) is *not tested*. Live's manual describes
mixer clip envelopes as *modulation* relative to the current value; confirming that needs a playback probe like
9.4. Until then a converter should report clip envelopes on automated parameters.

## 9.4 MIDI controllers

A MIDI track has 131 controller pointees in
`DeviceChain/MainSequencer/MidiControllers/ControllerTargets.0` .. `.130`. Clip envelopes (and, *not tested*,
track automation) on them send MIDI. Mapping confirmed by playback (cc_*: crafted envelopes played into a virtual
MIDI port):

| slot | sends | values |
|---|---|---|
| `.0` | pitch bend | -8192..8191 (14-bit value - 8192) |
| `.1` | channel pressure | 0..127 |
| `.2` | (CC 0, bank MSB): not usable, the envelope is dropped on load | |
| `.3` .. `.33` | CC 1 .. 31 | 0..127 |
| `.34` | (CC 32, bank LSB): dropped | |
| `.35` .. `.121` | CC 33 .. 119 | 0..127 |
| `.122` .. `.129` | (CC 120..127, channel mode): dropped | |
| `.130` | unknown; dropped | |

So **CC n = `.(n + 2)`** for every usable CC. Bank select and program change are clip fields instead (6.7).
Live drops envelopes on the unusable slots silently when loading, and keeps the rest unchanged (including
hand-picked event Ids).

## 9.5 Lock Envelopes and `LockEnvelope`

Options > Lock Envelopes (whether automation stays put when clips move) is an **application preference**, not
stored (lk_lock: file identical). The set simply stores where the points ended up: lk_locked (Lock on) kept the
volume points at 0 and 1 while the clip moved; lk_free (Lock off) moved them with the clip (2, 3, plus a held
point at 0). A reader needs nothing more.

Every `AutomationTarget` / `ModulationTarget` has a `LockEnvelope` value, 1 by default only on `ControllerTargets.1`,
`.11` (CC 9) and `.66` (CC 64), 0 elsewhere. No case changed it, including lk_locked / lk_free. *Meaning open.*

## 9.6 Open

- Curve orientation (y), interpolation domain (linear value vs dB) for volume.
- Clip envelope + automation interaction.
- `BoolEvent` (mute / device on automation); track automation on `ControllerTargets`.
- `LockEnvelope` per target.
- Note expressions (MPE) are not sent through a MIDI port by Live 11 (cc_mpe, cc_mpe2; 6.7).
