# 9 Mixer

## 9.1 Channel strip tree
`2624` (+0x02 u32 strip count) holds one strip per track. Link strips to tracks by UID (8.3).
```
2624/261c  audio  (261e aux, 261d master: same layout)   own +0x12 = input monitor (audio)
  200b                  strip data: session path (noise), elastic algorithm (9.11)
    200a                +0x02 solo safe; child 2015 = track view record (8.4)
  261b                  the channel
    102d                solo, automation mode, HEAT (9.3, 9.10); child 2619 = name + UID
    2627                inserts: 11 slots (9.7)
    260d                main channel: current values, outputs, volume, mute, panners (9.3-9.5)
    260d#1 .. #10       sends A .. J (9.6)
    4856                mirror of outputs / sends (ignore, but see 9.6)
2624/2621  instrument   plays the role of 261b directly: 102d, 2627, 11 x 260d, 4856
2624/2620  MIDI         102d, 2611/2036 (9.9)
2624/261f  VCA master   102d, 2610 (9.8)
2624/263b  folder, 2624/2623 video
```
`261b` own payload: +0x03 input (9.5), +0x05 active, +0x20..+0x47 object IDs (ignore), **+0x48 i32 track delay
in samples**, the input name (9.5).

## 9.2 Values and the "current value" record
Each `260d` has a child **`1029`** with the *current* values (where the playhead and VCAs put them) and a few
settings that exist **only** there. Read values from the parameter records (`260a`, 2.5). Read these settings
from `1029`:

| offset | type | setting |
|---|---|---|
| +0x02 | u8 | send: `01` post-fader, `00` pre-fader |
| +0x47 | u8 | stereo pan knobs linked (`01`) |
| +0x50 | u8 | send: follow main pan (`01`) |
| +0x105 | u8 | surround panner front/rear linked (`01`, default) |
| +0x107 | u8 | **height automation override**: `00` the height mode (9.4, p11) overrides height automation (default; the mode button is blue), `01` it doesn't and height automation applies (the button is yellow: click the selected mode again) |

