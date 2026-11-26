# 10 Devices

Effects and instruments on a track: the device list, the fields every device has, parameters, racks, plugins,
sidechains and Simpler. The track's mixer is not a device in this sense (chapter 7); device automation is in 9.3.
This chapter does not list every device's parameters (10.3 says how to find them).

**Words used in the comments.** *ignore* = carries no music: skip it when reading, copy it from a template when
writing. *not tested* = no test set changed it. *inferred* = a guess that fits the data. *sampled* = seen in one
test set. Everything still open is collected in [Appendix C](C-open.md).

## 10.1 Device chain

From `dv_two.als`: EQ Eight, then Utility, on an audio track.

```xml
<AudioTrack Id="14">
  ...
  <DeviceChain>
    ...
    <DeviceChain>
      <Devices>
        <!--
          The devices IN SIGNAL ORDER (= document order). The element name is the device kind.
          @Id: list Id, not a position (moving a device re-creates it with a new Id, 2.2).
          Kinds seen in the corpus:
            Eq8 EQ Eight             StereoGain Utility          Compressor2 Compressor
            Operator                 OriginalSimpler Simpler     PluginDevice a VST3 plugin (10.5)
            AudioEffectGroupDevice   Audio Effect Rack (10.4)
            InstrumentGroupDevice    Instrument Rack             DrumGroupDevice Drum Rack
            MxDeviceMidiEffect       a Max for Live MIDI effect (inside a preset); not decoded
            inside factory presets: ChannelEq, Saturator, GlueCompressor, Limiter, DrumBuss,
            Reverb, Redux2, Drift, Amp, AutoFilter
          Return tracks and the master have a device chain too, in the same place.
        -->
        <Eq8 Id="0">...</Eq8>
        <StereoGain Id="1">...</StereoGain>
      </Devices>
      <SignalModulations />             <!-- empty in every test set; not tested -->
    </DeviceChain>
  </DeviceChain>
```

## 10.2 A device

From `dv_eq8_name.als`: EQ Eight renamed to "My EQ". The head, down to `SourceContext`, is the same in every
device; the rest is the device's own.

```xml
<Eq8 Id="0">
  <LomId Value="0" />                   <!-- ignore -->
  <LomIdView Value="0" />               <!-- ignore -->
  <IsExpanded Value="false" />          <!-- ignore: view -->
  <On>                                  <!-- the device's on switch, a parameter record (2.4), so it
    <LomId Value="0" />                      can be automated. dv_eq8_off: false = device off -->
    <Manual Value="true" />
    <AutomationTarget Id="22155">...</AutomationTarget>
    <MidiCCOnOffThresholds>...</MidiCCOnOffThresholds>   <!-- ignore: MIDI mapping thresholds -->
  </On>
  <ModulationSourceCount Value="0" />   <!-- ignore -->
  <ParametersListWrapper LomId="0" />   <!-- ignore -->
  <Pointee Id="22156" />                <!-- the device's own pointee (2.3); nothing refers to it -->
  <LastSelectedTimeableIndex Value="0" />       <!-- ignore: view -->
  <LastSelectedClipEnvelopeIndex Value="0" />   <!-- ignore: view -->
  <LastPresetRef>...</LastPresetRef>    <!-- the preset the device was loaded from, if any (below) -->
  <LockedScripts />                     <!-- ignore -->
  <IsFolded Value="false" />            <!-- ignore: view -->
  <ShouldShowPresetName Value="true" /> <!-- ignore: view -->
  <UserName Value="My EQ" />            <!-- name typed by the user; "" = Live shows the kind or preset
                                             name -->
  <Annotation Value="" />               <!-- info text -->
  <SourceContext>...</SourceContext>    <!-- ignore: the browser entry -->
  <OverwriteProtectionNumber Value="2819" />   <!-- the version guard again (1.2) -->
  <Precision Value="0" />               <!-- from here on: EQ Eight's own fields. Plain values like
                                             these are settings that cannot be automated; not tested -->
  <Mode Value="0" />
  <EditMode Value="false" />
  <SelectedBand Value="2" />            <!-- ignore: view -->
  <GlobalGain>...</GlobalGain>
  <Scale>...</Scale>
  <Bands.0>...</Bands.0>                <!-- the eight bands: 10.3 -->
  ...
  <Bands.7>...</Bands.7>
  <SpectrumAnalyzer>...</SpectrumAnalyzer>   <!-- ignore: display -->
  <Live8ShelfScaleLegacyMode Value="false" />
  <AuditionOnOff Value="false" />
  <AdaptiveQFactor Value="1.12" />
  <AdaptiveQ>...</AdaptiveQ>
</Eq8>
```

