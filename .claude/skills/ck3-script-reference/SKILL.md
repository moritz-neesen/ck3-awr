---
name: "ck3-script-reference"
description: Look up Crusader Kings III effects, triggers, scope links, modifiers, on_actions, custom localization and GUI data functions in the game's own script_docs output; use before you write or review any CK3 script or localization.
---

# CK3 script reference (script_docs, CK3 1.21.1.1)

Use this skill before you write or review CK3 script, and to learn how a CK3 system works: an effect, a trigger, a scope link, a modifier, an on_action, a `[…]` function in localization or GUI. Do not write a name from memory. Look it up here. If it is not here, it does not exist (or it is a scripted effect, trigger or value from the game files; search those).

The data is the game's own output, not the wiki. The game wrote it with the console command `script_docs` (and `data_types`) in CK3 **1.21.1.1** on 2026-12-09.

## 1. Files

| File in `references/` | Content | Entry format |
|---|---|---|
| `effects.log` | every effect (2,409): description, syntax, supported scopes and targets | `name - description` … `Supported Scopes: …` / `Supported Targets: …`, entries split by `--------------------` |
| `triggers.log` | every trigger (2,173): the same, plus `Traits:` (for example `<, <=, =, !=, >, >=`, `yes/no`) | as above |
| `event_targets.log` | scope links (`liege`, `primary_title`, `title:`, `array_define:` …): `Requires Data`, `Global Link`, `Input Scopes`, `Output Scopes` | as above |
| `event_scopes.log` | scope types: can it evaluate triggers, run effects, store variables; its save token | `type:` then fields, entries split by a blank line |
| `modifiers.log` | every modifier tag and its use areas (character, province, county, …). `$X$` stands for a database key, for example `$MEN_AT_ARMS_TYPE$_damage_add` | `Tag: …` / `Use areas: …` |
| `on_actions.log` | every on_action: `From Code: Yes/No`, `Expected Scope` | `name:` then fields |
| `custom_localization.log` | custom loc functions (`GetFaithSacredLanguage` …): scope, random valid, entries | `name:` then fields |
| `data_types/*.txt` | GUI and localization functions (`Character.GetFirstNameNoTooltip`, `GetTitleByKey( Arg0 )` …): definition type, return type | `name` / `Description:` / `Definition type:` / `Return type:` |

`data_types/` is from CK3 1.20 (24 October 2026). Run `data_types` in the console again and replace the folder (section 5).

`references/wiki/` holds 53 concept pages of the CK3 modding wiki (how scopes, lists, variables, script values, events, decisions, story cycles, localization, the interface and mod structure work). They are a Markdown copy from [jesec/ck3-modding-wiki](https://github.com/jesec/ck3-modding-wiki) of 2026-08-06, under CC BY-SA 3.0 (`LICENSE.txt`). The list pages are left out, because the logs replace them. Each page says the version it was last checked for; many say 1.1 to 1.8. Use them to learn how a system works, never as proof that a name exists: check every name with the logs.

## 2. How to look up

The script `scripts/lookup.py` reads all files:

```
python3 scripts/lookup.py create_maa_regiment provisions_use_mult on_16th_birthday
python3 scripts/lookup.py --search 'maa_regiment'
python3 scripts/lookup.py --scope character --kind effect --search 'travel'
python3 scripts/lookup.py GetFirstNameNoTooltip
```

- An exact name prints the full entry from each file that has it, or `NOT FOUND`.
- A modifier key such as `archer_cavalry_damage_add` matches its `$X$` pattern. Short patterns such as `$TAX_SLOT_TYPE$_add` match many keys; check that the key in `$X$` exists (for example in `common/men_at_arms_types/`).
- Without Python: `grep -n -A12 '^create_maa_regiment - ' references/effects.log`; for on_actions `grep -n -A3 '^on_16th_birthday:' references/on_actions.log`.

## 3. What the logs do not have, and where to look

| Need | Where |
|---|---|
| When an on_action fires and which saved scopes it gives (`scope:actor` …) | the comments in vanilla `common/on_action/*.txt` (code on_actions have a comment block above them) |
| What a modifier does, percent or flat | the name: `_mult` = factor (0.1 = +10 %), `_add` = flat value; then its vanilla use: `grep -rn '<tag> = ' game/common` |
| Scripted effects, triggers, values, lists | vanilla `common/scripted_effects/`, `scripted_triggers/`, `script_values/`, `scripted_lists/` (they are not in the logs) |
| Fields of a database object (decision, event, interaction …) | the `.info` file in the vanilla folder, for example `common/decisions/_decisions.info` |
| Examples of use | `grep -rn '<name> = ' game/common game/events` |
| Concepts: scopes, lists, variables, script values, weights | `references/wiki/Scopes.md`, `Lists.md`, `Variables.md`, `Script_values.md`, `Weight_modifier.md`, `Scripting.md` |
| How a database object or system works (events, decisions, interactions, story cycles, struggles, traits, titles, history, GUI) | `references/wiki/<Topic>_modding.md`, `Event_modding.md`, `Interface.md`, `Customizable_localization.md`, `Localization.md`, `Mod_structure.md`, `Mod_compatibility.md` |
| Console commands (for tests) | `references/wiki/Console_commands.md` (checked for 1.19) |

The wiki lists ([Effects](https://ck3.paradoxwikis.com/Effects_list), [Triggers](https://ck3.paradoxwikis.com/Triggers_list), [Modifier list](https://ck3.paradoxwikis.com/Modifier_list), [Scopes list](https://ck3.paradoxwikis.com/Scopes_list)) add only a little: a description for some modifiers and a category column; some notes; prose and examples on the Data types page; a note that numbers with more than five decimals read as 0. The Scopes list was last edited in March 2024. Prefer the logs.

## 4. Validation

This skill is for lookup without any install. To check a whole mod, use **ck3-tiger** (a validator for CK3 script, localization and GUI), then start the game with `-debug_mode` and read `error.log`.

If `pxtk` (the CLI of the Paradox Modding Toolkit, with its own skill "paradox-toolkit") is installed, prefer it for checks: `pxtk validate --baseline …` (structural checks and Tiger, only new findings), `pxtk impact <name>` (callers and overrides), `pxtk logs --since …` (error.log after a playtest). Use this skill for quick lookups and where `pxtk` is not available.

## 5. Update after a game patch

1. Start CK3 with the launch option `-debug_mode`, load a game, open the console.
2. Type `script_docs`, then `data_types`.
3. The files are in `Documents/Paradox Interactive/Crusader Kings III/logs/` (Linux with Proton: `~/.local/share/Steam/steamapps/compatdata/1158310/pfx/drive_c/users/steamuser/Documents/Paradox Interactive/Crusader Kings III/logs/`).
4. Copy `effects.log`, `triggers.log`, `event_targets.log`, `event_scopes.log`, `modifiers.log`, `on_actions.log`, `custom_localization.log` and the folder `data_types/` into `references/`.
5. Change the version and the date in this file. A `diff` of the old and new `effects.log` and `triggers.log` shows what the patch removed or added; check each removed name in the mod.
