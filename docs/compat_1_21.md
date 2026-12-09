# Compatibility scan: CK3 1.21.0 "Florin" / Silk and Silver

Scan date: 2026-11-29 (second scan, replaces the first one).
Method: object-by-object diff of two full game copies (`~/ck3_reference/1.20` = 1.20.1, `~/ck3_reference/1.21` = 1.21.0;
the installed game is identical to the 1.21 copy in `common/` and `events/`). Every line below was checked in the game
files. Patch notes were used only to find places to look.
The new Diwan download (Workshop 3822970988, "for CK3 1.21", 326 files) was compared with our merged copy.

Numbers: vanilla `common/` 1431 files changed, 346 added, 19 removed; `events/` 350 changed, 34 added;
`gui/` 107 changed; `history/` 585 changed; 2114 English loc keys removed.

The work is split into GitHub issues #1–#19 (parent issue #42). This file stays the report of the scan.

Legend: **BREAK** = error or wrong behaviour in 1.21. **MERGE** = our copy of a vanilla object is out of date.
**DESIGN** = works, but a decision is necessary. **OK** = checked, no action.

## 1. Result in short

- Our own AWR code (Aurora, Nizar, Naples, Hunted, chase, chapters) has few hard breaks: all 66 titles, 12 characters,
  13 POI types, all on_actions, GUI types and data functions that we use still exist.
- Most breaks are in the files that we copied from Diwan 1.0.0 (written for 1.20) and in `gui/hud.gui`.
- Diwan itself has a new, much larger version for 1.21. The decision "re-merge the new Diwan or port the old one"
  comes first, because it decides how much of section 3 is work at all.

## 2. Breaks in AWR-own files

| File | Problem (1.20 -> 1.21) | Fix |
|---|---|---|
| `common/defines/iqta_defines.txt` | BREAK. Vanilla `NGovernment.GOVERNMENT_TYPES` has the new entry `"merchant_government"`. Our list replaces the vanilla list and does not have it. | Add `"merchant_government"` (new Diwan also adds `"iqta_desert_government"`). |
| `history/titles/awr_titles.txt` (`c_napoli`) | BREAK. Vanilla moved Sergios V from `1053.1.1` to `1053.4.1` (and `968.1.1` to `969.1.1`). Our entry `1053.1.2` is now earlier than vanilla, thus Sergios V is count again. | Use `1053.4.2`. |
| `common/situation/situations/awr_famine.txt` (Fatimid crisis, famine; rechecked 2026-11-29) | BREAK. Removed modifier keys, each in both phases: `tax_mult` (lines 136, 143, 178, 185), `development_growth_factor` (137, 144, 179, 186), `county_opinion_add = -10` (138, 145, 180, 187), `monthly_county_control_growth_factor` (133, 175). Removed icon `county_modifier_development_negative.dds` (127, 169). | `all_tax_mult`; `prosperity_growth_factor`; `popular_opinion_add` (range is now -4..+4, thus -10 must become about -1 or -2); `monthly_control_change_mult`; icon `county_modifier_prosperity_negative.dds`. |
| `common/scripted_effects/awr_famine_effects.txt` | BREAK. `development_level > 0` (lines 167, 171) and `change_development_level = -$DEV$` (193) do not exist. | `prosperity_level`, `change_prosperity_level`. Check the size of `DEV`: compare with the vanilla 1.21 prosperity numbers. |
| `localization/*/awr_fatimid_l_*.yml:81` (`AWR_FAMINE_IMPACT_EFFECTS`) | Text says "development loss" / "Entwicklungsverlust". | "prosperity" / the German vanilla word for it. |
| `zz_awr_mpo_decisions.txt` (`mpo_gok_world_conquest_decision`) | MERGE. Vanilla: `order_by = development_level` -> `prosperity_level` (3x), tooltips `gok_*_lose_development_tt` -> `gok_*_lose_prosperity_tt`, trigger order changed. | Copy the 1.21 object again, then apply the `# AWR` lines. |
| `zz_awr_laamp_decisions.txt` (`visit_local_settlement_decision`) | MERGE. `has_ep3_dlc_trigger` -> `has_playable_adventurer_dlc_trigger`. | Change one line. |
| `zz_awr_middle_europe_decisions.txt` (`establish_the_electorate_of_saxony_decision`) | MERGE. New line `sort_order = 100`. | Add the line. |
| `zz_awr_visiting_poi_effect.txt` (`visiting_poi_effect`) | MERGE. New vanilla block: +25 stewardship XP for cultures with `stewardship_gain_from_foreign_poi` in a foreign-culture province. | Add the block. |
| `gui/hud.gui` (full copy) | MERGE. 810 lines changed in vanilla; our copy has 3 AWR lines. Removed names in our copy: `map_mode_1`..`map_mode_20`, `ShouldShowBlocInHUD`, `GetPlayer.GetLiege.GetDiarchy`, `county_development`. | Take the 1.21 file and apply the 3 AWR lines again. |
| `gui/interaction_modify_vassal_window.gui` (full copy, from Diwan) | MERGE. 15 lines changed in vanilla. New Diwan does not replace this window any more (it uses `gui/00_iqta_types.gui`). | See section 3. |