The preset reference, from `rk_instr.als` (an Instrument Rack loaded from the Core Library):

```xml
<LastPresetRef>
  <Value>
    <FilePresetRef Id="1">              <!-- Id: ignore -->
      <FileRef>                         <!-- same fields as a clip's file (6.2) -->
        <RelativePathType Value="5" />  <!-- 5 = inside a Live Pack, here the Core Library -->
        <RelativePath Value="Racks/Instrument Racks/Bass/808 Drifter.adg" />
        <Path Value="C:/ProgramData/Ableton/Live 11 Suite/Resources/Core Library/Racks/Instrument Racks/Bass/808 Drifter.adg" />
        <Type Value="1" />
        <LivePackName Value="Core Library" />
        <LivePackId Value="www.ableton.com/0" />
        <OriginalFileSize Value="0" />  <!-- 0 / 0 for presets: not checked by Live -->
        <OriginalCrc Value="0" />
      </FileRef>
    </FilePresetRef>
  </Value>
</LastPresetRef>
<!-- Only a record of where the device came from: its full state is in the set. A reader does not need
     the preset file. -->
```

## 10.3 Parameters

From `dv_eq8_gain.als`: band 1 gain of EQ Eight set to +6 dB.

```xml
<Bands.0>
  <!--
    Built-in device parameters are parameter records (2.4) at FIXED PATHS, not looked up by the
    name Live shows: "1 Gain A" in Live is Bands.0/ParameterA/Gain here. Values are in the unit
    Live shows (dB, Hz, %).
    To map a path to a name for another device: load it, compare with the API's parameter list,
    or change one parameter and diff the sets (the method of dv_eq8).
  -->
  <ParameterA>                          <!-- A = the values used in Stereo mode. ParameterB: the
                                             second channel in L/R or M/S mode (inferred from Live's
                                             "1 Gain A / B" names; not tested) -->
    <IsOn>                              <!-- band on -->
      <LomId Value="0" />
      <Manual Value="true" />
      <AutomationTarget Id="22161">...</AutomationTarget>
      <MidiCCOnOffThresholds>...</MidiCCOnOffThresholds>
    </IsOn>
    <Mode>                              <!-- filter type, an enum; values not decoded -->
      <LomId Value="0" />
      <Manual Value="2" />
      <AutomationTarget Id="22162">...</AutomationTarget>
    </Mode>
    <Freq>                              <!-- Hz -->
      <LomId Value="0" />
      <Manual Value="30" />
      <MidiControllerRange>...</MidiControllerRange>
      <AutomationTarget Id="22163">...</AutomationTarget>
      <ModulationTarget Id="22164">...</ModulationTarget>
    </Freq>
    <Gain>                              <!-- dB -->
      <LomId Value="0" />
      <Manual Value="6" />              <!-- +6 dB, as set -->
      <MidiControllerRange>...</MidiControllerRange>
      <AutomationTarget Id="22165">...</AutomationTarget>   <!-- at_dev automates this one (9.3) -->
      <ModulationTarget Id="22166">...</ModulationTarget>
    </Gain>
    <Q>
      <LomId Value="0" />
      <Manual Value="0.7071067095" />
      <MidiControllerRange>...</MidiControllerRange>
      <AutomationTarget Id="22167">...</AutomationTarget>
      <ModulationTarget Id="22168">...</ModulationTarget>
    </Q>
  </ParameterA>
  <ParameterB>...</ParameterB>          <!-- same fields -->
</Bands.0>
```

## 10.4 Racks

From `rk_map.als`: EQ Eight and Utility grouped into an Audio Effect Rack, band 1 gain mapped to Macro 1, Macro 1
at about half, and one variation stored. Repeated fields of the macros (`.2` .. `.15`) are cut.

