# Appendix A - Path index

Element -> what it is -> section. Paths relative to `Ableton/LiveSet/`; `<Track>`, `<Clip>`, `<Device>` as in
the chapters.

## Set level

| path | content | section |
|---|---|---|
| `@MinorVersion`, `@Creator` (on `Ableton`) | Live version | 1.2 |
| `NextPointeeId` | pointee allocator | 2.3 |
| `OverwriteProtectionNumber` | version guard | 1.2 |
| `Tracks/AudioTrack`, `MidiTrack`, `GroupTrack`, `ReturnTrack` | tracks in display order | 5.1 |
| `MasterTrack` | master; song parameters | 5.1, 4, 7.6 |
| `MasterTrack/DeviceChain/Mixer/Tempo` | song tempo (read its envelope) | 4.1 |
| `MasterTrack/DeviceChain/Mixer/TimeSignature` | signature (read its envelope) | 4.3 |
| `MasterTrack/DeviceChain/Mixer/GlobalGrooveAmount` | groove amount | 4.5 |
| `MasterTrack/DeviceChain/Mixer/CrossFade` | crossfader | 7.5 |
| `MasterTrack/AutomationEnvelopes` | tempo / signature map, master automation | 4.2, 4.3, 9 |
| `PreHearTrack/DeviceChain/Mixer/Volume` | cue volume | 7.6 |
| `SendsPre/SendPreBool[Id=n]` | return n pre / post | 7.4 |
| `Scenes/Scene` | scenes | 8.4 |
| `Transport/LoopOn`, `LoopStart`, `LoopLength` | arrangement loop | 4.4 |
| `Locators/Locators/Locator` | locators | 11 |
| `GroovePool/Grooves/Groove` | grooves | 4.5 |
| `ScaleInformation` | key / scale | 4.6 |
| `GlobalQuantisation`, `AutoQuantisation` | quantisation | 4.6 |
| `Annotation` | set info text | 4.6 |

## Track level

| path | content | section |
|---|---|---|
| `<Track>@Id` | track identity (used by routing) | 2.2, 5.1 |
| `<Track>/Name/EffectiveName`, `UserName` | name | 5.2 |
| `<Track>/Color` | colour index | 2.7 |
| `<Track>/TrackGroupId` | group membership | 5.4 |
| `<Track>/TrackDelay` | track delay | 5.3 |
| `<Track>/Freeze` | frozen | 8.6 |
| `<Track>/AutomationEnvelopes/Envelopes/AutomationEnvelope` | automation | 9.1 |
| `<Track>/TakeLanes/TakeLanes/TakeLane` | take lanes | 8.5 |
| `<Track>/DeviceChain/*Routing/Target` | routing | 7.3 |
| `<Track>/DeviceChain/Mixer/Volume`, `Pan`, `PanMode`, `SplitStereoPan*` | level, pan | 7.1 |
| `<Track>/DeviceChain/Mixer/Speaker`, `SoloSink` | mute (true = on), solo | 7.2 |
| `<Track>/DeviceChain/Mixer/Sends/TrackSendHolder` | sends | 7.4 |
| `<Track>/DeviceChain/Mixer/CrossFadeState` | crossfade assign | 7.5 |
| `<Track>/DeviceChain/MainSequencer/ClipSlotList/ClipSlot` | Session slots | 8.3 |
| `<Track>/DeviceChain/MainSequencer/Sample/ArrangerAutomation/Events` | arrangement audio clips | 8.2 |
| `<Track>/DeviceChain/MainSequencer/ClipTimeable/ArrangerAutomation/Events` | arrangement MIDI clips | 8.2 |
| `<Track>/DeviceChain/MainSequencer/Recorder/IsArmed`, `TakeCounter` | arm, take counter | 5.3, 8.5 |
| `<Track>/DeviceChain/MainSequencer/MonitoringEnum` | monitoring | 5.3 |
| `<Track>/DeviceChain/MainSequencer/MidiControllers/ControllerTargets.N` | MIDI controller pointees | 9.4 |
| `<Track>/DeviceChain/FreezeSequencer` | freeze render | 8.6 |
| `<Track>/DeviceChain/DeviceChain/Devices` | devices | 10.1 |

## Clip level

| path | content | section |
|---|---|---|
| `<Clip>/CurrentStart`, `CurrentEnd` | position (arrangement) | 6.2 |
| `<Clip>/Loop/*` | loop, start / end marker | 6.3 |
| `<Clip>/IsWarped`, `WarpMarkers/WarpMarker` | warping | 6.4 |
| `<Clip>/SampleRef/FileRef` | audio file | 6.5 |
| `<Clip>/SampleVolume`, `PitchCoarse`, `PitchFine`, `WarpMode`, `Fades/*` | audio clip settings | 6.6 |
| `<Clip>/Notes/KeyTracks/KeyTrack/Notes/MidiNoteEvent` | notes | 6.7 |
| `<Clip>/Notes/PerNoteEventStore` | note expressions (MPE) | 6.7 |
| `<Clip>/BankSelectCoarse`, `BankSelectFine`, `ProgramChange` | bank / program | 6.7 |
| `<Clip>/Envelopes/Envelopes/ClipEnvelope` | clip envelopes | 6.8 |
| `<Clip>/TakeId` | take | 6.9 |
| `<Clip>/Name`, `Color`, `Disabled`, `Launch*`, `GrooveSettings/GrooveId` | common fields | 6.10 |

## Device level

| path | content | section |
|---|---|---|
| `<Device>/On` | on / off | 10.2 |
| `<Device>/UserName` | name | 10.2 |
| `<Device>/Branches/*Branch` | rack chains | 10.4 |
| `<Device>/MacroControls.N` | macros | 10.4 |
| `<Device>/Branches/DrumBranch/BranchInfo/ReceivingNote` | drum pad note (128 - n) | 10.4 |
| `<Device>/PluginDesc/Vst3PluginInfo` | plugin identity and state | 10.5 |
| `<Device>/ParameterList/PluginFloatParameter` | plugin parameter slots | 10.5 |
| `<Device>/SideChain` | sidechain | 10.6 |
| `<Device>/Player/MultiSampleMap` | Simpler sample | 10.7 |
| `*/KeyMidi` | MIDI / macro mapping | 10.4 |
