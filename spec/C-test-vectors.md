# Appendix C - Test vectors

Each vector is a session derived from its parent by one change; the diff of the pair shows the field. The
change column says what was done in Pro Tools. Sessions without a parent are reference files. The
sessions are in [`data/sessions`](../data/sessions), this table as CSV in [`data/vectors.csv`](../data/vectors.csv).

The values a reader should get from the fields a vector targets are in [`data/expected.csv`](../data/expected.csv):
one row per field (session, block path, own-payload offset, type, value, note). It is checked
against the files. Every vector has rows; a row with block path `-` marks one with no field to check
(a noise baseline, a reference file, or a change Pro Tools doesn't save) and says why.

320 sessions (the corpus, chapter 0), and 1 other file (`md_program.mid`).

## 1 Container

| session | parent | change |
|---|---|---|
| `noise_A` |  | Save As of a fresh empty session (noise baseline) |
| `noise_B` | `noise_A` | Save As without changes |
| `noise_C_from_A` | `noise_A` | close and reopen noise_A, then Save As without changes |
| `noise_Bb` | `noise_B` | add a mono audio track and delete it again: shows the residue of a deleted track (counters), not pure noise |
| `base` |  | fresh session, all defaults, main counter set to Samples. Root of almost every chain |
| `base_resave` | `base` | Save As without changes (noise check for the base chain) |

## 2 Shared encodings

| session | parent | change |
|---|---|---|
| `tr_utf8` | `tr_mono_1` | rename TRK_A to `TRK_Äö` + U+07C0 + a trailing space (UTF-8, 2-byte sequences) |
| `mk_utf8` | `mk_1` | rename MRK_A to `MRK_Ü`, comment `CMT_é€` (3-byte sequence) |
| `af_utf8` | `tr_mono_1` | import `SRC_ÄÖü.wav` and place it on TRK_A at 0 (non-ASCII file name) |
| `tr_color` | `tr_mono_1` | TRK_A colour: magenta, top row, entry 5 |
| `cl_colour` | `cl_place_0` | clip colour: row 2, column 3 of the palette |
| `cl_colour_2` | `cl_colour` | clip colour: last row, last column of the palette |

## 3 Session

| session | parent | change |
|---|---|---|
| `s_48k_24` |  | new session, 24-bit 48 kHz, defaults |
| `s_441k_24` |  | new session, 24-bit 44.1 kHz, defaults |
| `s_441k_24_il` |  | new session, 24-bit 44.1 kHz, interleaved files |
| `s_96k_24` | `base` | new session (not a Save As), 24-bit 96 kHz, otherwise like base |
| `s_start_01h` | `base` | session start 00:00:00:00 -> 01:00:00:00 |
| `s_start_10s` | `base` | session start -> 00:00:10:00 (480000 samples) |
| `s_length_limit` | `base` | session end limit -> 12:34:56:00 |
| `s_fps_25` | `base` | timecode rate -> 25 |
| `s_fps_2997df` | `base` | timecode rate -> 29.97 drop |
| `s_tc_a` | `base` | timecode rate -> 23.976, timecode 2 rate -> 24 |
| `s_tc_b` | `base` | timecode rate -> 29.97, timecode 2 rate -> 30 drop |
| `s_tc_c` | `base` | timecode rate -> 47.952, timecode 2 rate -> 48 |
| `s_tc_d` | `base` | timecode rate -> 50, timecode 2 rate -> 59.94, session start -> 00:00:10:00 |
| `s_tc_e` | `base` | timecode rate -> 59.94 drop, timecode 2 rate -> 60 drop |
| `s_tc_f` | `base` | timecode rate -> 100, timecode 2 rate -> 119.88 |
| `s_tc_g` | `base` | timecode rate -> 119.88 drop, timecode 2 rate -> 120 |
| `s_tc_h` | `base` | timecode rate -> 120 drop, feet+frames rate -> 23.976 |
| `s_tc_timecode2` | `base` | timecode 2 rate -> 60 |
| `s_tc_feetFrames` | `base` | feet+frames rate 24 -> 25 |
| `s_tc_drop_start` | `base` | timecode rate -> 29.97 drop, session start -> 01:00:00;00 |
| `s_pullup` | `base` | audio rate pull -> 4 % down |
| `s_pullup_b` | `base` | audio rate pull -> 4 % up and 0.1 % down |
| `s_pullup_c` | `base` | audio rate pull -> 0.1 % up |
| `s_pandepth` | `base` | pan depth -3 -> -6 dB |
| `s_pandepth_25` | `base` | pan depth -> -2.5 dB |
| `s_pandepth_45` | `base` | pan depth -> -4.5 dB |
| `s_delaycomp_off` | `tr_mono_1` | Options > Delay Compensation off |
| `s_info` | `io_base` | Session Info: five entries INFO_1 ... INFO_5 |
| `s_info_label` | `s_info` | rename the Session Info label #1 to LABEL_1 |
| `ui_options` | `tr_mono_1` | flip most Options-menu toggles (all but Delay Compensation, HEAT, Transport / Video Online; Loop Record of the three exclusive record modes; one toggle missed) |
| `ui_editmode` | `tr_mono_1` | edit mode Slip -> Grid, grid 1/16 -> 1/8, strength 50 %, swing 20 % (the ui_options toggles were reset by hand) |

## 4 Tempo, meter and key signature

| session | parent | change |
|---|---|---|
| `s_tempo_100` | `base` | tempo 120 -> 100 |
| `s_tempo_133` | `base` | tempo 120 -> 133 |
| `s_tempo_133-33` | `base` | tempo 120 -> 133.33 |
| `s_tempo_change` | `base` | tempo change to 140 at bar 5 (120 before) |
| `s_tempo_ramp` | `s_tempo_change` | linear tempo ramp 120 at bar 3 -> 140 at bar 5 (Tempo Operations > Linear) |
| `s_meter_7_8` | `base` | meter 4/4 -> 7/8 |
| `s_meter_change` | `base` | meter change to 3/4 at bar 3 (4/4 before) |
| `s_keysig` | `base` | key signature D major at bar 1 |
| `s_keysig_minor` | `base` | key signatures F minor at bar 1, A major at bar 3 |

## 5 Audio files

| session | parent | change |
|---|---|---|
| `cl_import` | `mx_send_a` | import SRC_QQ.wav into the Clip List only (the whole cl_ chain therefore has send A) |
| `cl_import_2` | `cl_place_0` | import a second file SRC_RR.wav into the Clip List only |
| `cl_place_rr` | `cl_import_2` | place a second copy of SRC_QQ at 300000 |
| `cl_place_rr_3` | `cl_place_rr` | place SRC_RR on TRK_A (files in two folders) |
| `cl_stereo` | `tr_stereo_1` | import a stereo WAV and place it on TRK_ST at 0 |
| `af_order` | `tr_mono_1` | import SRC_RR, then SRC_QQ; place only SRC_QQ at 0 (clip -> file index 1) |
| `af_third` | `cl_place_rr_3` | import SRC_SS.wav (16-bit 44.1 kHz stereo, converted and split on import); place its left channel at 1000000 |
| `af_clear_unused` | `cl_import_2` | Clip List > Clear Unused (removes SRC_RR) |
| `ren/ren_base` |  | new session in its own folder: TRK_A, SRC_ORIG.wav copied in and placed at 0 |
| `ren/ren_clip_only` | `ren/ren_base` | rename the clip to CLP_X, "name clip only" |
| `ren/ren_clip_file` | `ren/ren_base` | rename the clip to CLP_Y, "name clip and disk file" |

## 6 Clips

| session | parent | change |
|---|---|---|
| `cl_trim_start` | `cl_place_0` | trim the clip start by 1000 samples |
| `cl_trim_start_2000` | `cl_place_0` | trim the clip start by 2000 samples (split and delete) |
| `cl_trim_end` | `cl_place_0` | trim the clip end by 1000 samples |
| `cl_rename` | `cl_place_0` | rename the clip to CLIP_ZZZZZ |
| `cl_rating` | `cl_place_0` | clip rating -> 3 |
| `cl_two` | `cl_place_0` | second placement of the clip at 250000 |
| `cl_gain_m6` | `cl_place_0` | clip gain -> -6 dB |
| `cl_gain_m12` | `cl_place_0` | clip gain -> -12 dB |
| `cl_gain_p6` | `cl_place_0` | clip gain -> +6 dB |
| `cl_gain_two` | `cl_two` | clip gain -6 dB on the second placement only |
| `cl_gainline` | `cl_place_0` | clip gain line: two breakpoints, about 0 dB at 60000 and -12 dB at 180000 |
| `cl_gainline_trim` | `cl_gainline` | trim the clip start by about 24000 samples, then move the clip to 100000 |
| `cfx_gain` | `cl_place_0` | clip effects: input trim -6 dB, one EQ band -5.6 dB |
| `cfx_bypass` | `cfx_gain` | Clip > Clip Effects > Bypass |
| `cl_audiosuite` | `cl_place_0` | AudioSuite Reverse, rendered as a new file (SRC_QQ-Reverse_01-01) |
| `cl_51_place_b` | `tr_51` | a Signal Generator 5.1 clip at 0 (six mono files) and `SRC_51.wav` at 240000 (one interleaved 6-channel file) |
| `el_tce` | `el_poly` | TCE the clip to twice its length (factor 200 %) |
| `el_warp_1` | `el_poly` | Warp view: add one warp marker at about 120000 |
| `el_warp_2` | `el_warp_1` | drag the warp marker to 150528 |
| `el_warp_3` | `el_warp_1` | add a second warp marker at 200000 (stored: 199936) |
| `el_warp_off` | `el_poly` | trim the clip start by 24064, move the clip to 100000, add a warp marker at 200000 |
| `cg_group` | `cl_two` | select both placements, Clip > Group |
| `cg_rename` | `cg_group` | rename the clip group to GRP_CL |
| `cg_move` | `cg_group` | move the clip group to 100000 |
| `tr_freeze` | `cl_place_0` | Track > Freeze TRK_A (EQ3 in insert A); writes Rendered Files/SRC_QQ-FZ.wav |

## 7 Timeline

| session | parent | change |
|---|---|---|
| `cl_place_0` | `cl_import` | place the whole-file clip on TRK_A at 0. Parent of most clip vectors |
| `cl_place_123456` | `cl_place_0` | move the clip to 123456 |
| `cl_place_far` | `cl_place_0` | move the clip to 300000000 (field width) |
| `cl_mute` | `cl_place_0` | mute the clip |
| `cl_mute_two` | `cl_two` | mute the second placement only |
| `cl_lock_edit` | `cl_place_0` | Clip > Edit Lock |
| `cl_lock_time` | `cl_place_0` | Clip > Time Lock |
| `cl_gain_bypass` | `cl_gain_m6` | Clip > Clip Gain > Bypass |
| `cl_playlist` | `cl_place_0` | new empty playlist on TRK_A; the original becomes an alternate |
| `pls_dup` | `cl_place_0` | duplicate the playlist (the copy becomes active), move the clip on the playlist now named TRK_A to 100000 |
| `pls_switch` | `pls_dup` | switch TRK_A back to the other playlist (SRC_QQ) |
| `pls_rename` | `pls_dup` | rename the active playlist TRK_A to PLS_X |
| `pls_comp` | `pls_dup` | playlist lanes: copy 0-48000 of the alternate playlist to the main playlist |
| `tr_stereo_mono` | `tr_stereo_1` | add a mono track TRK_M below TRK_ST |
| `cl_ticks_place` | `tr_timebase_ticks` | tick-based TRK_A: place SRC_QQ at bar 3 (grid mode) |
| `cl_ticks_tempo` | `cl_ticks_place` | tempo 120 -> 100; the clip stays at bar 3 |
| `cl_fadein` | `cl_place_0` | fade-in over the first 4800 samples |
| `cl_fadeout` | `cl_place_0` | fade-out over the last 4800 samples |
| `cl_fadeboth` | `cl_fadein` | add a fade-out over the last 4800 samples |
| `cl_fadein_9600` | `cl_place_0` | fade-in over the first 9600 samples, equal gain. Parent of the fade dialog vectors |
| `cl_fadein_9600_equalPower` | `cl_fadein` | fade-in over 9600 samples, equal power (superseded by fd_in_power) |
| `cl_fadein_shape` | `cl_fadein` | change the fade-in shape (superseded by fd_in_scurve) |
| `cl_two_fade2` | `cl_two` | fade-in over 4800 samples on the second placement only |
| `cl_xfade` | `cl_two` | overlap the two placements, crossfade of 2048 samples from the cut at 235200 |
| `cl_stereo_fade` | `cl_stereo` | fade-in over the first 9600 samples of the stereo clip |
| `fd_in_long` | `cl_place_0` | fade-in over 100000 samples (3-byte length) |
| `fd_in_123456` | `cl_place_123456` | fade-in over the first 9600 samples of the clip at 123456 |
| `fd_out_123456` | `cl_place_123456` | fade-out over the last 9600 samples of the clip at 123456 |
| `fd_ticks` | `cl_ticks_place` | fade-in over 9600 samples on the tick-based track |
| `fd_in_std` | `cl_fadein_9600` | open the fade dialog and press OK without a change |
| `un_fade_undo` | `cl_fadein_9600` | set S-curve, OK, then Edit > Undo |
| `fd_in_scurve` | `cl_fadein_9600` | fade-in shape S-curve |
| `fd_in_power` | `cl_fadein_9600` | fade-in slope equal power |
| `fd_in_power_b` | `cl_fadein_9600` | fade-in slope equal power |
| `fd_in_scurve_power` | `cl_fadein_9600` | fade-in S-curve with equal power |
| `fd_in_preset1` | `cl_fadein_9600` | fade-in shape: preset entry 1 |
| `fd_in_preset2` | `cl_fadein_9600` | fade-in shape: preset entry 2 |
| `fd_in_preset3` | `cl_fadein_9600` | fade-in shape: preset entry 3 |
| `fd_in_preset4` | `cl_fadein_9600` | fade-in shape: preset entry 4 (linear) |
| `fd_in_preset6_b` | `cl_fadein_9600` | fade-in shape: preset entry 6 |
| `fd_in_std_drag_max` | `cl_fadein_9600` | Standard: drag the curve fully left |
| `fd_in_std_drag_mid` | `cl_fadein_9600` | Standard: drag the curve about halfway left |
| `fd_in_std_drag_right` | `cl_fadein_9600` | Standard: drag the curve fully right |
| `fd_in_scurve_drag` | `fd_in_scurve` | S-curve: drag the curve fully left |
| `fd_curve_l_small` | `cl_fadein_9600` | Standard: drag about a quarter left |
| `fd_curve_l_mid` | `cl_fadein_9600` | Standard: drag about halfway left |
| `fd_curve_l_far` | `cl_fadein_9600` | Standard: drag about three quarters left |
| `fd_curve_r_mid` | `cl_fadein_9600` | Standard: drag about halfway right |
| `fd_curve_s_mid` | `fd_in_scurve` | S-curve: drag partway right |
| `fd_out_scurve` | `fd_out_123456` | fade-out shape S-curve |
| `fd_out_preset2` | `fd_out_123456` | fade-out shape: preset entry 3 |
| `fd_out_drag` | `fd_out_123456` | fade-out Standard: drag the curve fully left |
| `fd_out_curve` | `cl_place_0` | fade-out over the last 9600 samples, Standard, dragged about halfway left |
| `fd_x_centred` | `cl_place_0` | split the clip at 120000, crossfade 4800 samples centred on the cut |
| `fd_x_scurve` | `cl_xfade` | crossfade: both shapes S-curve |
| `fd_x_power` | `cl_xfade` | crossfade: slope equal power |
| `fd_x_unlinked` | `cl_xfade` | crossfade: slope none, out S-curve, in Standard |
| `fd_x_unlinked_in` | `cl_xfade` | crossfade: slope none, in S-curve, out Standard |
| `fd_x_presets` | `cl_xfade` | crossfade: slope none, in preset entry 3, out preset entry 6 |
| `cl_loop` | `cl_place_0` | Clip > Loop: 3 loops, no crossfade |
| `cl_loop_len` | `cl_place_0` | Clip > Loop by length: 600000 samples |
| `cl_loop_until` | `cl_place_0` | Clip > Loop until the end of the session / next clip |
| `cl_loop_xfade_b` | `cl_trim_start` | Clip > Loop: 3 loops with a crossfade (equal gain, Standard, centred, 25 ms); the clip was trimmed further first |
| `cl_loop_xfade_pre` | `cl_loop_xfade_b` | loop crossfade placement -> pre-slice |
| `cl_loop_xfade_post` | `cl_loop_xfade_b` | loop crossfade placement -> post-slice |
| `cl_loop_xfade_two` | `cl_loop_xfade_b` | copy the looped clip to 1000000, set the copy's crossfade to 10 ms |
| `cl_loop_fade` | `cl_loop_xfade_b` | add a fade-in of about 4800 samples to the looped clip |

## 8 Tracks

| session | parent | change |
|---|---|---|
| `tr_mono_1` | `base` | one mono audio track TRK_A. Parent of most track and mixer vectors |
| `tr_mono_2` | `tr_mono_1` | add a mono track TRK_BBB below TRK_A |
| `tr_mono_3` | `tr_mono_2` | add a mono track TRK_CCCCC |
| `tr_rename` | `tr_mono_1` | rename TRK_A to TRK_QQQQQQQ |
| `tr_reorder` | `tr_mono_2` | drag TRK_BBB above TRK_A |
| `tr_delete_mid` | `tr_mono_3` | delete the middle track TRK_BBB |
| `tr_stereo_1` | `base` | one stereo audio track TRK_ST |
| `tr_51` | `base` | one 5.1 audio track TRK_51 |
| `tr_aux_1` | `base` | one stereo aux input AUX_A |
| `tr_master_1` | `base` | one stereo master fader MST_A |
| `tr_midi_1` | `base` | one MIDI track MID_A |
| `tr_inst_1` | `base` | one instrument track INS_A, no plugin |
| `tr_folder_1` | `tr_mono_1` | routing folder FLD_A containing TRK_A |
| `fo_basic` | `tr_mono_2` | basic folder containing TRK_A (keeps the default name BASIC) |
| `fo_two` | `fo_basic` | move TRK_BBB into FLD_B too |
| `fo_nested` | `fo_two` | a basic folder inside BASIC (named FLD_B), TRK_A moved into it |
| `fo_closed` | `fo_basic` | collapse FLD_B |
| `tr_comment` | `tr_mono_1` | TRK_A comment CMT_QQQ |
| `tr_hide` | `tr_mono_2` | hide TRK_BBB |
| `mx_inactive` | `tr_mono_1` | make TRK_A inactive |
| `tr_timebase_ticks` | `tr_mono_1` | TRK_A timebase samples -> ticks |
| `tr_flags` | `tr_mono_3` | record-arm TRK_A, input-monitor TRK_BBB, mute TRK_CCCCC |
| `mx_solo_safe` | `tr_mono_1` | solo safe on TRK_A |
| `mx_solo_safe_b` | `tr_mono_3` | solo safe on TRK_BBB |
| `vc_1` | `tr_mono_2` | add a VCA master VCA_A |

## 9 Mixer

| session | parent | change |
|---|---|---|
| `mx_send_a` | `tr_mono_1` | TRK_A send A -> Bus 1-2, -10 dB |
| `mx_vol_m6` | `tr_mono_1` | TRK_A volume -> -6 dB |
| `mx_vol_m12` | `tr_mono_1` | TRK_A volume -> -12 dB |
| `mx_vol_p6` | `tr_mono_1` | TRK_A volume -> +6 dB |
| `mx_vol_inf` | `tr_mono_1` | TRK_A volume -> -inf |
| `mx_master_vol` | `tr_master_1` | master fader -> -4 dB |
| `mx_pan_l100` | `tr_mono_1` | TRK_A pan -> <100 |
| `mx_pan_r100` | `tr_mono_1` | TRK_A pan -> 100> |
| `mx_pan_l50` | `tr_mono_1` | TRK_A pan -> <50 |
| `mx_pan_st` | `tr_stereo_1` | TRK_ST pans (already unlinked): left -50, right +30 |
| `mx_pan_st_link` | `tr_stereo_1` | TRK_ST: link the two pan knobs (they were unlinked) |
| `mx_pan_51_5` | `base` | five tracks on a 5.1 output: panned FL, FR, RL, RR; the fifth unlinked with divergence 22 / 44 / 77, LFE +12, centre 50 % |
| `mx_pan_51_b` | `mx_pan_51_5` | track 1 unlink front/rear, track 2 solo, track 3 mute, track 5 front X -30, rear X +60, F/R 0, centre 0 % |
| `mx_pan_712` | `base` | six tracks on a 7.1.2 output: defaults, height 50, size 30, side 40 %, height mode Wedge, front X -30 |
| `mx_pan_712_hgt` | `mx_pan_712` | track 1 height off, track 3 zones "front and sides" |
| `mx_pan_712_yel` | `mx_pan_712_hgt` | track 4 height mode Sphere, track 6 Ceiling clicked twice (button yellow: height automation override off) |
| `mx_pan_712_yel2` | `mx_pan_712_yel` | track 5 Wedge clicked again (button yellow: height automation override off) |
| `mx_mute` | `tr_mono_1` | mute TRK_A |
| `mx_solo` | `tr_mono_1` | solo TRK_A |
| `mx_trackdelay` | `tr_mono_1` | track delay offset +100 samples |
| `mx_out_bus` | `tr_mono_1` | TRK_A output -> Bus 1-2 |
| `mx_out_bus34` | `tr_mono_1` | TRK_A output -> Bus 3-4 |
| `mx_out_two` | `tr_mono_1` | TRK_A: second output Bus 3-4 next to Speakers 1-2 (Speakers 1-2 removed and re-added first) |
| `mx_out_two_2` | `tr_mono_1` | TRK_A: second output Bus 3-4, nothing else |
| `mx_in` | `tr_mono_1` | TRK_A input Microphone 1 -> Microphone 2 |
| `mx_in_none` | `tr_mono_1` | TRK_A input -> none |
| `io_out_mono` | `tr_mono_1` | new mono bus MONO_BUS, TRK_A output -> MONO_BUS (I/O setup carried surround paths from earlier sessions) |
| `io_out_subpath` | `tr_mono_1` | TRK_A output -> the sub-path Bus 3 |
| `io_bus_rename` | `mx_out_bus34` | rename Bus 3-4 to DRUMS in the I/O Setup |
| `io_base` | `base` | remove all inputs, outputs, buses and inserts from the I/O Setup |
| `io_input` | `io_base` | add one mono input INPT_A |
| `io_output` | `io_base` | add one mono output |
| `io_bus` | `io_base` | add one mono bus BUS_A |
| `io_insert` | `io_base` | add one mono hardware insert on input channel 1 |
| `tr_bus_51` | `tr_51` | add a 5.1 aux, send from TRK_51 at -22.2 dB (no 5.1 bus offered as output) |
| `mx_send_level` | `mx_send_a` | send A level -10 -> -20 dB |
| `mx_send_pre` | `mx_send_a` | send A pre-fader |
| `mx_send_bus34` | `mx_send_a` | send A destination Bus 1-2 -> Bus 3-4 |
| `mx_send_two` | `mx_send_a` | add send C -> Bus 5-6, -3 dB |
| `mx_send_mute` | `mx_send_a` | mute send A |
| `mx_send_fmp` | `mx_send_a` | send A: Follow Main Pan on (it was off) |
| `mx_send_pan` | `mx_send_fmp` | send A pan -> <40 |
| `mx_mute_sends` | `mx_send_two` | Track > Mute Sends > Sends A-E |
| `pl_eq3` | `tr_mono_1` | EQ3 7-Band in insert A of TRK_A, plugin window open |
| `pl_eq3_bypass` | `pl_eq3` | bypass EQ3 |
| `pl_eq3_param` | `pl_eq3` | EQ3 input gain -> -6 dB |
| `pl_inactive` | `pl_eq3` | make the EQ3 insert inactive |
| `pl_two_inserts` | `pl_eq3` | Dyn3 Compressor/Limiter in insert C |
| `pl_sidechain` | `pl_two_inserts` | Dyn3 key input -> Bus 1 |
| `mx_bypass_eq` | `pl_two_inserts` | Track > Bypass Inserts > EQ |
| `pl_aux` | `tr_aux_1` | EQ3 in insert A of AUX_A |
| `pl_master` | `tr_master_1` | EQ3 (stereo) in insert A of MST_A |
| `pl_3rd` | `tr_mono_1` | Kontakt Player (Piano Uno) in insert A of TRK_A |
| `pl_3rd_param` | `pl_3rd` | Kontakt: Tone -> -100 |
| `pl_q3` | `tr_mono_1` | FabFilter Pro-Q 3 in insert A of TRK_A, defaults |
| `pl_q3_param` | `pl_q3` | Pro-Q 3 output gain -> +6 dB |
| `in_plugin` | `tr_inst_1` | Click II on INS_A (no instrument plugin installed yet) |
| `inst_plugin` | `tr_inst_1` | Xpand!2 in insert A of INS_A, defaults |
| `inst_midi_trk` | `inst_plugin` | add a MIDI track MID_A, output at its default |
| `inst_route` | `inst_midi_trk` | MID_A output -> the instrument on INS_A |
| `inst_vol` | `tr_inst_1` | INS_A volume -6 dB, pan <50 |
| `md_vol` | `tr_midi_1` | MID_A MIDI volume 90, pan <32 |
| `md_offset` | `md_1note` | MIDI track offset 1000 samples |
| `vc_2` | `vc_1` | group TRK_A and TRK_BBB as GRP_AAA, assigned to VCA_A |
| `vc_vol` | `vc_2` | VCA_A fader -> -6 dB |
| `vc_mute` | `vc_2` | mute VCA_A |
| `vc_grp_ac` | `tr_mono_3` | group TRK_A and TRK_CCCCC as GRP_B |
| `tr_group_1` | `tr_mono_1` | track group containing TRK_A |
| `mx_heat` | `cl_place_0` | HEAT on, bypass on |
| `mx_heat_2` | `mx_heat` | HEAT drive min, tone max, bypass off |
| `mx_heat_3` | `mx_heat_2` | TRK_A HEAT PRE on (drive and tone are global) |
| `mx_heat_4` | `mx_heat_3` | TRK_A HEAT bypass on |
| `mx_heat_off` | `mx_heat_2` | Options > Activate HEAT off |
| `mx_heat_2tr` | `tr_mono_2` | HEAT on; TRK_A on, TRK_BBB bypassed |
| `mx_heat_pre` | `mx_heat_2tr` | PRE on TRK_A and on the bypassed TRK_BBB |
| `el_poly` | `cl_place_0` | TRK_A Elastic Audio Polyphonic (the clip gets analysed) |
| `el_rhythmic` | `el_poly` | Elastic Audio Polyphonic -> Rhythmic |
| `el_mono` | `el_poly` | Elastic Audio Polyphonic -> Monophonic |
| `el_varispeed` | `el_poly` | Elastic Audio Polyphonic -> Varispeed |

## 10 Automation

| session | parent | change |
|---|---|---|
| `au_vol_1pt` | `tr_mono_1` | volume breakpoint at 48000, -6 dB |
| `au_vol_1pt_val` | `au_vol_1pt` | the breakpoint value -> -12 dB |
| `au_vol_1pt_pos` | `au_vol_1pt` | the breakpoint -> 96000 |
| `au_vol_2pt` | `au_vol_1pt` | add a breakpoint at 96000, 0 dB |
| `au_vol_3pt` | `au_vol_2pt` | add a breakpoint at 144000, -inf |
| `au_vol_p6` | `tr_mono_1` | volume breakpoint at 48000, +6 dB |
| `au_vol_far` | `tr_mono_1` | volume breakpoint at 300000000, -6 dB (field width) |
| `au_vol_ticks` | `tr_timebase_ticks` | tick-based TRK_A: volume breakpoint at bar 3, -6 dB |
| `au_pan_1pt` | `tr_mono_1` | pan breakpoint at 48000, <100 |
| `au_pan_st` | `mx_pan_st` | TRK_ST right pan breakpoint at about 96000, 50> |
| `au_mute_1pt` | `tr_mono_1` | mute automation from 48000 |
| `au_send` | `mx_send_a` | AUX_A volume breakpoint at 96000, -20 dB; a new TRK_A with a send to AUX_A and a send level breakpoint at 96000, -12 dB |
| `au_send_mute` | `mx_send_a` | send A mute breakpoint at about 96000 |
| `au_plugin` | `pl_eq3` | automate the EQ3 input gain: one breakpoint at about 96000, about -6 dB |
| `au_plugin_vals` | `au_plugin` | EQ3 low band frequency: breakpoints at its minimum (20 Hz) and maximum (500 Hz) |
| `au_plugin_freq` | `pl_eq3` | EQ3 mid band frequency: breakpoints at 125 Hz and 1000 Hz |
| `au_mode` | `tr_mono_3` | automation modes off, latch, touch, touch/latch, write, read + trim, read on seven tracks |
| `au_trim` | `au_vol_1pt` | read + trim mode, volume trim breakpoint at about 96000, -3 dB |
| `mx_pan_51_auto` | `mx_pan_51_5` | track 5 front divergence breakpoint at about 96000, about 50 %; panning modes changed on tracks 1-3 |
| `mx_pan_712_snap` | `mx_pan_712_yel` | track 1 speaker snap automation: off at 48000, on at 96000 |

## 11 MIDI

| session | parent | change |
|---|---|---|
| `md_clip` | `tr_midi_1` | empty MIDI clip from bar 1 to bar 2 on MID_A |
| `md_1note` | `md_clip` | one note C3, velocity 100, bar 1 beat 2, a quarter note |
| `md_note_pitch` | `md_1note` | pitch C3 -> D3 |
| `md_note_vel` | `md_1note` | velocity 100 -> 64 |
| `md_note_len` | `md_1note` | length 1/4 -> 1/8 |
| `md_2notes` | `md_1note` | add E3, velocity 80, an eighth note at bar 3 beat 1 |
| `md_cc` | `md_1note` | CC1 events: 32 at 1\|2\|000, 96 at 1\|4\|000 |
| `md_pitchbend` | `md_1note` | pitch bend +8191 at 1\|3\|000 |
| `md_program` | `md_1note` | program change 10 at 1\|1 |
| `md_program.mid` | `md_program` | not a session: File > Export > MIDI of md_program (it writes program byte 10, as stored) |
| `md_program_bank` | `md_1note` | program change 127 at 1\|1 (Pro Tools offers no bank) |
| `md_route` | `in_plugin` | add MID_A, output -> channel 1-1 (no instrument to route to) |
| `md_rtp` | `md_1note` | Real-Time Properties: transpose +12, duration + an eighth note |
| `md_rtp_transpose` | `md_1note` | Real-Time Properties: transpose +5 only |
| `md_rtp_dur` | `md_1note` | Real-Time Properties: duration + a sixteenth note only |
| `md_rtp_write` | `md_rtp` | Edit > Consolidate Clip (bakes the properties into the notes) |

## 12 Markers

| session | parent | change |
|---|---|---|
| `mk_1` | `base` | marker MRK_A at 48000 |
| `mk_2` | `mk_1` | add a marker MRK_BBB at 96000 |
| `mk_range` | `base` | selection memory location RNG_A 48000-96000 |
| `mk_far` | `mk_1` | move MRK_A to 300941312 (field width) |
| `mk_bbt` | `mk_1` | MRK_A reference Absolute -> Bar\|Beat |
| `mk_color` | `mk_1` | MRK_A colour Ctrl+1 (purple) |
| `mk_comment` | `mk_1` | MRK_A comment CMT_ZZZ |
| `mk_ruler2` | `mk_1` | move MRK_A to the second marker ruler |
| `mk_zoom` | `mk_1` | MRK_A general properties: Zoom Settings only |
| `mk_trackvis` | `mk_1` | MRK_A general properties: Track Visibility only |
| `mk_none` | `base` | memory location MEM_N without a time (stores zoom) |
| `mk_track` | `tr_mono_1` | track marker at 48000 on TRK_A (keeps the default name Location 1: MRK_T was not applied) |
| `mk_track_b` | `tr_mono_2` | track marker MRK_T at 860160 on TRK_BBB |
| `mk_track_b_reorder` | `mk_track_b` | drag TRK_BBB above TRK_A |
| `tr_marker_target` | `tr_mono_2` | marker target moved from TRK_BBB to the marker ruler |

## 13 Video

| session | parent | change |
|---|---|---|
| `vd_track_b` | `base` | video track VID_A, `VID_SRC.mp4` (720p60) at frame 5857 |
| `vd_syncoffset` | `base` | video sync offset 40 quarter frames and 21 ms |
| `vd_engine_off` | `base` | after a restart of Pro Tools: add one marker |

## B Not session data

| session | parent | change |
|---|---|---|
| `ui_scroll` | `tr_mono_1` | scroll the edit window (the cursor may have moved) |
| `ui_zoom` | `tr_mono_1` | zoom in a few steps |
| `ui_select` | `tr_mono_1` | timeline selection 48000-96000 on TRK_A |
| `ui_window` | `tr_mono_1` | move and resize the Mix window |
| `ui_window2` | `ui_window` | move and resize the Edit window |
| `ui_trackselect` | `tr_mono_1` | click the TRK_A name (it may have been selected already) |

## F Worked example

| session | parent | change |
|---|---|---|
| `EXAMPLE/EXAMPLE` |  | new empty session (worked example base) |
| `EXAMPLE/ex_minimal` | `EXAMPLE/EXAMPLE` | one mono track, SRC_ÄÖü.wav imported, start trimmed by 0.1 s, placed at 1 s, a marker at the clip start, fader -6.0 dB; edit mode Grid, counter Min:Sec |
