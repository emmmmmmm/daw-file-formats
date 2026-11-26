# Appendix E - Privacy considerations

A session holds more than the production. It names the machine that saved it, the user's account and folder
layout, and the history of where the session was saved. None of this matters for reading the session. Anyone who
shares, archives or publishes sessions should know where these values are. This appendix lists what we found;
we cannot guarantee that it is complete, so a session may hold personal data in places not listed here.

## E.1 Network hardware address (MAC)
Pro Tools embeds the **6-byte Ethernet MAC address** of the saving machine in three places:

| location | encoding |
|---|---|
| `2603/2602/2601/2600` +0x02 | 8-byte host ID: u8 (`15`, `24` seen), u8 `04`, 6-byte MAC. On `Speakers 1-2` it is followed by 4 zero bytes, a `ref` to a bus and the bus name `str`. One record per bus mapped to an output, so it is in **every** session with the default I/O, including empty ones (`io_base`, with the I/O emptied, has none; `mx_pan_51_5` has three). Probably the bus's per-machine "Mapping to Output" (*inferred*) |
| `1004/1003/2106` (own +0x9e+L+w, 5.1) | SMPTE UMID of each audio file (below) |
| WAV files, `bext` chunk, UMID field | the same UMID as in `2106` |

The UMID is a 32-byte SMPTE 330M basic UMID made with the "SMPTE method" of material numbers:
```
06 0a 2b 34 01 01 01 05 01 01 0f 10    universal label (byte 11 = 0x10: material number by SMPTE method)
13                                     length of the rest (19)
00 00 00                               instance number
8 bytes                                the file UID (the `1001` ref, 5.1)
2 bytes                                random
6 bytes                                node: the MAC address
```
In the WAV `bext` chunk it is the first half of the 64-byte extended UMID; the second half is zero. The file UID
also sits in the WAV's `umid` and `regn` chunks (5.3); they carry no MAC.

## E.2 User name, paths, volumes
Absolute paths contain the Windows user name and the folder layout:

