# 10 Devices

Effects and instruments on a track. Paths are relative to a device element (`<Device>`) unless they start with
`<Track>`.

**Questions this chapter answers**

| question | section |
|---|---|
| which devices are on a track, in which order, on or off? | 10.1, 10.2 |
| where is a device parameter, in which unit? | 10.3 |
| racks: chains, macros, drum pads | 10.4 |
| a plugin: which one, its parameters, its state | 10.5 |
| sidechain inputs | 10.6 |
| Simpler: which sample | 10.7 |

## 10.1 Device chain

`<Track>/DeviceChain/DeviceChain/Devices` lists the devices **in signal order** (document order). The element
name is the device class; `@Id` is a list Id, not a position (dv_move: Utility moved first became `Id="2"`).

| element | device | evidence |
|---|---|---|
| `Eq8` | EQ Eight | dv_eq8 |
| `StereoGain` | Utility | dv_two |
| `Compressor2` | Compressor | sd_comp |
| `Operator` | Operator | dv_operator |
| `OriginalSimpler` | Simpler | sm_load |
| `AudioEffectGroupDevice`, `InstrumentGroupDevice`, `DrumGroupDevice` | Audio Effect / Instrument / Drum Rack | rk_* |
| `PluginDevice` | VST3 plugin (VST2 / AU: *not tested*) | pl_* |
| `MxDeviceMidiEffect` (and presumably `MxDeviceAudioEffect`, `MxDeviceInstrument`) | Max for Live device; *not decoded* | rk_instr (inside a preset) |
| `ChannelEq`, `Saturator`, `GlueCompressor`, `DrumBuss`, `Reverb`, `MidiPitcher`, ... | other built-ins, seen inside presets | rk_drum |

The track's mixer (7) is not in this list. The master and returns have device chains too (dv_master_eq).

## 10.2 Common device fields

| field | meaning | evidence |
|---|---|---|
| `On/Manual` | device on (a parameter: automatable) | dv_eq8_off |
| `UserName` | name typed by the user; "" = the class or preset name | dv_eq8_name |
| `Annotation` | info text | |
| `LastPresetRef` | the preset file the device was loaded from (a `FileRef`, 6.5) | rk_instr |
| `IsFolded`, `IsExpanded`, `ShouldShowPresetName`, `LastSelected*` | view state | |
| `SourceContext` | browser entry; ignore | |
| `Pointee@Id` | the device's own pointee (2.3); *what references it is open* | |

## 10.3 Parameters

Built-in device parameters are **parameter records** (2.4) at fixed structural paths, **not** by display name:
EQ Eight "1 Gain A" is `Bands.0/ParameterA/Gain/Manual` (dv_eq8_gain). Values are in the unit **shown in the UI**
(dB, Hz, %): EQ gain 6 = +6 dB, Operator Filter Freq 12000 = 12 kHz (ce_dev).

This document does not list every device's parameters. To map a path to a name, load the device in Live and
compare with the API's parameter list (the method of dv_eq8), or diff a set where one parameter was changed.

## 10.4 Racks

| field | meaning | evidence |
|---|---|---|
| `Branches/<Kind>Branch@Id` | one chain (`AudioEffectBranch`, `InstrumentBranch`, `DrumBranch`, `MidiEffectBranch`*) in document order | rk_instr, rk_group |
| `<Branch>/Name` | chain name | rk_chain |
| `<Branch>/DeviceChain/.../Devices` | the chain's devices (e.g. `AudioToAudioDeviceChain/Devices`) | rk_group |
| `<Branch>/MixerDevice/Volume/Manual`, `Panorama/Manual`, `Speaker/Manual` | chain volume (linear), pan, on (= not muted) | rk_chain, rk_pad |
| `MacroControls.0..15/Manual` | macro values, 0..127 | rk_macro (64) |
| `MacroDisplayNames.n`, `MacroDefaults.n` | macro names, defaults | rk_macro |
| `NumVisibleMacroControls` | macros shown (changes two at a time: 8 -> 10) | rk_add_macro |
| `MacroVariations/MacroSnapshots/MacroSnapshot` | variations: `SnapshotName`, `MacroValues.n`, `MacroHasValue.n` (only **mapped** macros are stored) | rk_variation, rk_map |

*`MidiEffectBranch` by analogy, not seen.

**Macro mappings** are stored on the **target** parameter as a `KeyMidi` element with `Channel` 16 and
`NoteOrController` = macro index (0 = Macro 1): the same shape as a MIDI mapping (rk_map). Mapping ranges and how
a macro value turns into the target value: *not decoded*.