Checked, no action:
- `house.house_power_score` (`awr_chapter_triggers.txt:257, 268`): the script value was removed, but it is now a code value
  of the house scope and vanilla uses it 45 times. `define:NHouse|POWERFUL_HOUSE_MINIMUM_POWER` is still 40.
  The old script value is now `administrative_house_power_score`.
- `zz_awr_poi_values.txt`, `zz_awr_spymaster_values.txt`, `zz_awr_interaction_triggers.txt`,
  `zz_awr_diarchy_scripted_effects.txt`: the vanilla objects did not change.
- Fatimid crisis, other files (`awr_famine_events.txt`, `awr_famine_triggers.txt`, `awr_famine_projects.txt`,
  `awr_fatimid_events.txt`, `awr_fatimid_effects.txt`, `window_awr_famine.gui`): no removed name; the situation and
  great project formats did not lose a key that we use.
- `has_building_with_flag = { flag = travel_point_of_interest_wonder / _martial }` (`awr_poi_triggers.txt`): still valid.
- Own GUI files (`awr_story_banner.gui`, `window_awr_famine.gui`, scripted widgets): no removed type, template or function.
- Localization: no removed vanilla key or game concept is used by AWR-own texts.
- Province IDs that we use: no ID was given to another place. `province:2575` is still the city of Rome (see 4).

## 3. Diwan

### 3.1 The old merged copy (Diwan 1.0.0 for 1.20) in 1.21
- 27 of our `zz_awr_diwan_*` objects are copies of vanilla objects that changed (examples: `revoke_title_interaction` -26 +81,
  `support_candidacy_interaction` -22 +35, `give_noble_family_title_effect` +38, `petition_liege_decision` -31 +31,
  `nation_fracturing_faction` +17, all clan succession laws, events `petition_liege.0101 / .9000 / .9001`).
- Removed names that these files use: `development_level`, `flag:development`, `flag:county_opinion`, `county_opinion`,
  `county_opinion_add`, `development_growth_factor`, `character_capital_county_monthly_development_growth_add`,
  `*_development_progress_loss`, `medium_development_level`, `city_construction_is_castle`,
  `city_construction_is_temple_citadel`, `admin_tradeport_obligation_bonus`, `syphon_treasury_gold_gain_*`,
  scripted trigger `is_governor`, script value `governor_efficiency`.
- `history/titles/awr_diwan_titles.txt`: 32 of 75 titles changed in vanilla, but only `change_development_level` ->
  `change_prosperity_level`. Our file has no such lines (we add only holders/governments), thus OK. Regenerate it only
  if the generator copies vanilla lines.

### 3.2 The new Diwan (for 1.21)
- Size: 1544 objects that we do not have (old copy: about 500). Of our 502 Diwan objects, 90 are the same, 59 changed,
  353 are gone (338 of them are the old title-holder flavorization, replaced by 390 new entries).
- Structure: `zzz_` single overrides, its changes are marked `# IQTA MOD` (1336 markers). It no longer replaces whole
  vanilla files, except `gui/window_character.gui` and `gui/window_succession_change_law.gui`.
