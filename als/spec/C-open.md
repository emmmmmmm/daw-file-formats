# Appendix C - Open questions

Ordered by impact on reading. Each item names a **proposed case** that would close it (not in the corpus yet;
names follow the lab's prefixes). *Audio probe* = a set written by hand, played and recorded inside Live
(chapter 0).

## C.1 Affects what plays (high)

| question | section | proposed case(s) |
|---|---|---|
| Fade curve shape for `CurveSlope` / `CurveSkew` other than 0: the default (smoothstep) and the midpoint with skew 0 (0.5 + slope / 4) are known; three candidate models miss by 0.007 .. 0.03 | 6.2 | audio probe `pv_fade_grid` (a grid of slope -0.9 .. 0.9 x skew (range not known: find it first), one fade per clip) to fit the law; the existing pv_fades data first |
| Crossfade placement in general: measured once (au_xfade_b: the crossfade ends at the cut, length cut down to the right clip's material before its start marker); warped clips and longer material not measured | 6.3 | `au_xfade_c` (warped, plenty of material, short selection) + audio probe; `au_xfade_d` (selection centred on the cut) |
| How device parameters are interpolated by automation: volume moves in fader position (9.1); pan and tempo linearly. Device parameters stored in dB, Hz or their own scale (Appendix D): linear in the stored value, in Live's knob position, or in dB? | 9.1, D | audio probe `pv_dev_gain` (Utility gain automated -30 .. 0 dB), `pv_dev_filter` (Auto Filter frequency, measured with a sine sweep) |
| Tempo staircase in other signatures: is the step always a 16th note (a quarter of a beat), or a fraction of the bar or of the denominator? | 4.1 | audio probe `pv_tempo_68` (6/8), `pv_tempo_34` |
| Rack zones as heard: how the key / velocity / chain-select crossfades scale the chain (linear, equal power) | 10.4 | MIDI + audio probe `pv_zone_vel` (velocity sweep into a rack with a faded zone) |
| `SavedPlayingOffset`: 4 after a 1-bar Session recording, 8 after launching over the Arrangement, 0 while playing. Unit and meaning | 8.2 | `sc_offset_b` (launch over an arrangement clip at beat 16), `sc_offset_c` (2-bar recording) |

## C.2 Affects how it is carried (medium)

| question | section | proposed case(s) |
|---|---|---|
| Return-to-return sends: `Active` stayed false although the send was set (mx_return_send). What turns it on, and does a send with Active false sound? | 7.3 | `mx_return_send_ui` (manual: enable the send in Live's mixer) + audio probe |
| Scene follow actions: scenes store a `FollowAction` block; whether Live 11 can set it | 8.3 | `sc_follow` (manual, check the scene's launch box) |
| Clip follow actions: action values other than Next (4) and Stop (1), `LoopIterations`, `JumpIndex` | 6.1 | `md_follow_all` (manual: one clip per action) |
| Rack chain output (`RoutingHelper`) | 10.4 | `rk_chain_out` (manual) |
| MIDI mapping modes (`ControllerMapMode` other than 0: relative, takeover) | 2.4 | `dv_midi_map_rel` (manual) |
| `ResetNonautomatedMidiControllersOnClipStarts`: stored per set (1.3); what Live sends when it is on | 1.3 | `so_reset_cc_probe` (MIDI probe: a CC envelope clip, then a clip without one) |
| Device parameters stored in their own scale (284 rows of Appendix D): how the stored number maps to the shown value | D | per device: read `str_for_value` over the whole range (the API gives it), as was done for the fader (7.1) |
| VST2 / AU plugins, `DeviceType` values other than 2, when `IsPlaceholderDevice` becomes true (a missing VST3 left it false) | 10.5 | `pl_vst2` (needs a VST2 plugin; none installed in the lab), `pl_missing_b` (remove an installed plugin, then open) |
| Groove algorithm (behaviour, not data) | 4.3 | audio or MIDI probe, if ever needed |

## C.3 Partly understood (low)

- `TakeId` 0 vs 1 on clips never recorded (6.1): harmless for reading.
- `HiddenLoopStart/End`: they look like the loop brace while the loop is off, but with the loop on they do not
  match the start marker (md_start_marker: hidden 0 .. 4, start marker 2). `OutMarker` with the loop off (6.1).
- `Sync`, `IsSongTempoMaster`, `FileRef/Type` (1 in every set), the `OriginalCrc` algorithm, `SampleUsageHint`
  (6.2).
- `TransientLoopMode` 1 vs 2 and the `TransientResolution` values other than 3 and 6 (6.2).
- `LockEnvelope` per target: 1 on `ControllerTargets` .1, .11, .66 by default, unchanged by Lock Envelopes; the
  device `Pointee` (2.3, 9.5, 10.2).
- `PostProcessFreezeClips` (0, 2 after freezing), `NeedArrangerRefreeze` (always true), `HasStop` (always true),
  `LoopIsSongStart`, punch, `InKey`, `SmpteFormat`, `CrossfadeCurve` (always 2), `SoloOrPflSavedValue`,
  `PitchbendRange`, `MemorizedFirstClipName` (set by flattening), `LinkedTrackGroupId` (4.2, 4.4, 5.2, 5.3, 7.4,
  8.2, 8.5).
- Top-level fields constant in every set: `UseWarperLegacyHiQMode`, `MidiPrelisten`, `SignalModulations`,
  `LinkedTrackGroups` (1.3).
- The clip's `ScaleInformation` and `IsInKey` (6.1).
- Routing `MpeSettings`; the mixer's `On` switch (always true); the five `*ModulationTarget`s of `MainSequencer`
  (7.2, 7.1, 5.2).
- Rack fields: `LockId` / `LockSeal` (a factory preset's seal, reset to 0 by editing; inferred), `MacroDefaults`,
  `IsAutoSelectEnabled`, `ExcludeMacroFrom*` (10.4).
- Plugin fields: `ParameterIdFlankBool`, `StoredAllParameters`, `PowerMacro*`, `MpeEnabled` (10.5).
- The -63072000 constant (2.6).
- Crossfader position range (-1 .. 1 inferred) (7.4).
- `ControllerTargets.130` (9.4).
- The groove `Grid` values (4.3).
- The bottom of the volume fader (position below 0.03) has no formula yet; a table of values is in 7.1.
- Note expressions are not sent through a MIDI port by Live 11; untested via an MPE plugin (6.3, 9.4).
- Appendix D: Operator's "Le Init" has no stored record; 191 stored records are not offered by the Live API
  (listed per device).

## C.4 Scope and versions

- Only Live 11.3.43 on Windows. Sets from Live 10 and 12, and macOS sets, are not verified (`MajorVersion`,
  `SchemaChangeCount`, 1.2). Devices change between versions (Appendix D).
- `Ableton Project Info/` content (1.4).
- Publishing: the corpus files contain absolute paths with the lab's user name and factory-preset paths with
  third-party names (Appendix B); they need scrubbing before release, and the scrub needs a load test.
- The audio probes measure Live 11's playback engine at 48 kHz; resampling to other rates and the HiQ / Fade
  clip options were not measured.
