# Appendix A - Test vectors

Every set of the corpus with its parent and the one change between them. `how`: **script** = made by a
Remote Script snippet through the Live API, **manual** = made by hand from written steps, **probe** = a set
played and recorded: `cc_*` into a virtual MIDI port (9.4), `pv_*` as audio inside Live (chapter 0). Most `pv_*`
sets were written by hand from their parent (envelope, loop or fade values put into the XML), then opened,
played and saved by Live. A note "not stored" means the change left the file identical; "not possible" means
Live refused the change; "user:" quotes the note left in a manual set's info text.

All sets descend from `base` (one audio track, no returns, 8 scenes, 120 BPM, 4/4), made from Live 11.3.43's
default template. The audio probes are in a second project folder, `probe Project/`, rooted in `pr_seed` (a copy
of `base`) with the test files `pr_ramp.wav`, `pr_left.wav`, `pr_right.wav` and `pr_mono.wav`. The source of
this table is `cases.csv` in the lab.

Where the files are, in [`data/`](../data/README.md):
- every other set (388, `base` included), scrubbed, in `data/sessions/base Project/`;
- `au_xfade_b`, `au_fade_curve_2`, `au_fade_unw` in `data/sessions/probe Project/`; their test files are not
  shipped but written byte for byte by `make_signals.py` there;
- the `pv_*` probes: not published as sets, their recordings as `data/probes/<set>.csv`;
- the `pr_*` probe parents: not published (described here as the parents of the probes);
- sets marked **not stored** / **not possible**: no file.

## Chapter 1

| set | parent | how | change |
|---|---|---|---|
| t_smoke | base | script | workflow test: tempo 120 -> 123 and rename the audio track |
| so_reset_cc | base | script | Options > MIDI Envelope Auto-Reset toggled (stored in the set or an app preference?) |
| so_reset_cc_back | base | script | Options > MIDI Envelope Auto-Reset toggled again (restores the preference if it is one) |
| so_chase | base | script | Options > Chase MIDI Notes toggled (stored in the set or an app preference?) (**not stored**) |
| so_chase_back | base | script | Options > Chase MIDI Notes toggled again (restores the preference if it is one) (**not stored**) |
| so_delay_comp | base | script | Options > Delay Compensation toggled (stored in the set or an app preference?) |
| so_delay_comp_back | base | script | Options > Delay Compensation toggled again (restores the preference if it is one) |
| so_reduced_latency | base | script | Options > Reduced Latency When Monitoring toggled (stored in the set or an app preference?) |
| so_reduced_latency_back | base | script | Options > Reduced Latency When Monitoring toggled again (restores the preference if it is one) |

## Chapter 2

| set | parent | how | change |
|---|---|---|---|
| md_palette | md_clip | script | colour palette: every color_index 0..69 set on the clip and on track 2, RGB read back (ends at 69) |
| dv_midi_map | dv_eq8 | manual | MIDI mapping: CC 20 on channel 3 from loopMIDI mapped to EQ Eight '1 Gain A' |

## Chapter 4

| set | parent | how | change |
|---|---|---|---|
| so_tempo_frac | base | script | tempo 120 -> 95.5 |
| so_sig | base | script | time signature 4/4 -> 7/8 |
| so_loop | base | script | arrangement loop on, start 4, length 12 beats |
| so_groove | base | script | global groove amount 1.0 -> 0.5 |
| so_swing | base | script | swing amount 0 -> 0.25 (**not stored**) |
| so_scale | base | script | scale C Major -> A Minor |
| so_metro | base | script | metronome on (**not stored**) |
| so_ctq | base | script | global launch quantisation 4 -> 7 |
| so_mrq | base | script | MIDI record quantisation 0 -> 5 |
| so_overdub | base | script | arrangement MIDI overdub on |
| so_sig_68 | base | script | time signature 6/8 (formula check) |
| so_sig_516 | base | script | time signature 5/16 (formula check) |
| so_sig_32 | base | script | time signature 3/2 (formula check) |
| so_tempo_sig | base | script | tempo then signature: which event Ids get used |
| so_sig_128 | base | script | time signature 12/8 (formula: expect 308) |
| so_sig_9916 | base | script | time signature 99/16 (formula: expect 494) |
| so_sig_11 | base | script | time signature 1/1 (formula: expect 0) |
| gv_groove | md_clip | manual | groove assigned to a MIDI clip (groove pool entry) |
| pv_tempo_up | pr_warp | probe | tempo automation 120 (beat 4) -> 180 (beat 12), warped Re-Pitch clip: tempo ramp in beats or time |
| pv_tempo_down | pr_warp | probe | tempo automation 120 (beat 4) -> 60 (beat 12), warped clip |
| pv_tempo_curve | pr_warp | probe | tempo 120 -> 180 (beats 4..12), segment curved (at_curve control points) |
| pv_tempo_unw | pr_base | probe | tempo 120 -> 180 (beats 4..12) under an unwarped clip |
| pv_tempo_step | pr_warp | probe | tempo jump 120 -> 90 at beat 8 (two events at the same time) |
| at_tempo_rec | base | script | tempo automation recorded: 130 at ~4, 140 at ~8 (API change while recording) |
| so_solo_in_place | base | script | Options > Solo in Place toggled (stored in the set or an app preference?) |
| so_solo_in_place_back | base | script | Options > Solo in Place toggled again (restores the preference if it is one) |
| so_ctq_0 | base | script | global launch quantisation 4 -> 0 |
| so_ctq_13 | base | script | global launch quantisation 4 -> 13 |
| so_mrq_8 | base | script | MIDI record quantisation 0 -> 8 |
| at_sig_menu | base | script | Create > Add Time Signature Change with the playhead at beat 8 (where does it land?) |
| at_sig_change_b | base | manual | time signature 3/4 at bar 3, back to 4/4 at bar 6 (typed positions) (user: 3/4 at bar 3, 4/4 at bar 6) |

