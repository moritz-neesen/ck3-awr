---
name: ck3-overrides
description: Decide how a Crusader Kings III mod changes vanilla content (full file, single key, priority field, append or merge) and how to verify it; use before you copy or change any vanilla object.
---

# CK3 overrides: by file or by key

Use this skill before a mod changes a vanilla object: a decision, an event, a scripted effect, an on_action, a character, a title, a GUI window, a localization key. It tells you which method the game supports for that content, how to write it, and how to check that it works.

State: CK3 **1.21.1.1**. Checked on 2026-12-09 against the vanilla `.info` files, the strings in `binaries/ck3.exe`, and the logs of a real game start with a large mod.

Evidence tags:
- **[info]** a vanilla `.info` file says it.
- **[exe]** a string in `ck3.exe` shows it (keyword or error text).
- **[log]** `database_conflicts.log` or `error.log` of a real game start shows it.
- **[test]** we saw it in our own in-game tests.
- **[wiki]** the CK3 wiki says it; not verified by us.

In the AWR repository, `docs/override_rules.md` lists the overrides that the mod has now.

## 1. Choose the method

Go down the list and take the first method that works:

1. **No override:** append or add (section 5). Example: your own on_action called from a vanilla one, a history date entry one day later, your own portrait modifier group.
2. **Priority field:** for events (`id_override_priority`) and history characters (`history_override_priority`). Section 4.
3. **Single key (LIOS):** a `zz_<mod>_<name>.txt` file in the same subfolder, with a full copy of the one object. Section 3.
4. **Full file:** a file with the same relative path and name as vanilla. Use it only when nothing else works (a GUI window, a gene file). It blocks every later vanilla change to that file.

Never use `INJECT:`, `REPLACE:`, `TRY_INJECT:`, `TRY_REPLACE:`, `INJECT_OR_CREATE:` or `REPLACE_OR_CREATE:`. They exist in EU5 and Victoria 3, not in CK3. The 1.21.1.1 executable has none of these keywords. [exe] The game reads `INJECT:my_key` as a new key with that literal name.

## 2. Load order

1. The game reads each folder (for example `common/decisions/`) from vanilla and all mods together.
2. **Same relative path and name as a vanilla file:** the game reads only the mod file. If two mods have the same file, the mod lower in the playset wins. [wiki]
3. The game reads the files in **ASCII order of the file name**. The source (vanilla or mod) does not change the order. [log]
   ASCII order: digits < uppercase < `_` < lowercase. Thus `zz_` sorts after `z_`, `k_` and `awr_`; `00_` sorts first.
4. A mod file does not win automatically. Choose the file name for the rule of the content (`zz_` for LIOS, `00_` for FIOS).
5. `replace_path = "<folder>"` in `descriptor.mod` stops the game from reading the vanilla files of that folder, not its subfolders. [exe] Use it only for a full replacement of a folder.

## 3. Rules per content type

**LIOS** = "last in, only served": the last definition of a key wins. **FIOS** = "first in, only served": the first definition wins.

| Content | Rule | How | Evidence |
|---|---|---|---|
| `common/` databases: decisions, character interactions, scripted effects, scripted triggers, script values, laws, casus belli, council positions and tasks, court positions and tasks, men-at-arms types, traits, factions, doctrines, domicile types, subject contracts, tax slots, house unities, customizable localization, combat phase events, diarchy types, puppets, … | LIOS by top-level key | `zz_<mod>_<name>.txt` in the same subfolder; full copy of the object. You cannot remove an object, and you cannot change part of an object. | [log] each folder in the list wrote `Overriding entry` lines |
| `common/defines` | per value inside a category | Write only the changed values: `NCharacter = { BASE_HEALTH = 5.5 }` | [wiki] |
| `common/on_action` | lists are added, blocks are not | `events`, `random_events`, `on_actions` of the same on_action are added together. A second `trigger` or `effect` block for the same on_action is a conflict. Append effects with your own on_action (section 5). | [info] `_on_actions.info` |
| `events/` | highest `id_override_priority` wins | Section 4.1 | [info, exe, log] |
| `history/characters` | highest `history_override_priority` wins | Section 4.2 | [info, exe, log] |
| `history/titles`, `history/provinces` | merged by date | Date entries from all files are added together. For the same date and key, the file that loads later wins. Safer: a date one day later. | [log, test] |
| `common/holdings`, `common/districts` (new in 1.21) | holdings list districts, districts list buildings | To add a building, override the one district object (LIOS assumed, check the log). In 1.20 you needed a full copy of `holdings.txt`; that is no longer necessary. A building listed twice in one district is an error. | [info] `_districts.info`; [exe] `Duplicate district building type` |
| `common/landed_titles` | unclear | The exe has `Duplicate landed title name`. Do not redefine a vanilla title; change it with history or effects. If you must, test it and read `error.log`. | [exe]; [wiki] says LIOS |
| GUI types and templates (`gui/*.gui`) | FIOS | Your own `types` block in `00_<mod>_<name>.gui`. A window can only be replaced with a full copy of its file. The exe reports `Type '…' already registered at …` and `Template '…' already registered at …`. | [wiki, exe] |
| Localization | duplicate key = error | Replacement keys go in `localization/<language>/replace/` (or `localization/replace/<language>/`). Keys there win without an error. | [exe] `/replace/`, `Duplicate localization key. Key '…' is defined in both '…' and '…'.` [log] |
| Portrait genes (`common/genes`) | LIOS per gene; templates inside a gene: duplicate = error | New templates (for example clothes) often need the full vanilla gene file. | [exe] `Overriding entry '…' for database gene database`, `duplicate gene template name` |
| Portrait modifier groups (`gfx/portraits/portrait_modifiers`) | FIOS per group name | Add your own group with its own name and priority; do not reuse a vanilla group name. | [exe] `Portrait Modifier Pack '…' already exists, ignoring second occurence` |
| Fonts | FIOS | | [exe] `Font '…' already exists, using the current one` |

