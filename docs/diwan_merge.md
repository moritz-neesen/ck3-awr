# Diwan merged into AWR

Source: "Diwan: Realms of Governors and Clans" by Hobo Sapien, Steam Workshop 3822970988, version 1.0.0, for CK3 1.20.
AWR is a private mod for six players; the merge saves a second subscription and checksum problems.
**Do not load the original Diwan mod together with AWR** (duplicate objects and loc keys).

## What changed against the original
The original replaces 23 vanilla files completely. AWR uses single overrides wherever possible (see `docs/override_rules.md`):

| Original (full vanilla copy) | AWR | Objects |
|---|---|---|
| 19 files in `common/` | `zz_awr_diwan_<original name>` in the same folder (LIOS) | 380, of them 333 title-holder flavorization entries |
| `events/.../petition_liege_events.txt`, `events/diarchy_events/diarchy_events.txt` | `events/awr_diwan_event_overrides.txt` with `id_override_priority = 1` | 4 events + 5 file-local scripted effects/triggers |
| `gui/shared/lists.gui` | `gui/00_awr_diwan_types.gui` (FIOS, own `types` block) | 1 type |
| `gui/interaction_modify_vassal_window.gui` | full copy (only possible way) | 1 window |

- `@ai_skill_diff_lower_threshold` and `@ai_skill_diff_upper_threshold` are file-local constants of
  `00_diarch_interactions.txt`; they are copied into `zz_awr_diwan_00_diarch_interactions.txt`.
- Own files of the mod (`iqta_*`, icons, `iqta_defines.txt`) are copied unchanged, with a header line.
- Localization: English copied (`awr_diwan_l_english.yml`, `replace/awr_diwan_replace_l_english.yml`; a stray `"` fixed),
  German added (`awr_diwan_l_german.yml`, `replace/awr_diwan_replace_l_german.yml`), following `docs/conventions.md`.

## After a game update
Compare every `zz_awr_diwan_*` object, the four events and the window with the new vanilla files.
`iqta_defines.txt` repeats the full vanilla `GOVERNMENT_TYPES` list plus `iqta_government`: check it for new vanilla governments.

## Test
1. `database_conflicts.log`: one "Overriding entry" line per `zz_awr_diwan_*` object (shows that LIOS works for
   customizable localization, diarchy types, puppet types, tax slots and flavorization too).
2. `error.log`: no duplicate event ID for the four events, no unknown scripted effect in `diarchy.1201`.
3. In game: the Fatimids and the Great Seljuks are Diwan at game start; Nizar (41706) is a governor;
   the vassal contract window shows the Diwan block; German texts appear.
