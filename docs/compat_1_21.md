# Compatibility scan: CK3 1.21.0 "Florin" / Silk and Silver

Scan date: 2026-11-29. Installed game: `release/1.21.0` (files of 18 Nov, 13 files of the 20 Nov hotfix). Mod state: commit `b5fd083`, written for 1.20.1.1.
Method: static comparison only. The mod was **not** started on 1.21 yet (the last 1.21 run had no mods enabled).
No copy of the 1.20 vanilla files exists, so "vanilla changed" is inferred from our `zz_` copies (they are 1.20.1.1 plus our marked changes).

Checks that were run (scripts in the session scratch folder, not in the repo):
1. Every object in a `zz_` file against the same object in vanilla 1.21 (392 objects).
2. `gui/hud.gui`, `gui/interaction_modify_vassal_window.gui` and the four event overrides against vanilla.
3. Every identifier in `common/`, `events/`, `history/`, `gui/` of the mod against all identifiers of vanilla 1.21 (about 517,000) and against `ck3.exe` strings.
4. Typed references: titles, characters, dynasties, houses, cultures, faiths, provinces, events, traits, modifiers, casus belli, court positions, event backgrounds, themes, perks, governments, schemes, stories, points of interest, regions, laws, on_actions, arguments of vanilla scripted effects and triggers.
5. Localization: `$key$` references, game concepts, `replace/` keys. Graphics paths.

Result of 4 and 5: **all names still exist** (no missing title, character, event, trait, culture, faith, province ID, concept or loc key). The problems are in the points below.

## A. Breaks the mod (fix first)

| # | What | Where in the mod | Why |
|---|---|---|---|
| A1 | `NGovernment.GOVERNMENT_TYPES` | `common/defines/` (Diwan) | Our list replaces the vanilla list and has no `merchant_government`. Add it (and keep `iqta_government`). |
| A2 | Naples holder | `history/titles/awr_titles.txt` | Vanilla moved Sergios V from 1053.1.1 to **1053.4.1**. Our entry is 1053.1.2, so vanilla now wins and Sergios Valerian does not hold Naples. Use 1053.4.2 or later. |
| A3 | `gui/hud.gui` | full-file copy | 816 lines differ. 17 `hud_maintab` textures we reference are gone, `ShouldShowBlocInHUD` is gone. Copy the 1.21 file again and insert the `awr_story_banner = {}` line (block `in_progress_systems` still exists). |
| A4 | `gui/interaction_modify_vassal_window.gui` | full-file copy (Diwan) | 168 lines differ. Merge the Diwan block into the 1.21 file. |
| A5 | Development is now Prosperity | `awr_famine_effects.txt` (`development_level`, `change_development_level`), `awr_famine.txt`, `iqta_themes.txt`, `zz_awr_mpo_decisions.txt`, Diwan `zz_` files, event overrides | Vanilla script no longer uses `development_level`, `change_development_level`, `development_growth_factor`, `*_development_progress_loss`, `medium_development_level`. New names: `prosperity_level`, `change_prosperity_level`, `prosperity_growth_factor`, `*_prosperity_progress_loss`, `medium_prosperity_level`. Icon `county_modifier_development_negative.dds` is now `county_modifier_prosperity_negative.dds`. |
| A6 | County opinion is now Popular opinion | `awr_famine.txt`, Diwan tax collector, petition, faction files | `county_opinion_add` → `popular_opinion_add`; `county_opinion` → `popular_opinion`. Scale is now −4 to +4, so `-10` is far too much. |
| A7 | Control modifiers | `awr_famine.txt`, `iqta_themes.txt`, Diwan tax collector | `monthly_county_control_growth_factor` does not exist any more. New family: `monthly_control_change*`, `monthly_control_change_when_above/below_baseline_*`. Control now moves to a baseline (−10 to +10). |
| A8 | Taxes | `awr_famine.txt` (`tax_mult` in a county modifier) | Taxes are split by type (`urban_tax_mult`, `commerce_tax_mult`, `civic_tax_mult`, …; `domain_tax_mult`, `vassal_tax_mult`). `monthly_income` is split: `monthly_income` for characters, `monthly_tax` for provinces. Check each use. |
| A9 | Event overrides | `events/awr_diwan_event_overrides.txt` | `petition_liege.0101/.9000/.9001` changed in vanilla (prosperity, popular opinion). `diarchy.1201` moved to `events/diarchy_events/diarchy_events.txt`; copy again with its file-local effects. |
| A10 | Diwan government | `common/governments/iqta_government_types.txt` | Rules `city_construction_is_castle` and `city_construction_is_temple_citadel` do not exist any more. 1.21 governments have new keys (`build_queue_reserve_categories`, `holding_build_gold_cost`, `district_build_gold_cost`, `gold`, `government_uses_governor_efficiency`, `title_maa_setup`). Compare with the 1.21 `administrative_government` and `clan_government`. |
| A11 | Diwan contract | `iqta_themes.txt` | `admin_tradeport_obligation_bonus` does not exist any more. |

