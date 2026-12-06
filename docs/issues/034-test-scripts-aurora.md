# 034 - Test scripts: Aurora (Naples, chapter I, Constantinople, chase, later chapters)

- Status: in work (first part built 2026-12-06, not tested in game)
- Type: work
- Priority: 3 (1 = first)
- Depends on: 033
- Source: user request 2026-12-06; playtests 2026-11-30 and 2026-12-01 (each test needed the whole road from Naples)

## Jump points (each sets the state of normal play)
| Script | State after the script |
|---|---|
| `awr_aurora_flight` | After The Flight: camp, Irene, Hunted active, start pause, guided road (`awr_road_guided`) |
| `awr_aurora_harbour` | Leon and Shabbetai joined (with their posts), Hunted active, camp at the Adriatic harbour, `awr_road.4` next |
| `awr_aurora_byz` | Followers up to Dobroslav joined, camp in Constantinople, `awr_road.7` (Hagia Sophia) fires |
| `awr_aurora_work` | Chapter II, `awr_road.10` (Empty Purse) fires; contracts spawn at once |
| `awr_aurora_quest_N` | Chase: stop N (3–17) is the next target (`awr_quest_step`, `awr_quest_target`), camp near it |
| `awr_aurora_ch3` … `ch6` | Chapter N with the goals of the earlier chapters done (followers, POI points, army, titles as far as a script can set them) |

## Single actions
- `awr_aurora_capture`: the county holder of her location gets `awr_hunted.20` now (no cooldown, no roll).
- `awr_aurora_hunted_event`: one random Hunted event now.
- `awr_aurora_contracts`: run `awr_byz_spawn_contracts_effect` now (log shows the count).
- `awr_aurora_follower_N`: one follower joins now (with post, if the camp building exists).
- `awr_aurora_vision` / `awr_aurora_sign`: one vision / one sign on the road.
- Kidnap and convent: start the abduction scheme against her; jump to the convent (`awr_in_convent`).
- Existing: `awr_naples_skip` (deathbed in Naples).

## Notes
- Many states depend on travel (`start_travel_plan`); a script can use `teleport` style effects only where they exist (check
  `set_location` / domicile move effects in 1.21).
- Test list: issue 024.

## Built 2026-12-06 (see `docs/testing.md`)
`awr_aurora_harbour`, `_byz`, `_work`, `_quest_1` and `_3` … `_17`, `_capture`, `_hunted_event`, `_contracts`, `_kidnap`, `_convent`,
`_follower_<key>`; `awr_goto_N` sets the state after chapter I for N ≥ 2.
Camp jumps use `move_domicile` (vanilla effect); a stop is also checked one day later (`awr_test.3`).

Not built yet:
- `awr_aurora_flight` (use `awr_naples_skip` and play the takeover).
- Chapters 3–6 with the goals of the earlier chapters done (followers, POI points, army, titles).
- Vision and sign now; the steppe rider (Head Groom) as follower.

Decision 2026-12-06 (user): the parts that are not built yet wait. They depend on open design decisions.