```xml
<AudioEffectGroupDevice Id="2">
  ...                                   <!-- the device head, as in 10.2 -->
  <Branches>
    <!--
      The rack's CHAINS, in display order. Kinds: AudioEffectBranch, InstrumentBranch,
      DrumBranch (MidiEffectBranch by analogy, not seen). Grouping devices moved them into the
      first chain and kept their pointee ids.
    -->
    <AudioEffectBranch Id="0">
      <LomId Value="0" />
      <Name>
        <EffectiveName Value="EQ Eight | Utility" />   <!-- chain name, as in a track's Name (5.2) -->
        <UserName Value="" />
        <Annotation Value="" />
        <MemorizedFirstClipName Value="" />
      </Name>
      <IsSelected Value="true" />       <!-- ignore: view -->
      <DeviceChain>
        <AudioToAudioDeviceChain Id="0">   <!-- Instrument and Drum Racks: MidiToAudioDeviceChain -->
          <Devices>                     <!-- the chain's devices, in signal order (10.1) -->
            <Eq8 Id="0">...</Eq8>
            <StereoGain Id="1">...</StereoGain>
          </Devices>
          <SignalModulations />
        </AudioToAudioDeviceChain>
      </DeviceChain>
      <BranchSelectorRange>...</BranchSelectorRange>   <!-- chain select zone (below) -->
      <IsSoloed Value="false" />        <!-- chain solo; not tested -->
      <SessionViewBranchWidth Value="55" />      <!-- ignore: view -->
      <IsHighlightedInSessionView Value="false" />   <!-- ignore: view -->
      <SourceContext>...</SourceContext>   <!-- ignore -->
      <Color Value="17" />              <!-- palette index (2.7) -->
      <AutoColored Value="true" />      <!-- ignore -->
      <AutoColorScheme Value="0" />     <!-- ignore -->
      <SoloActivatedInSessionMixer Value="false" />   <!-- not tested -->
      <DevicesListWrapper LomId="0" />  <!-- ignore -->
      <MixerDevice>...</MixerDevice>    <!-- the chain's volume, pan, on: below -->
    </AudioEffectBranch>
  </Branches>
  <IsBranchesListVisible Value="false" />          <!-- ignore: the four Is...Visible are view -->
  <IsReturnBranchesListVisible Value="false" />
  <IsRangesEditorVisible Value="false" />
  <AreDevicesVisible Value="true" />
  <NumVisibleMacroControls Value="8" />            <!-- macros shown; "add macro" adds two (rk_add_macro:
                                                        10). All 16 are stored either way -->
  <MacroControls.0>                     <!-- Macro 1 .. Macro 16 = MacroControls.0 .. .15, each a
    <LomId Value="0" />                      parameter record (2.4) -->
    <Manual Value="63.5" />             <!-- 0 .. 127 -->
    ...
  </MacroControls.0>
  ...
  <MacroDisplayNames.0 Value="Macro 1" />   <!-- macro name, as shown -->
  ...
  <MacroDefaults.0 Value="-1" />        <!-- default value for "reset"; -1 = none. Not tested -->
  ...
  <MacroAnnotations.0 Value="" />       <!-- info text -->
  ...
  <ForceDisplayGenericValue.0 Value="false" />   <!-- ignore: display -->
  ...
  <IsAutoSelectEnabled Value="false" /> <!-- not tested -->
  <ChainSelector>...</ChainSelector>    <!-- the chain selector, a parameter record 0 .. 127 (below) -->
  <ChainSelectorRelativePosition Value="-1073741824" />   <!-- ignore: view -->
  <ViewsToRestoreWhenUnfolding Value="0" />   <!-- ignore -->
  <ReturnBranches />                    <!-- the rack's own return chains: none here. The 808 Core
                                             Kit has two (ReturnBranch); not decoded -->
  <BranchesSplitterProportion Value="0.5" />   <!-- ignore: view -->
  <ShowBranchesInSessionMixer Value="false" /> <!-- ignore: view -->
  <LockId Value="0" />                  <!-- 0 here, 1001 / -1188285171 in the 808 Core Kit preset;
  <LockSeal Value="0" />                     not decoded -->
  <ChainsListWrapper LomId="0" />       <!-- ignore -->
  <ReturnChainsListWrapper LomId="0" /> <!-- ignore -->
  <MacroVariations>
    <MacroSnapshots>
      <MacroSnapshot Id="0">            <!-- one stored variation -->
        <AutogeneratedNameIndex Value="1" />
        <SnapshotName Value="Variation 1" />
        <MacroValues.0 Value="63.5" />  <!-- Macro 1's value in this variation ... -->
        <MacroValues.1 Value="-1" />
        ...
        <MacroHasValue.0 Value="true" />   <!-- ... stored because Macro 1 is MAPPED. Unmapped
        <MacroHasValue.1 Value="false" />       macros are not stored (rk_variation: none at all) -->
        ...
      </MacroSnapshot>
    </MacroSnapshots>
  </MacroVariations>
  <ExcludeMacroFromRandomization.0 Value="false" />   <!-- ignore: .0 .. .15, macro randomize / -->
  ...
  <ExcludeMacroFromSnapshots.0 Value="false" />       <!-- variation options; not tested -->
  ...
  <AreMacroVariationsControlsVisible Value="false" /> <!-- ignore: view -->
</AudioEffectGroupDevice>
<!--
  MACRO MAPPINGS are not stored on the rack but on the TARGET parameter, as a KeyMidi element with
  Channel 16 and NoteOrController = macro index (2.4). Here: EQ Eight's Bands.0/ParameterA/Gain.
  How a macro value turns into the target's value: not decoded. Sampled: Macro 1 at 63.5 of 127
  and the gain (range -15 .. 15 dB) at 0, which fits a mapping over the full range:
    target = Min + macro / 127 * (Max - Min)          (inferred)
-->
```

