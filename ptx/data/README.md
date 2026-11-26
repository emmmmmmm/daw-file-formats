# Sample sessions

The test vectors of [Appendix C](../spec/C-test-vectors.md): Pro Tools 2026.R1 (26.4.1) sessions, each derived
from its parent by one change.

- [`vectors.csv`](vectors.csv): one row per vector: `session`, `parent`, `chapter`, `change` (what was done in
  Pro Tools). Sessions without a parent are reference files.
- [`expected.csv`](expected.csv): the values a reader should get: `session`, `path` (block path), `offset`
  (own payload), `type`, `value`, `note`. A row with path `-` marks a vector with no field to check; the note
  says why. Types as in chapter 0, the odd widths `u24` ... `u56` of 2.4, `str` (u32 length + UTF-8) and `hexN` (N raw bytes); a path ending in
  ` raw` reads the block's whole payload instead of its own payload.
- [`sessions/`](sessions/): the files, in Pro Tools' layout: `Audio Files/`, `Rendered Files/` and
  `Video Files/` next to the sessions, `ren/` and `EXAMPLE/` as their own session folders. The stored paths
  point to the folders the sessions were made in; resolve them as in 5.2.

The sessions are scrubbed (Appendix E): user name, project folders, MAC address and volume serial numbers are
replaced. All audio and video was generated or recorded by us.

License: CC-BY-4.0.
