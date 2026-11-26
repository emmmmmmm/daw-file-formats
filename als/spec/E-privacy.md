# Appendix E - Privacy considerations

A Live Set is readable text, so anything identifying is easy to find, and easy to overlook when sharing a set.
Found by scanning every `Path`, name and text value of the corpus.

## E.1 Identifying data in a set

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

## E.2 Scrubbing

A set can be anonymised by plain text edits:

1. Rewrite every `Path` value: replace the user folder (and other identifying folder names) by a neutral one.
   Live tries `RelativePath` first (6.5), so project samples still resolve.
2. Optionally replace the `Path` and `RelativePath` of factory-preset `LastPresetRef`s: they are not used for
   playback.
3. Rename timestamped files (`Samples/Recorded`, `Samples/Processed/Freeze`) and update `RelativePath` / `Path`
   accordingly.
4. Clear `Annotation`s and user names if needed.
5. Re-gzip. A hand-edited set loads in Live (1.1); *not yet tested* for a scrubbed set with renamed files.

Third-party plugin blobs (10.5) should be zeroed or dropped if their content is unknown, as for the `.ptx`
samples.

## E.3 Open

- A scrub tool and a load test of scrubbed sets with renamed sample files.
- macOS sets (paths, other fields).
