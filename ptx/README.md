# Pro Tools session format (.ptx)

The `.ptx` file format holds the arrangement, edits, mix and automation of a production, potentially years of
work. The format is closed and undocumented, and only Pro Tools reads it. When a licence lapses, a version stops
running, or the software goes away, the audio files survive but the session that gives them meaning does not.

This document describes the format well enough to **read** a .ptx file without Pro Tools. It has two goals:
- **long-term availability:** keep archived sessions readable regardless of the software that wrote them.
- **interoperability:** move a session into other tools (AAF, Json, a plain-text dump) as faithfully as
  the target allows.

No Avid SDK or scripting API (incl. PTSL) has been used, nothing has been disassembled - this is a description of observed data only.
It is not affiliated with or endorsed by Avid. *Pro Tools* is a trademark of Avid Technology. Other names (HEAT, Elastic Audio, AudioSuite, AAX, Kontakt, FabFilter Pro-Q ...) are trademarks of their respective owners.

## Scope
- **Version:** Pro Tools 2026.R1 (26.4.1) on Windows. The container is unchanged since PT 10 (see chapter 1);
  the content layout of older or newer versions and of macOS sessions is not verified.
- **Coverage:** *tracks, playlists, clips, fades, loops, clip gain, elastic audio / warp, clip groups, the
  mixer (volume, pan incl. surround, mute / solo, sends, I/O by name, inserts), automation, plugins
  (identity, bypass, automation, Avid parameter state), MIDI notes / controllers / program changes, tempo,
  meter, key signature, markers, video placement, session setup.* That covers the content of most sessions.
- **Not covered:** the inside of third-party plugin state (carry it as an opaque blob), the hardware side of
  the I/O setup, Dolby Atmos / object tracks, ARA state, Track > Commit. See Appendix D.

## Chapters

| # | chapter | content | 
|---|---|---|
| 0 | [Introduction](spec/00-introduction.md) | motivation, scope, method, notation, confidence levels, reading overview | 
| 1 | [Container](spec/01-container.md) | header, XOR scheme, `5A` blocks, own payload, top level, `0002` index, `0003` version | 
| 2 | [Shared encodings](spec/02-encodings.md) | strings, samples / ticks, references, variable-width fields, **parameter record**, units, defaults, colour palette | 
| 3 | [Session](spec/03-session.md) | format, timecode, session start, pull-up, pan depth, grid, Session Info | 
| 4 | [Tempo, meter, key](spec/04-tempo-meter.md) | tempo events (ramps = steps), meter, key signature | 
| 5 | [Audio files](spec/05-audio-files.md) | path tree, per-file format, multi-mono and interleaved files, resolving files | 
| 6 | [Clips](spec/06-clips.md) | clip entry, warp / TCE, clip effects, clip gain, clip groups, MIDI clips, freeze | 
| 7 | [Timeline](spec/07-timeline.md) | playlists and lanes, multi-channel, placements, fades + curve formula, loops |
| 8 | [Tracks](spec/08-tracks.md) | track list, kinds, links to strips / playlists, settings, folders | 
| 9 | [Mixer](spec/09-mixer.md) | strip tree, current values, volume / solo / delay, panners, I/O, sends, plugins, VCA / groups, MIDI strips, HEAT, elastic |
| 10 | [Automation](spec/10-automation.md) | lane -> record table, plugin automation, tapers | 
| 11 | [MIDI](spec/11-midi.md) | note chunks, controllers, program change, RTP | 
| 12 | [Markers](spec/12-markers.md) | memory locations, rulers, track markers |
| 13 | [Video](spec/13-video.md) | video track, files, placement in frames |
| A | [Block index](spec/A-block-index.md) | block -> role -> section | 
| B | [Not session data](spec/B-ignore.md) | what to ignore | 
| C | [Test vectors](spec/C-test-vectors.md) | every session and its parent; the files are in [`data/`](data/) | 
| D | [Open questions](spec/D-open-questions.md) |unknown or partially understood sections | 
| E | [Privacy considerations](spec/E-privacy.md) | MAC address, user paths, other identifying data; how to scrub | 
| F | [Worked example](spec/F-walkthrough.md) | one session read byte by byte: header to mixer strip | 
