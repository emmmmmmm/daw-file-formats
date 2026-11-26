# 2 Object model

How values, lists, IDs and references are written, shared by all later chapters.

**Questions this chapter answers**

| question | section |
|---|---|
| how is a value stored; booleans, numbers, text? | 2.1 |
| which `Id` attributes are identities, which are list positions? | 2.2 |
| how do I resolve a `PointeeId`? | 2.3 |
| what is inside one parameter (`Manual`, `AutomationTarget`, ...)? | 2.4 |
| which time unit, which gain unit? | 2.5 |
| what is the event at time -63072000? | 2.6 |
| what does a colour number mean? | 2.7 |

## 2.1 Values

- Almost every value is an element with a `Value` attribute: `<Tempo><Manual Value="120"/></Tempo>`.
  Exceptions are attribute-style records: note events, automation events, warp markers
  (`<FloatEvent Id="0" Time="4" Value="1"/>`), `Locator`-like lists use the element style again.
- Booleans: `true` / `false`.
- Numbers: decimal text. Floats are printed in the **shortest form that round-trips** (`0.1995263398`,
  `4.5495416042291046`): read them as IEEE doubles; integers have no decimal point.
- Text: XML-escaped UTF-8 (`Name`, `Annotation`, `UserName`, paths).
- Empty text `""` means "not set" for user names: `Name/UserName` "" = the track keeps its automatic name.
- Hex blobs (plugin state, 10.5) are text of hex digit pairs, broken into lines with tabs.

## 2.2 Three kinds of `Id`

| kind | where | meaning | stable? |
|---|---|---|---|
| **pointee ID** | `AutomationTarget`, `ModulationTarget`, `*ModulationTarget` (sequencer), `ControllerTargets.N`, `Pointee` | document-wide identity of something that can be automated, modulated or referenced | yes: never renumbered on save |
| **list Id** | tracks, scenes, clip slots, clips, devices, branches, locators, key tracks, send holders, take lanes, envelopes, warp markers | numbers items within one list | no: items are re-created with new Ids on edits (au_move, dv_move) |
| **event Id** | `FloatEvent`, `EnumEvent`, `WarpMarker` | a per-run creation counter | no: meaningless when reading |

**List Ids are not positions.** Document order is the order (track order, device chain order, ...). The Id is
"next free number" at creation: moving Utility before EQ Eight re-creates it as `StereoGain Id="2"`, first in the
list (dv_move); deleting a track leaves the others' Ids alone (tr_delete).

**Exception: track Ids are references.** A track's `Id` is used *by value* in routing strings
(`AudioOut/Track.14/TrackIn`, 7.3; `AudioIn/Track.14/PostFxOut`, 10.6) and in `TrackGroupId` (5.4). It is
stable for the life of the track. `TrackSendHolder Id` and `SendPreBool Id` are the **return index** (7.4).

When writing: keep list Ids unique within their list, event Ids unique within their envelope.

## 2.3 Pointee IDs

`LiveSet/NextPointeeId` is the allocator: a new object takes consecutive IDs starting there, and the counter
advances by exactly the number taken (tr_audio 26, tr_return 23, tr_midi 152 incl. 131 `ControllerTargets`,
dv_eq8 137, Utility 21, Operator 380). Duplicating takes fresh IDs the same way (tr_dup). Existing IDs are never
renumbered; low IDs (1..27 on master and pre-hear) are left from the template the set descends from.

### Recipe: resolve a `PointeeId`

1. Index every element with an `Id` attribute whose tag is `AutomationTarget`, `ModulationTarget`, any
   `*ModulationTarget`, `ControllerTargets.<n>` or `Pointee`.
2. Look up the `PointeeId` value. The **parent** of the found element is the parameter record (2.4); its tag is
   the parameter (`Volume`, `Pan`, `Tempo`, `Gain`, ...), its ancestors say which device and track.
3. Envelopes use the `AutomationTarget` Id (track automation and clip envelopes alike: at_vol, sa_env).
4. An unknown ID: Live drops the envelope on load (cc_* on unusable controller slots). Skip it.

