# Appendix F - Worked example

One set read from file to "which note sounds when": `md_arr` (a MIDI clip copied to the Arrangement at beat 8).
Each step names the section it uses.

## F.1 File (1.1, 1.2)

`md_arr.als` is 7411 bytes of gzip (header `1f 8b 08 00 00000000 00 0b`: no name, MTIME 0, OS 11) holding 77850
bytes of XML:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Ableton MajorVersion="5" MinorVersion="11.0_11300" SchemaChangeCount="7" Creator="Ableton Live 11.3.43" ...>
  <LiveSet>
    <NextPointeeId Value="22307" />
    <OverwriteProtectionNumber Value="2819" />
```

`MinorVersion` `11.0_11300` = Live 11.3: the version this document describes.

## F.2 Song (4.1, 4.3)

`MasterTrack/DeviceChain/Mixer/Tempo/AutomationTarget@Id` = 8. The master's envelope with `PointeeId` 8 has one
event, the default `FloatEvent Time="-63072000" Value="120"`: **120 BPM** for the whole set. The signature
envelope (`PointeeId` 10) has `EnumEvent Value="201"`: (201 mod 99) + 1 = 4, 2^(201 div 99) = 4: **4/4**.

## F.3 Tracks (5.1)

`Tracks` holds `AudioTrack Id="14"` ("1-Audio") and `MidiTrack Id="15"` ("2-MIDI"), in that order.

## F.4 The clip (8.2, 6.2, 6.3)

`MidiTrack[Id=15]/DeviceChain/MainSequencer/ClipTimeable/ArrangerAutomation/Events` holds one clip:

| field | value |
|---|---|
| `MidiClip@Time`, `CurrentStart` | 8 |
| `CurrentEnd` | 12 |
| `Loop/LoopOn` | true |
| `Loop/LoopStart`, `LoopEnd`, `StartRelative` | 0, 4, 0 |
| `Name` | Clip A |
| `Disabled` | false |
| `TakeId` | 0 (not from a take, 6.9) |

The clip plays song beats 8..12. Loop on, start marker `S` = 0 + 0 = 0, loop length 4: one pass, no wrap.
Clip time `t` = song beat - 8.

## F.5 Notes (6.7)

| `KeyTrack` `MidiKey` | `Time` | `Duration` | `Velocity` | `VelocityDeviation` | `OffVelocity` | `Probability` |
|---|---|---|---|---|---|---|
| 60 (C4) | 0 | 1 | 100 | 0 | 64 | 1 |
| 64 (E4) | 1 | 0.5 | 64 | 10 | 30 | 0.5 |

So C4 sounds at song beat 8 for 1 beat, E4 at beat 9 for half a beat, at velocity 64 +- a random spread of 10,
released at velocity 30, and plays only half of the time (`Probability` 0.5).

## F.6 Seconds (3.4)

At a constant 120 BPM a beat is 0.5 s: C4 at **4.0 s** for 0.5 s, E4 at **4.5 s** for 0.25 s.

## F.7 Mixer (7)

The MIDI track has no instrument (`Devices` is empty), so it makes no sound; its `AudioOutputRouting/Target` is
`AudioOut/Master` and `MidiOutputRouting/Target` is `MidiOut/None`. A converter would emit the clip as MIDI.