A chain's mixer and zones, from `rk_chain.als` (the first chain of an Instrument Rack set to volume -14 dB, pan
-0.5, renamed "Chain X"):

```xml
<InstrumentBranch Id="0">
  ...
  <MixerDevice>
    ...                                 <!-- a device head (10.2) -->
    <Speaker>...</Speaker>              <!-- chain on: true = plays (as a track's Speaker, 7.1) -->
    <Volume>
      <Manual Value="0.1995263398" />   <!-- LINEAR amplitude like a track's volume: -14 dB -->
      ...
    </Volume>
    <Panorama>
      <Manual Value="-0.5" />           <!-- pan, -1 .. 1 -->
      ...
    </Panorama>
    <SendInfos />                       <!-- sends to the rack's return chains; none here -->
    <RoutingHelper>...</RoutingHelper>  <!-- Target "AudioOut/None", "No Output": not tested -->
    <SendsListWrapper LomId="0" />
  </MixerDevice>
  <ZoneSettings>
    <!--
      ZONES decide which chains get a note: only notes inside KeyRange and VelocityRange reach
      the chain; the Crossfade* values fade it in and out at the edges. BranchSelectorRange (above)
      does the same for the ChainSelector value. Defaults below (everything passes); none of the
      three was changed in any test set: not tested.
    -->
    <KeyRange>
      <Min Value="0" />                 <!-- MIDI notes 0 .. 127 -->
      <Max Value="127" />
      <CrossfadeMin Value="0" />
      <CrossfadeMax Value="127" />
    </KeyRange>
    <VelocityRange>
      <Min Value="1" />                 <!-- velocities 1 .. 127 -->
      <Max Value="127" />
      <CrossfadeMin Value="1" />
      <CrossfadeMax Value="127" />
    </VelocityRange>
  </ZoneSettings>
</InstrumentBranch>
```

**Drum Rack pads.** A `DrumGroupDevice` has one `DrumBranch` per **filled** pad; empty pads are not stored. From
`rk_pad.als` (808 Core Kit; first pad muted, second pad in choke group 1, third pad sending note 72):

