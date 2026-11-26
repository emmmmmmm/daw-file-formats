# Appendix B - Not session data

Bytes that change between saves without any change in content, or that hold editor state; a diff tool should mask them.

**Per save**
- The XOR key byte (0x13) and every position in `0002` and the 0x14 pointer.
- `2067`: session folder, file name and the **save history** (one record per earlier Save As, with absolute
  paths) and a 16-letter per-save ID (16 nibbles in the alphabets `bcdfghmpqrsvwxyz` / `BCFHJMPQRSTVWXYZ`, a
  generated 64-bit value, not a hash).
- `2062` +0x50: a counter.
- `0003`: the u32 before the trailing UID (1.7).
- `2058` +0x5d / +0x65 (set the same way in every session saved after a point; meaning unknown), `2097` +0x03 (a
  counter next to the MIDI destinations).
- `2032/270a` +0x4d: 64 bytes (a GUID and three SMPTE labels `06 0e 2b 34 ...`), zero in older sessions. Written
  into every session saved after the first import of `VID_SRC.mp4`, also after a restart of Pro Tools
  (`vd_engine_off`), so it comes from the machine's stored settings, not from the session.
- Object IDs (2.3), renumbered on every save.
- Clip modification stamp `2629` +0x89: u32 ms since Pro Tools was launched + u32 counter, made like a UID (E.3). Rewritten on every
  edit of the clip or its fade, even an undone one.
- Marker GUIDs (12.1), regenerated on every edit.

**Volatile references**
- `260e` +0x02 and `261b` +0x03 I/O path indices: renumbered when the I/O setup or the audio device changes. Use
  the bus ID and name.
- `1022/1021` hardware channel numbers, and the whole of `1022` and `2603` when the session is opened on another
  audio interface (Pro Tools merges the machine's stored I/O setup into the session on open).

**Copies**
- The `1029` / `2514` current values (9.2). Read the parameter records instead.
- Second copies of tempo, meter, key (`2718`, `2719`, `271b`), of the group list (`202b`), of `251a`, of `1021`.
- Timecode display strings in `207b/4530`, `2066`, `2530`, `.../2581/2066`, `2024/0f3e`.
- `2023` +0x40 (derived pull factor).
- The legacy half of `204d` (3.2).

**UI and view state**
- `2015` +0x02 (track selected), `201f` / `2015` marker target (follows the selection), `2587` (window /
  last-touched lists, rotating values at `2587/2551/258b/258a/2589` +0x02), `2016/2011` (window coordinates),
  `201b` (Session Setup window: +0x02 = sections expanded, `201b/2011` = window rect), `2017` (+0x19 and
  `2587/2551/2554` +0x14: Delay Compensation view shown), `20a2/2011` and `2587/2551/4825` (colour palette window), `2058`, `2025` (Options toggles), `2056` +0x0f, `2587/2551/258b/2553`
  +0xc7, `484e/484d` (tool focus).
- Lane view entries `2015/203d`, `203e`, `203f`, `203a` (which automation / controller lanes are shown).
- `2624/261c/200b` session folder path (+0x29) and the `2104` bytes under `2015` (uninitialised once, zeros
  after reopening).

**Not stored at all:** delay compensation on/off, video sync offset, panning modes, most Options toggles.

**Parser noise:** stray `5A` children inside `0002`, `2036`, `261b` (1.3).
