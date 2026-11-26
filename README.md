# DAW File Formats

A DAW session holds the arrangement, edits, mix and automation of a production, potentially years of work. The audio
files it plays are standard formats; the session that gives them meaning is not. If a format is undocumented, only the program that wrote it can read it. When a licence lapses, a version stops running or the software
goes away, the audio survives but the session does not.

This repository aspires to describe such formats well enough to **read** a session without the software that wrote it, with the goals of
- **long-term availability:** keep archived sessions readable regardless of the software that wrote them.
- **interoperability:** move a session into other tools as faithfully as the target allows.

Everything here is written from observed data: sessions made for the purpose, compared change by change and checked
against what the program does. Every format includes the test sessions it was derived from.

| folder | format |
|---|---|
| [`ptx/`](ptx/) | Pro Tools session (`.ptx`), PT 2026.R1: [spec](ptx/README.md), [sample data](ptx/data/) |
| [`als/`](als/) | Ableton Live Set (`.als`), Live 11.3: [spec](als/README.md), [sample data](als/data/) |

Not affiliated with or endorsed by Avid or Ableton. *Pro Tools* is a trademark of Avid Technology; *Ableton* and
*Live* are trademarks of Ableton AG; other names belong to their owners.