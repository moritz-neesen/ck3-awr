# CK3 override rules (game version 1.20.1.1)

This document tells how a mod changes vanilla content in CK3 1.20.
It also tells which method the AWR mod uses for each change.

Status: researched on 2026-10-19, section 5.1 added on 2026-10-24.
- **[file]**: the rule is written in a vanilla `.info` file.
- **[exe]**: the rule is visible in strings of `binaries/ck3.exe`.
- **[test]**: we saw the rule in our own in-game tests.
- **[wiki]**: the rule comes from the CK3 wiki and is not verified by us.

---

## 1. What is new in 1.20

1.20 ("Crozier", By God Alone) adds two override fields. Before 1.20, you could replace
events and history characters only by a full file override.

| Field | Where | Function |
|---|---|---|
| `id_override_priority = <int>` | in an event | Replaces one event with the same ID. [file, exe] |
| `history_override_priority = <int>` | in a history character | Replaces one character with the same ID. [file, exe] |

1.20 does **not** add `INJECT:`, `REPLACE:`, `TRY_INJECT:`, `TRY_REPLACE:`,
`INJECT_OR_CREATE:` or `REPLACE_OR_CREATE:`. These prefixes exist in EU5 and Victoria 3.
The CK3 1.20.1.1 executable does not contain these keywords, and vanilla does not use them. [exe]
Do not use them in CK3. The game reads `INJECT:my_key` as a new key with that literal name.

---

## 2. Basic load order

1. The game reads each folder (for example `common/decisions/`) from vanilla and from all mods together.
2. **Full file override:** if a mod has a file with the **same relative path and name** as vanilla,
   the game uses only the mod file. If two mods have the same file, the mod
   **lower in the playset** wins. [wiki]
3. The game then reads the remaining files in **ASCII order of the filename**. The source
   (vanilla or mod) does not change this order.
   Example from our test: `history/titles/k_sicily.txt` (vanilla) loads after
   `awr_titles.txt` (mod). [test]
4. Because of rule 3, a mod file does **not** win automatically. Use a filename that sorts
   in the correct position:
   - `zz_` sorts last (for LIOS).
   - `00_` sorts first (for FIOS).
5. `replace_path = "<folder>"` in `descriptor.mod` stops the game from reading the vanilla files
   in that folder. It does not apply to subfolders. The keyword exists in the
   executable. [exe] Use it only when the mod gives a full replacement for the folder.

ASCII order: digits < uppercase < `_` < lowercase. Thus `zz_` sorts after `z_`, `k_` and `awr_`.

---

## 3. Rules per content type

**LIOS** = "last in, only served": the last definition with the same key wins.
**FIOS** = "first in, only served": the first definition wins.

| Content | Rule | Notes |
|---|---|---|
| Most `common/` databases (decisions, interactions, traits, scripted effects, scripted triggers, script values, opinion modifiers, landed titles, coats of arms, …) | LIOS by top-level key | Use `zz_<mod>_<name>.txt` in the **same subfolder** as vanilla. The game writes an entry to `database_conflicts.log` (section 6). You cannot remove an object, only replace it. You cannot change only part of an object: copy the full object. [wiki, test] |
| `common/defines` | Per value inside a category | Write only the changed values, for example `NCharacter = { BASE_HEALTH = 5.5 }`. [wiki] |
| `common/on_action` | Mixed | `events`, `random_events`, `on_actions` lists are **added together**. A second `trigger` or `effect` block for the same on_action **replaces** the first one and gives an error. Add effects with your own on_action in `on_actions = { … }` (see section 5). [file] |
| `events/` (1.20+) | Highest `id_override_priority` wins | Vanilla default = 0. The same ID with the same priority is an error (section 4.1). [file, exe] |
| `history/characters` (1.20+) | Highest `history_override_priority` wins | Only the base attributes and the birth date are replaced. Date entries are added together (section 4.2). [file, exe] |
| `history/titles`, `history/provinces` | Merged by date | Date entries from all files are added together. For the **same date and the same key**, the file that loads later (ASCII order) wins. Use a later date (for example +1 day) to be safe. [test] |
| GUI types and templates (`gui/*.gui`) | FIOS | Use `00_<name>.gui`. You can replace windows only with a full file override of the named file (for example `window_character.gui`). [wiki] |
| Localization | Duplicate key → error | Put replacement keys in `localization/<language>/replace/` (or `localization/replace/<language>/`). Keys in `replace/` win and give no error. The error text is "Duplicate localization key. Key '…' is defined in both '…' and '…'". [wiki, exe] |
| Portrait genes (`common/genes`) | LIOS | Log entry "Overriding entry … for database gene database". To add new gene templates (for example new clothes), you often must replace the full vanilla gene file. [exe, wiki] |
| Portrait modifiers (`gfx/portraits/portrait_modifiers`) | Groups are added; weights decide | We add our own group with a higher priority. We do not replace vanilla groups. [test] |
| `common/holdings/holdings.txt` (new buildings in a holding) | Full file override | Two mods that add buildings to a holding are not compatible. [wiki] |

