# 017 - Follower gifts copy perk values that changed

- Status: open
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