**Never hard-code IDs.** The song tempo is pointee 8 in this corpus only because of the template: always find
`MasterTrack/DeviceChain/Mixer/Tempo/AutomationTarget@Id` first.

## 2.4 Parameter record

Every automatable parameter is an element with this shape (track volume):

```xml
<Volume>
  <LomId Value="0"/>
  <Manual Value="1"/>                         <!-- the static value -->
  <MidiControllerRange><Min Value="0.0003162277571"/><Max Value="1.99526238"/></MidiControllerRange>
  <AutomationTarget Id="16136"><LockEnvelope Value="0"/></AutomationTarget>
  <ModulationTarget Id="16137"><LockEnvelope Value="0"/></ModulationTarget>
</Volume>
```

| child | meaning |
|---|---|
| `Manual` | the parameter's value when it is not automated, in its stored unit (2.5) |
| `MidiControllerRange/Min`, `Max` | the parameter's range in the same unit (MIDI-mapping range) |
| `AutomationTarget@Id` | pointee ID for automation and clip envelopes |
| `ModulationTarget@Id` | a second pointee; no case referenced it (*meaning open*) |
| `LockEnvelope` | 0 / 1; *meaning open* (9.5) |
| `KeyMidi` | a MIDI or macro mapping, if present (10.4) |

Switch-like parameters (`On`, `Speaker`, `CrossFadeState`) have no `ModulationTarget` and no range. Some values
that are not automatable are plain elements (`SoloSink`, `PanMode`, `MonitoringEnum`).

**Which value is current?** If an automation envelope (9) targets the parameter, the envelope wins and `Manual` is
only the last static value (at_tempo: `Tempo/Manual` 120, envelope 140). Otherwise `Manual`.

## 2.5 Units

| quantity | unit | example |
|---|---|---|
| time on the Arrangement | **song beats**: quarter notes from the arrangement start, whatever the signature | locator at 8 = bar 3 in 4/4 (so_cue) |
| time inside a clip | **clip time**: beats (warped) or file seconds (unwarped), 6.1 | |
| tempo | BPM | `Tempo/Manual` 95.5 (so_tempo_frac) |
| volume, send, clip gain, rack chain volume | **linear amplitude**, 1 = 0 dB | LOM 0.5 -> 0.1995263398 = -14 dB (mx_vol) |
| -inf dB | 0.0003162277571 (= -70 dB, the bottom of the range) | default send (tr_return) |
| pan | -1 (left) .. 1 (right) | mx_pan |
| device parameters | the value shown in the UI (dB, Hz, %) | EQ Eight gain 6 = +6 dB (dv_eq8_gain) |
| percentages of song settings | 0..100 | groove amount 50 (so_groove) |
| track delay | ms, or samples if `IsValueSampleBased` (5.3) | tr_delay |

Converting song beats to seconds needs the tempo map (4.2).

## 2.6 The default event (-63072000)

Every envelope (automation 9, clip envelope 6.8, tempo / signature 4) starts with an event at
`Time="-63072000"`. It holds the value **before the first real point**, and with no other points, the value for
all time. (-63072000 = 2 x 365 x 86400, two years in seconds, though it sits in a beat field; *meaning of the
number open*.)

With exactly one real point the envelope is a **constant**: Live sets the default event to the same value
(at_tempo: 140 / 140; ce_cc). A ramp needs two real points.

## 2.7 Colours

`Color` on tracks, clips and scenes is an **index into Live's colour palette** (the API's `color_index`):
tr_color 17 -> 5, md_clip_color 3, sc_color 10. -1 = no colour (scenes). The palette has 70 entries (0..69)
in Live 11's colour chooser (*inferred* from the UI; the highest index in the corpus is 40). The RGB values of the palette are not
stored in the set and *not decoded yet* (D).

## 2.8 Open

- The RGB palette.
- `ModulationTarget`: what refers to it.
- `LockEnvelope` per target (9.5).
- The -63072000 constant.