---

## 4. The two new 1.20 fields in detail

### 4.1 `id_override_priority` (events)

From `game/events/_events.info`:
- The mod event can be in a file with a different name. You do not replace the full vanilla event file.
- Vanilla events have the default priority 0. The definition with the highest value replaces all other definitions.
- Two definitions with the same ID and the same priority are an error:
  ```
  Duplicated event ID <id> with the same override priority <n> found:
  	Location A: …
  	Location B: …
  	If this is intentional for modding, make sure you give one definition a higher id_override_priority.
  ```
- **Hot-reload caveat:** if you edit a file while the game runs, the game reloads the event from
  the edited file and ignores the priority. Restart the game before you test an override.
- You must copy the full event. The override replaces the event; it does not merge blocks.
- The namespace of the vanilla event must exist. The vanilla file declares it already.

Example:
```
# events/awr_vanilla_event_overrides.txt
ep3_laamp_decision_event.1000 = {
	id_override_priority = 1
	# … full copy of the vanilla event, with AWR changes …
}
```

### 4.2 `history_override_priority` (history characters)

From `game/history/_characters.info`:
- The mod character can be in a file with a different name. You do not replace the full culture file
  (for example `italian.txt` with hundreds of characters).
- Vanilla characters have the default priority 0. The highest value wins.
- Two definitions with the same ID and the same priority are an error:
  ```
  Duplicate character id <id> found in history.
  	If this is intentional for modding, make sure you give one definition a higher history_override_priority.
  ```
  **Before 1.20, a second entry with the same ID made a duplicate character. In 1.20 it is an error.**
- **What the override replaces:** "Only the base attributes … and the date of birth".
  The base attributes are the keys at the top of the character block:
  `name, dna, female, martial, prowess, diplomacy, intrigue, stewardship, learning, trait, father, mother,
  disallow_random_traits, obscured, rite, faith, culture, dynasty, dynasty_house, ethnicity,
  give_nickname, sexuality, health, fertility, portrait_override`.
- **What the override adds:** all other content, mainly the date entries
  (`add_spouse`, `effect`, `employer`, `death`, …), is added to the vanilla entries.

Consequences:
1. Copy **all** base attributes from the vanilla character. The `.info` file does not tell
   whether a base attribute that is missing is kept or lost. Assume it is lost.
2. Copy the birth date entry (`<date> = { birth = … }`). If it has an `effect`, copy the effect too.
   It is possible that the effect then runs two times. Thus, use only effects that can run two times
   without a different result, for example flags.
3. Do **not** copy other date entries. Vanilla keeps them, and a copy runs them two times
   (for example `add_spouse` or `add_gold`).
4. Do not put `set_house`, `set_culture` or `set_character_faith_no_effect` in history. Use
   `dynasty_house`, `culture`, `faith`. [file]

Example: see `history/characters/awr_vanilla_character_patches.txt`.

---

## 5. Methods that avoid an override

Prefer these methods, because they do not break when vanilla changes:

| Need | Method |
|---|---|
| Add an effect to a vanilla on_action | `on_game_start_after_lobby = { on_actions = { awr_on_game_start_after_lobby } }` and put the effect in your own on_action. |
| Change a vanilla character at game start | A date entry with `effect = { … }` in your own on_action or event, or `history_override_priority` (section 4.2). |
| Change a title holder | A date entry in `history/titles` one day after the vanilla date. |
| Change the look of a character | Your own portrait modifier group with a weight trigger `character:<id> ?= this`. |
| Add a change to a vanilla scripted effect | There is no merge. Use a `zz_` copy of the full effect and add a call to your own effect at the start. Mark each change with `# AWR`. |


### 5.1 Pitfall: file-local definitions

Some definitions are valid only in the file where they are written.
A full-file copy keeps them. A single-entry override (a `zz_` file or an event with
`id_override_priority`) does not see them, and the game gives an error or uses 0.

