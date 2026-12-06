# 037 - Test scripts: Nizar and the Fatimid crisis

- Status: open
- Type: work
- Priority: 3 (1 = first)
- Depends on: 033, 009
- Source: user request 2026-12-06; `docs/fatimid_crisis.md` "Test (console)"

## Existing scripts (check against 1.21 and the new Diwan)
`awr_famine_start`, `awr_famine_event`, `awr_famine_broke` (Caliph's treasury to 0), `awr_famine_end`,
`awr_fatimid_revolt` (`.1`), `awr_fatimid_vizier` (`.3`), `awr_fatimid_heir` (`.4`), `awr_nizar_ch2` (state after chapter I),
`awr_test_guard`, `awr_test_maa`, `awr_test_war_nizar`, `awr_test_war_regent`.
Check: the famine keys changed in 1.21 (issues 003, 004); Diwan adds a Caliphate situation (issue 009).

## Chapters
I · Chaos im Kalifat (famine over, influence level 3, all counties of `d_palestine`) · II · Der Thron von Kairo
(caliph and imam, no regency, Nasir removed) · III · Befehlshaber der Gläubigen (`e_arabia`, Baghdad, …) · finale.

## New scripts
| Script | Effect |
|---|---|
| `awr_nizar_ch1_goals` | Famine ended, influence level 3, he holds all de jure counties of `d_palestine` |
| `awr_nizar_support` | Direct vassals of the Caliph get the secret "Supporting Nasir al-Dawla" / support for Nizar (plan ch. II §4) |
| `awr_nizar_oust` | Conditions of "Oust the Traitor" true now |
| `awr_nasir_dies` / `awr_nasir_prison` | Nasir is removed (chapter II goal) |
| `awr_nizar_caliph` | Nizar becomes Caliph and imam (`k_egypt`, `d_shiite`), no regency |
| Caliphate situation (Diwan) | Move the phase; start the heir petition (after 009) |

Add Nizar to the shared scripts (033): `goto`, `next`, `hold`, `win`.
Tests: issues 021, 022.
