# Appendix D - Open questions

Collected from the chapters' "Open" sections, ordered by impact on reading. Each item names a **proposed case**
that would close it (not in the corpus yet; names follow the lab's prefixes).

## D.1 Affects what plays (high)

| question | section | proposed case(s) |
|---|---|---|
| Tempo ramps: does Live interpolate tempo linearly in beats or in time? Curved tempo segments? | 4.2 | `at_tempo_ramp` (two points 120 -> 140 over 8 bars; measure with a rendered click or a playback probe), `at_tempo_curve` |
| Signature change time: at_sig_change asked for bar 5 (beat 16) but stored `Time` 28 | 4.3 | `at_sig_change_b` (change at bar 3 by typing the position; also a change after a 3/4 section) |
| Looped arrangement clips longer than one loop (the `mod` branch) | 6.3 | `md_arr_loop2` (clip loop 0..4 stretched to 12 beats) |
| Unwarped clips under tempo changes; fade units on unwarped clips | 6.3, 6.6 | `au_warp_off_tempo`, `au_warp_off_fade` |
| Crossfade placement around the cut, fade curve shape (`CurveSkew`, `CurveSlope`) | 6.6 | `au_xfade_b` (asymmetric selection), `au_fade_curve_2` (extreme curves both ways) |
| Automation curves: y orientation, interpolation domain for volume (linear vs dB) | 9.2 | `at_curve_up`, `at_curve_down` (+ a playback/render probe) |
| Clip envelopes vs track automation on the same parameter | 9.3 | `ce_vs_at` (volume automated and enveloped; render) |
| "Back to Arrangement": is a launched Session clip saved? (`SavedPlayingSlot`) | 3.2, 8.3 | `sc_playing` (launch a clip, save while playing) |
| Frozen Session clips | 8.6 | `fz_session` |

## D.2 Affects how it is carried (medium)

| question | section | proposed case(s) |
|---|---|---|
| Colour palette RGB values | 2.7 | screenshot of the colour chooser (as done for `.ptx`) |
| MIDI routing targets (ports, channels, other tracks) | 7.3 | `rt_midi_out_port`, `rt_midi_in_ch`, `rt_midi_track` |
| `BoolEvent` (mute / device on automation); track automation on `ControllerTargets` | 9.1, 9.4 | `at_mute`, `at_dev_on`, `at_cc` |
| Nested groups | 5.4 | `gr_nested` |
| Return-to-return sends (`Active` true), `PostMixerOut` tap | 7.4, 10.6 | `mx_return_send`, `sd_route_post_mixer` |
| Macro mapping ranges | 10.4 | `rk_map_range` |
| Several take lanes; lane order vs `@Id` | 8.5 | `tk_rec_arr2` (two arrangement takes) |
| Scene follow actions, scene signature | 8.4 | `sc_follow`, `sc_sig` |
| Track delay in samples / negative | 5.3 | `tr_delay_smp`, `tr_delay_neg` |
| VST2 / AU plugins, missing plugin placeholder, Max for Live devices | 10 | `pl_vst2`, `pl_missing` (open a set on a machine without the plugin), `m4l_*` |
| Locator `IsSongStart`, typed locator names | 11 | `so_cue_name` (manual), `so_cue_start` |
| Pan law, groove algorithm (behaviour, not data) | 7.1, 4.5 | render probes, if ever needed |

## D.3 Partly understood (low)

- `TakeId` 0 vs 1 on clips never recorded (6.9): harmless for reading.
- `HiddenLoopStart/End`; `OutMarker` with the loop off (6.12).
- `Sync`, `IsSongTempoMaster`, `FileRef/Type`, the `OriginalCrc` algorithm (6.12).
- `TransientLoopMode` 1 vs 2 and the `TransientResolution` values other than 3 and 6 (6.6).
- `LockEnvelope` per target, `ModulationTarget`, the device `Pointee` (2.4, 9.5, 10.2).
- `PostProcessFreezeClips`, `HasStop`, `LoopIsSongStart`, punch, `InKey`, `SmpteFormat`, `CrossfadeCurve`,
  solo modes, `PitchbendRange`, `MemorizedFirstClipName`, `LinkedTrackGroupId`.
- The -63072000 constant (2.6).
- `ControllerTargets.130` (9.4).
- Quantisation enum values beyond the two that were set (4.6).
- Note expressions are not sent through a MIDI port by Live 11; untested via an MPE plugin (6.7, 9.4).

## D.4 Scope and versions

- Only Live 11.3.43 on Windows. Sets from Live 10 and 12, and macOS sets, are not verified (`MajorVersion`,
  `SchemaChangeCount`).
- `Ableton Project Info/` content.
- Publishing: the corpus files contain absolute paths with the lab's user name and factory-preset paths with
  third-party names (Appendix E); they need scrubbing before release, and the scrub needs a load test.
