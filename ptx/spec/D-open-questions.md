# Appendix D - Open questions

Ordered roughly by impact.

## Reading
- **Alternate playlists -> track.** The active playlist is found by name (7.1). Nothing links an alternate
  playlist to its track yet (`202d/202c` is a candidate).
- **Third-party plugin state.** Opaque per vendor (Kontakt: proprietary, compressed). FabFilter's parameters are
  readable by position; whether a VST3 host accepts the AAX chunk unchanged is untested.
- **Fade curves:** only preset 6 is measured among the presets (kind `02`), and the equal-power slope only on a
  linear curve. The constant 1280 in the exponent may be 32768/25.
- **Channel formats** other than mono, stereo, LCR, quad, 5.0, 5.1, 7.1.2 (7.1, Atmos beds, Ambisonics) and
  object tracks.
- **Positions past the u32 range** of automation (~1118 bars of 4/4 in ticks; ~24.8 h at 48 kHz in samples).
- **MIDI:** aftertouch, sysex, bank select (the `c0` byte of a program change), chord symbols; output to an
  external MIDI port (`2004`).
- **Video format** (`270a`, 13): when Pro Tools adopts an imported video's format, and the second frame rate.
- **Hardware inserts, track input modes, ARA clip state, Track > Commit**: not sampled.
- **Versions and platforms:** only PT 2026.R1 on Windows. macOS paths (`103a` volume nodes) and other versions
  are unverified.

## Partly understood
- `2519` +0x02..+0x0b and the u16 list at +0x10 (value 3).
- `2519` entry: the 5 bytes after the channel format; `251a` beyond the listed fields.
- `1014` bytes after the playlist UID.
- Sends: the 6 bytes at `260d#n` +0x02; how an empty send slot is marked (*inferred*: no `260e`).
- Groups: `202a` N+0x05 flags and the `258e` attributes (which controls are linked).
- Markers: the u32 at name+0x7c, the sentinel fields of the General Properties (pre/post roll, track heights,
  group enables, window configuration), the second `4826`.
- Clip effects: the second, all-default `4400` record; parameter ranges beyond input trim and EQ gain.
- TCE: `2628` gain-index field holds 0x26 without a `2637` entry.
- HEAT: `2604` +0x0f; which `l_sld*` / `d_sld*` value of the hidden plugin is drive or tone.
- Freeze: the frozen-state bytes in `261b` +0x76 and `200a` +0x0c.
- MIDI RTP: velocity, delay and quantize fields of `2502`.
- `103a` file node u32 = 2 (renamed files, freeze renders).
- I/O: hardware mapping in `1021`, `2033` session path choices, `4501` +0x0a / +0x6f.
- Block type byte (1.3) and which type paths `0002` indexes (writing only).
- `0003`: the varying u32 and the trailing UID (1.7).
- `2600`: the host ID's first byte (`15`, `24`) and whether the record is the per-machine output mapping (E.1).
- `2106`: the child `4301`.
- `2036` +0x12 (`80` -> `ff` after a program change).
- Markers: `2077` C+0x28 (changes with the colour).
- `2602` / `1021`: the hardware channel run after the name. `251a` track-marker lane flag: a second sample
  (`mk_track_b`) has it at another offset.
- Options toggles: which of the ~8 bytes in `2025` / `2058` / `2024` is which toggle (3.6).
