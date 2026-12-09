---
name: awr-implementation
description: Implement or change a feature of the CK3 mod "Alle Wege führen nach Rom" (AWR): map of the mod's systems and shared helpers, the work order for one GitHub issue, and known traps. Use before you write or change AWR script, events or localization.
---

# AWR implementation

Use this skill when you build or change something in the AWR mod (repository `moritz-neesen/ck3-awr`, local folder `Documents/Paradox Interactive/Crusader Kings III/mod/alle_wege_nach_rom` in the Proton prefix). It holds what is specific to AWR. For CK3 in general it points to the other skills:

| Need | Skill |
|---|---|
| Does an effect, trigger, scope link, modifier or on_action exist, in which scope? How does a CK3 system work? | `ck3-script-reference` |
| Change a vanilla object (file, key, priority, append) | `ck3-overrides` (our list: `docs/override_rules.md`) |
| Event text | `ck3-event-writing` |
| Decisions, tooltips, concepts, modifiers, toasts, contracts | `ck3-ui-text` |
| German text, story window, status lines | `docs/conventions.md` |

The plan for Aurora is the Claude Doc "Aurora – Plan"; each issue #44–#68 carries its plan excerpt.

## 1. Map of the mod

### Systems

| System | Main files | Flow and key state |
|---|---|---|
| **Chapter framework** (all six players) | `common/story_cycles/awr_story_<figure>.txt`, `common/scripted_effects/awr_chapter_effects.txt`, `common/scripted_triggers/awr_chapter_triggers.txt`, `common/decisions/awr_chapter_decisions.txt`, `common/customizable_localization/awr_chapter_custom_loc.txt`, `events/awr_chapter_events.txt`, `events/awr_victory_events.txt` | One story per figure. Story variables: `awr_chapter` (current chapter, 99 = done), `awr_goal_days` (auto-complete after 60 days), `awr_hold_months` (finale). Goal trigger `awr_<figure>_chapter_<n>_goal_trigger` is used by the decision and the automatic check. Complete with `awr_<figure>_chapter_<n>_complete_effect` → `awr_chapter_complete_effect` (variables, prestige, event, toast to all players). Story window text: `docs/conventions.md` "Story window text". |
| **Naples prologue** | `events/awr_naples_events.txt` (`awr_naples.1`–`.6`), `awr_naples_effects.txt` | Sergios → deathbed → takeover (creates Aurora's story) → flight. Global vars `awr_papal_legate`, `awr_nikolaos`. |
| **Road, chapter I** | `events/awr_road_events.txt`, `awr_road_effects.txt`, `awr_road_triggers.txt` | Benevento → "Which Way?" (`awr_road.9`) → harbour → Constantinople (`awr_road.7`, Hagia Sophia, ends chapter I); work phase and contracts (`awr_byz_*`); rest (`awr_rest_start_effect`). Flag `awr_road_guided`. |
| **Hunted** | `events/awr_hunted_events.txt`, `awr_hunted_effects.txt`, `awr_hunted_triggers.txt` | Tier by distance from Rome (`awr_hunted_tier`), capture roll per province (`awr_hunted_apprehend_roll_effect`), escape, kidnap, convent. Ends with chapter I (`awr_hunted_end_effect`). |
| **Travel hooks** | `awr_aurora_travel_effects.txt`, `common/on_action/awr_on_actions.txt` | `on_domicile_moved` → `awr_aurora_step_effect` (each province, also for a child) → `awr_aurora_province_effect`; arrival → `awr_aurora_arrival_effect`; pulse `awr_aurora.1` every 2 days → `awr_aurora_pulse_effect`. Vanilla province effects run only for adult rulers; that is why these hooks exist. |
| **Followers** | `events/awr_follower_events.txt`, `awr_follower_effects.txt`, `awr_follower_triggers.txt` | Each follower waits in a region (`awr_follower_<key>_here_trigger`). Flags: `awr_follower_<key>` on him, `awr_follower_<key>_joined` on Aurora. Keys: soldier, caravan, smuggler, huntsman, scholar, chaplain, merchant, bard, rider (flag `awr_steppe_rider`). Gifts: `awr_follower_perks_active_trigger = { FLAG POSITION }` in the travel hooks. Protection: `awr_follower_protected_trigger`. |
| **Chase of the light** | `events/awr_quest_events.txt` (`awr_quest.1`–`.17`), `awr_quest_effects.txt`, `events/awr_vision_events.txt` | Target and step: `awr_quest_set_target_effect`, `awr_quest_step_effect` (called from the step effect), variable `awr_quest_step`, flag `awr_quest_started`. |
| **POI count** | `awr_poi_effects.txt`, `awr_poi_triggers.txt`, `zz_awr_visiting_poi_effect.txt`, `zz_awr_poi_values.txt` | Vanilla `visiting_poi_effect` (override) → `awr_poi_count_effect` and `awr_aurora_poi_visit_effect` (follower gifts at POIs, visions). |
| **Camp** | `events/awr_camp_events.txt`, `awr_camp_effects.txt`, `common/decisions/awr_aurora_decisions.txt` | Hunts and lessons (to become events, #55). Outcomes as in vanilla feasts: desc with chance, toast, follower as icon. |
| **Steppe** | `events/awr_steppe_events.txt`, `awr_steppe_effects.txt`, `awr_steppe_triggers.txt` | Rider (variable `awr_steppe_rider` on Aurora), language scheme, romance (both 18+). |
| **Fatimid crisis, Nizar** | `awr_famine*`, `awr_fatimid*`, `awr_nizar*`, `common/situation/situations/awr_famine.txt` | See `docs/fatimid_crisis.md`, `docs/plan_nizar_chapter2.md`. |
| **Diwan merge** | `zz_awr_diwan_*`, `history/titles/awr_diwan_titles.txt`, `gui/00_awr_diwan_*` | A merged copy of the Diwan mod; see `docs/diwan_merge.md`. Do not edit without that document. |
| **Start** | `events/awr_start_events.txt`, `awr_on_game_start_after_lobby` | Game start, coming of age (`awr_start.10`). |

### Shared helpers

- `awr_log_effect = { MSG = "…" }`: a line `AWR: …` with all scopes in `debug.log`. Put one at each important step.
- `character:awr_aurora`, `character:awr_sergios` (history ids are strings: `awr_aurora`, `awr_sergios`, `awr_irene`, …). Player figures are vanilla ids: Otto 7060, Mathilde 7757, Nizar 41706, Nikephoros 1740.
- `awr_has_story_chapter_trigger = { TYPE = awr_story_aurora CHAPTER = 2 }`: "is she in chapter 2".
- `awr_follower_appoint_effect`, `awr_follower_joined_effect`, `awr_follower_count_effect`.
- Test effects: `common/scripted_effects/awr_test_effects.txt` (`awr_test_<name>_effect`), one-line scripts in `tools/run/`, decision "AWR Test Menu" (`-debug_mode`). See `docs/testing.md`.

### Naming

- Everything new starts with `awr_`: effects `awr_<system>_<what>_effect`, triggers `…_trigger`, values `…_value`, flags and variables `awr_<what>`, loc keys `awr_<system>…`.
- Event namespaces: one per system (`awr_road`, `awr_hunted`, `awr_follower`, `awr_quest`, `awr_camp`, `awr_steppe`, `awr_chapter`, `awr_vision`, `awr_test`, …). Continue the numbering of the file.
- Overrides of vanilla objects: `zz_awr_<name>.txt` in the vanilla subfolder; events with `id_override_priority`.
- Comments in the script files are German (keep the language of the file). Docs and issues are English.

## 2. Work order for one issue

1. **Understand.** Read the issue, its plan excerpt and its "Needs"/"Stream" lines. Find the system in section 1 and read its main files. Search for a similar feature in AWR (`grep -rn`) and copy its pattern before you invent one.
2. **Look up.** Check every effect, trigger, scope link, modifier and on_action that you will use (`ck3-script-reference`); check the scope where you use it. If you touch a vanilla object, choose the method with `ck3-overrides`.
3. **Write the script.** UTF-8 with BOM. Reuse the helpers. A comment above each new effect or trigger: `# Scope: …` and what it does. `awr_log_effect` at each important step.
4. **Write the text.** Events with `ck3-event-writing`, the rest with `ck3-ui-text`, both languages (`docs/conventions.md`). Run `python3 tools/check_loc.py | grep -v zz_awr_diwan`: it must report no missing key; "gleich" lines for script-only values (`$…$`, `[…]`, names) are expected. Remove loc keys that the change makes unused.
5. **Check.**
   - ck3-tiger: compare against a run before your change; only new findings in mod files count (section 3 lists the known false alarms). In a claude.ai session, Claude runs tiger in its cloud workspace: a tiger build from the current source (the release lags behind the game) and a copy of the game's text files from `ck3_reference/<version>` (the virtual machine on the laptop has too little memory). On the laptop: `pxtk validate --baseline …`.
   - A scripted test in `tests/awr_*.txt` for the new state, if it can be checked after game start or after an effect (`game/tests/_tests.info`). Run it in the console with `scripted_tests awr` (debug mode, a game loaded); the game writes a JUnit file `*_testoutput.xml`. The startup options `-scripted_tests` and `-automated_test` do not run them (tested 2026-12-09); `tools/run_scripted_tests.sh` tries `-run_console_action`.
   - A jump script for manual tests: an `awr_test_<name>_effect` and a one-line file in `tools/run/` (`docs/testing.md`).
   - State honestly what you could not test in game.
6. **Close.** Comment on the issue: what changed, which files, how to test, what is not tested. Update `docs/aurora_chapter1.md` or `docs/testing.md` if visible behaviour or tests changed, and `docs/override_rules.md` for a new override. Commit message: English, first line `<what> (#<issue>)`, then the details. In a claude.ai session the laptop repo is the working copy (shell in the virtual machine); the laptop has no GitHub login, so Claude pushes through its cloud clone with a git bundle (`git bundle create … origin/main..main`, stage, fetch, push) and then moves `origin/main` on the laptop.

## 3. Known traps

- **Scope of travel effects:** `delay_travel_plan` and other travel-plan effects need `current_travel_plan ?= { … }`; on_actions such as `on_travel_plan_start` give the character (bug fixed in `awr_rest_on_action`, 2026-12-09).
- **Perk keys are not the perk names:** many adventurer perks have their own display name on an old key ("High-stakes Bartering" = `fearful_troops_perk`, "See How It's Done" = `organized_muster_rolls_perk`, "Worldly Knowledge" = `centralization_perk`; find them with `grep -rn '"<name>"' localization/english` in the game, then the key without `_adventurer_name`). "Destination Focus" is a focus (`has_focus = wanderer_destination_focus`), not a perk.
- **Aurora is a child in chapter I:** vanilla travel and lifestyle effects often run only for adults or rulers. Use the AWR travel hooks (section 1), and test as a child.
- **History dates:** change a vanilla holder with a date one day after the vanilla date; the same date is merged, and the file that loads later wins.
- **File-local definitions:** a `zz_` copy does not see `@values` or file-local scripted effects of the vanilla file; copy them (`ck3-overrides`).
- **After a game patch:** compare every `zz_awr_*` copy and the Diwan merge with the new vanilla version; run `script_docs` again.
- **ck3-tiger false alarms in AWR:** `awr_log_effect` ("does not need macro arguments": the `$MSG$` is inside a string); `awr_diwan_titles.txt` ("two definition blocks": intended date merge); 1.21 names that the tiger build does not know yet, for example `change_prosperity_level`, `prosperity_growth_factor`, `popular_opinion_add` in a county modifier, the `holder` field of `create_dynamic_title` (check them in `ck3-script-reference` before you change anything); strict-scope warnings in vanilla `01_event_backgrounds.txt` and the Diwan files (`zz_awr_diwan_iqta_overrides.txt`) that change between runs; "`on_declared_war` expects scope:target_character" in a casus belli `on_declaration` (all 125 vanilla CBs call it the same way; the effect reads `scope:target_character` only in a Guelph/Ghibelline branch that first checks `exists = scope:requesting_character`); "`secret_exposed_notification_effect` expects scope:victim" in a secret's `on_expose` (vanilla secrets call it the same way; it reads `scope:victim` only for murder secrets); "expects list `awr_byz_created` to exist" through the test menu (`awr_test_aurora_contracts_effect`): `any_in_list` on a list that has no entry yet is false, as in vanilla `pam_seeded_cardinals` (issue #71). Parallel work: one git worktree and branch per issue; scripted tests that change the game state get keys with `awx_`, so `scripted_tests awr` runs only read-only checks.
- **Two copies of the mod:** `~/projects/alle_wege_nach_rom` is an empty old folder; the real mod is the one in the CK3 user folder.
