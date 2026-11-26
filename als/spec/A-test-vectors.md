# Appendix A - Test vectors

Every set of the corpus with its parent and the one change between them. `how`: **script** = made by a
Remote Script snippet through the Live API, **manual** = made by hand from written steps, **probe** = a
hand-written set played into a virtual MIDI port and recorded (9.4). A note "not stored" means the change
left the file identical; "not possible" means Live refused the change.

All sets descend from `base` (one audio track, no returns, 8 scenes, 120 BPM, 4/4), made from Live 11.3.43's
default template. The source of this table is `cases.csv` in the lab; the files are not published yet
(Appendix B, C.4).

## Chapter 1

| set | parent | how | change |
|---|---|---|---|
| t_smoke | base | script | workflow test: tempo 120 -> 123 and rename the audio track |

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

## Chapter 11

| set | parent | how | change |
|---|---|---|---|
| so_cue | base | script | locator at beat 8 (CuePoint.name is read-only in the Live 11 API). **Stored at beat 0**: within one script call the playhead had not moved yet; see so_cue2 |
| so_cue2 | base | script | two locators at 8 and 16.5 (default names, order/IDs); steps: the playhead moves only between calls, set_or_delete_cue toggles |