## B. Vanilla objects we override that changed in 1.21 (re-merge)

| Our file | Object | Vanilla change to take over |
|---|---|---|
| `zz_awr_laamp_decisions.txt` | `visit_local_settlement_decision` | `has_ep3_dlc_trigger` → `has_playable_adventurer_dlc_trigger` (adventurers are now base game). |
| `zz_awr_visiting_poi_effect.txt` | `visiting_poi_effect` | New block: stewardship XP for cultures with `stewardship_gain_from_foreign_poi`. |
| `zz_awr_mpo_decisions.txt` | `mpo_gok_world_conquest_decision` | `is_shown` reordered, development → prosperity (3 `order_by`, 2 tooltips). |
| `zz_awr_middle_europe_decisions.txt` | Electorate of Saxony | Vanilla added `sort_order = 100`; rest is our Anno 1066 version. Low priority. |
| Diwan: `revoke_title_interaction` | | Large vanilla change (republic rules, Guelph/Ghibelline modifiers, treasury on abandoning land). |
| Diwan: `support_candidacy_interaction` | | `has_order_of_succession = appointment`, `scope:major_influence_option`. |
| Diwan: `diarch_syphon_treasury_interaction` | | New `unlock_syphon_treasury_interaction` parameter, prosperity names. |
| Diwan: `GetGovernmentIcon`, `GetGovernmentTypeIcon` | | New merchant government entries. |
| Diwan: `convert_to_administrative_decision`, `convert_to_feudalism_from_administrative_decision` | | `decision_group_type = realm`, republic conditions, prosperity. |
| Diwan: `petition_liege_decision` | | Prosperity and popular opinion petitions. |
| Diwan: `nation_fracturing_faction` | | Guelph/Ghibelline and republic blocks, popular opinion. |
| Diwan: 8 succession laws | | Merchant and adventurer government flags; clan partition laws now `always = no`, indexes +1. |
| Diwan: `give_noble_family_title_effect` | | New `liege = $LIEGE$` argument, republic branch, county tier. |
| Diwan: 4 tax collector obligations | | Renamed modifiers; MAA maintenance −0.05 (was −0.1). |
| Diwan: 333 `title_holders` flavorization entries | | No vanilla change found (only our `iqta_government`). |

Unchanged in vanilla (only our lines differ): `update_diarchy_swing_with_perspective_effect`, `imprison_neutral_is_valid_showing_failures_only_triggers_trigger`, `spymaster_find_secrets_secret_discovery_chance`, the 7 POI script values, `vizierate`, `clan_tax_slot`, `change_to_administrative_effect`, `change_authority_effect`.

The Diwan workshop folder (3822970988) is now **empty** on this computer. We cannot compare with a 1.21 version of Diwan from here.

## C. Map and history

- **Rome is split.** `c_roma` is now the Vatican county (capital `b_vaticano`, province 2577, with Sutri, Paterno, Farfa). The city (province 2575, Ostia, Trastevere) is the new `c_roma_urbs`. The Catholic holy site stays in `c_roma`.
  - `awr_holds_rome_trigger` (finale, "the city of Rome") tests `c_roma` = Vatican. Decide: Vatican, city, or both.
  - Hunted distance, convent, vision exclusion use `c_roma`: still correct.
