# Ableton Live Set format (.als)

A Live Set holds the arrangement, session clips, mix and automation of a production. It is gzip-compressed XML,
so it opens with any tool, but nothing documents what the values mean: units, which of two copies wins, which
IDs are references, how loop values and warp markers turn into "this second of that file plays now".

This document describes the format well enough to **read** a set without Live. See the
[project README](../README.md) for why. The chapters are annotated
XML: real excerpts from a corpus of test sets, with every value's unit and meaning in a comment next to it, and
an evidence table per chapter. Where reading a set needs to know how Live plays it (tempo ramps, automation
curves, fades, pan law, clip envelopes), that was measured.

It is a description of observed data, not affiliated with or endorsed by Ableton. *Ableton* and *Live* are
trademarks of Ableton AG; other names belong to their owners.

## Chapters

| # | chapter | content |
|---|---|---|
| 0 | [Introduction](spec/00-introduction.md) | scope, method (diffs and probes), notation, status words, glossary |
| 1 | [File](spec/01-file.md) | gzip, root element and version, top level, project folder |
| 2 | [Object model](spec/02-object-model.md) | values, the three kinds of `Id`, pointee ids, parameter record, units, default event, colours |
| 3 | [Reading a set](spec/03-reading.md) | pipeline, Arrangement vs Session, what plays at beat x, beats -> seconds, two copies of a value |
| 4 | [Song](spec/04-song.md) | tempo and signature maps, tempo ramps, loop, grooves, key, quantisation |
| 5 | [Tracks](spec/05-tracks.md) | track kinds and order, names, state, delay, groups |
| 6 | [Clips](spec/06-clips.md) | clip time, loop, warp markers, files, fades and crossfades, notes, note expressions, clip envelopes |
| 7 | [Mixer and routing](spec/07-mixer.md) | volume and the fader curve, pan law, mute / solo, audio and MIDI routing, sends / returns, crossfader |
| 8 | [Arrangement and Session](spec/08-arrangement-session.md) | arrangement clips, clip slots, playing slot, scenes, take lanes and comping, freeze |
| 9 | [Automation](spec/09-automation.md) | envelopes, interpolation, curves, switches, MIDI controllers, clip envelopes vs automation, Lock Envelopes |
| 10 | [Devices](spec/10-devices.md) | device chain, parameters, racks, zones, macros, drum pads, plugins, sidechain, Simpler |
| 11 | [Locators](spec/11-locators.md) | locators |
| A | [Test vectors](spec/A-test-vectors.md) | every test set: parent, how it was made, the change |
| B | [Privacy considerations](spec/B-privacy.md) | identifying data in a set; scrubbing |
| C | [Open questions](spec/C-open.md) | what is not known yet, by impact, with proposed cases |
| D | [Device parameters](spec/D-device-parameters.md) | every parameter of the 77 built-in and Max for Live devices |

Data ([`data/`](data/README.md)): the scrubbed test sets, the audio probe recordings, and `device-parameters.csv`, the table of Appendix D with more columns.
