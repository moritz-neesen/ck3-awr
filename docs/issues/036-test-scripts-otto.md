# 036 - Test scripts: Otto

- Status: open
- Type: work
- Priority: 4 (1 = first)
- Depends on: 033, 014
- Source: user request 2026-12-06

## Chapters (code: `awr_chapter_triggers.txt`)
I · Das Haus sichern (own son is primary heir) · II · Kurfürst (`awr_is_prince_elector_trigger`) · III · Die Krone (`e_hre`) ·
IV · Investitur (Pope as puppet) · V · Finale: Heilig und Römisch (Roman finale, 10 years hold).

## Jump points and actions
| Script | Effect |
|---|---|
| `awr_otto_son_heir` | A son is the primary heir |
| `awr_otto_elector` | He holds an elector title (Saxony after `awr_saxony` – script exists) |
| `awr_otto_hre` | He holds `e_hre` (and the HRE elector list is valid) |
| `awr_otto_pope_puppet` | The Pope becomes his puppet (same as 035) |
| `awr_otto_bodies` | "Leichen im Keller" (`awr_otto.1`) fires now |
| Guelphs and Ghibellines (after 014 is built) | Make him Ghibelline leader; "Ghibelline Advantage" now |

Existing: `awr_saxony` (Saxony replaces Angria as elector). Shared scripts (033).
