# 005 - Merge four small `zz_awr_*` overrides with vanilla 1.21

- Status: open
- Type: merge
- Priority: 2 (1 = first)
- Depends on: -
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

| File / object | Vanilla change |
|---|---|
| `zz_awr_mpo_decisions.txt` / `mpo_gok_world_conquest_decision` | `order_by = development_level` -> `prosperity_level` (3x); tooltips `gok_new_nomad_counties_lose_development_tt`, `gok_other_counties_lose_development_tt` -> `..._prosperity_tt`; trigger order changed. Also check event `mpo_greatest_of_khans.0030` (-9 +9) and `gok_upgrade_realm_and_government_effect` (-43 +43) which the file references. |
| `zz_awr_laamp_decisions.txt` / `visit_local_settlement_decision` | `has_ep3_dlc_trigger` -> `has_playable_adventurer_dlc_trigger`. Decision group `adventurer_minor` lost one line. |
| `zz_awr_middle_europe_decisions.txt` / `establish_the_electorate_of_saxony_decision` | new `sort_order = 100`. |
| `zz_awr_visiting_poi_effect.txt` / `visiting_poi_effect` | new block: +25 stewardship XP for cultures with `stewardship_gain_from_foreign_poi` in a foreign-culture province. |

Method: copy the 1.21 object, then apply the lines marked `# AWR` again (`docs/override_rules.md`).

Not changed in vanilla, no action: `zz_awr_poi_values.txt`, `zz_awr_spymaster_values.txt`,
`zz_awr_interaction_triggers.txt`, `zz_awr_diarchy_scripted_effects.txt`.
