# 10 Automation

Automation is not a separate structure. Every automatable value is a parameter record (2.5) holding its static
value and its breakpoints. To read a lane, find its record.

## 10.1 Where the lanes are
| lane | record |
|---|---|
| volume | `.../261b/260d/260a` |
| mute | `.../261b/260d/260a#1` |
| LFE level | `.../261b/260d/260a#2` |
| volume trim | `.../261b/260d/260a#3` |
| pan, panner parameter *k* | `.../260d/260c/260a#k`; right channel of a stereo track: `.../260d/260c#1/260a#k` |
| send level / mute (slot n) | `.../260d#n/260a`, `.../260d#n/260a#1` |
| send pan | `.../260d#n/260c/260a#k` |
| VCA fader / mute | `261f/2610/260a`, `2610/260a#1` |
| plugin parameter | `.../2616/2614/260f/260b` (10.2) |
| clip gain line | `2637` entry (6.4) |
| MIDI controllers | `MdCDS` sets in the MIDI chunk (11.2) |

`.../261b` stands for `2624/261c/261b`, `2624/261e/261b`, `2624/261d/261b`, or `2624/2621` on instrument tracks.

## 10.2 Plugin automation
`2616/2614` +0x02 u8 = number of automated parameters, one child `260f` each:

| field | |
|---|---|
| child `260b` | the parameter record, value width 4 |
| +0x03 `str` | parameter name (`Input Level`) |
| last `str` of the payload | parameter ID (`inpt`, the 4CC used in the Avid state chunk as `d_inpt`) |

Values are **normalised i32**: `(v + 2^30) / 2^31` = 0..1 of the plugin's own control range (-2^30 = minimum,
2^30-1 = maximum). The taper to real units is defined by each plugin. DAWproject and most hosts take normalised
values directly. Measured tapers (EQ3, for reference):

| parameter | taper |
|---|---|
| EQ3 Input Level `inpt` | linear dB, `-20 + 26 n` |
| EQ3 Low Band Freq `frq2` | log, `20 * 25^n` Hz |
| EQ3 Mid Band Freq `frq4` | log, `125 * 64^n` Hz |

## 10.3 Timebase
On a tick-based track every record of the track has timebase `01` and origin `ZERO_TICKS`, and the breakpoint
positions are u32 ticks. Everything else is samples from the session start.

## 10.4 Mode
The track's automation mode (off / read / write / touch / latch / touch-latch, plus trim) is in `102d` (9.3).
It is playback state. 

## Test vectors
`au_vol_1pt`, `au_vol_1pt_pos`, `au_vol_1pt_val`, `au_vol_2pt`, `au_vol_3pt`, `au_vol_far`, `au_vol_ticks`,
`au_mute_1pt`, `au_pan_1pt`, `au_pan_st`, `au_trim`, `au_send`, `au_send_mute`, `mx_pan_51_auto`,
`mx_pan_712_snap`, `au_plugin`, `au_plugin_vals`, `au_plugin_freq`, `au_mode`.
Positive value: `au_vol_p6`.
