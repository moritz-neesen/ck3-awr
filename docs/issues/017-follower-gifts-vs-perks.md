# 017 - Follower gifts copy perk values that changed

- Status: done (not tested in game)
- Type: design
- Priority: 4 (1 = first)
- Depends on: 013
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

Our follower gifts imitate wanderer perks. Vanilla 1.21 changed some of them:

| Perk | 1.20 -> 1.21 |
|---|---|
| Far and Wide | different faith / culture opinion 10 -> 5 |
| Travel Companion | opinion 15 -> 10 |
| Local Inspection | settled: typed tax (`mining_tax_mult`) in place of `domain_tax_mult` |
| See How It's Done (gold) | 20 -> 2 |
| Journey, Roaming | only new icons |
| Been There Done That, Storyteller | not changed |

Decide for each gift: follow vanilla, or keep the old size (see the decision in 013: softer for Aurora).
Places: `awr_aurora_travel_effects.txt`, `awr_follower_effects.txt`, loc `awr_follower_l_*.yml` (numbers in texts).

## Done (2026-11-29, no change needed)
Decision of the user: keep the 1.20 values. The gifts do not use the vanilla perks or their modifiers; they have their
own amounts (Far and Wide: +10 prestige XP per holding, Been There Done That +30 % via our `zz_awr_poi_values.txt`,
Visiting Churches +150 piety, Destination +50 prestige). Thus the 1.21 perk changes do not reach them. The only two
gifts that used vanilla values were changed in issue 012 (smuggler gold, merchant loot share).
The camp domicile parameters that the follower events check (`camp_unlocks_*_officer`) still exist in 1.21.
