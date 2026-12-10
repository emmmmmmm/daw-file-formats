# DAW File Formats

**DAW File Formats** is my ongoing attempt to understand how audio software stores its data. It is interesting to compare the different approaches vendors chose to serialize audio projects. It's a reference, but also a record of how I learned to read these
formats.

A DAW save file usually holds the arrangement, edits, mix and automation of a production, potentially years of work. The audio
files it plays are standard formats; the session that gives them meaning is not. If a format is undocumented, only the
program that wrote it can read it. When a licence lapses, a version stops running or the software goes away, the raw
audio survives but the context does not.

The following pages try to describe such formats well enough to **read** a save file without the software that wrote it, with the goals of
- **long-term availability:** keep archived sessions readable regardless of the software that wrote them.
- **interoperability:** move a session into other tools as faithfully as the target allows.
- **learning:** study how industry-standard programs structure session data.

Everything here is a description of observed data: save files made for the purpose, compared change by change and checked
against what the program does. Every format includes the test sessions it was derived from.

| folder | format |
|---|---|
| [`ptx/`](ptx/) | Pro Tools session (`.ptx`), PT 2026.R1: [spec](ptx/README.md), [sample data](ptx/data/) |
| [`als/`](als/) | Ableton Live Set (`.als`), Live 11.3: [spec](als/README.md), [sample data](als/data/) |

Not affiliated with or endorsed by Avid or Ableton. *Pro Tools* is a trademark of Avid Technology; *Ableton* and
*Live* are trademarks of Ableton AG; other names belong to their owners.