## Chapter 5

| set | parent | how | change |
|---|---|---|---|
| tr_audio | base | script | second audio track at the end |
| tr_midi | base | script | MIDI track at the end (index 1); parent of md_* |
| tr_return | base | script | first return track (A); parent of the send/return cases |
| tr_dup | base | script | duplicate the audio track (ID remapping) |
| tr_color | base | script | track colour index 17 -> 5 |
| tr_mute | base | script | track mute on |
| tr_solo | base | script | track solo on |
| tr_arm | base | script | track record arm on |
| tr_monitor_in | base | script | monitoring Off (2) -> In (0) |
| tr_monitor_auto | base | script | monitoring Off (2) -> Auto (1) |
| tr_off | base | script | track activator off (track deactivated) |
| tr_delay | base | manual | track delay 10 ms |
| gr_group | tr_audio | manual | group of the two audio tracks |
| gr_fold | gr_group | manual | group folded |
| tr_delete | tr_audio | script | delete track 1 (do the others keep their Ids?) |
| tr_return2 | tr_return | script | second return track (B) |
| tr_del_return | mx_send | script | delete return A again (sends removed?) |
| gr_nested | gr_group | manual | group track grouped again (Edit > Group on the selected group track): nested groups |
| tr_delay_smp | base | manual | track delay in samples: 100 samples |
| tr_delay_neg | base | manual | negative track delay: -10 ms |

## Chapter 6