The current values (for reference, don't use): +0x03 i32 volume (incl. trim and VCA offset), +0x07 mute, +0x0b
LFE, +0x0f..+0x27 panner 1 p0..p6 (i32), +0x2b.. panner 2 p0..p6, copies 0x56 later; +0x9d, +0xa5 ... +0xc5 p8..p13
(8 bytes apart).

## 9.3 Main channel `260d`
Children in order: `1029`, `260e` x outputs, `260a` volume, `260a#1` mute, `260a#2` LFE level, `260c` panner,
`260c#1` second panner, `260a#3` volume trim, `485a`.

| setting | location | encoding |
|---|---|---|
| volume | `260d/260a` | i16 0.1 dB, -1440 = -inf |
| mute | `260d/260a#1` | 0 / 1 |
| LFE level | `260d/260a#2` | 0.1 dB, default -1440 |
| volume trim | `260d/260a#3` | 0.1 dB |
| solo | `261b/102d` +0x02 | `01` soloed |
| automation mode | `261b/102d` +0x03 | 0 off, 1 read, 2 latch, 3 touch, 4 write, 5 touch/latch |
| automation trim | `261b/102d` +0x04 | `01` = trim mode on |
| track delay | `261b` +0x48 | i32 samples |

The master (`261d`) has the same layout.

## 9.4 Panners `260c`
+0x02: 14 presence flags; then up to 14 `260a` children, **one per parameter**, each a full parameter record
with its own automation. A missing parameter has its default.

A mono source has one meaningful panner (`260c`; `260c#1` stays at defaults). A **stereo** source has one per
channel: `260c` = left, `260c#1` = right, each with its own p0 (defaults -100 / +100). The panner used depends on
the output format (9.5). Pan depth is a session setting (3.3).

| # | parameter | range | default |
|---|---|---|---|
| 0 | front X = the stereo pan | -100 L .. +100 R | 0 |
| 1 | rear X (follows front X while front/rear is linked) | -100 .. +100 | 0 |
| 2 | Y | +100 front .. -100 rear | 100 |
| 3 | front divergence | % | 100 |
| 4 | rear divergence | % | 100 |
| 5 | front/rear divergence | % | 100 |
| 6 | center | % | 100 |
| 7 | side (7.x formats) | % | 100 |
| 8 | height | % | 0 |
| 9 | size | % | 0 |
| 10 | height enabled | 0 / 1 | 1 |
| 11 | height mode (whether it overrides height automation: 9.2) | 0 Freeform, 1 Wedge, 2 Sphere, 3 Ceiling | 0 |
| 12 | zones | 0 All, 1 Front and Side; 2 Front and Rear, 3 Front-Center and Rear, 4 Front, 5 Rear (2-5 *inferred*) | 0 |
| 13 | speaker snap | 0 / 1 (automation only) | 0 |

The order is Pro Tools' own (the pan automation menu). On stereo outputs only p0 matters. Panning *modes*
(three-knob, divergence editing, AutoGlide) are not stored.

## 9.5 Outputs, inputs, buses
**Route record `260e`** (track outputs, send destinations, plugin key inputs):

| offset | type | field |
|---|---|---|
| +0x02 | u16 | I/O path index: **volatile**, renumbered when the I/O changes; ignore |
| +0x05 | u8 | track active (`01`) |
| +0x0a | ref | **bus ID**: stable identity of the bus |
| +0x1a | ref | sub-paths only: the parent bus ID |
| +0x26 | str | **bus name** (`Speakers 1-2`, `Bus 3-4`, `Bus 3`, user names) |
| N+0x00 | u8, u8 | channel format (the two bytes can differ: 7.1.2 = `0e 11`); the second byte is repeated after a `0c` near the end of the record |

**Channel format enum:** 0 mono, 1 stereo, 2 LCR, 3 quad, 5 = 5.0, 6 = 5.1, `0e`/`11` = 7.1.2. Values for 7.1,
Atmos and others are not sampled.

- A track output names a **bus**. The bus is mapped to hardware outputs in the I/O setup (`Speakers 1-2` -> the
  interface's analog outputs). For conversion, the bus name and format are enough.
- **Outputs:** one `260e` per output in `260d`; `260d` own +0x02 u8 = output count. **No `260e` = no output.**
  `4856` mirrors the list (count at +0x1e, one `260e` and one `485e` per output), but its order can be stale after
  outputs are removed and re-added: take the order from `260d`.
- **Input:** `261b` +0x03 u8 path index (`ff ff` = none; volatile). The input **name** is a `str` in `261b`'s own
  payload between the last `260d` and `4856`, followed by 4 zero bytes and a `ref` (zeroed when there's no input).
  Find it by the pattern `str, 00 00 00 00, 2a 00 00 00`.
- **Bus list `2603/2602`** (one entry per bus incl. sub-paths): +0x02 u8 category (0 input, 1 output, 2 bus,
  3 insert), +0x03 u8 format, +0x04 str name, u32 channel count, u16 per channel, u16 parent (`ff ff` = top
  level, else volatile), `ref` bus ID, [`ref` parent ID for sub-paths].
- **Path list `1022/1021`**: all hardware and bus paths, same start as `2602`, the list stored twice. The
  hardware mapping inside it is not decoded.
- Bus IDs are UIDs (2.3) from the run that created the bus: built-in buses date from the machine's first I/O
  setup (in the corpus all `1a 3c 01 00` + u32 0x42bbf5 + original index; another machine will differ, E.3),
  user buses from when they were added. They link
  `260e` -> `2602` -> `1021`. Renaming a bus updates the name in every `260e` that uses it, the ID stays.

**I/O setup (partly decoded; not needed for reading).** In Pro Tools 2026 the main outputs (`Speakers 1-2`, `5.1`)
are **buses** with a *Mapping to Output* (bus `Speakers 1-2` -> output path `Analog 1 / Analog 2`). Tracks name the
bus, so the hardware side only matters for writing.
- `2602` after the name: u32 channel count, one u16 internal bus channel per channel (allocated from 1 upwards in
  list order), u16 parent, `ref` bus ID, [`ref` parent ID]. A bus mapped to an output has a child `2601/2600`
  holding a host ID with the machine's MAC address (E.1).
- `1021` starts like `2602`, then repeats the name and ends with a run `01 00 01 00 01 00` on inputs, outputs and
  inserts (zeros on buses; probably the hardware channel mapping, *inferred*). New path IDs look like
  `xx xx 0x 00 xx 04 e6 80`, increasing in creation order. Every path is listed twice (`1022` +0x02 and +0x0a = the
  two counts). Inputs, outputs and inserts are only in `1022`; buses are also in `2603`.
- Default names of new paths: `Insert`, `OUTPT`. Creating a 5.1 aux adds a bus path with its sub-paths
  (`5.1.5.0`, `.Quad`, `.LCR`, `.Stereo`, six mono channels).
- `2033`: session-wide path choices (audition / monitor path? *inferred*) that Pro Tools fills with the first
  output and bus: the output name `str` at +0x3b5, a bus `ref` at +0x15d, a u16 at +0x24 (`ff ff` -> `00 00`). The
  rest of `2033` lists channel formats (`7.1.2`, `Object`, ...).
- With the I/O emptied, `2603` and `1022` have count 0, `4501` +0x0a and +0x6f change from 1 to -1, and the
  default `1018` plugin entry is dropped (9.7).
- Opening a session on another interface merges that machine's I/O setup into `1022` / `2603` (Appendix B).

## 9.6 Sends `260d#1` ... `#10`
`260d#n` = send slot n (1 = A ... 10 = J). Same children as the main channel: `1029` (pre/post +0x02, follow main
pan +0x50), `260e` destination, `260a` **level** (a new send starts at -inf), `260a#1` **mute**, `260a#2` LFE
level, `260c` pan, `260c#1` second panner, `260a#3`, `485a`.
- An unused slot has no `260e` destination (*inferred*).
- An unedited send lacks `260a#2` and the second panner; Pro Tools writes them on the first edit. With fewer than
  four `260a` children, read only `#0` (level) and `#1` (mute) by position.
- `260d#n` own +0x02: 6 bytes, unknown (`01 00 01 01 00 01` once).
- Track > Mute Sends sets the mute record of each existing send; there is no track-level flag.
- Follow main pan is also at `4856/485e#n` +0x0b.

## 9.7 Inserts and plugins
> **Reading a plugin**
> 1. **Find it.** Audio, aux and master: `2624/261c|261e|261d/261b/2627/2616#n/2615/2613/1038`; instrument:
>    `2624/2621/2627/2616#n/2615/2613/1038` (no `261b`, 9.1). `#n` counts plugins, not slots: get the slot from
>    the child position in `2627` (`2625` = empty).
> 2. **Cut the blob.** `1038` +0x06 u32 = payload size - 0x0e. The plugin's state is +0x0e to the payload end:
>    a header up to +0x42, then vendor data (layout below). Read it as a raw payload (1.3): the vendor bytes
>    can look like child blocks (3 of the 32 states before scrubbing, all third-party; none in the samples,
>    where that data is zeroed).
> 3. **Name it.** Match the three 4CCs at +0x12 against the byte-reversed IDs in `1018/1017`; skip `Polyphonic`
>    and the hidden HEAT in slot 10 (9.10).
> 4. **See also** plugin automation `2616/2614` (10.2) and personal data in the state (E.3).

**Slots `261b/2627`:** +0x02 u16 = 11, then **11 children, one per slot**: `2616` = plugin, `2625` = empty. The
slot is the child position: 0..9 = inserts A..J, 10 = hidden (HEAT, 9.10).
```
2616            +0x02 u8 bypass (01)
  2615
    2613        +0x04, +0x08 u8 active (01; 00 = made inactive)
      1038      plugin state chunk
      260e      key input / sidechain (route record, empty when unused)
  2614          +0x02 u8 number of automated parameters (10.2)
```
Track > Bypass Inserts > *category* (EQ, Dynamics, ...) sets the bypass flag of each matching plugin; no category
flag is stored. An unused key input is an empty route record (path index `ff ff`, no ID, empty name).

**Plugin types `1018/1017`:** +0x02 u32 count. Every session already holds one entry, the Elastic Audio
algorithm `Polyphonic` (`Digi` `FelP` `Poly`, `com.avid.aax.fela.2sola`, 9.11), even without any plugin; skip it when listing plugins. `1017`: +0x03 `str` name (`EQ3 7-Band`), N+0x00 three 4CC IDs
(manufacturer, product, type), **each byte-reversed**, N+0x13 `str` bundle ID (`com.avid.aax.digidesign.eq3.7band`).

**Instance -> type:** `1038` +0x12 holds the same three 4CCs in plain order (`Digi` `47e3` `7emr`). Match them
against the reversed IDs in `1017`. Mono and stereo instances of one plugin have different type IDs (EQ3:
`7emr` mono, `7esr` stereo). Instrument plugins are ordinary inserts on the instrument track (9.9).

| plugin | manufacturer, product, type | bundle ID |
|---|---|---|
| EQ3 7-Band (mono) | `Digi` `47e3` `7emr` | `com.avid.aax.digidesign.eq3.7band` |
| HEAT (hidden, 9.10) | `Digi` `pcok` `pTM1` | `com.avid.aax.heat` |
| FabFilter Pro-Q 3 | `FabF` `FQ3p` `FQ32` | `com.fabfilter.Pro-Q.3.AAX` |
| Kontakt 8 | `NiIn` `NiK8` `K211` | `com.native-instruments.aax.Kontakt 8` |

Other samples: Dyn3, Click II (`...sdk.megaclick`), Xpand!2 (`com.air.Xpand!2`).

**State `1038`** (all 32 samples):

| offset | type | content |
|---|---|---|
| +0x02 | u8 | `01` |
| +0x06 | u32 | payload size - 0x0e |
| +0x0a | u32 **BE** | length of the first state chunk, counted from +0x0e; = payload size - 0x0e, except Click II and Xpand!2, which have further undecoded data after it |
| +0x0e | i32 BE | `ffffffff` Avid, `00000000` FabFilter, `00000001` Kontakt (a version? *inferred*) |
| +0x12 | 3 x 4CC | manufacturer, product, type (plain order) |
| +0x1e | 4CC | chunk ID: `elck` (all Avid and Xpand!2), `FFPs`, `NiK8` |
| +0x22 | 32 bytes | chunk name, zero-padded: `Complete Controls State`, `FabFilter Plugin State`, `plug settings` |
| +0x42 | | vendor data |

Vendor data:
- Avid plugins: `Complete Controls State`, records `<t>_<4CC>`, 2 zero bytes, **big-endian** value: `d_` = f64,
  `l_` = i32 (`d_inpt` = -6.0). Values in real units (Hz, dB).
- FabFilter (Pro-Q 3): `FabFilter Plugin State`, then `FFBS`, u32 1, u32 count (358), count x f32 LE (24 bands x
  13 + globals, no names), then an `FQ3p` trailer with the preset name, the track name and `CuSV` /
  `_PerTrackIndex` / `FFEx` records. Output gain is float #315, linear over +-36 dB (+6 dB = 0.16667); a byte
  after the track name flips on any change ("modified since preset"? *inferred*).
  **The f32 array is format-independent:** the plugin's VST3 state is a 0x54-byte host header, the same `FFBS`
  block, an extra `FFpr` section and the `FQ3p` trailer ending in `FFed` + preset name; its `.ffp` preset is
  `FQ3p`, u32 4, u32 358 and the same floats. A converter can rebuild a VST3 state around the floats (untested in a
  VST3 host).
- Kontakt 8: an opaque 63 KB vendor chunk (`NiK8plug settings`, `hsin` / `DSIN` sections, GUIDs, compressed
  data); a one-knob change rewrites it throughout.
- Others: opaque. Carry the whole `1038` payload as a blob.

**In the published samples, third-party vendor data is zeroed** (E.4): in every `1038` whose manufacturer
(+0x12) is not `Digi`, the bytes from +0x42 to the payload end are zero. The header (sizes, 4CCs, chunk ID and
name) is kept, so the plugin can still be named and cut out. This affects Kontakt 8, Pro-Q 3 and Xpand!2. The
vendor-data layouts above were read from the unscrubbed sessions, so they can't be checked against the samples
(the expected value of `pl_q3_param` at +0x53a is marked as such). Avid's Complete Controls States are kept. A
zeroed state is still a valid file: Pro Tools opens it, and the plugin loads with its default settings.

## 9.8 VCA and groups
- **VCA master** `261f` (children `102d`, `2515/200a/2015`, `2610`): own +0x08 `str` = name of the group it
  controls (empty before assignment). Fader `261f/2610/260a`, mute `2610/260a#1` (parameter records); current-value
  copies in `2610/2514` (+0x02 / +0x0b fader, +0x06 / +0x0f mute; don't read). Member tracks' static volumes don't
  include the VCA offset; their `1029` current volume does.
- **Groups `202b`:** +0x02 and +0x06 u32 count (the list is stored twice), `202a` records:

| offset | type | field |
|---|---|---|
| +0x02 | str | group name (`<ALL>` = built-in) |
| N+0x00 | u8 | `02` |
| N+0x01 | i32 | group id (-1 = `<ALL>`) |
| N+0x05 | u8, u8 | `01 01` on user groups (edit / mix? *inferred*) |
| N+0x07 | u32 | member count *k* |
| N+0x0b | | *k* x u16 member = 0-based index in the track list |
| | | `fe ff`, u16 flags (`10 80` `<ALL>`, `19 80` user group), 6 bytes (`01 00 00 00 00 00`) |
| | u16 | assigned VCA master, track index; `ff ff` = none |

Group ids are per session (two sessions can both have a group 1). Child `258e` (64 bytes) = group attributes,
presumably which controls the group links: `01` at +0x06, +0x09, +0x3b..+0x3d on user groups, cleared on `<ALL>`
(not varied, not decoded).

## 9.9 MIDI and instrument strips
- **MIDI track** `2620/2611/2036` (read the raw payload, 1.3): +0x02 u8 volume (0..127, default 96), +0x0a u8 pan
  (64 = centre), copies at +0x18 / +0x20; +0x12 u8 `80`, `ff` after a program change was added (*sampled*); +0x24 u8
  `01` = output to a track, **+0x39 `ref` = UID of the instrument track** it plays (the track, not the plugin). An
  instrument track's own `2036` holds the flag and its own UID (its built-in MIDI input).
- Output to an external MIDI port is not decoded. `2004` lists the MIDI destination names (`2005` records; an
  instrument plugin adds one such as `Xpand!2 1`), with a counter in `2097` +0x03; display data, not needed.
- MIDI track offset: `2620` own +0x0f i32 samples.
- **Instrument track** `2621`: audio layout (volume, pan, sends, inserts) as `261b`. The instrument is the plugin
  in its inserts.

## 9.10 HEAT
Avid's saturation stage (Options > Activate HEAT). Drive and tone are global, a track only has PRE and bypass.

| field | location | encoding |
|---|---|---|
| drive, tone | `2604` +0x02, +0x06 | i32 normalised (2.6), 0 = 0.5 = centre (default) |
| bypass | `2604` +0x0a | u8 `01` |
| HEAT activated | `2604` +0x0b and +0x0e | u8 `01` (always set together) |
| (unknown) | `2604` +0x0f | u8, set after some activations |
| | `2604` +0x10 | u8 `01` in every sample |
| PRE (per track) | `.../261b/102d` +0x05 | u8 `01` |
| bypass (per track) | `.../261b/102d` +0x06 | u8 `01`; independent of PRE; also sets the hidden plugin's bypass |

Drive and tone keep their values while HEAT is off. Activating HEAT puts a hidden `HEAT` plugin into slot 10 of
every track and adds its `1018` type entry; deactivating removes both. The hidden plugin's state (`l_sld1`,
`d_sld2`, `d_sld3`, `l_sld4`, `d_sld5`) mirrors the settings in an unknown mapping: read `2604`. Skip the plugin
when listing inserts (Pro Tools shows no slot for it). No other DAW has an equivalent: carry HEAT as metadata.

## 9.11 Elastic audio
In `261c/200b`, after the session path strings and the volume serial: `02 01` + `str` algorithm (`Polyphonic`,
`Rhythmic`, `Monophonic`, `Varispeed`) and a state child `252c`. The track flag is `251a` N+0x16 (8.1). Read the
name.

`252c` is a plugin state like `1038` (Complete Controls State): 4CC `DigiFelP` (Polyphonic), `FelR`, `FelM`,
`FelV`; Polyphonic has two parameters (`d_c001`, `l_c002`), Rhythmic one (`d_c001`), Monophonic and Varispeed
none. The algorithm also gets a `1018` type entry. Elastic Audio writes its analysis into the source file (5.3).

## Test vectors
`mx_vol_m6`, `mx_vol_m12`, `mx_vol_p6`, `mx_vol_inf`, `mx_master_vol`, `mx_mute`, `mx_solo`, `au_trim`,
`mx_trackdelay`, `au_mode`; `mx_pan_l100`, `mx_pan_r100`, `mx_pan_l50`, `mx_pan_st`, `mx_pan_st_link`,
`mx_pan_51_5`, `mx_pan_51_b`, `mx_pan_712`, `mx_pan_712_hgt`, `mx_pan_712_yel`, `mx_pan_712_snap`; `mx_out_bus34`,
`mx_out_two`, `mx_out_two_2`, `mx_in`, `mx_in_none`, `tr_51`, `io_out_mono`, `io_out_subpath`,
`io_bus_rename`, `io_base`, `io_bus`; `mx_send_two`, `mx_send_level`, `mx_send_pre`, `mx_send_mute`,
`mx_send_pan`, `mx_send_fmp`, `mx_mute_sends`; `pl_two_inserts`, `pl_eq3_bypass`, `pl_eq3_param`, `pl_inactive`,
`pl_aux`, `pl_master`, `pl_3rd`, `pl_3rd_param`, `pl_q3`, `pl_q3_param`, `pl_sidechain`, `mx_bypass_eq`,
`in_plugin`, `inst_plugin`; `io_input`, `io_output`, `io_insert`, `tr_bus_51`; `vc_1`, `vc_vol`, `vc_mute`,
`vc_grp_ac`, `tr_group_1`; `md_vol`, `inst_route`, `inst_vol`, `md_offset`; `mx_heat`, `mx_heat_2`,
`mx_heat_2tr`, `mx_heat_3`, `mx_heat_4`, `mx_heat_off`, `mx_heat_pre`; `el_poly`, `el_rhythmic`, `el_mono`, `el_varispeed`.
Parents and second samples: `mx_send_a`, `mx_out_bus`, `mx_send_bus34`, `pl_eq3`, `inst_midi_trk`, `vc_2`,
`mx_pan_712_yel2`.
