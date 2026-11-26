# 1 File

**Questions this chapter answers**

| question | section |
|---|---|
| how do I get at the XML? | 1.1 |
| which Live version wrote this set? | 1.2 |
| what is at the top level? | 1.3 |
| what does the project folder around it hold? | 1.4 |

## 1.1 Container

An `.als` file is a **gzip** stream (RFC 1952) around one UTF-8 XML document. Nothing else: no header of its
own, no checksum beyond gzip's CRC-32, no second stream.

| gzip field | value in every set |
|---|---|
| flags | 0 (no file name, no comment) |
| MTIME | 0 |
| XFL | 0 |
| OS | 11 (NTFS) |

The XML starts with `<?xml version="1.0" encoding="UTF-8"?>`, uses **CRLF** line ends and **tab** indentation.
Re-saving a set without changes produces byte-identical XML (batch 1: no churn in 60 re-saves), but see
Appendix B for values that change on some saves.

A set written by hand (not by Live) loads if it is valid XML of this shape: `cc_*` sets with crafted clip
envelopes, and edited event Ids (90000+) were accepted and kept (9.4).

## 1.2 Root element and version

```xml
<Ableton MajorVersion="5" MinorVersion="11.0_11300" SchemaChangeCount="7"
         Creator="Ableton Live 11.3.43" Revision="b466d4f5...">
  <LiveSet> ... </LiveSet>
</Ableton>
```

| attribute / element | meaning |
|---|---|
| `@MajorVersion` | document format generation; 5 *(the same for Live 10-12 according to other tools; not verified)* |
| `@MinorVersion` | `<major>.0_<major><minor><patch>`: `11.0_11300` = Live 11.3 |
| `@SchemaChangeCount` | schema revision within the minor version (7) |
| `@Creator` | product and full version as text |
| `@Revision` | the build's source revision (a 40-hex-digit hash); identifies the build, not the machine |
| `LiveSet/OverwriteProtectionNumber` | 2819 = 0x0B03 = Live 11.3. *Inferred*: lets an older Live refuse to overwrite the set |

A reader should check `@MinorVersion` and treat anything other than `11.0_*` as unverified.

## 1.3 Top level of `LiveSet`

Children in document order, grouped. "->" = the chapter that covers them.

| element(s) | content | -> |
|---|---|---|
| `NextPointeeId` | allocator of pointee IDs | 2.3 |
| `OverwriteProtectionNumber` | version guard | 1.2 |
| `Tracks` | audio, MIDI, group and **return** tracks, in display order | 5 |
| `MasterTrack` | master: mixer, song tempo / signature parameters and their automation | 4, 7 |
| `PreHearTrack` | the cue / preview channel (mixer only) | 7.6 |
| `SendsPre` | per return: send taps pre or post fader | 7.4 |
| `Scenes` | Session rows | 8.4 |
| `Transport` | arrangement loop, punch | 4.4 |
| `GlobalQuantisation`, `AutoQuantisation` | launch / record quantisation | 4.6 |
| `ScaleInformation`, `InKey` | the set's scale | 4.6 |
| `Locators` | arrangement locators | 11 |
| `GroovePool` | grooves used by clips | 4.5 |
| `AutomationMode`, `ArrangementOverdub` | transport switches | 4.6 |
| `AutoColorPicker*` | the next colour for new tracks | B |
| `Annotation` | the set's info text | 4.6 |
| everything else (`Grid`, `TimeSelection`, `SequencerNavigator`, `ViewStates`, `*ListWrapper`, `LomId*`, `ExpressionLanes`, `ContentLanes`, `TrackHeaderWidth`, `VideoWindowRect`, ...) | view state | B |

Not stored at all (the file is identical after the change): swing amount (so_swing), metronome (so_metro),
Options > Lock Envelopes (lk_lock). These are application settings.

## 1.4 The project folder

Live saves a set inside a **project folder** (`<name> Project/`). What the set refers to there:

| folder | content | written by |
|---|---|---|
| `Samples/Recorded/` | recordings: `<track name> <nnnn> [<yyyy-mm-dd hhmmss>].wav` | recording (tk_rec_audio) |
| `Samples/Processed/Freeze/` | freeze renders: `Freeze <track> [<yyyy-mm-dd hhmmss>]-<n>.wav` | freeze (fz_freeze) |
| `Samples/Processed/Reverse/` | reversed copies: `<name> R.wav` | clip reverse (au_reverse) |
| `Backup/` | earlier versions of the set, written when Live overwrites it | every save over an existing file |
| `Ableton Project Info/` | project metadata (not part of the set; not analysed) | Live |

How a clip finds its file is 6.5. Samples outside the project (other folders, the Core Library) are referenced
in place unless the user runs *Collect All and Save*.

## 1.5 Open

- `MajorVersion` / `SchemaChangeCount` across Live versions; sets from Live 10 and 12.
- `Ableton Project Info/` content.