| set | parent | how | change |
|---|---|---|---|
| md_clip | tr_midi | script | 1-bar session clip in slot 1: C3 (60) 0/1 vel 100; E3 (64) 1/0.5 vel 64, prob 0.5, vel dev 10, release 30 |
| md_note_mute | md_clip | script | mute the E3 (64) note |
| md_clip_loop | md_clip | script | clip loop 0.5..3 |
| md_clip_markers | md_clip | script | loop off, start marker 1, end marker 3 |
| md_clip_launch | md_clip | script | launch mode Gate, quantisation 8, legato, velocity amount 0.5 |
| md_clip_mute | md_clip | script | clip deactivated |
| md_clip_color | md_clip | script | clip colour 3 |
| md_clip_sig | md_clip | script | clip signature 3/4 |
| au_gain | fz_flatten | script | audio clip gain LOM 0.4 (0 dB?) -> 0.5 |
| au_pitch | fz_flatten | script | audio clip transpose +3 st, detune +20 ct |
| au_warp_mode | fz_flatten | script | audio clip warp mode -> 4 (Complex) |
| au_warp_off | fz_flatten | script | audio clip warp off |
| au_name | fz_flatten | script | audio clip renamed + colour 7 |
| au_fade_in | fz_flatten | manual | fade in ~1 beat |
| au_fade_out | fz_flatten | manual | fade out ~1 beat |
| au_fade_curve | au_fade_in | manual | fade-in curve changed |
| au_xfade | au_split | manual | crossfade over the split |
| au_reverse | fz_flatten | manual | reverse (re-renders a _R.wav file) |
| au_warp_marker | fz_flatten | manual | one user warp marker moved |
| sa_clip | base | script | session audio clip in slot 1 from the Core Library (sample outside the project; track auto-renamed) |
| sa_two | sa_clip | script | same sample again in slot 2 (shared SampleRef?) |
| sa_env | sa_clip | script | clip envelope: track volume step 0.3 at beat 1..2 |
| sa_env2 | sa_clip | script | clip envelope: pan, three steps (event Id order) |
| sa_env_clear | sa_env | script | clip envelope removed again (compare with sa_clip) |
| ce_midi_vol | md_clip | script | MIDI clip envelope: track volume step |
| ce_dev | dv_operator | script | MIDI clip envelope on an Operator parameter (Filter Freq) |
| ce_arr | op_arr | manual | clip envelope inside an arrangement MIDI clip (the API refuses: session clips only) |
| md_start_marker | md_clip | script | start marker 2 with loop 0..4 (StartRelative = start - loop start?) |
| md_loop_start1 | md_clip | script | loop start 1 only |
| md_dup_loop | md_clip | script | duplicate loop (4 -> 8 beats, notes copied: NoteIds) |
| ce_cc | md_clip | manual | MIDI CC clip envelopes: pitch bend + mod wheel |
| ext_sample | base | manual | sample from a folder outside the project and the library |
| wp_params | sa_clip | manual | per-mode warp parameters (the API setters are Simpler-only: on clips they are silent no-ops) |
| wp_tones | sa_clip | script | Tones (only the mode took effect: the parameter setters are Simpler-only, silent no-ops on clips) |
| wp_texture | sa_clip | script | Texture (only the mode took effect: the parameter setters are Simpler-only, silent no-ops on clips) |
| wp_repitch | sa_clip | script | Re-Pitch |
| wp_complex | sa_clip | script | Complex |
| wp_complexpro | sa_clip | script | Complex Pro (only the mode took effect: the parameter setters are Simpler-only, silent no-ops on clips) |
| wp_ram | sa_clip | script | RAM mode on |
| wp_double | sa_clip | manual | Warp x2 (double tempo) (Sample box button; the API has these for Simpler only) |
| wp_half | sa_clip | manual | Warp :2 (half tempo) (Sample box button; the API has these for Simpler only) |
| wp_markers | sa_clip | manual | two added warp markers, one moved (stretch between them) |
| wp_seg_bpm | sa_clip | manual | segment BPM 90 -> 100 |
| wp_hiq_fade | sa_clip | manual | HiQ off, clip Fade off |
| mp_pitch | md_clip | manual | MPE: per-note pitch bend ramp on C3 (60) |
| mp_slide | md_clip | manual | MPE: per-note slide ramp on C3 (60) |
| mp_press | md_clip | manual | MPE: per-note pressure ramp on E3 (64) |
| pr_base | pr_seed | script | probe parent: pr_ramp.wav (L 0.5, R ramp) unwarped in the Arrangement at beat 0, 16 beats |
| pr_warp | pr_base | script | probe parent: the pr_base clip warped, Re-Pitch (resampling keeps the ramp exact) |
| pr_sess | pr_seed | script | probe parent: pr_ramp.wav as a Session clip (slot 1), warped Re-Pitch, loop 0..16 on |
| pr_fades | pr_seed | script | probe parent: six unwarped 4-beat clips of pr_ramp at beats 4, 12, 20, 28, 36, 44 (fade probes) |
| pr_fades_w | pr_fades | script | probe parent: the six pr_fades clips warped Re-Pitch |
| pr_xf | pr_seed | script | probe parent: pr_left.wav at beats 0..8 and pr_right.wav at 8..16 on one track, unwarped (crossfade cases) |
| pr_mono | pr_seed | script | probe parent: pr_mono.wav (mono, 0.5) unwarped in the Arrangement at beat 0, 16 beats (pan law, mono source) |
| pv_ref | pr_base | probe | reference recording, no automation (alignment, unity gain) |
| pv_loop_a | pr_warp | probe | arrangement clip loop 2..6 on, start marker 2, clip 16 beats long (loops 4x): the mod rule |
| pv_loop_b | pr_warp | probe | loop 4..8, start marker 6 (StartRelative 2) |
| pv_loop_c | pr_warp | probe | loop 4..8, start marker 2 (StartRelative -2, before the loop) |
| pv_loop_d | pr_warp | probe | clip moved to beat 4 (CurrentStart 4, CurrentEnd 18), loop 0..4, start marker 1 |
| pv_fades | pr_fades | probe | fades on unwarped clips at tempo 90 (units beats or seconds?): length 1 in/out, slope +-0.9, skew +-0.5 |
| pv_fades_w | pr_fades_w | probe | as pv_fades on warped clips |
| pv_xf_ref | pr_xf | probe | two adjacent clips without crossfade (left/right signals): the reference for au_xfade_b |
| md_launch_all | md_clip | script | clips in slots 2..15 with launch quantisation 0..13 and launch mode i % 4 |
| md_arr_loop2 | md_arr | manual | arrangement MIDI clip with its loop on, stretched to three loop lengths |
| au_xfade_b | pr_xf | manual | crossfade with an asymmetric selection: 2.3 (beat 6) to 3.2 (beat 9) around the cut at beat 8 (user: selected 2.3..3.2 but the fade was created from bar 3 onwards (not enough overlap?)) |
| au_fade_curve_2 | pr_base | manual | extreme fade curves: fade-in 1 bar curved fully up, fade-out 1 bar curved fully down |
| au_fade_unw | pr_base | manual | fade-in on an unwarped clip dragged to 1 bar (what Live writes as FadeInLength) (user: fades don't snap to the grid) |
| md_follow | md_clip | manual | clip follow action: Next after 2 bars, chance A 70 / B 30, B = Stop |
| pv_xfade_b | au_xfade_b | probe | the crossfade of au_xfade_b (L = left clip gain, R = right clip gain) |
| pv_fade_curve_2 | au_fade_curve_2 | probe | the extreme fade curves of au_fade_curve_2 |
| pv_fade_unw | au_fade_unw | probe | the dragged fade-in of au_fade_unw (unwarped clip) |

## Chapter 7

| set | parent | how | change |
|---|---|---|---|
| mx_vol | base | script | track volume 0.85 (0 dB) -> 0.5 |
| mx_pan | base | script | track pan -> -0.5 (25L?) |
| mx_split | base | script | split stereo pan mode, L -0.25, R 0.75 |
| mx_xfade_a | base | script | crossfade assign none (1) -> A (0) |
| mx_master_vol | base | script | master volume -> 0.5 |
| mx_cue_vol | base | script | master cue (preview) volume -> 0.5 |
| mx_crossfader | base | script | master crossfader -> 0.5 |
| mx_send | tr_return | script | send A on the audio track -> 0.5 |
| mx_return_vol | tr_return | script | return A volume 0.5, pan 0.5 |
| rt_out_sends | base | script | audio track output Master -> Sends Only |
| rt_out_ext | base | script | audio track output -> Ext. Out (default channel) |
| rt_out_return | tr_return | script | audio track output -> return A (**not possible**) |
| rt_out_track | tr_audio | script | track 2 output -> track 1 |
| rt_in_none | base | script | audio track input -> No Input |
| rt_in_ch | base | script | audio track input -> Ext. In channel 1 (mono) |
| rt_in_resample | base | script | audio track input -> Resampling |
| mx_send_pre | tr_return | manual | return A sends switched to Pre |
| pv_vol_down | pr_base | probe | volume automation 0 dB (beat 2) -> -30 dB (beat 10), linear: interpolation domain |
| pv_vol_up | pr_base | probe | volume automation -30 dB (beat 2) -> 0 dB (beat 10) |
| pv_vol_zero | pr_base | probe | volume automation 0 dB (beat 2) -> -inf (value 0, beat 10) |
| pv_pan | pr_base | probe | pan automation -1 (beat 2) -> +1 (beat 10), stereo source: pan law |
| pv_pan_mono | pr_mono | probe | pan automation -1 -> +1 (beats 2..10), mono source: pan law |
| rt_midi_out_port | tr_midi | script | MIDI track output -> loopMIDI Port, channel 2 |
| rt_midi_in_port | tr_midi | script | MIDI track input <- UC Midi Port 1, channel 3 (loopMIDI as input offers only All Channels here) |
| rt_midi_in_kbd | tr_midi | script | MIDI track input <- Computer Keyboard |
| rt_midi_track | tr_midi | script | second MIDI track; track 2 output -> track 3 (MIDI to another track) |
| rt_midi_in_track | tr_midi | script | second MIDI track; track 3 input <- track 2 (post FX) |
| mx_return_send | tr_return2 | script | return A sends to return B (return-to-return send) |

## Chapter 8

| set | parent | how | change |
|---|---|---|---|
| sc_name | base | script | scene 1 named Intro |
| sc_tempo | base | script | scene 2 tempo 140 |
| sc_color | base | script | scene 3 colour 10 |
| sc_create | base | script | 9th scene at the end |
| sc_delete | base | script | delete the 8th scene |
| sc_dup | base | script | duplicate scene 1 |
| md_arr | md_clip | script | copy the clip to the arrangement at beat 8 |
| md_dup_slot | md_clip | script | duplicate clip slot 1 into slot 2 |
| op_arr | dv_operator | script | Operator track: 1-bar arrangement clip at 0 (C2, G2, C3 = 48, 55, 60), session clip removed, disarmed; parent of the fz_ chain |
| fz_freeze | op_arr | script | freeze the Operator track (Edit > Freeze Track via menu message) |
| fz_flatten | fz_freeze | script | flatten the frozen track -> audio track with the rendered clip |
| tl_lane | fz_flatten | script | take lane on the flattened track (Create > Insert Take Lane) |
| au_split | fz_flatten | manual | split the clip at beat 3 (2 beats) |
| au_move | fz_flatten | manual | clip moved from beat 0 to beat 8 |
| sa_arr | sa_clip | script | session audio clip copied to the arrangement at beat 4 |
| tl_comp | tl_lane | manual | comping: one take, a range copied to the main lane |
| tk_edit_again | md_clip_color | script | TakeId: second edit of a clip that already has TakeId 0 |
| tk_new_dup | tr_midi | script | TakeId: create + copy to arrangement in one run (op_arr without notes/name/delete) |
| tk_new_dup_del | tr_midi | script | TakeId: like tk_new_dup, session clip deleted (as op_arr) |
| tk_new_edit | tr_midi | script | TakeId: create, then rename in a later call of the same run |
| tk_dup_arr2 | md_arr | script | TakeId: second arrangement copy of a clip (counter 0) |
| tk_rec_midi | tr_midi | script | TakeId: session MIDI recording, 1 bar, no input (counter 0 -> ?) |
| tk_rec_midi2 | tk_rec_midi | script | TakeId: second session MIDI recording into slot 2 |
| tk_rec_arr | tr_midi | script | TakeId: arrangement MIDI recording, ~1 bar, no input |
| tk_rec_audio | base | script | TakeId: session audio recording, 1 bar (input silence; counter 1 -> ?) |
| sc_playing | md_clip | script | Session clip playing at save time (SavedPlayingSlot / Offset) |
| sc_stopped | md_clip | script | Session clip launched, then stopped (transport stopped) before saving |
| sc_back_arr | md_arr | script | Session clip launched over the Arrangement (Back to Arrangement lights), transport stopped |
| sc_back_arr_play | md_arr | script | as sc_back_arr, saved while the clip still plays |
| fz_session | op_arr | script | frozen track with a Session clip (Operator, slot 1) |
| tk_rec_arr2 | tk_rec_arr | script | second arrangement MIDI recording over the first (takes / take lanes) |
| sc_sig | tr_midi | script | scene 1 time signature 3/4 |
| sc_sig_tempo | tr_midi | script | scene 2 time signature 7/8 and tempo 100 |

## Chapter 9

| set | parent | how | change |
|---|---|---|---|
| at_vol | base | manual | volume automation: 2 breakpoints |
| at_curve | at_vol | manual | curved automation segment |
| at_dev | dv_eq8 | manual | device parameter automation: one breakpoint |
| at_tempo | base | manual | tempo automation 120 -> 140 from bar 3 to bar 5 |
| at_sig_change | base | manual | time signature change to 3/4 at bar 5 |
| lk_lock | tr_midi | script | Options > Lock Envelopes on (**not stored**) |
| lk_locked | op_arr | manual | clip moved with Lock Envelopes ON: does the automation stay, does any LockEnvelope change? |
| lk_free | op_arr | manual | control for lk_locked: same edit with Lock Envelopes OFF |
| cc_smoke | md_clip | probe | crafted clip envelope played into a virtual MIDI port (method check) |
| cc_sweep | md_clip | probe | crafted envelopes on every `ControllerTargets` slot: which ones send which CC |
| cc_bank | md_clip | probe | bank 5 / 7, program 12: order and values sent at launch |
| cc_mpe | mp_pitch | probe | note expressions played to a MIDI port: not sent |
| cc_mpe2 | mp_pitch | probe | as cc_mpe with MPE enabled on the port: still not sent |
| pv_vol_curve_a | pr_base | probe | as pv_vol_down, segment curved with the control points Live wrote in at_curve |
| pv_vol_curve_b | pr_base | probe | as pv_vol_curve_a with the control points mirrored (x <-> y) |
| pv_vol_curve_up | pr_base | probe | as pv_vol_up, segment curved (at_curve control points) |
| pv_ce_sess | pr_sess | probe | Session clip envelope on track volume 0 dB (clip beat 2) -> -30 dB (beat 6), clip launched |
| pv_ce_sess_at | pr_sess | probe | as pv_ce_sess plus arrangement volume automation constant 0.5: which wins / how they combine |
| pv_ce_sess_fader | pr_sess | probe | as pv_ce_sess with the volume fader (Manual) at 0.5 |
| pv_ce_arr | pr_warp | probe | arrangement clip envelope on the volume ModulationTarget, value 0 (clip beat 2) -> 1 (beat 10): range and meaning |
| pv_ce_arr_at | pr_warp | probe | as pv_ce_arr plus arrangement volume automation constant 0.5 |
| pv_ce_arr_fader | pr_warp | probe | as pv_ce_arr with the volume fader (Manual) at 0.5 |
| pv_ce_arr_pan | pr_warp | probe | arrangement clip envelope on the pan ModulationTarget, 0 -> 1 over clip beats 2..10 |
| at_mute | base | script | track on/off automation (BoolEvent), recorded: off at ~4, on at ~8 (API change while recording) |
| at_dev_on | dv_eq8 | script | device on/off automation (EQ Eight), recorded: off at ~4, on at ~8 |
| at_send_rec | tr_return | script | send A automation recorded: 0.5 at ~4, 0.2 at ~8 |
| at_cc | tr_midi | manual | arrangement automation of a MIDI controller on a MIDI track (ControllerTargets), if Live offers it (user: Live offers only Mixer in the automation chooser (no MIDI Ctrl)) |
| lk_locked_b | op_arr | manual | redo of lk_locked: automation points at bars 1 and 2, clip moved to bar 3, Lock Envelopes ON |
| pv_ce_arr_neg | pr_warp | probe | arrangement volume ModulationTarget clip envelope -1 -> 0 (is the range -1..1?) |
| pv_ce_arr_pan_neg | pr_warp | probe | arrangement pan ModulationTarget clip envelope -1 -> 0 |

## Chapter 10

| set | parent | how | change |
|---|---|---|---|
| dv_eq8 | base | script | EQ Eight on the audio track |
| dv_eq8_off | dv_eq8 | script | EQ Eight device off |
| dv_eq8_gain | dv_eq8 | script | EQ Eight band 1 gain -> 6.0 |
| dv_eq8_name | dv_eq8 | script | rename the EQ Eight device |
| dv_two | dv_eq8 | script | second device (Utility) after EQ Eight |
| dv_master_eq | base | script | EQ Eight on the master track |
| dv_operator | tr_midi | script | Operator on the MIDI track |
| rk_audio | base | script | empty Audio Effect Rack |
| rk_macro | rk_audio | script | rack Macro 1 -> 64 |
| rk_add_macro | rk_audio | script | one more visible macro (8 -> 10?) |
| rk_variation | rk_macro | script | macro variation stored |
| rk_instr | tr_midi | script | first Instrument Rack preset from Core Library > Bass (chains, devices, macro mappings) |
| rk_chain | rk_instr | script | rack chain 1: volume 0.5, pan -0.5, renamed |
| rk_drum | tr_midi | script | 808 Core Kit (Drum Rack with Simpler pads) |
| rk_drum_empty | tr_midi | script | empty Drum Rack |
| rk_pad | rk_drum | script | drum pads: first pad muted, second choke group 1, third out note 72 |
| rk_copy_pad | rk_drum | script | copy the first pad to the next empty one |
| sd_comp | tr_audio | script | Compressor on track 2 |
| sd_route | sd_comp | script | sidechain on, fed from track 1 (default channel) |
| sd_route_pre | sd_route | script | sidechain channel -> Pre FX |
| sm_load | tr_midi | script | sample on a MIDI track -> Simpler |
| sm_slice | sm_load | script | Simpler playback mode Slice |
| sm_warp | sm_load | script | Simpler sample warped, Complex |
| dv_move | dv_two | script | move Utility before EQ Eight (device list Ids) |
| dv_delete | dv_two | script | delete EQ Eight, Utility stays |
| pl_proq | base | script | FabFilter Pro-Q 3 (VST3) on the audio track |
| pl_proq_param | pl_proq | manual | Pro-Q 3: one band added in its own GUI (only the state blob can change: Live lists no parameters) |
| pl_proq_off | pl_proq | script | Pro-Q 3 device off |
| pl_rx | base | script | iZotope RX 11 De-click (VST3, second vendor) on the audio track |
| pl_rx_param | pl_rx | script | RX 11 De-click: first exposed plugin parameter -> 75% (ParameterList vs blob) |
| rk_group | dv_two | manual | two devices grouped into an Audio Effect Rack |
| rk_map | rk_group | manual | macro 1 mapped to EQ Eight band 1 gain, plus a stored variation (an unmapped rack stores none: rk_variation) |
| sd_route_post_mixer | sd_route | script | sidechain channel -> Post Mixer |
| sd_gain | sd_route | script | sidechain gain and dry/wet changed (Compressor S/C parameters) |
| rk_chain_solo | rk_instr | script | instrument rack chain 1 soloed |
| rk_chain_sel | rk_instr | script | rack Chain Selector parameter -> 64 |
| rk_macro_0 | rk_map | script | macro 1 (mapped to EQ Eight gain) at 0: mapping function |
| rk_macro_127 | rk_map | script | macro 1 at 127 |
| rk_macro_32 | rk_map | script | macro 1 at 32 |
| sm_region | sm_load | script | Simpler sample start / end moved (25 %, 75 %) |
| sm_slice_pts | sm_slice | script | Simpler slicing by Manual, one slice inserted at 40 % |
| pl_missing | pl_proq | script | Pro-Q 3 with its VST3 Uid and name changed in the XML: what Live writes for a missing plugin |
| m4l_max_audio | base | script | Max for Live: empty 'Max Audio Effect' on the audio track |
| m4l_max_midi | tr_midi | script | Max for Live: empty 'Max MIDI Effect' on the MIDI track |
| rk_return | rk_drum | manual | Drum Rack return chain (Reverb) with pad C1's send at about 50 % |
| rk_zone_key | rk_instr | manual | rack chain 1 key zone limited to C1..B1 |
| rk_zone_vel | rk_instr | manual | rack chain 1 velocity zone 64..127 with a fade at the bottom (user: the fade bar only moves inside the zone: fade at about 80) |
| rk_chain_select | rk_instr | manual | rack chain 1 chain-select zone 0..63 |
| rk_map_range | rk_map | manual | macro 1 mapping range changed to min 20 % / max 80 % (user: min/max are shown in dB: set to -10 -> 10 dB) |
| rk_range_0 | rk_map_range | script | macro 1 at 0 with the mapping range -10..10 dB (rk_map_range) |
| rk_range_32 | rk_map_range | script | macro 1 at 32 with the mapping range -10..10 dB (rk_map_range) |
| rk_range_64 | rk_map_range | script | macro 1 at 64 with the mapping range -10..10 dB (rk_map_range) |
| rk_range_127 | rk_map_range | script | macro 1 at 127 with the mapping range -10..10 dB (rk_map_range) |

## Chapter 11

| set | parent | how | change |
|---|---|---|---|
| so_cue | base | script | locator at beat 8 (CuePoint.name is read-only in the Live 11 API). **Stored at beat 0**: within one script call the playhead had not moved yet; see so_cue2 |
| so_cue2 | base | script | two locators at 8 and 16.5 (default names, order/IDs); steps: the playhead moves only between calls, set_or_delete_cue toggles |
| so_cue_order | so_cue2 | script | third locator at beat 4, before the existing two (list order vs time) |
| so_cue_name | so_cue2 | manual | locator 1 renamed to 'Verse' (typed name) |
| so_cue_start | so_cue2 | manual | locator 1 set as song start |

## Appendix D

| set | parent | how | change |
|---|---|---|---|
| dv_all_beat_repeat | base | script | parameter sweep: Beat Repeat (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_delay | base | script | parameter sweep: Delay (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_echo | base | script | parameter sweep: Echo (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_filter_delay | base | script | parameter sweep: Filter Delay (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_grain_delay | base | script | parameter sweep: Grain Delay (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_looper | base | script | parameter sweep: Looper (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_spectral_time | base | script | parameter sweep: Spectral Time (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_amp | base | script | parameter sweep: Amp (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_cabinet | base | script | parameter sweep: Cabinet (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_drum_buss | base | script | parameter sweep: Drum Buss (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_dynamic_tube | base | script | parameter sweep: Dynamic Tube (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_erosion | base | script | parameter sweep: Erosion (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_overdrive | base | script | parameter sweep: Overdrive (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_pedal | base | script | parameter sweep: Pedal (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_redux | base | script | parameter sweep: Redux (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_saturator | base | script | parameter sweep: Saturator (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_vinyl_distortion | base | script | parameter sweep: Vinyl Distortion (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_compressor | base | script | parameter sweep: Compressor (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_gate | base | script | parameter sweep: Gate (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_glue_compressor | base | script | parameter sweep: Glue Compressor (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_limiter | base | script | parameter sweep: Limiter (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_multiband_dynamics | base | script | parameter sweep: Multiband Dynamics (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_auto_filter | base | script | parameter sweep: Auto Filter (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_channel_eq | base | script | parameter sweep: Channel EQ (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_eq_eight | base | script | parameter sweep: EQ Eight (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_eq_three | base | script | parameter sweep: EQ Three (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_envelope_follower | base | script | parameter sweep: Envelope Follower (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_lfo | base | script | parameter sweep: LFO (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_shaper | base | script | parameter sweep: Shaper (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_auto_pan | base | script | parameter sweep: Auto Pan (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_chorus_ensemble | base | script | parameter sweep: Chorus-Ensemble (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_phaser_flanger | base | script | parameter sweep: Phaser-Flanger (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_shifter | base | script | parameter sweep: Shifter (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_corpus | base | script | parameter sweep: Corpus (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_hybrid_reverb | base | script | parameter sweep: Hybrid Reverb (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_resonators | base | script | parameter sweep: Resonators (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_reverb | base | script | parameter sweep: Reverb (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_spectral_resonator | base | script | parameter sweep: Spectral Resonator (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_vocoder | base | script | parameter sweep: Vocoder (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_align_delay | base | script | parameter sweep: Align Delay (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_external_audio_effect | base | script | parameter sweep: External Audio Effect (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_spectrum | base | script | parameter sweep: Spectrum (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_tuner | base | script | parameter sweep: Tuner (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_utility | base | script | parameter sweep: Utility (audio_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_analog | tr_midi | script | parameter sweep: Analog (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_collision | tr_midi | script | parameter sweep: Collision (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_drift | tr_midi | script | parameter sweep: Drift (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_electric | tr_midi | script | parameter sweep: Electric (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_external_instrument | tr_midi | script | parameter sweep: External Instrument (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_impulse | tr_midi | script | parameter sweep: Impulse (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_operator | tr_midi | script | parameter sweep: Operator (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_sampler | tr_midi | script | parameter sweep: Sampler (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_simpler | tr_midi | script | parameter sweep: Simpler (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_tension | tr_midi | script | parameter sweep: Tension (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_wavetable | tr_midi | script | parameter sweep: Wavetable (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_ds_clang | tr_midi | script | parameter sweep: DS Clang (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_ds_clap | tr_midi | script | parameter sweep: DS Clap (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_ds_cymbal | tr_midi | script | parameter sweep: DS Cymbal (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_ds_fm | tr_midi | script | parameter sweep: DS FM (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_ds_hh | tr_midi | script | parameter sweep: DS HH (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_ds_kick | tr_midi | script | parameter sweep: DS Kick (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_ds_sampler | tr_midi | script | parameter sweep: DS Sampler (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_ds_snare | tr_midi | script | parameter sweep: DS Snare (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_ds_tom | tr_midi | script | parameter sweep: DS Tom (instruments), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_midi_arpeggiator | tr_midi | script | parameter sweep: Arpeggiator (midi_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_midi_chord | tr_midi | script | parameter sweep: Chord (midi_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_midi_envelope_midi | tr_midi | script | parameter sweep: Envelope MIDI (midi_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_midi_expression_control | tr_midi | script | parameter sweep: Expression Control (midi_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_midi_midi_monitor | tr_midi | script | parameter sweep: MIDI Monitor (midi_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_midi_mpe_control | tr_midi | script | parameter sweep: MPE Control (midi_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_midi_note_echo | tr_midi | script | parameter sweep: Note Echo (midi_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_midi_note_length | tr_midi | script | parameter sweep: Note Length (midi_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_midi_pitch | tr_midi | script | parameter sweep: Pitch (midi_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_midi_random | tr_midi | script | parameter sweep: Random (midi_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_midi_scale | tr_midi | script | parameter sweep: Scale (midi_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_midi_shaper_midi | tr_midi | script | parameter sweep: Shaper MIDI (midi_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_all_midi_velocity | tr_midi | script | parameter sweep: Velocity (midi_effects), every parameter moved, API names/ranges/display strings in out/results |
| dv_code_beat_repeat | base | script | parameter codes: Beat Repeat on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_delay | base | script | parameter codes: Delay on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_echo | base | script | parameter codes: Echo on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_filter_delay | base | script | parameter codes: Filter Delay on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_grain_delay | base | script | parameter codes: Grain Delay on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_looper | base | script | parameter codes: Looper on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_spectral_time | base | script | parameter codes: Spectral Time on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_amp | base | script | parameter codes: Amp on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_cabinet | base | script | parameter codes: Cabinet on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_drum_buss | base | script | parameter codes: Drum Buss on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_dynamic_tube | base | script | parameter codes: Dynamic Tube on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_erosion | base | script | parameter codes: Erosion on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_overdrive | base | script | parameter codes: Overdrive on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_pedal | base | script | parameter codes: Pedal on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_redux | base | script | parameter codes: Redux on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_saturator | base | script | parameter codes: Saturator on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_vinyl_distortion | base | script | parameter codes: Vinyl Distortion on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_compressor | base | script | parameter codes: Compressor on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_gate | base | script | parameter codes: Gate on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_glue_compressor | base | script | parameter codes: Glue Compressor on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_limiter | base | script | parameter codes: Limiter on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_multiband_dynamics | base | script | parameter codes: Multiband Dynamics on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_auto_filter | base | script | parameter codes: Auto Filter on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_channel_eq | base | script | parameter codes: Channel EQ on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_eq_eight | base | script | parameter codes: EQ Eight on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_eq_three | base | script | parameter codes: EQ Three on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_envelope_follower | base | script | parameter codes: Envelope Follower on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_lfo | base | script | parameter codes: LFO on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_shaper | base | script | parameter codes: Shaper on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_auto_pan | base | script | parameter codes: Auto Pan on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_chorus_ensemble | base | script | parameter codes: Chorus-Ensemble on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_phaser_flanger | base | script | parameter codes: Phaser-Flanger on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_shifter | base | script | parameter codes: Shifter on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_corpus | base | script | parameter codes: Corpus on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_hybrid_reverb | base | script | parameter codes: Hybrid Reverb on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_resonators | base | script | parameter codes: Resonators on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_reverb | base | script | parameter codes: Reverb on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_spectral_resonator | base | script | parameter codes: Spectral Resonator on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_vocoder | base | script | parameter codes: Vocoder on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_align_delay | base | script | parameter codes: Align Delay on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_external_audio_effect | base | script | parameter codes: External Audio Effect on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_spectrum | base | script | parameter codes: Spectrum on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_tuner | base | script | parameter codes: Tuner on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_utility | base | script | parameter codes: Utility on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_analog | tr_midi | script | parameter codes: Analog on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_collision | tr_midi | script | parameter codes: Collision on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_drift | tr_midi | script | parameter codes: Drift on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_electric | tr_midi | script | parameter codes: Electric on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_external_instrument | tr_midi | script | parameter codes: External Instrument on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_impulse | tr_midi | script | parameter codes: Impulse on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_operator | tr_midi | script | parameter codes: Operator on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_sampler | tr_midi | script | parameter codes: Sampler on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_simpler | tr_midi | script | parameter codes: Simpler on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_tension | tr_midi | script | parameter codes: Tension on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_wavetable | tr_midi | script | parameter codes: Wavetable on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_ds_clang | tr_midi | script | parameter codes: DS Clang on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_ds_clap | tr_midi | script | parameter codes: DS Clap on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_ds_cymbal | tr_midi | script | parameter codes: DS Cymbal on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_ds_fm | tr_midi | script | parameter codes: DS FM on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_ds_hh | tr_midi | script | parameter codes: DS HH on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_ds_kick | tr_midi | script | parameter codes: DS Kick on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_ds_sampler | tr_midi | script | parameter codes: DS Sampler on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_ds_snare | tr_midi | script | parameter codes: DS Snare on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_ds_tom | tr_midi | script | parameter codes: DS Tom on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_midi_arpeggiator | tr_midi | script | parameter codes: Arpeggiator on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_midi_chord | tr_midi | script | parameter codes: Chord on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_midi_envelope_midi | tr_midi | script | parameter codes: Envelope MIDI on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_midi_expression_control | tr_midi | script | parameter codes: Expression Control on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_midi_midi_monitor | tr_midi | script | parameter codes: MIDI Monitor on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_midi_mpe_control | tr_midi | script | parameter codes: MPE Control on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_midi_note_echo | tr_midi | script | parameter codes: Note Echo on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_midi_note_length | tr_midi | script | parameter codes: Note Length on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_midi_pitch | tr_midi | script | parameter codes: Pitch on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_midi_random | tr_midi | script | parameter codes: Random on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_midi_scale | tr_midi | script | parameter codes: Scale on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_midi_shaper_midi | tr_midi | script | parameter codes: Shaper MIDI on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
| dv_code_midi_velocity | tr_midi | script | parameter codes: Velocity on 1 + K tracks; copy k moves the stepped parameters whose number has bit k set (resolves which record is which) |
