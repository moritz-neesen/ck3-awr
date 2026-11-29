# 011 - Rome is split: treat `c_roma` and `c_roma_urbs` as Rome

- Status: done
- Type: work
- Priority: 2 (1 = first)
- Depends on: -
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

## Decision (2026-11-29)
"Rome" means both counties.

## Facts
- `c_roma`: capital now `b_vaticano` (province 2577), holder the Pope.
- `c_roma_urbs` (new): `b_roma` (province 2575), Ostia, Palo; holder `frangipani_11`, liege `k_papal_state`.

## Places to change
| Place | Now | Change |
|---|---|---|
| `awr_chapter_triggers.txt:168` | `title:c_roma.holder.top_liege ?= this` | must be true for both counties |
| `awr_story_nizar.txt:194` | the same test | the same |
| `awr_follower_triggers.txt:112` | `NOT = { county = title:c_roma }` | also `c_roma_urbs` |
| `awr_poi_triggers.txt:19, 41` | `province:2575` (city) | decide: city, Vatican (2577) or both |
| `awr_hunted_effects.txt:52-60, 413` | `title:c_roma.title_province` (distance to the Pope, convent) | no change, the Vatican is correct |

Also check texts that say "Rome" for the convent and the goal.

## Done (2026-11-29)
- `awr_holds_rome_trigger` (`awr_chapter_triggers.txt`; used by all finales and the story window lines) now needs
  `c_roma` and `c_roma_urbs` in the realm.
- `awr_story_nizar.txt` (flavor event `awr_nizar.41`, Rome in the realm): same, both counties.
- `awr_follower_triggers.txt` (Christian holy sites except Rome): excludes both counties.
- `awr_poi_triggers.txt`: no change. Province 2575 is still the city of Rome, and vanilla 1.21 still uses 2575 for
  Rome as a Grand City (`travel_point_of_interest_types.txt`, `07_dlc_ep3_scripted_effects.txt`).
- `awr_hunted_effects.txt` (distance to the Pope, convent): no change; `c_roma.title_province` is now the Vatican (2577).
- Texts: `awr_finale_rome_city_tt`, `awr_line_rome_ok/no` now say "Rome (the city and the Vatican)", EN and DE.
  Goal texts that say "the city of Rome" stay as they are.
Not yet tested in game.