```xml
<DrumBranch Id="0">
  ...                                   <!-- Name: "Bass Drum", the chain's devices, MixerDevice ... -->
  <MixerDevice>
    ...
    <Speaker>
      <Manual Value="false" />          <!-- pad muted (the pad's mute = its chain's Speaker) -->
  ...
  <BranchInfo>
    <ReceivingNote Value="92" />        <!-- the PAD: 128 - MIDI note. 92 -> note 36 = C1 -->
    <SendingNote Value="60" />          <!-- the note passed on into the chain (default 60 = C3) -->
    <ChokeGroup Value="0" />            <!-- 0 = none -->
  </BranchInfo>
</DrumBranch>
<DrumBranch Id="1">                     <!-- "Rim Shot" -->
  ...
  <BranchInfo>
    <ReceivingNote Value="91" />        <!-- note 37 = C#1 -->
    <SendingNote Value="60" />
    <ChokeGroup Value="1" />            <!-- choke group 1 -->
  </BranchInfo>
</DrumBranch>
<DrumBranch Id="2">                     <!-- "Snare Drum" -->
  ...
  <BranchInfo>
    <ReceivingNote Value="90" />        <!-- note 38 = D1 -->
    <SendingNote Value="72" />          <!-- sends C4 into its chain -->
    <ChokeGroup Value="0" />
  </BranchInfo>
</DrumBranch>
```

Factory presets are large: the 808 Core Kit is about 33 000 elements with 3227 pointee ids, and carries preset
paths of its own (Appendix B).

## 10.5 Plugins

From `pl_proq_param.als`: FabFilter Pro-Q 3 (VST3) with one band added in its own window, and two of its
parameters added to Live's list with Configure (band 1 frequency and gain).

```xml
<PluginDevice Id="0">
  ...                                   <!-- the device head (10.2). On/Manual = device on (pl_proq_off) -->
  <PluginDesc>
    <Vst3PluginInfo Id="0">
      <WinPosX Value="95" />            <!-- ignore: plugin window position -->
      <WinPosY Value="72" />
      <NumAudioInputs Value="2" />      <!-- audio buses: Pro-Q 3 has 2 inputs (inferred: main +
      <NumAudioOutputs Value="1" />          sidechain), RX 11 De-click 1 -->
      <IsPlaceholderDevice Value="false" />   <!-- true when the plugin was missing on load; not tested -->
      <Preset>
        <Vst3Preset Id="1">             <!-- Id 0 -> 1: rewritten on every change to the plugin -->
          <OverwriteProtectionNumber Value="2819" />
          <MpeEnabled Value="0" />      <!-- not tested -->
          <MpeSettings>...</MpeSettings>
          <ParameterSettings />
          <IsOn Value="true" />
          <PowerMacroControlIndex Value="-1" />   <!-- not tested -->
          <PowerMacroMappingRange>...</PowerMacroMappingRange>
          <IsFolded Value="false" />    <!-- ignore -->
          <StoredAllParameters Value="true" />    <!-- not tested -->
          <DeviceLomId Value="0" />     <!-- ignore: the four *LomId -->
          <DeviceViewLomId Value="0" />
          <IsOnLomId Value="0" />
          <ParametersListWrapperLomId Value="0" />
          <Uid>...</Uid>                <!-- the same class id as below -->
          <DeviceType Value="2" />
          <ProcessorState>...</ProcessorState>     <!-- THE PLUGIN'S STATE: two chunks written by the
          <ControllerState>...</ControllerState>        plugin itself, as hex text (2.1). Carry them
                                                        as opaque blobs (below) -->
          <Name Value="" />
          <PresetRef />
        </Vst3Preset>
      </Preset>
      <Name Value="Pro-Q 3" />          <!-- the plugin's name, as shown -->
      <Uid>
        <!-- THE PLUGIN'S IDENTITY: the VST3 class id (16 bytes) as four signed 32-bit integers.
             Look the plugin up by this, not by Name. -->
        <Fields.0 Value="1925503857" />
        <Fields.1 Value="2051884442" />
        <Fields.2 Value="-1182903948" />
        <Fields.3 Value="1568977821" />
      </Uid>
      <DeviceType Value="2" />          <!-- 2 for both plugins (audio effects); other values not seen -->
    </Vst3PluginInfo>
  </PluginDesc>
  <MpeEnabled Value="false" />          <!-- not tested -->
  <MpeSettings>...</MpeSettings>
  <ParameterList>
    <!--
      Always 128 PluginFloatParameter slots: the plugin parameters Live exposes for automation.
      Each has an AutomationTarget and a ModulationTarget (so 256 of a plugin's 263 pointees).
      Plugins with many parameters (Pro-Q 3) list none until the user adds them with Configure.
    -->
    <PluginFloatParameter Id="0">...</PluginFloatParameter>   <!-- "Band 1 Frequency": Manual is
                                                                   log2(Hz), 9.572 = 761 Hz -->
    <PluginFloatParameter Id="1">
      <ParameterName Value="Band 1 Gain" />   <!-- the plugin's parameter name -->
      <ParameterId Value="3" />         <!-- the plugin's own parameter id -->
      <ParameterIdFlankBool Value="false" />  <!-- not tested -->
      <VisualIndex Value="1" />         <!-- position in Live's list -->
      <ParameterValue>
        <LomId Value="0" />
        <Manual Value="6.20408249" />   <!-- the plugin's plain value: +6.2 dB -->
        <MidiControllerRange>
          <Min Value="-30" />
          <Max Value="30" />
        </MidiControllerRange>
        <AutomationTarget Id="22159">...</AutomationTarget>
        <ModulationTarget Id="22160">...</ModulationTarget>
      </ParameterValue>
      <LastUserRange>                   <!-- the plain range again -->
        <First Value="-30" />
        <Last Value="30" />
      </LastUserRange>
      <LastInternalRange>               <!-- 0 .. 1: the normalised range VST3 uses -->
        <First Value="0" />
        <Last Value="1" />
      </LastInternalRange>
    </PluginFloatParameter>
    <PluginFloatParameter Id="2">       <!-- an unused slot: -->
      <ParameterName Value="" />
      <ParameterId Value="-1" />
      <ParameterIdFlankBool Value="false" />
      <VisualIndex Value="1073741823" />   <!-- 0x3FFFFFFF -->
      <ParameterValue>
        <LomId Value="0" />
        <Manual Value="0.1234567687" /> <!-- a fixed filler value -->
        ...
    ...                                 <!-- slots 3 .. 127, unused -->
  </ParameterList>
  <AxisX Value="1" />                   <!-- the device's X-Y control: 1-based slot index; 0 = none -->
  <AxisY Value="2" />
  <SideChain>...</SideChain>            <!-- 10.6 -->
</PluginDevice>
```

