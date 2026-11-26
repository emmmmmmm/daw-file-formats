# 7 Mixer and routing

Paths are relative to a track (`<Track>`); the mixer is `<Track>/DeviceChain/Mixer`, which is itself a device
with the usual parameter records (2.4). The same element exists on audio, MIDI, group, return and master tracks
and on the pre-hear channel.

**Questions this chapter answers**

| question | section |
|---|---|
| volume, pan, mute, solo of a track | 7.1, 7.2 |
| where does a track's audio / MIDI go, where does it come from? | 7.3 |
| how much goes to which return, pre or post fader? | 7.4 |
| crossfader | 7.5 |
| master and cue | 7.6 |

## 7.1 Level and pan

| field | meaning | evidence |
|---|---|---|
| `Mixer/Volume/Manual` | fader, **linear amplitude** (1 = 0 dB; range 0.0003162 (-70 dB = -inf) .. 1.99526 (+6 dB)) | mx_vol, mx_master_vol, mx_return_vol |
| `Mixer/Pan/Manual` | pan -1 .. 1 | mx_pan, mx_return_vol |
| `Mixer/PanMode` | 0 = one pan knob, 1 = split stereo | mx_split |
| `Mixer/SplitStereoPanL/Manual`, `SplitStereoPanR/Manual` | split-stereo pans for the left / right input, -1..1 (defaults -1 / 1) | mx_split |
| `Mixer/On` | the mixer device's on switch; always true (*not tested*) | |

dB = `20 * log10(value)`. The API's fader position (0..1) is not stored: LOM 0.5 -> 0.1995263398 (-14 dB),
LOM 0.85 -> 1 (0 dB). How Live pans a stereo signal with one knob (pan law) is *not described here*.

Read `PanMode` to know which pan values apply: the others keep their values.

## 7.2 Mute and solo

| field | meaning | evidence |
|---|---|---|
| `Mixer/Speaker/Manual` | **true = the track plays** (the Track Activator button); false = muted | tr_mute, tr_off |
| `Mixer/SoloSink` | solo | tr_solo |
| `LiveSet/SoloOrPflSavedValue`, `LiveSet/SoloInPlace` | solo mode settings; *not tested* | |

`Speaker` is a parameter (automatable); `SoloSink` is a plain value. Note the opposite sense of a clip's
`Disabled` (6.10).

## 7.3 Routing

Four routing elements per track: `DeviceChain/AudioInputRouting`, `MidiInputRouting`, `AudioOutputRouting`,
`MidiOutputRouting`. Each has:

| child | meaning |
|---|---|
| `Target` | where to: a path-like string, below. **The value to read** |
| `UpperDisplayString`, `LowerDisplayString` | the two lines Live shows ("Ext. In" / "2"); a display cache, may be stale |
| `MpeSettings` | MPE zone of a MIDI input (`ZoneType`, `FirstNoteChannel`, `LastNoteChannel`); *not tested* |

**Audio output targets** (rt_*):

| `Target` | meaning | evidence |
|---|---|---|
| `AudioOut/Master` | the master | base |
| `AudioOut/GroupTrack` | the track's group (5.4) | gr_group |
| `AudioOut/None` | Sends Only | rt_out_sends |
| `AudioOut/External/S<n>` | hardware stereo pair n (0-based: `S0` = 1/2) | rt_out_ext |
| `AudioOut/Track.<id>/TrackIn` | another track's input, by track `@Id` | rt_out_track |

Return tracks cannot be output targets (rt_out_return: Live does not offer them).

**Audio input targets:**

| `Target` | meaning | evidence |
|---|---|---|
| `AudioIn/External/M<n>` | hardware mono input n (0-based: `M1` = input 2) | base, rt_in_ch |
| `AudioIn/External/S<n>` | hardware stereo pair n (`S0` = 1/2) | rt_out_ext (offered list) |
| `AudioIn/Master` | Resampling (the master output) | rt_in_resample |
| `AudioIn/None` | No Input | rt_in_none |
| `AudioIn/Track.<id>/<tap>` | another track, tap `PreFxOut` / `PostFxOut` / (*inferred*) `PostMixerOut` | sd_route (sidechain, 10.6) |

**MIDI:** `MidiIn/External.All/-1` = all inputs, all channels (default); `MidiOut/None` = no MIDI output
(default). Other MIDI targets (a port, a channel, another track): *not decoded*. A MIDI track with an instrument
outputs audio via `AudioOutputRouting` like an audio track.

Hardware channel numbers depend on the machine's audio interface: keep them as labels.

## 7.4 Sends and returns

Every track has one `Mixer/Sends/TrackSendHolder` per return track; `TrackSendHolder@Id` = the **return index**
(0 = return A = the first `ReturnTrack` in `Tracks`, 1 = B, ...).

| field | meaning | evidence |
|---|---|---|
| `TrackSendHolder/Send/Manual` | send level, linear amplitude like volume; default 0.0003162277571 = -inf | mx_send (0.1 = -20 dB) |
| `TrackSendHolder/Active` | true on normal tracks; **false** on return tracks (a return's sends to returns are off by default) | tr_return2 |
| `LiveSet/SendsPre/SendPreBool[Id=n]` | return n is fed **pre** fader (true) or post (false), for all tracks | mx_send_pre |

Adding a return adds a holder to every track (returns included) and a `SendPreBool`; deleting it removes them
(tr_return2, tr_del_return).

## 7.5 Crossfader

| field | meaning | evidence |
|---|---|---|
| `Mixer/CrossFadeState/Manual` | assign: 0 A, 1 none (default), 2 B | mx_xfade_a |
| `MasterTrack/DeviceChain/Mixer/CrossFade/Manual` | crossfader position, -1 (A) .. 1 (B) *inferred*; default 0 | mx_crossfader (0.5) |
| `LiveSet/CrossfadeCurve` | crossfader curve; 2 in every set, *not tested* | |

## 7.6 Master and cue

The master's mixer has the same fields plus the song parameters (`Tempo`, `TimeSignature`,
`GlobalGrooveAmount`, `CrossFade`, chapter 4). The master's `AudioOutputRouting` names the hardware output.

`LiveSet/PreHearTrack/DeviceChain/Mixer/Volume/Manual` is the **cue** (preview) volume (mx_cue_vol), linear.
It does not affect the mix.

## 7.7 Open

- MIDI routing targets other than the defaults.
- `PostMixerOut` tap; return-to-return sends (`Active` true on a return).
- Crossfader range; `CrossfadeCurve`, solo modes.
- Pan law (not data, but a converter needs it to match the sound).
