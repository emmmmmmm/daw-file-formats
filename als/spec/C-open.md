# Appendix C - Open questions

Ordered by impact on reading. Each item names a **proposed case**
that would close it (not in the corpus yet; names follow the lab's prefixes).

## C.1 Affects what plays (high)

| question | section | proposed case(s) |
|---|---|---|
| Tempo ramps: does Live interpolate tempo linearly in beats or in time? Curved tempo segments? | 4.1 | `at_tempo_ramp` (two points 120 -> 140 over 8 bars; measure with a rendered click or a playback probe), `at_tempo_curve` |
| Signature change time: at_sig_change asked for bar 5 (beat 16) but stored `Time` 28 | 4.1 | `at_sig_change_b` (change at bar 3 by typing the position; also a change after a 3/4 section) |
| Looped arrangement clips longer than one loop (the `mod` line) | 6.1 | `md_arr_loop2` (clip loop 0..4 stretched to 12 beats) |
| Unwarped clips under tempo changes; fade units on unwarped clips | 6.3, 6.2 | `au_warp_off_tempo`, `au_warp_off_fade` |
| Crossfade placement around the cut, fade curve shape (`CurveSkew`, `CurveSlope`) | 6.3, 6.2 | `au_xfade_b` (asymmetric selection), `au_fade_curve_2` (extreme curves both ways) |
| Automation curves: y orientation, interpolation domain for volume (linear vs dB) | 9.2 | `at_curve_up`, `at_curve_down` (+ a playback/render probe) |
| Arrangement clip envelopes point at the `ModulationTarget` (ce_arr, sampled): value range (the pan envelope sat at 1), relative or absolute, how it combines with automation | 2.3, 6.3 | `ce_arr_vol` (volume clip envelope in an arrangement clip at a few levels, with and without track automation; render), `ce_arr_dev` (a device parameter) |
| Clip envelopes vs track automation on the same parameter (Session clips) | 9.4 | `ce_vs_at` (volume automated and enveloped; render) |
| `SavedPlayingSlot` / `SavedPlayingOffset`: set after Session recording and playback (slot 0 or 1, offset 0 or 4). Is it the clip playing at save time? Does it mean the track was off the Arrangement ("Back to Arrangement")? Offset unit? | 3.2, 5.2, 8.2 | `sc_playing` (launch a clip, save while playing), `sc_stopped` (launch, stop, save), `sc_back_arr` (launch, then Back to Arrangement, save) |
| Rack zones: key, velocity and chain-select ranges (`ZoneSettings`, `BranchSelectorRange`, `ChainSelector`); never changed | 10.4 | `rk_zone_key` (chain 1 only C1..B1), `rk_zone_vel`, `rk_chain_select` (two chains, selector zones, selector value) |
| Macro mapping ranges: how a macro value turns into the target value (full-range mapping inferred from one sample) | 10.4 | `rk_map_range` (mapping min / max changed, macro at 0, 64, 127) |
| Frozen Session clips | 8.5 | `fz_session` |

## C.2 Affects how it is carried (medium)

| question | section | proposed case(s) |
|---|---|---|
| Colour palette RGB values | 2.7 | screenshot of the colour chooser (as done for `.ptx`) |
| MIDI routing targets (ports, channels, other tracks) | 7.2 | `rt_midi_out_port`, `rt_midi_in_ch`, `rt_midi_track` |
| `BoolEvent` (mute / device on automation); track automation on `ControllerTargets` | 9.1, 9.4 | `at_mute`, `at_dev_on`, `at_cc` |
| Nested groups | 5.3 | `gr_nested` |
| Return-to-return sends (`Active` true), `PostMixerOut` tap | 7.3, 7.2, 10.6 | `mx_return_send`, `sd_route_post_mixer` |
| MIDI mappings (`KeyMidi` with a real MIDI channel; `ControllerMapMode`) | 2.4 | `dv_midi_map` (map a CC to EQ gain, manual) |
| Rack return chains (`ReturnBranches`, the chains' `SendInfos`), chain solo, chain output (`RoutingHelper`) | 10.4 | `rk_return` (Drum Rack: a pad's send to a return chain), `rk_chain_solo` |
| Sidechain gain and dry / wet (`SideChain/RoutedInput/Volume`, `DryWet`) | 10.6 | `sd_gain` |
| Several take lanes; lane order vs `@Id` | 8.4 | `tk_rec_arr2` (two arrangement takes) |
| Scene follow actions, scene signature | 8.3 | `sc_follow`, `sc_sig` |
| `ResetNonautomatedMidiControllersOnClipStarts`: what it resets, and whether it is an Options setting stored per set | 1.3 | `so_reset_cc` (toggle it; play a CC envelope clip then a clip without one into the probe port) |
| Track delay in samples / negative | 5.2 | `tr_delay_smp`, `tr_delay_neg` |
| VST2 / AU plugins, missing plugin placeholder, Max for Live devices | 10.1, 10.5 | `pl_vst2`, `pl_missing` (open a set on a machine without the plugin), `m4l_*` |
| Simpler beyond the sample: zones, sample region, loop, slices, the synth section | 10.7 | `sm_region` (start / end moved), `sm_slice_pts` (manual slices) |
| Built-in device parameter maps (only the parameters touched are known); EQ Eight `Mode` enum, `ParameterB` | 10.3 | per device on demand: change each parameter, diff (method of dv_eq8) |
| Locator `IsSongStart`, typed locator names, list order | 11.1 | `so_cue_name` (manual), `so_cue_start`, `so_cue_order` (second locator before the first) |
| Pan law, groove algorithm (behaviour, not data) | 7.1, 4.3 | render probes, if ever needed |

## C.3 Partly understood (low)

- `TakeId` 0 vs 1 on clips never recorded (6.1): harmless for reading.
- `HiddenLoopStart/End`: they look like the loop brace while the loop is off, but with the loop on they do not
  match the start marker (md_start_marker: hidden 0 .. 4, start marker 2). `OutMarker` with the loop off (6.1).
- `Sync`, `IsSongTempoMaster`, `FileRef/Type`, the `OriginalCrc` algorithm, `SampleUsageHint` (6.2).
- `TransientLoopMode` 1 vs 2 and the `TransientResolution` values other than 3 and 6 (6.2).
- `LockEnvelope` per target, the device `Pointee` (2.3, 9.5, 10.2).
- `PostProcessFreezeClips`, `NeedArrangerRefreeze` (always true), `HasStop`, `LoopIsSongStart`, punch, `InKey`,
  `SmpteFormat`, `CrossfadeCurve`, solo modes, `PitchbendRange`, `MemorizedFirstClipName` (set by flattening),
  `LinkedTrackGroupId` (4.2, 4.4, 5.2, 5.3, 7.4, 8.2, 8.5).
- Top-level fields constant in every set: `LatencyCompensation` (2), `UseWarperLegacyHiQMode`, `MidiPrelisten`,
  `SignalModulations`, `LinkedTrackGroups` (1.3).
- Clip launch: `LaunchQuantisation` values other than 0 and 8, `LaunchMode` 0 / 2 / 3, follow actions, the
  clip's `ScaleInformation` and `IsInKey` (6.1).
- Routing `MpeSettings`; the mixer's `On` switch; the five `*ModulationTarget`s of `MainSequencer` (7.2, 7.1, 5.2).
- Rack fields: `LockId` / `LockSeal` (1001 / -1188285171 in the 808 Core Kit), `MacroDefaults`,
  `IsAutoSelectEnabled`, `ExcludeMacroFrom*` (10.4).
- Plugin fields: `DeviceType` values other than 2, `ParameterIdFlankBool`, `StoredAllParameters`,
  `PowerMacro*`, `MpeEnabled` (10.5).
- The -63072000 constant (2.6).
- Crossfader position range (-1 .. 1 inferred) (7.4).
- `ControllerTargets.130` (9.4).
- Quantisation enum values beyond the two that were set; the groove `Grid` values (4.4, 4.3).
- Note expressions are not sent through a MIDI port by Live 11; untested via an MPE plugin (6.3, 9.4).

## C.4 Scope and versions

- Only Live 11.3.43 on Windows. Sets from Live 10 and 12, and macOS sets, are not verified (`MajorVersion`,
  `SchemaChangeCount`, 1.2).
- `Ableton Project Info/` content (1.4).
- Publishing: the corpus files contain absolute paths with the lab's user name and factory-preset paths with
  third-party names (Appendix B); they need scrubbing before release, and the scrub needs a load test.
