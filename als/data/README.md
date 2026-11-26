# Data

The test sets of [Appendix A](../spec/A-test-vectors.md) and what the audio probes measured. Ableton Live 11.3.43
Suite on Windows.

- [`sessions/base Project/`](sessions/base%20Project/): 388 sets, `base` and every case derived from it, as a Live
  project folder with its `Samples/` (one recording, freeze renders, a reversed render). Open any set in Live.
- [`sessions/probe Project/`](sessions/probe%20Project/): the manual fade sets `au_xfade_b`, `au_fade_curve_2`
  and `au_fade_unw`. Their test files are not shipped: run `python make_signals.py` there first, it writes
  `Samples/Imported/pr_*.wav` byte for byte as the sets expect them.
- [`probes/`](probes/): one CSV per audio probe (`pv_*`, chapter 0): Live's main output recorded while it played
  the probe set, one row per millisecond: `sec` (from the start of the recording), `L`, `R` (sample values),
  `gain` = L / 0.5 and `src_frame` = R / L * 2,880,000, the frame of `pr_ramp.wav` playing (meaningful only for
  probes playing `pr_ramp.wav`; `nan` where L is silent). The first 1024 samples of a recording are silent
  (Live's latency). Each probe's set is described in Appendix A.
- [`device-parameters.csv`](device-parameters.csv): the table of [Appendix D](../spec/D-device-parameters.md)
  with more columns.

The sets are scrubbed (Appendix B.2): paths name `C:/Users/user01/Desktop/Studio/...`; Live finds project
samples through `RelativePath` wherever the folder is. The one sample outside the project (`ext_sample`) is
missing on purpose. All audio was generated or recorded by us; the factory presets and Core Library samples the
sets reference are Ableton's and not included.

License: CC-BY-4.0.
