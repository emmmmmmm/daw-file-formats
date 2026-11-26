# Appendix A - Block index

Content types that carry session data, by top-level block. Of the 143 top-level blocks, 107 never changed in the
corpus (`0003` is listed anyway) (defaults, preferences, unexercised features) and are not listed.

| block | role | ch. |
|---|---|---|
| (first, @0x14) | u32 offset of `0002` | 1.5 |
| `0002` | block position index | 1.6 |
| `0003` | product, version, platform | 1.7 |
| `0f3d` | volume list `0f3c` | 5.1, E |
| `1004` | audio files: `103a` path tree, `1003` per file (`1001` format, `2106` BWF metadata) | 5.1 |
| `1006` | video files: `103a` path tree, `1005` metadata | 13 |
| `1015` | audio playlists `1014` | 7.1 |
| `1018` | plugin types `1017` | 9.7 |
| `1022` | I/O path list `1021` (hardware + buses) | 9.5 |
| `1028` | sample rate, pull-up/down, pan depth, format | 3.1, 3.3 |
| `1040` | grid `103d` | 3.4 |
| `1054` | audio lanes `1052`, placements `1050/104f` | 7.1, 7.3 |
| `1055` | video lanes `1053`, placements `1051/104f` | 13 |
| `1058` | MIDI lanes `1057`, placements `1056/104f`, RTP `2502` | 7.1, 11.4 |
| `2000` | MIDI note / controller chunks | 11 |
| `2004` | MIDI destination names `2005` | 9.9 |
| `2023` | derived pull factor | 3.3 |
| `2024` | edit mode | 3.4 |
| `2028` | tempo map (copy `2718/2028`) | 4.1 |
| `2029` | meter map (copy `2719/2029`) | 4.2 |
| `2025`, `2058` | Options toggles (partly), a `Documents` path in `2058` | 3.6, E |
| `2027` | session paths `2064/1000`, `2064/102a` (noise) | E |
| `202b` | groups `202a` (+ `258e` attributes) | 9.8 |
| `202d` | playlist-related records `202c` (role unknown) | D |
| `2030` | markers `2077` | 12 |
| `2032/270a` | session video format | 13 |
| `2033` | session I/O choices (not decoded) | D |
| `204b` | bit depth, rate, session name (copy) | 3.1 |
| `204d` | timecode, session start, length limit | 3.2 |
| `2067` | Session Info fields, session path, save history | 3.5, B |
| `201f` | marker target ruler | 12.3 |
| `2107` | name + UID registry `210b` | 8.3 |
| `210c` | folder membership | 8.5 |
| `2433` | key signature `2432` (copy `271b/2433`) | 4.3 |
| `2519` | track list, `251a` details, `251b` marker rulers, session format trailer | 8.1, 3.1, 12.2 |
| `2603` | bus list `2602` (+ `2601/2600` output mapping with host ID) | 9.5, E |
| `2604` | HEAT (global) | 9.10 |
| `2624` | mixer strips (`261c` audio, `261d` master, `261e` aux, `261f` VCA, `2620` MIDI, `2621` instrument, `2623` video, `263b` folder) | 9 |
| `262a` | audio clips `2629` / `2628` (+ `2636` warp) | 6.1, 6.2 |
| `262c` | clip groups `262b`; members in `2428`, names `2424`, origin `2426` | 6.6 |
| `262e` | video clips `262d` | 13 |
| `2630` | fades and loop crossfades `262f` | 7.4, 7.5 |
| `2632` | freeze render clips `2631` | 6.8 |
| `2634` | MIDI clips `2633` | 6.7 |
| `2637` | clip gain | 6.4 |
| `4400` | clip effects | 6.3 |

**Nested blocks used across chapters**

| block | role | ch. |
|---|---|---|
| `260a` / `260b` | parameter record (static value + automation) | 2.5 |
| `260c` | panner (14 parameter records) | 9.4 |
| `260d` | channel / send (outputs, volume, mute, pan) | 9.3, 9.6 |
| `260e` | route record (output, send destination, key input) | 9.5 |
| `1029` | current values + link / FMP / pre-post settings | 9.2 |
| `102d` | solo, automation mode, HEAT; `2619` name + UID | 9.3, 8.3 |
| `2627` / `2616` / `2625` | insert slots / plugin / empty slot | 9.7 |
| `2613/1038` | plugin state | 9.7 |
| `2614/260f` | automated plugin parameter | 10.2 |
| `2015` | track view record (comment, colour, arm, timebase) | 8.4 |
| `242b` | loop settings | 7.5 |
| `2502` | MIDI Real-Time Properties | 11.4 |
| `2636` | warp / TCE points | 6.2 |
| `252c` | Elastic Audio algorithm state | 9.11 |
| `2106` | audio file metadata, UMID | 5.1, E |
| `2036` | MIDI volume / pan / output | 9.9 |
