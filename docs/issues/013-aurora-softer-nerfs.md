# 013 - Aurora: softer sight-XP rule and softer gold nerfs

- Status: done (not tested in game)
- Type: design
- Priority: 3 (1 = first)
- Depends on: 012
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

## Decision (2026-11-29)
The new sight-XP rule is softer for Aurora. The adventurer gold nerfs are softer for her too. Numbers are open.

## Facts
- `poi_lifestyle_experience_effect` (1.21, `00_travel_effects.txt`): XP of a sight is divided by 2 / 3 / 4 / 5 after
  10 / 20 / 30 / 40 visited sights. Counter `var:visited_pois_lifestyle_var`, never reset. Not in 1.20.
- Base XP values did not change; we already override them in `zz_awr_poi_values.txt`.
- The chase (Jerusalem to Yazd, then India) with scenic routes passes 40 sights early.
- Gold: `see_how_its_done_gold_reward_value` 20 -> 2 (Dobroslav's gift uses it);
  `adventurers_make_local_deals_option_value` loot/4 -> loot/10; contract and reward values, see 012.
- Other nerfs she meets: `learn_on_the_job_percentage` 20 -> 10; Far and Wide opinion 10 -> 5; Travel Companion
  15 -> 10; `lifestyle_hunter` same-trait opinion 10 -> 5; `lifestyle_blademaster` popular opinion lower.

## Options for XP
a) Override `poi_lifestyle_experience_effect` with softer steps for the story owner (for example /1.5 /2 /2.5 /3).
b) Keep vanilla and give the difference back in `awr_aurora_poi_visit_effect`.
c) Raise the thresholds for her (20 / 40 / 60 / 80).
Option (b) needs no vanilla override.

## Options for gold
Own values for the follower gifts and story rewards between the 1.20 and the 1.21 size (for example one half in place
of one quarter); start gold and bribe stay in proportion.

## Done when
Numbers are decided and noted here; then implement and test the XP curve on the chase.

## Done (2026-11-29)
Decision of the user: combine "double thresholds" and "softer divisors"; once Aurora is landed, the vanilla rule
applies. Gold: see issue 012 (softer column).
New override `common/scripted_effects/zz_awr_travel_effects.txt` (full copy of the 1.21 `poi_lifestyle_experience_effect`):
for `character:awr_aurora` with `is_landed = no`: XP / 1.5 / 2 / 2.5 / 3 after 20 / 40 / 60 / 80 visited sights; else the
vanilla rule (/ 2 / 3 / 4 / 5 after 10 / 20 / 30 / 40). The counter `visited_pois_lifestyle_var` runs on unchanged, so
after she gets land the vanilla step for her real count applies at once. Listed in `docs/override_rules.md`.