| location | content |
|---|---|
| `1004/103a`, `1006/103a` | path trees of the audio and video files (5.1, 13); volume nodes carry the volume serial number |
| `0f3d/0f3c` | one record per volume used by the files, with its serial number |
| `2067` | session folder and file name, the **save history** (one record per earlier Save As, with absolute paths), a per-save ID (Appendix B) |
| `2058` | a path under the user's `Documents` folder |
| `204b` | the bounce folder (`...\Documents\Pro Tools\Bounced Files\`) and the last bounce file name; these can name another project's folder and file (*sampled*) |
| `1028` | the path of the machine's `Last Used.pio` I/O settings in `AppData` |
| `2624/261c/200b` | session folder path and volume serial, per audio track |
| `2027/2064/1000`, `2027/2064/102a` | session paths and the volume serial |
| `2426/2425` | the path of the session a clip group was made in (6.6) |

**macOS** (*sampled*: one session saved by Pro Tools on macOS, not part of the corpus). The same blocks hold
macOS paths, and some hold more than on Windows:
- the **account name** as the component after `Users` (`1028`, `2058`, plugin settings paths below). A macOS
  account name is often the person's full name;
- the per-user **temporary folder** `/private/var/folders/<2 chars>/<random name>/`. Its name stays the same for
  one user account on one machine, so it works like an ID. It is in `2027/2064/1000` and in
  `2550/2551/255c/2064/1000` and `2587/2551/255c/2064/1000` (the path of a plugin's settings file, one record
  per plugin window that was open when the session was saved);
- **volume names** (`Macintosh HD`, external drives) and their mount paths (`/Volumes/<name>/` in `0f3c`). The
  4 bytes that hold the volume serial on Windows hold a date on macOS (seconds since 1904, *inferred*: probably
  the volume's creation date).

## E.3 Other identifying content
- **Device names** of the audio interface in the I/O path list `1022` (`Analog 1-8`, `Microphone 1-2`, ...).
- **Text the user typed:** track, clip and marker names, comments, Session Info fields (3.5).
- **Plugin state** (`1038`) can contain vendor data such as preset names, library names or file paths (Kontakt's
  chunk is opaque and has not been checked). A third-party plugin's state is also the vendor's content, and it
  may hold more than parameter values (a Kontakt instrument can carry scripts).
- `0003` names the edition (`Pro Tools Studio`), which hints at the licence type.
- **UIDs** (2.3) and clip modification stamps (`2629` +0x89) are made the same way: u32 milliseconds since Pro
  Tools was launched, then a u32 counter shared by all new IDs of that run. At launch the counter starts at the
  value of a clock that runs at 100 000 per second: between launches on the same day, the start values differ
  by exactly the elapsed time x 100 000 (*sampled*). The step does not hold overnight, so the clock is probably
  time since the computer started (*inferred*). Example (`EXAMPLE/ex_minimal`, Appendix F): track
  `8b 89 00 00 | 94 6e db 8e`, its playlist `... | 95 6e db 8e`, the clip stamps `... | ca 6e db 8e` and
  `cb ...`. The UIDs are **not machine-bound**: they only date objects relative to each other.
- The IDs of the I/O setup (`1021`, `2600`, `2602`: buses and paths) come from the machine's stored I/O settings
  (`Last Used.pio`, E.2), made in the run that created them: here the built-in buses date from the first
  launch of Pro Tools on this machine. They are the same in every session saved on one machine (*inferred*).
- FILETIME stamps in `2106` give the time of recording or import.

**Not found** in any session of the corpus: the Windows machine GUID, other network addresses, the computer
name, e-mail addresses, iLok / PACE or Avid account strings. Some binary IDs have no known source (marker and
clip-effects GUIDs, the `0003` UID).

## E.4 Removing personal data
To anonymise a session, replace each value **consistently** across the session and its audio files, so that the
cross-references (path tree <-> files on disk, UMID in `2106` <-> `bext`) still match:
- the MAC with a locally administered address (e.g. `02 00 00 00 00 01`), in `2600`, every `2106` UMID and every
  WAV `bext` chunk;
- the user name and folder names in every path, the volume serial, the device names;
- the save history in `2067` can be emptied.

A replacement string of a different length changes the block sizes, so the sizes and the `0002` index have to be
rebuilt and the file re-XORed (1.2, 1.6). Pro Tools accepts such a file (there is no checksum). A replacement
of the **same length** avoids this: then only bytes change, in place.

In the corpus, the user name only occurs as a whole path component (u32 length + name, right after the component
`Users`), the MAC only in `2600` and the UMIDs, and the volume serial only in `0f3c` and the path records of E.2.
On macOS the patterns differ (*sampled*): the MAC inside each UMID is stored in reverse byte order, `2600`
records can hold the MACs of several machines in more than one layout, and names are stored as decomposed
Unicode (NFD), so a search for a name has to match that form.

The published samples of Appendix C are scrubbed this way:

| value | replaced by |
|---|---|
| user name | `user01` (cut or padded to the original length) |
| the two folders above the session folders | `Studio`, `Sessions` (block sizes and `0002` rebuilt) |
| MAC | `02 00 00 00 00 01` |
| volume serial | `01 00 00 00` |
| vendor data of third-party plugin states (`1038` from +0x42 to the payload end, manufacturer at +0x12 not `Digi`, 9.7) | zero bytes (same length) |

Kept: session, track, clip and file names, the save history (its paths with the replaced user name), Session Info,
timestamps, device names, the state of Avid's own plugins (Complete Controls State). The zeroed plugin states are
Kontakt 8 (`pl_3rd`, `pl_3rd_param`), FabFilter Pro-Q 3 (`pl_q3`, `pl_q3_param`) and Xpand!2 (`inst_plugin`,
`inst_midi_trk`, `inst_route`); their `1038` header still names the plugin. Pro Tools opens these sessions without
a warning, and the plugins load with their default settings. Pro Tools opens scrubbed sessions, also with a
replacement of another length. The stored paths now point to another user's folder: Pro Tools still finds the
audio files in the `Audio Files` folder next to the session, and asks for them when they are missing there.

## Test vectors
Host ID: `base`, `mx_pan_51_5`, `io_base` (none). Audio file UMIDs: `cl_import`, `cl_two`, `af_third`,
`cl_51_place_b` (UMID <-> file UID). Save history:
`noise_B`, `base_resave`. Clip group origin path: `cg_group`.
