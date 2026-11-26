# 4 Tempo, meter and key signature

All three maps exist twice: `2028` / `2718/2028` (tempo), `2029` / `2719/2029` (meter), `2433` / `271b/2433`
(key). The copies were identical in every sample. Read the top-level one.

## 4.1 Tempo map `2028`
| offset | type | field |
|---|---|---|
| +0x09 | u32 | inner length |
| +0x0d | u32 | event count |
| +0x11 | | events, 0x3d bytes each |
| end - 8 | f64 | session sample rate |

Event (offsets from the event start):

| offset | type | field |
|---|---|---|
| +0x00 | str | `Const` (event type; the only one observed) |
| +0x09 | | u16 1, u32 0x2e, `TMS`, ... (constant) |
| +0x1d | u8 | `01` on the first event only (the session's initial tempo) |
| +0x22 | u64 | position, `ZERO_TICKS + ticks` (no tick flag) |
| +0x2c | f64 | tempo in BPM |
| +0x34 | u32 | beat unit in ticks (960000 = quarter note) |

The first event is at tick 0. **Tempo ramps are stored as steps**: Pro Tools writes a series of plain `Const`
events (a linear 120 -> 140 ramp became 14 intermediate events). Take the events as a step function.

Ticks -> samples: walk the events in order. Between two events, `samples += delta_ticks / 960000 * 60 / bpm *
sample_rate`. The tempo applies per quarter note; a beat unit other than 960000 is not sampled.

## 4.2 Meter map `2029`
| offset | type | field |
|---|---|---|
| +0x0d | u32 | event count (**0 = implicit 4/4 from bar 1**) |
| +0x11 | | events, 0x24 bytes each |

Event: u64 position (`ZERO_TICKS + ticks`), u32 bar number (1-based), u32 numerator, u32 denominator, 16 bytes
(constant in all samples).

## 4.3 Key signature `2433`
+0x02 u8 event count; one child `2432` per event, in time order:

| offset | type | field |
|---|---|---|
| +0x02 | u64 | position, `ZERO_TICKS + ticks` (no tick flag) |
| +0x0a | u8 | mode: 1 major, 0 minor |
| +0x0b | u8 | 1 = sharps, 0 = flats |
| +0x0c | u8 | number of accidentals |

D major = `01 01 02`, F minor = `00 00 04`. No events = no key signature.

## Test vectors
`s_tempo_100`, `s_tempo_133`, `s_tempo_133-33`, `s_tempo_change`, `s_tempo_ramp`; `s_meter_change`,
`s_meter_7_8`; `s_keysig`, `s_keysig_minor`.