- Removed counties: Orbetello, Tivoli, Foggia (now Capitanate). We do not use them. New duchy `d_upper_lombardy` is in region `world_europe_south_italy`.
- Province history was restructured (districts replace building lists; `province_mapping` removed). Our `2690 = { 1066.1.1 = { holding = church_holding } }`: vanilla has no dated `holding` lines any more. Test in game; if it fails, set districts.
- Title history now has `change_prosperity_level` lines per county.
- Vanilla characters we patch (7060, 7757, 41706, 1740, 3096) still exist. Nizar (41706) now has vanilla stats and `education_learning_2`; our patch replaces them.
- New 1066 bookmark "Channels of Commerce" (default with the DLC). Start date is still 1066.9.15.

## D. New vanilla content that overlaps our stories

- **Guelphs and Ghibellines situation** (`guelph_ghibelline`, northern Italy) starts in 1066 with phases In Nomine Domini, Dictatus Papae, Concordat of Worms. Starting participants include **Mathilde (7757)**, Godfrey the Bearded, Welf IV, Otto of Nordheim. This is vanilla's Investiture Controversy. It overlaps Mathilde's story and Otto's chapter IV "Investitur". Northern Italian titles now have `can_create = { gg_can_create_northern_italian_titles_trigger = yes }`.
- **Republic and merchant governments** (`merchant_government`, patrician families, trade posts, trade leagues). Venice, Genoa, Amalfi and others change. Republic rulers cannot imprison republic characters without a reason.
- A hegemony title replaces the old "Restore Carolingian Borders" decision (`h_carolingian`).

## E. Balance: adventurers and gold (Aurora)

- Adventurers are base game now. Gold income for them was rebalanced and starting gold is much lower.
- Camp building costs are now 15 / 30 / 45 / 60 / 75 / 90 gold per tier (our plan doc says 60 / 120 / 180: about 4 times less now). Pavilion 2/3/4: 50 / 90 / 130.
- Contract gold values: tiny 10, minor 15, medium 20, major 30.
- `see_how_its_done_gold_reward_value` is **2** gold per point of interest (our doc says 20). Dobroslav's gift uses this value.
- XP values for points of interest are unchanged (25 / 50 / 100 / 300, ×1.5, ×1.3 with Been There Done That).
- Our fixed gold amounts are now too high by a factor of about 4 to 10: Flight +75; Dobroslav bribe 50; Hunted events 25 / 30 / 40 / 60 and +40; **handover to Rome +500**; Fatimid events 200; famine 50; `awr_bribe_guard_cost_value`; war cost 200 in `awr_wars.txt`; Valerian Guard `buy_cost` 50.
- Men-at-arms: cheaper to recruit, more expensive in peace. `awr_turkish_defectors` uses vanilla maintenance values, so it follows.
- Apprehend war: vanilla now transfers all titles on attacker victory; defeat still imprisons the adventurer (our capture chain still works by `on_imprison`).
- Abduct: full opinion penalties now apply (also to family and friends of the victim).

## F. Still valid (checked)

`on_domicile_moved`, `on_travel_plan_start/arrival/movement` (movement still adult-only), `add_travel_waypoint`, `players_use_planner`, `move_domicile`, `delay_travel_plan`, `start_tributary` with `tributary_settled`, `history_override_priority`, `id_override_priority`, `on_vassal_assigned/removed`, all camp officer positions and `camp_unlocks_*` parameters, all province IDs in our POI trigger (the vanilla POI tracker condition is unchanged), all counties of the chase for the light and of the India round trip.

## G. Not checked (needs a game start)

- GUI data functions in our own windows (`awr_story_banner.gui`, `window_awr_famine.gui`, Diwan types).
- Great project, situation and subject contract formats beyond key names.
- Everything at run time: read `error.log` after the first start with the mod on 1.21.

## Suggested order

1. A1, A2, A3 (game starts, Naples correct, HUD works).
2. A5–A8 in our own files (famine), B rows for Aurora (`visit_local_settlement_decision`, `visiting_poi_effect`, GoK decision).
3. Start the game, read `error.log`.
4. Diwan re-merge (A4, A9–A11, B) – the largest part.
5. Decisions: Rome trigger (C), gold rescale (E), Guelph/Ghibelline overlap (D).