| Definition | Where it is valid | What to do in a single-entry override |
|---|---|---|
| `@name = value` (script constant) | Only in its file. CK3 has no folder for global constants. | Copy each `@` line that the entry uses to the top of the `zz_` file. |
| `scripted_effect name = { … }` or `scripted_trigger name = { … }` at the top level of an event file | Only in that event file. Global ones are in `common/scripted_effects/` and `common/scripted_triggers/`. | Copy each helper that the event uses into the override event file. Keep the same name. |

How to find them before a merge:
1. Search the source file for `^@` and for `^scripted_(effect|trigger) `.
2. Search the copied entry for each name that you found.
3. Copy only the names that the entry uses.

In vanilla 1.20.1.1, 379 event files contain file-local scripted effects or triggers.
Thus, check each event override for them.

Example in AWR (Diwan merge):
- `zz_awr_diwan_00_diarch_interactions.txt` has copies of `@ai_skill_diff_lower_threshold` and `@ai_skill_diff_upper_threshold`.
- `events/awr_diwan_event_overrides.txt` has copies of the 5 `diarchy_1201_…` and `diarchy_mandates_…` helpers from `events/diarchy_events.txt`.

Note for Stellaris modders: Stellaris also has file-local `@` constants (global ones are in
`common/scripted_variables/`). File-local scripted effects and triggers are a CK3 (Jomini) feature.

---

## 6. How to verify an override

| Log (in `Documents/Paradox Interactive/Crusader Kings III/logs/`) | Text to look for |
|---|---|
| `database_conflicts.log` | `Overriding entry '<key>' for database '<db>' in '<file>'`. Each LIOS override writes one line. Use `awr_` / `zz_awr_` in the filename to find our lines quickly. |
| `error.log` | `Duplicated event ID`, `Duplicate character id`, `Duplicate localization key`, `Event … share the same id` |

The logs are empty until the game has started with the mod. Start the game with
`-debug_mode` for full error output.

After each game update, compare all `zz_` copies with the new vanilla file (for example with `diff`).
A copy that is not updated keeps the old vanilla behaviour without any error.

---

## 7. Overrides in the AWR mod

| File | Vanilla object | Method | Verified |
|---|---|---|---|
| `common/decisions/dlc_decisions/ep_3/zz_awr_laamp_decisions.txt` | `visit_local_settlement_decision` | LIOS, full copy, `# AWR` markers | yes, `database_conflicts.log` |
| `common/scripted_effects/zz_awr_visiting_poi_effect.txt` | `visiting_poi_effect` | LIOS, full copy, first lines call `awr_poi_count_effect` and `awr_aurora_poi_visit_effect` (Aurora's followers, gifts, visions) | yes, `database_conflicts.log` (first line); second line not yet tested |
| `common/scripted_triggers/zz_awr_laamp_triggers.txt` | `valid_laamp_basic_trigger` | LIOS, full copy, `# AWR` block at the end: while Aurora has `awr_hunted_strong_modifier`, rulers with opinion of the Pope +20 or more offer no contracts | no, test needed |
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
| `common/on_action/awr_on_actions.txt` | `on_game_start_after_lobby`, `on_16th_birthday`, `on_travel_plan_movement`, `on_travel_plan_arrival`, `on_death`, `on_imprison`, `on_title_gain`, `quarterly_playable_pulse` | Append with `on_actions = { … }` | yes |
| `gfx/portraits/portrait_modifiers/awr_characters.txt` | – | Own group, priority 20 | yes, in game |

Test for the character patches:
1. `error.log` must not contain `Duplicate character id`.
2. In game, Otto, Mathilde, Nizar and Nikephoros must have their names, houses, traits, spouses and titles.
3. In the character debug tooltip, health must be 7 + modifiers.

---

## Sources

- Vanilla documentation: `game/events/_events.info`, `game/history/_characters.info`,
  `game/history/_history.info`, `game/history/_provinces.info`, `game/common/on_action/_on_actions.info` (1.20.1.1)
- Strings in `binaries/ck3.exe` (1.20.1.1)
- [1.20.0 patch notes (SteamDB)](https://steamdb.info/patchnotes/25588574/): "Added history_override_priority …", "Added id_override_priority …"
- [1.20.1 patch notes (SteamDB)](https://steamdb.info/patchnotes/25870654/): "Expanded 131 .info documentation files"
- [CK3 Wiki – Modding](https://ck3.paradoxwikis.com/index.php?title=Modding&section=21)
- [CK3 Modding wiki mirror (jesec)](https://github.com/jesec/ck3-modding-wiki/blob/master/wiki_pages/Modding.md), older than 1.20
- [EU5 Wiki – Mod structure](https://eu5.paradoxwikis.com/Mod_structure), for the INJECT/REPLACE prefixes that CK3 does not have
