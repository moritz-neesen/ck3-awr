# CK3 overrides in the AWR mod

The general rules (load order, LIOS/FIOS per content type, `id_override_priority`, `history_override_priority`,
file-local definitions, how to verify) are in the skill `ck3-overrides` (`.claude/skills/ck3-overrides/SKILL.md`),
checked for CK3 1.21.1.1. This file lists only the overrides that the AWR mod has.

Add a line here for each new override. After each game patch, compare each copy with the new vanilla object.

## Overrides in the AWR mod

| File | Vanilla object | Method | Verified |
|---|---|---|---|
| `common/decisions/dlc_decisions/ep_3/zz_awr_laamp_decisions.txt` | `visit_local_settlement_decision` | LIOS, full copy, `# AWR` markers | yes, `database_conflicts.log` |
| `common/scripted_effects/zz_awr_travel_effects.txt` | `poi_lifestyle_experience_effect` | LIOS, full copy (1.21.0); AWR branch first: softer sight-XP rule for the landless Aurora (issue 013) |
| `common/scripted_effects/zz_awr_visiting_poi_effect.txt` | `visiting_poi_effect` | LIOS, full copy, first lines call `awr_poi_count_effect` and `awr_aurora_poi_visit_effect` (Aurora's followers, gifts, visions) | yes, `database_conflicts.log` (first line); second line not yet tested |
| `common/script_values/zz_awr_poi_values.txt` | `travel_miniscule_lifestyle_xp`, `travel_minor_lifestyle_xp`, `travel_medium_xp`, `travel_major_xp`, `been_there_done_that_check_multiplier_value`, `point_of_interest_piety_value`, `point_of_interest_minor_piety_value` | LIOS, full copies; `has_perk = been_there_done_that_perk` also true with the flag `awr_perk_been_there` (Aurora's Scholar) | no, test needed |
| `common/decisions/dlc_decisions/mpo/zz_awr_mpo_decisions.txt` | `mpo_gok_world_conquest_decision` ("Reform the Great Khaganate") | LIOS, full copy, one `# AWR` line sets `global_var:awr_gok_reformed` | no, test needed |
| `common/decisions/zz_awr_middle_europe_decisions.txt` | `establish_the_electorate_of_saxony_decision` ("Establish the Electorate of Saxony", disabled in vanilla) | LIOS, full copy of the Anno 1066 version, two `# AWR` lines (own loc key, `awr_saxony_elector_effect`) | no, test needed |
| `common/script_values/zz_awr_spymaster_values.txt` | `spymaster_find_secrets_secret_discovery_chance` | LIOS, full copy, `# AWR` block: +15 with `awr_digging_for_dirt_modifier` | no, test needed |
| `common/*/zz_awr_diwan_*.txt` (19 files) | Diwan: changed objects of 19 vanilla files (see `docs/diwan_merge.md`) | LIOS, single objects instead of the full-file copies of the original mod | no, test needed |
| `events/awr_diwan_event_overrides.txt` | Diwan: `petition_liege.0101`, `.9000`, `.9001`, `diarchy.1201` | `id_override_priority = 1`; file-local scripted effects/triggers of `diarchy_events.txt` copied | no, test needed |
| `history/titles/awr_diwan_titles.txt` | `government = iqta_government` for 75 titles at 1066.9.1 | title history date entry (merges with vanilla) | no, test needed |
| `common/decisions/dlc_decisions/ep_3/zz_awr_diwan_06_ep3_admin_decisions.txt` | `convert_to_administrative_decision`: Diwan option, `# AWR` markers | LIOS (Diwan copy) | no, test needed |
| `gui/00_awr_diwan_types.gui` | Diwan: type `hbox_vassal_contract_button` (`gui/shared/lists.gui`) | FIOS, own `types` block | no, test needed |
| `gui/interaction_modify_vassal_window.gui` | Diwan: vassal contract window | **full file** (a window can only be replaced as a whole) | no, test needed |
| `common/scripted_effects/zz_awr_diarchy_scripted_effects.txt` | `update_diarchy_swing_with_perspective_effect` | LIOS, full copy, one `# AWR` line: `awr_nasir_regency_clamp_effect` (Nasir's regency power stays at 90) | no, test needed |
| `common/scripted_triggers/zz_awr_interaction_triggers.txt` | `imprison_neutral_is_valid_showing_failures_only_triggers_trigger` | LIOS, full copy, `# AWR` block: Nasir cannot imprison his own secret supporters (also as regent) | no, test needed |
| `gui/hud.gui` | Vanilla HUD (1.20.1.1): one line `awr_story_banner = {}` as first item of `in_progress_systems` (marker `AWR:`); type in `gui/awr_story_banner.gui` | **full file**. A scripted widget cannot use the `InGameBottomBar` context (tested), so the banner cannot join the HUD row without this override. After a game patch: copy the new vanilla file and add the line again. | no, test needed |
| `history/titles/awr_titles.txt` | `c_napoli` holder | Date merge, 1053.1.2 (vanilla 1053.1.1) | yes, in game |
| `history/provinces/awr_provinces.txt` | Province 2690 (Wied) holding | Date merge | yes, in game |
| `history/characters/awr_vanilla_character_patches.txt` | Characters 7060, 7757, 41706, 1740, 3096 (health 7) | `history_override_priority = 1`, base attributes and birth entry copied | **no, test needed** |
| `common/customizable_localization/zz_awr_ep3_custom_loc.txt` | `GetAdventurerType` (`07_ep3_custom_loc.txt`) | LIOS, full copy, one `# AWR` entry for the camp purpose `camp_purpose_awr_preachers` (else the text `ADVENTURER` shows a gap for Norbert) | no, test needed |
| `common/on_action/awr_on_actions.txt` | `on_game_start_after_lobby`, `on_16th_birthday`, `on_travel_plan_movement`, `on_travel_plan_arrival`, `on_death`, `on_imprison`, `on_title_gain`, `quarterly_playable_pulse` | Append with `on_actions = { … }` | yes |
| `gfx/portraits/portrait_modifiers/awr_characters.txt` | – | Own group, priority 20 | yes, in game |

Test for the character patches:
1. `error.log` must not contain `Duplicate character id`.
2. In game, Otto, Mathilde, Nizar and Nikephoros must have their names, houses, traits, spouses and titles.
3. In the character debug tooltip, health must be 7 + modifiers.

---

Not an override: the camp purpose "Preachers" (`camp_purpose_awr_preachers`, `common/laws/awr_norbert_laws.txt`) is a new
law key with `law_group_type = camp_purpose`. Laws are a database by key; the law group (`00_realm_law_groups.txt`) only
names its default, so neither the group nor `00_realm_laws.txt` is copied. Vanilla reads the purpose almost only through
law flags (`laamp_contracts_weight_up_*`, `unlocks_*`), which the new law sets. Vanilla code that tests the six purposes
by name simply does not match it: `GetLaampDescribeType*` fall back to "wanderer", the game-start flavourisation finds no
branch (AWR sets `flavourise_camp_purpose_scholars` itself), clothing and illustration triggers use their defaults, and
the building tooltips "must be Scholars" do not name Preachers (the flag check itself passes). Law icon: none in the mod
(`gfx/interface/icons/laws/camp_purpose_awr_preachers.dds` missing; copy the vanilla `camp_purpose_scholars.dds` there).