**State blobs.** Vendor formats are not part of this document. Two seen, neither containing user or licence
data: Pro-Q 3's `ProcessorState` is a FabFilter "FFBS" chunk (int32 1, int32 count, then float32 values in the
same plain units as the parameter list: float 0 = band 1 used, 1 = its frequency as log2(Hz), 2 = its gain in
dB). RX 11's is "sSC\0" followed by zlib-compressed JSON.

## 10.6 Sidechain

From `sd_route.als`: a Compressor on track 2 with its sidechain on, fed from track 1 (`AudioTrack Id="14"`).

```xml
<Compressor2 Id="0">
  ...
  <SideChain>
    <OnOff>                             <!-- sidechain on (a parameter record, 2.4) -->
      <LomId Value="0" />
      <Manual Value="true" />
      <AutomationTarget Id="22207">...</AutomationTarget>
      <MidiCCOnOffThresholds>...</MidiCCOnOffThresholds>
    </OnOff>
    <RoutedInput>
      <Routable>
        <Target Value="AudioIn/Track.14/PostFxOut" />
        <!-- The source, as a track input routing (7.2): "AudioIn/Track.<track @Id>/<tap>".
             PostFxOut = after the source's devices (Live: "Post FX"); PreFxOut = before them
             (sd_route_pre); PostMixerOut inferred. Default "AudioIn/None", shown "No Output". -->
        <UpperDisplayString Value="1-Audio" />     <!-- display cache, ignore -->
        <LowerDisplayString Value="Post FX" />
        <MpeSettings>...</MpeSettings>
      </Routable>
      <Volume>                          <!-- sidechain gain; not tested -->
        <LomId Value="0" />
        <Manual Value="1" />
        ...
      </Volume>
    </RoutedInput>
    <DryWet>                            <!-- sidechain dry / wet; not tested -->
      <LomId Value="0" />
      <Manual Value="1" />
      ...
    </DryWet>
  </SideChain>
```

