# Ableton Live Set format (.als)

A Live Set holds the arrangement, session clips, mix and automation of a production. It is gzip-compressed XML,
so it opens with any tool, but nothing documents what the values mean: units, which of two copies wins, which
IDs are references, how loop values and warp markers turn into "this second of that file plays now".

This document describes the format well enough to **read** a set without Live. It is a **lookup**: each chapter
starts with the questions it answers, gives recipes for computing what plays, and field tables with the evidence
for each field.

It is a description of observed data, not affiliated with or endorsed by Ableton. *Ableton* and *Live* are
trademarks of Ableton AG; other names belong to their owners.

**Status: first draft** (2026-11-23). Scope: Live 11.3.43 on Windows.

## Chapters

| # | chapter | content |
|---|---|---|
| 0 | [Introduction](spec/00-introduction.md) | scope, method, notation, confidence levels, glossary |
| 1 | [File](spec/01-file.md) | gzip, root element and version, top level, project folder |
| 2 | [Object model](spec/02-object-model.md) | values, the three kinds of `Id`, pointee IDs, parameter record, units, default event, colours |
| 3 | [Reading a set](spec/03-reading.md) | pipeline, Arrangement vs Session, what plays at beat x, beats -> seconds, duplicate values |
| 4 | [Song](spec/04-song.md) | tempo and tempo map, time signature encoding, loop, grooves, scale, quantisation |
| 5 | [Tracks](spec/05-tracks.md) | track kinds and order, names, state, groups |
| 6 | [Clips](spec/06-clips.md) | time frames, position, loop and markers, warp markers, files, audio and MIDI content, clip envelopes, takes |
| 7 | [Mixer and routing](spec/07-mixer.md) | volume, pan, mute / solo, routing targets, sends / returns, crossfader |
| 8 | [Arrangement and Session](spec/08-arrangement-session.md) | arrangement clips, clip slots, scenes, take lanes and comping, freeze |
| 9 | [Automation](spec/09-automation.md) | envelopes, value at a beat, curves, MIDI controllers, Lock Envelopes |
| 10 | [Devices](spec/10-devices.md) | device chain, parameters, racks and drum pads, plugins, sidechain, Simpler |
| 11 | [Locators](spec/11-locators.md) | locators |
| A | [Path index](spec/A-path-index.md) | element -> section |
| B | [Not set data](spec/B-ignore.md) | view state, caches, churn |
| C | [Test vectors](spec/C-test-vectors.md) | every case and its parent |
| D | [Open questions](spec/D-open-questions.md) | gaps, with proposed cases |
| E | [Privacy considerations](spec/E-privacy.md) | paths, names, timestamps; scrubbing |
| F | [Worked example](spec/F-walkthrough.md) | one set read from file to note times |
