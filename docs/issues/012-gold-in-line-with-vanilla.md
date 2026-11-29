# 012 - Bring our fixed gold amounts in line with vanilla 1.21

- Status: done (not tested in game)
- Type: work
- Priority: 3 (1 = first)
- Depends on: -
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

## Decision (2026-11-29)
Bring gold in line with vanilla. For Aurora see 013.

## Facts (1.20 -> 1.21)
- Adventurer rewards: minor 25 -> 15, medium 50 -> 20, major 80 -> 30, massive 120 -> 40, monumental 180 -> 60.
- Contract gold 50/75/100 -> 15/20/25. Camp buildings 60..360 -> 15..90. Pavilion 200/350/500 -> 50/90/130.
- `purchase_land_county_cost_value` 400 -> 200; estate 1000 -> 250; travel option costs halved; camp party 15 -> 10.
- The generic values `minor_gold_value`, `medium_gold_value`, `major_gold_value` did not change.

## Our literal amounts
`awr_hunted_events.txt` (8, with the handover reward 500), `awr_naples_effects.txt` (start gold 75),
`awr_follower_*` (Dobroslav bribe 50, `awr_smuggler_bribe_value`), `awr_fatimid_events.txt` (2),
`awr_fatimid_effects.txt` (1), `awr_famine_effects.txt` (2), `awr_wars.txt` (2), `awr_maa_types.txt` (buy cost 50).

## Work
List each amount with its purpose, then set it with a vanilla 1.21 value name where one fits (not a literal).
Ruler-side amounts (handover reward, Fatimid, wars) follow the landed economy; check how much landed income changed
before we divide them.

## Note from the game start test (2026-11-29)
Fatimid treasury in 1.21 at start: 300; monthly income +25.4 (after the famine -25 %), expenses -23.0, thus +2.3 per
month. The treasury does not fall by itself. It falls only when the Caliph pays 50 in a famine event
(`awr_famine_pay_effect`). The revolt still comes at the latest when the famine ends (recovery `on_start`). Check the
start treasury (300) and the payment (50) against the 1.21 economy together with the other amounts; see also 022.

## Inventory (2026-11-29)

### What vanilla changed (checked in the files)
- Landed side: literal gold costs of decisions and interactions did not change (median ratio 1.0 over 16 decisions;
  only 4 adventurer/bandit decisions were halved). The dynamic values (`minor/medium/major_gold_value`) are still
  "monthly income x factor"; only their minimum values went down (minor 15 -> 10, medium 50 -> 20, major 75 -> 30,
  massive 100 -> 40, monumental 200 -> 80).
- Adventurer side: about one third to one quarter (rewards 25/50/80/120/180 -> 15/20/30/40/60, contracts
  50/75/100 -> 15/20/25, camp buildings / 4, local deals loot/4 -> loot/10, See How It's Done 20 -> 2).

### A. Aurora (adventurer economy)
| Where | Now | Purpose | Vanilla-like (about / 3) | Softer (/ 2) |
|---|---|---|---|---|
| `awr_naples_effects.txt:226` | +75 | start gold at the flight | 25 | 40 |
| `awr_hunted.1` option c | -25 | pay the priest to forget her | 10 | 15 |
| `awr_hunted.2` option a, fail | -30 | the host betrays her, she loses money | 10 | 15 |
| `awr_hunted.3` option b, fail | -40 | Irene's trick fails | 15 | 20 |
| `awr_hunted.3` option c | -60 | pay the riders their bounty | 20 | 30 |
| `awr_hunted.5` option b | +40 | the host pays her to leave | 15 | 20 |
| `awr_smuggler_bribe_value` | -50 | Dobroslav joins for a bribe | 15 | 25 |
| merchant follower gift (`awr_aurora_travel_effects.txt:81`) | loot / 4 | copies vanilla "local deals" | loot / 10 | loot / 6 |
| smuggler follower gift | `see_how_its_done_gold_reward_value` | follows vanilla (20 -> 2) | 2 (no change) | own value 10 |

### B. Landed rulers (vanilla landed costs did not change: proposal = keep)
| Where | Now | Purpose | Proposal |
|---|---|---|---|
| `awr_hunted.30` option a | +500 | captor's reward for handing Aurora to the Pope | keep (or `major_gold_value`, income-scaled) |
| `awr_fatimid_effects.txt` | treasury 300 | Caliph's start treasury | keep; balance in issue 022 |
| `awr_famine_effects.txt` | -50 | Caliph pays to dampen a famine event | keep; balance in 022 |
| `awr_fatimid_events.txt` (`.3`) | -200 / +200 | the troops plunder the Caliph | keep |
| `awr_wars.txt` (power struggle CB) | -200 / +200 | Nasir's men plunder after victory | keep |
| `awr_nizar.20/.22` | 100, 200 for dukes, x2 for Nasir's man | Nizar buys a vassal's support | keep |
| `awr_bribe_guard_cost_value` | 300 + 100 per bribe | Nizar bribes the Turkish Guard | keep |
| `awr_famine_projects.txt` | 250 per contribution | Relief great project | keep |
| `zz_awr_middle_europe_decisions.txt` | 200 | Saxony elector decision (Anno 1066 value) | keep |
| `awr_diwan_effects.txt` | min 100 | start treasury of Diwan rulers with an empty treasury | keep |
| `awr_maa_types.txt` (`awr_valerian_guard`) | buy 50 | Leon's 10-man guard (spawned by script) | keep |
| Nizar events with `medium_gold_value` | dynamic | follow vanilla | no change |

## Done (2026-11-29)
Decision of the user: Aurora's amounts use the "Softer (/ 2)" column of table A; landed amounts (table B) stay.
Changed: start gold 40, priest 15, host 15, Irene 20, riders 30, host pays 20, Dobroslav 25, merchant gift loot / 6
(texts: "a sixth" / "ein Sechstel"), smuggler gift own value `awr_smuggler_poi_gold_value` = 10.
Each changed line has a comment with the 1.20 value.