- New content: Caliphate situation (`iqta_caliphate_situation`, own window and map titles), Diwan council
  (10 positions, 20 tasks), harem and concubine market, Mamluks (3490 loc lines of titles), Dawla, desert government
  `iqta_desert_government` with 3 nomad situations, 439 domicile objects, music, a game rule, 54 modifiers.
- Conflicts with AWR:
  - It hooks `on_death`, `on_combat_end_winner`, `quarterly_playable_pulse` (we also do; both append, thus OK).
  - It converts Clan realms at game start and quarterly again. We replaced this with title history (plan B). The same
    change is necessary again.
  - The Caliphate situation touches the Fatimids, thus Nizar's story and the Fatimid crisis. DESIGN.
  - `gui/window_character.gui` full replacement: we do not change this window. OK.
  - German localization does not exist for the new texts (about 5500 lines English).

## 4. Map and history

- Rome is split. `c_roma` now has the capital `b_vaticano` (province 2577) and is held by the Pope.
  New `c_roma_urbs` has `b_roma` (province 2575, Ostia, Palo) and is held by `frangipani_11` below `k_papal_state`.
  - `title:c_roma.title_province` (convent, Hunted distance): now the Vatican. OK, that is what we want.
  - `title:c_roma.holder.top_liege` (chapter goal, Nizar story): means the Vatican county. DESIGN: must the goal also
    include `c_roma_urbs`?
  - `awr_follower_triggers.txt:112` `NOT = { county = title:c_roma }`: add `c_roma_urbs`.
  - `awr_poi_triggers.txt:19, 41` `province:2575`: still the city, but the Pope's seat is 2577.
- `e_italy` (-173 +320), `e_byzantium` (-138 +292), `e_arabia` (+533) title trees changed (new baronies and counties).
  All titles that we use still exist with the same de jure chain and capital, except `c_roma`.
- `c_mainz`: liege `e_hre` -> `d_et_mainz` (Otto story: check the vassal picture).
- Naples: two new landless merchant houses have their capital in `c_napoli`
  (`c_merchant_starting_ben_shefatiah_capua`, `c_merchant_starting_ben_paltiel_capua`). Check them at the Takeover.
  A house "ben Shabbetai" sits in Siracusa; our caravan master has the same name.
- Holders in 1066 of all other titles that we use: not changed.
- Our 5 character overrides and 1 province override: vanilla did not change these entries.

## 5. New vanilla content that overlaps our stories (DESIGN)

- Situation `guelph_ghibelline` starts in history on 1059.4.13 (with the Silk and Silver DLC), phase
  `in_nomine_domini`. It has catalysts for excommunication, antipopes, "Rome occupied" and imprison/abduct of the
  other party. It overlaps Mathilde, Otto and Aurora's Pope.
- Merchant and republic governments (`government_is_merchant`, `government_is_republic`). Our capture roll and
  follower triggers do not know them. Merchants are landless with a domicile, like adventurers.
- Adventurers are base game now: `has_ep3_dlc_trigger` -> `has_playable_adventurer_dlc_trigger` in the camp officers
  and decisions. `is_landless_adventurer` now also needs `is_landed = no` and `has_domicile = yes`.
  `landless_adventurer_government` lost `council = no` and got `government_uses_landless_lifestyle_perks`.

## 6. Balance for Aurora

Experience:
- NEW: `poi_lifestyle_experience_effect` divides the XP of a sight by 2 / 3 / 4 / 5 after 10 / 20 / 30 / 40 visited
  sights (`var:visited_pois_lifestyle_var`, never reset). 1.20 had no such rule. The base values
  (`travel_medium_xp` and so on, which we override in `zz_awr_poi_values.txt`) did not change.
  The chase with scenic routes reaches 40 sights early, thus most of the route gives one fifth. DESIGN.
- `learn_on_the_job_percentage` 20 -> 10. `inspection_success_chance_value` 100 -> 40.

Gold (adventurer economy is about one quarter):
- Camp buildings 60/120/180/240/300/360 -> 15/30/45/60/75/90. Pavilion 200/350/500 -> 50/90/130.
- Adventurer gold rewards: minor 25 -> 15, medium 50 -> 20, major 80 -> 30, massive 120 -> 40, monumental 180 -> 60.
  Contract gold 50/75/100 -> 15/20/25. `see_how_its_done_gold_reward_value` 20 -> 2 (our Dobroslav gift uses it).
  `adventurers_make_local_deals_option_value`: loot / 4 -> loot / 10.