## 4. The priority fields

### 4.1 `id_override_priority` (events)

- The override can be in any file; you do not copy the vanilla event file.
- Vanilla events have priority 0. The highest value wins.
- The same ID with the same priority is an error: `Duplicated event ID <id> with the same override priority <n> found: … If this is intentional for modding, make sure you give one definition a higher id_override_priority.` [exe]
- Copy the full event. The override replaces it; blocks are not merged.
- The vanilla file declares the namespace already.
- Hot reload ignores the priority: restart the game before you test.

```
# events/<mod>_vanilla_event_overrides.txt
ep3_laamp_decision_event.1000 = {
	id_override_priority = 1
	# full copy of the vanilla event, with the changes marked
}
```

### 4.2 `history_override_priority` (history characters)

- The override can be in any file; you do not copy the culture file.
- Vanilla characters have priority 0. The highest value wins.
- The same ID with the same priority is an error: `Duplicate character id <id> found in history. If this is for modding, make sure you give one definition a higher history_override_priority. Otherwise combine the duplicates into a single definition.` [exe]
- The override replaces **only the base attributes and the birth date**: `name, dna, female, martial, prowess, diplomacy, intrigue, stewardship, learning, trait, father, mother, disallow_random_traits, obscured, rite, faith, culture, dynasty, dynasty_house, ethnicity, give_nickname, sexuality, health, fertility, portrait_override`. [info]
- All other entries (date entries such as `add_spouse`, `effect`, `employer`, `death`) are **added** to the vanilla entries.

Thus:
1. Copy all base attributes. Assume that a missing one is lost.
2. Copy the birth date entry. If it has an `effect`, the effect can run two times: use only effects that give the same result when they run two times (for example flags).
3. Do not copy other date entries; they would run two times.
4. Use `dynasty_house`, `culture`, `faith` in history, not `set_house`, `set_culture`, `set_character_faith_no_effect`.

## 5. Methods without an override

| Need | Method |
|---|---|
| Add an effect to a vanilla on_action | `on_game_start_after_lobby = { on_actions = { <mod>_on_game_start_after_lobby } }` and the effect in your own on_action. [info] |
| Change a vanilla character at game start | A date entry with `effect = { … }`, your own event, or `history_override_priority` (4.2). |
| Change a title holder | A date entry in `history/titles` one day after the vanilla date. |
| Change the look of a character | Your own portrait modifier group with a weight trigger `character:<id> ?= this`. |
| Add something to a vanilla scripted effect or trigger | No merge exists. A `zz_` copy of the full object with one call to your own effect at the start. Mark each change (`# <MOD>`). |
| Change one localization text | The key in `localization/<language>/replace/`. |

## 6. Pitfall: file-local definitions

Some definitions are valid only in their own file. A full-file copy keeps them; a single-key override (`zz_` file or an event with `id_override_priority`) does not see them, and the game logs an error or uses 0.

| Definition | Valid in | What to do |
|---|---|---|
| `@name = value` | only its file | Copy each `@` line that the object uses to the top of your file. |
| `scripted_effect name = { … }` / `scripted_trigger name = { … }` at the top level of an event file | only that event file | Copy each helper that the event uses into your override file, with the same name. |

Before each copy: search the source file for `^@` and `^scripted_(effect|trigger) `, then search the copied object for each name.

## 7. Verify

| Log (`Documents/Paradox Interactive/Crusader Kings III/logs/`) | What to look for |
|---|---|
| `database_conflicts.log` | `Overriding entry '<key>' for database '<folder>' in 'file: <file> line: <n>'`: one line for each LIOS override. Some databases print an empty name (`for database ''`, for example house unities); the file path shows which one. Each override that you meant must have a line, and no other line may have your file. |
| `error.log` | `Duplicated event ID`, `Duplicate character id`, `Duplicate localization key`, `already registered`, `Duplicate … ` |

Start the game with `-debug_mode` for full error output. The logs are written only after a game start with the mod.

**After each game patch:** compare every copied object with the new vanilla version (`diff`). A copy that is not updated keeps the old vanilla behaviour without any error.

## 8. Re-check for a new game version

Do this when a patch changes the version number:

1. Find the version: `strings -n 6 binaries/ck3.exe | grep -m3 -E '^[0-9]+\.[0-9]+\.[0-9]+'`.
2. Search the exe for new override keywords and duplicate messages:
   `strings -n 6 ck3.exe | grep -v '^\.?A' | grep -iE 'override|duplicat|already (defined|registered|exists)|replace_path|_priority|INJECT|REPLACE:' | sort -u`
   Compare the result with the same list for the previous version (`diff`).
3. Search the `.info` files: `grep -rniE 'overrid|duplicate|replace_path|modding' --include=*.info game/`.
4. Read the patch notes for "override", "modding" and ".info".
5. Update the state line and the evidence tags in this skill.

Sources: vanilla `.info` files (`events/_events.info`, `history/_characters.info`, `common/on_action/_on_actions.info`, `common/districts/_districts.info`); strings of `ck3.exe` 1.20.1.1 and 1.21.1.1; `database_conflicts.log` and `error.log` of 2026-12-08; patch notes 1.20.0 ("Added history_override_priority", "Added id_override_priority"); CK3 wiki "Modding".
