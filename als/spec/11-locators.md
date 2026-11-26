# 11 Locators

**Questions this chapter answers**

| question | section |
|---|---|
| which markers does the Arrangement have? | 11.1 |

## 11.1 Locators

`LiveSet/Locators/Locators/Locator@Id` (list Id; ordered by creation, not by time: sort by `Time`).

| field | meaning | evidence |
|---|---|---|
| `Time` | position, song beats | so_cue (8), so_cue2 (8, 16.5) |
| `Name` | name; Live's default names are "1", "2", ... in creation order | so_cue2 |
| `Annotation` | info text | |
| `IsSongStart` | the locator is the song start (*not tested*) | |

Locators have no length and no colour. The arrangement loop (4.4) is separate.

## 11.2 Open

- `IsSongStart`; locators with typed names (the Live 11 API cannot rename them: a manual case).