## 10.7 Simpler

From `sm_load.als`: a sample dropped on an empty MIDI track. Live creates a Simpler, names the track after the
sample and arms it.

```xml
<OriginalSimpler Id="0">
  ...                                   <!-- the device head (10.2) -->
  <Player>
    <MultiSampleMap>
      <SampleParts>
        <MultiSamplePart Id="0" InitUpdateAreSlicesFromOnsetsEditableAfterRead="false"
                         HasImportedSlicePoints="true" NeedsAnalysisData="true">
          <!-- One part = one sample. Simpler has one; the attributes are analysis bookkeeping
               (ignore). -->
          <LomId Value="0" />
          <Name Value="Acid Meltdown - C3" />
          <Selection Value="true" />    <!-- ignore -->
          <IsActive Value="true" />
          <Solo Value="false" />
          <KeyRange>...</KeyRange>      <!-- zones as in a rack chain (10.4); not tested -->
          <VelocityRange>...</VelocityRange>
          <SelectorRange>...</SelectorRange>
          <RootKey Value="60" />        <!-- the note that plays the sample unchanged: 60 = C3 -->
          <Detune Value="0" />          <!-- not tested -->
          <TuneScale Value="100" />     <!-- not tested -->
          <Panorama Value="0" />        <!-- not tested -->
          <Volume Value="1" />          <!-- not tested -->
          <Link Value="false" />
          <SampleStart Value="0" />     <!-- samples: the region that plays. 26200 = the file's last -->
          <SampleEnd Value="26200" />   <!-- sample (DefaultDuration 26201). Inferred -->
          <SustainLoop>...</SustainLoop>   <!-- not tested -->
          <ReleaseLoop>...</ReleaseLoop>
          <SampleRef>...</SampleRef>    <!-- THE FILE, as for an audio clip (6.2). Here type 5,
                                             "Samples/Multisamples/Synths/Acid Meltdown/
                                             Acid Meltdown - C3.aif" in the Core Library -->
          <SlicingThreshold Value="100" />   <!-- Slice mode settings; not tested -->
          <SlicingBeatGrid Value="4" />
          <SlicingRegions Value="8" />
          <SlicingStyle Value="0" />
          <SampleWarpProperties>...</SampleWarpProperties>
          <!-- WarpMarkers, WarpMode, IsWarped and the per-mode settings, as in an audio clip
               (6.2). sm_warp: IsWarped true, WarpMode 4 (Complex) -->
          ...                           <!-- slice points: not decoded -->
        </MultiSamplePart>
      </SampleParts>
      <LoadInRam Value="false" />
      <LayerCrossfade Value="0" />
      <SourceContext />
    </MultiSampleMap>
    ...                                 <!-- LoopModulators, Reverse, Snap, SampleSelector, SubOsc,
                                             InterpolationMode: not tested -->
  </Player>
  <Pitch>...</Pitch>                    <!-- Pitch, Filter, Shaper, VolumeAndPan, envelopes and LFOs:
  ...                                        Simpler's synth parameters; not decoded -->
  <Globals>
    ...
    <PlaybackMode Value="0" />          <!-- 0 Classic, 1 One-Shot, 2 Slice (sm_slice: 2) -->
    ...
  </Globals>
  ...
</OriginalSimpler>
```

## 10.8 Evidence

| topic | test sets |
|---|---|
| device list, order, Ids | dv_eq8, dv_two, dv_move, dv_delete, dv_master_eq |
| device on, name | dv_eq8_off, dv_eq8_name, pl_proq_off |
| parameters by path | dv_eq8, dv_eq8_gain, ce_dev, at_dev |
| preset reference | rk_instr, rk_drum |
| racks: chains, grouping | rk_audio, rk_instr, rk_group, rk_chain |
| macros, variations, mapping | rk_macro, rk_add_macro, rk_variation, rk_map |
| drum pads | rk_drum, rk_drum_empty, rk_pad, rk_copy_pad |
| plugins | pl_proq, pl_proq_off, pl_proq_param, pl_rx, pl_rx_param |
| sidechain | sd_comp, sd_route, sd_route_pre |
| Simpler | sm_load, sm_slice, sm_warp |
