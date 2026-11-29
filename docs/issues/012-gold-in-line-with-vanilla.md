# 012 - Bring our fixed gold amounts in line with vanilla 1.21

- Status: open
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
