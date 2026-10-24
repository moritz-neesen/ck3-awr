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
3. In game: only the Great Seljuks, the Fatimids and the Ghaznavids are Diwan at game start (the Almoravids,
   Western Karakhanids, Volga Bulgaria, Soomras and Zirids stay Clan); Nizar (41706) is a governor; no Diwan
   letter at game start (`ep3_decisions_event.4060` / `.4065`); the rulers and their duchy-rank governor house heads
   have a noble family title; the vassal contract window shows the Diwan block; German texts appear.
4. Decision "Adopt Administrative Government" for a Clan king of Islamic faith or Arabic, Iranian or Turkic culture:
   the Diwan option is shown and gives `iqta_government`.

## AWR changes to Diwan's behaviour (2026-10-24, plan B in `docs/research_diwan_realms.md`)

| Original | AWR |
|---|---|
| At game start, every independent Clan realm (Islam or Arabic/Iranian/Turkic culture, kingdom rank and up) is converted (`iqta_game_start_adopt`), with the vanilla letters to the vassals. | Diwan comes from title history: `history/titles/awr_diwan_titles.txt` (75 titles, generated from vanilla history). Only Seljuks, Fatimids, Ghaznavids and selected vassals. `awr_diwan_setup_effect` (on_game_start, no events) adds noble families, the governor trait and a start treasury. |
| Quarterly check converts such realms later (`iqta_clan_realm_becomes_iqta`). | Removed. |
| The decision `convert_to_administrative_decision` is hidden for such realms. | Shown, with an extra option "Diwan" (`go_iqta_government`, `flag:dynamic`), valid from kingdom rank for these realms. |

Governors at start (all other vassals stay Clan):
- Seljuks: Turkish amirs outside the Seljuk house (Atsiz, Eksuk, Ertigin, Murtaza). Seljuk princes and local dynasties stay Clan.
- Fatimids: Ismaili holders (Haydar of Damascus, al-Majid, al-Mustali, Abdul-Madjid, Nizar, Badr of Acre, Beirut) and the Egyptian counts (Qusayr, Farama, Firaun).
- Ghaznavids: Kemaladdin (Zamindawar), the princes Majdud and Izedyar, Abul Naim (Lahore).
To change the list: edit `REALMS` in the generator (see the file header) or the history file directly.

