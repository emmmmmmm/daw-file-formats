# Appendix B - Privacy considerations

A Live Set is readable text, so anything identifying is easy to find, and easy to overlook when sharing a set.
Found by scanning every `Path`, name and text value of the corpus.

## B.1 Identifying data in a set

| where | what | example (anonymised) |
|---|---|---|
| `FileRef/Path` of every sample, preset, groove | **absolute paths**: the Windows account name, the folder layout | `C:/Users/<user>/Desktop/<folders>/<set> Project/Samples/...` |
| `FileRef/RelativePath` (type 1, outside the project) | relative path climbing out of the project: reveals the folder depth and names | `../../../../../Documents/<folder>/ext.wav` |
| `LastPresetRef/.../FileRef/Path` inside **factory presets** (Drum Racks, Simpler, Reverb ...) | paths from the machines **where Ableton built the presets**: macOS home folders with the names of the people who made them | `/../../../Users/<name>/Music/Ableton/...` (rk_drum, rk_pad, rk_copy_pad) |
| recorded and rendered file names | **date and time** of a recording or freeze: `[yyyy-mm-dd hhmmss]` | `1-Audio 0001 [2026-11-23 092135].wav` |
| `SampleRef/LastModDate` | file modification time (Unix seconds) | |
| `Name`, `Annotation` everywhere | whatever the user typed | |
| `@Revision`, `@Creator` | Live build and version (not personal) | |

Not found in the corpus: machine names, licence or account data, network addresses. The gzip header carries no
file name or time (1.1). The two VST3 state blobs analysed (10.5) contain no user or licence data; other
vendors' blobs are unknown and may.

## B.2 Scrubbing

A set can be anonymised by plain text edits:

1. Rewrite every `Path` value: replace the user folder (and other identifying folder names) by a neutral one.
   Live tries `RelativePath` first (6.2), so project samples still resolve.
2. Optionally replace the `Path` and `RelativePath` of factory-preset `LastPresetRef`s: they are not used for
   playback.
3. Rename timestamped files (`Samples/Recorded`, `Samples/Processed/Freeze`) and update `RelativePath` / `Path`
   accordingly.
4. Clear `Annotation`s and user names if needed.
5. Re-gzip. Tested: the scrubbed corpus loads in Live 11.3 with renamed recordings, freezes and reverses
   found; only the sample outside the project (`ext_sample`) is reported missing, as its rewritten `Path`
   does not exist.

Third-party plugin blobs (10.5) should be zeroed or dropped if their content is unknown. The two in the
corpus (FabFilter Pro-Q 3, iZotope RX 11) hold only a preset name, the track name and binary data, and are kept.

How the published files (`data/sessions/`) were scrubbed: account names after `Users/` replaced by `user01`
(the lab's) and `user02`, `user03` (factory-preset builders); the lab folder `OpenPT` renamed `Studio` (whole
path components, so relative paths keep their depth); the dates in timestamped file names set to 2026-11-26
(times kept); `LastModDate` of project samples and the files' modification times set to 2026-11-26 12:00 UTC.
Names, annotations, Core Library paths and plugin states are kept. `Backup/` folders are left out.