- `purchase_land_county_cost_value` 400 -> 200. Estate 1000 -> 250. Travel option costs halved. Camp party 15 -> 10.
- Our fixed amounts are now high: start gold 75, Dobroslav bribe 50, handover reward 500 (`awr_hunted_events.txt`).

Perks and traits that our follower gifts copy:
- Far and Wide: opinion 10 -> 5. Travel Companion: 15 -> 10. Local Inspection: settled rulers get typed tax
  (`mining_tax_mult`) in place of `domain_tax_mult`. `lifestyle_hunter` same-trait opinion 10 -> 5.
  `lifestyle_blademaster` popular opinion +2/+3/+5 -> +1/+1/+3. `wanderer_destination_prestige_value` 50, new: 25 for merchants.

War and capture:
- `ep3_laamp_apprehend_adventurer_cb` now uses the generic `on_victory/on_defeat_aggressive_war_effect`. Defeat still
  imprisons the adventurer (`rightfully_imprison_character_less_verbose_effect`) and takes gold and artifacts.
  Our `on_imprison` hook still fits.
- Men-at-arms have a new field `control_value` (cultural types: 4). Our three types work without it.
- `abduct` scheme: not changed. `murder`: small change.

## 7. Renames to remember

| 1.20 | 1.21 |
|---|---|
| `development_level`, `change_development_level`, `*_development_*` values | `prosperity_level`, `change_prosperity_level`, `change_prosperity_progress` |
| `county_opinion`, `county_opinion_add` | `popular_opinion`, `popular_opinion_add` (range -100..100, shown as 9 levels) |
| `monthly_county_control_growth_*`, `..._decline_*` | `monthly_control_change`, `monthly_control_change_mult`, `control_baseline_add` |
| `tax_mult` | `all_tax_mult` and typed: `agricultural_`, `urban_`, `commerce_`, `maritime_`, `mining_`, `religious_`, ... `_tax_mult` |
| `every_special_building_province` | `every_special_district_province` |
| script value `house_power_score` | code value `house.house_power_score`; script value `administrative_house_power_score` |
| `has_ep3_dlc_trigger` (adventurer content) | `has_playable_adventurer_dlc_trigger` |

## 8. Not checked (needs a game start)

- `error.log` and `database_conflicts.log` after the fixes of section 2.
- Naples Takeover with the two merchant houses in the county.
- Does an adventurer have a council now (`council = no` was removed)? Effect on Irene and the camp cleanup.
- Guelph/Ghibelline events for the Pope, Mathilde and Otto in the first years.
- Aurora's XP curve on the chase.

## 9. Decisions (user, 2026-11-29) - recorded only, nothing is changed yet

1. **Diwan:** replace the old merged copy with the new version (merge the new Diwan again). Consequences: plan B
   (Diwan from title history, no conversion at game start) must be applied again; the Caliphate situation must be
   fitted to Nizar and the Fatimid crisis; German texts for the new content; `interaction_modify_vassal_window.gui`
   full copy can go.
2. **Rome:** both. "Holds Rome" means `c_roma` (Vatican) and `c_roma_urbs` (city). Also exclude both counties in
   `awr_follower_triggers.txt:112`.
3. **Guelphs and Ghibellines:** keep the vanilla situation and use it for Mathilde and Otto.
4. **Gold:** bring our fixed amounts in line with vanilla 1.21 (about one quarter): start gold, bribe, handover
   reward, and other literal amounts (`awr_hunted_events.txt` 8, `awr_fatimid_*` 3, `awr_famine_effects.txt` 2,
   `awr_wars.txt` 2, `awr_naples_effects.txt` 1, `awr_maa_types.txt`).
5. **Aurora is treated more softly than vanilla:** the sight-XP reduction is softer for her, and the adventurer gold
   nerfs are softer for her too. The exact numbers are open.

Order: section 2 -> Diwan merge -> hud.gui -> Rome -> gold and XP for Aurora -> Guelphs and Ghibellines for Mathilde/Otto.