**Grouping** devices into a rack moves them into the rack's first chain and keeps their pointee IDs (rk_group).

**Drum Rack pads** (`DrumBranch/BranchInfo`):

| field | meaning | evidence |
|---|---|---|
| `ReceivingNote` | **128 - MIDI note** of the pad (C1 = 36 -> 92) | rk_drum, rk_copy_pad (52 -> 76) |
| `SendingNote` | note sent into the chain (default 60) | rk_pad (72) |
| `ChokeGroup` | choke group, 0 = none | rk_pad (1) |

Empty pads are not stored. A pad's mute is its branch's `MixerDevice/Speaker`.

Factory presets are large (808 Core Kit: about 33 000 elements, 3227 pointee IDs) and carry preset paths of
their own (Appendix E).

## 10.5 Plugins

`PluginDevice` (pl_proq: FabFilter Pro-Q 3, pl_rx: iZotope RX 11 De-click, both VST3):

| field | meaning |
|---|---|
| `PluginDesc/Vst3PluginInfo/Name` | the plugin's name ("Pro-Q 3") |
| `PluginDesc/Vst3PluginInfo/Uid/Fields.0..3` | the VST3 class ID as four signed 32-bit integers: **the identity to look the plugin up by** |
| `PluginDesc/Vst3PluginInfo/DeviceType` | 2 for an audio effect (*inferred*) |
| `.../NumAudioInputs`, `NumAudioOutputs` | bus counts |
| `.../IsPlaceholderDevice` | true when the plugin was missing on load (*not tested*) |
| `.../Preset/Vst3Preset/ProcessorState`, `ControllerState` | the plugin's own state chunks, as hex text: **carry as an opaque blob** |
| `.../WinPosX`, `WinPosY` | plugin window position; view state |
| `On/Manual` | device on (pl_proq_off) |
| `ParameterList/PluginFloatParameter` | always 128 slots, below |

Any change to the plugin re-saves the preset (`Vst3Preset@Id` 0 -> 1, blob rewritten).

**Parameter slots.** Live exposes up to 128 plugin parameters, each with `ParameterName`, `ParameterId` (the
plugin's own parameter Id), `VisualIndex`, and `ParameterValue/Manual` in the plugin's plain range, plus
`AutomationTarget` / `ModulationTarget` pointees (263 pointees per plugin). Unused slots have `ParameterId` -1,
`VisualIndex` 1073741823 (0x3FFFFFFF), `Manual` 0.1234567687. Plugins with many parameters (Pro-Q 3) list none
until the user configures them (pl_proq_param: Band 1 Frequency as **log2(Hz)**, Gain in dB). The device's X-Y
control: `AxisX` / `AxisY` = 1-based slot index, 0 = none.

**State blobs.** Pro-Q 3 `ProcessorState` is FabFilter's "FFBS" chunk: int32 1, int32 count, then float32
values in the same plain units (float 0 = band 1 used, 1 = frequency log2(Hz), 2 = gain dB). RX 11 is "sSC\0" +
zlib-compressed JSON. Neither contained user or licence data. Vendor formats are not part of this document.

## 10.6 Sidechain

`<Device>/SideChain` (Compressor and others):

| field | meaning | evidence |
|---|---|---|
| `SideChain/OnOff/Manual` | sidechain on | sd_route |
| `SideChain/RoutedInput/Routable/Target` | source: `AudioIn/Track.<id>/PostFxOut`, `.../PreFxOut`; `AudioIn/None` = none (shown "No Output") | sd_route, sd_route_pre |

Display strings as in track routing (7.3).

## 10.7 Simpler

| field | meaning | evidence |
|---|---|---|
| `Player/MultiSampleMap/SampleParts/MultiSamplePart/SampleRef` | the sample (6.5) | sm_load |
| `.../MultiSamplePart/SampleWarpProperties/WarpMode`, `IsWarped` | warp settings as for clips (6.6) | sm_warp |
| `Globals/PlaybackMode` | 0 Classic, 1 One-Shot, 2 Slice | sm_slice |

Dropping a sample on a MIDI track creates a Simpler, names the track after the sample and arms it.

## 10.8 Open

- Parameter maps of built-in devices (only the ones touched are known).
- Max for Live devices, VST2 / AU plugins, missing-plugin placeholders.
- Macro mapping ranges; the device `Pointee`.
- Other `DeviceType` values.
