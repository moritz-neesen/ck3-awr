# 035 - Test scripts: Mathilde

- Status: open
- Type: work
- Priority: 4 (1 = first)
- Depends on: 033, 014
- Source: user request 2026-12-06

## Chapters (code: `awr_chapter_triggers.txt`)
I · Die Erbin (primary heir from her dynasty) · II · Canossa (Pope as puppet, `awr_pope_puppet_trigger`) ·
III · Italia (`e_italy` + "Unify Italy", or `h_roman_empire`) · IV · Finale (Roman finale, 10 years hold).

## Jump points and actions
| Script | Effect |
|---|---|
| `awr_mathilde_heir` | A child of her dynasty is the primary heir (chapter I goal true) |
| `awr_mathilde_pope_puppet` | The AI Pope becomes her puppet (`external_theological_agent_puppet` or a strong hook for a player Pope) |
| `awr_mathilde_italy` | She holds `e_italy` and the global flag of "Unify Italy" points to her |
| `awr_mathilde_rome` | She holds `c_roma` and `c_roma_urbs` (issue 011) and `h_roman_empire` |
| Guelphs and Ghibellines (after 014 is built) | Start or move the situation; make her Guelph leader; "Guelph Advantage" now |

Shared scripts (033): `goto`, `next`, `hold`, `win`. Each jump must also update the story display (`awr_story_mathilde_update_display_effect`).
