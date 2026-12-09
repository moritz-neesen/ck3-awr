# Diwan merged into AWR

Source: "Diwan: Realms of Governors and Clans" by Hobo Sapien, Steam Workshop 3822970988, version for CK3 1.21.0.3
(downloaded 2026-11-29). The author's README is in `docs/diwan_readme_1.21.txt`.
AWR is a private mod for six players; the merge saves a second subscription and checksum problems.
**Do not load the original Diwan mod together with AWR** (duplicate objects and loc keys).

History: the first merge (Diwan 1.0.0 for CK3 1.20, 2026-10) was replaced on 2026-11-29 (issue 007). The old files
are in `../../run/_to_delete/diwan_1.0.0/` (outside the mod folder).

## File names
322 files, copied unchanged except one first line (`# AWR: Datei aus "Diwan ..." ... Original: <path>`) and the AWR
lines named below.

| Original | In AWR | Why |
|---|---|---|
| same path as a vanilla file (full replacement): `common/activities/activity_types/hunt.txt`, `common/buildings/holding_buildings/00_nomad_buildings.txt`, `common/domiciles/buildings/00_yurt_buildings.txt`, `common/holdings/00_holdings.txt`, `common/situation/situations/game_extra_nomads_{arabs,horn,sahel}.txt`, `data_binding/mpo_macros.txt`, `events/activities/petition_liege_activity/petition_liege_events.txt`, `gfx/interface/illustrations/scripted_illustrations/ingame.txt`, `gui/window_character.gui` | same path | must replace the vanilla file |
| `common/**/zzz_X.txt`, `common/**/X.txt`, `events/X.txt`, `music/**/X.txt` | `zz_awr_diwan_X.txt` (leading `zzz_` dropped) | our prefix; still loads after vanilla (no vanilla file name starts with `zz`) |
| `gui/00_iqta_X.gui` | `gui/00_awr_diwan_X.gui` | GUI types: the `00_` load position stays |
| `gui/iqta_texticons.gui` | `gui/zz_awr_diwan_iqta_texticons.gui` | our prefix |
| other `gui/` files (`window_iqta_caliphate.gui`, `window_succession_change_law.gui`, `event_window_widgets/...`) | same name | window and widget names can be referenced by name (`gui_window_name`) |
| `localization/english/X_l_english.yml`, `localization/replace/english/...` | `zz_awr_diwan_X_l_english.yml` | our prefix |
| `gfx/`, `music/*.ogg` | same path | referenced by path |

Not copied: `README.txt` (now `docs/diwan_readme_1.21.txt`), `descriptor.mod`, `thumbnail.png`,
`common/buildings/00_nomad_buildings.txt` (empty placeholder of the author).

German: `localization/german/zz_awr_diwan_*_l_german.yml` and `localization/replace/german/...` are generated from the
English files: 204 of 5633 lines reuse our old German translation (where the English text did not change); all other
lines are English (issue 010).

## AWR changes to Diwan (plan B, see `docs/research_diwan_realms.md`)
| Where | Change |
|---|---|
| `common/game_rules/zz_awr_diwan_iqta_game_rules.txt` | default of `iqta_diwan_adoption` = `iqta_diwan_adoption_decision` (original: `..._kingdoms`). Effect: no Clan realm turns Diwan on its own, at game start or later; a Clan king or emperor can still take the Diwan with "Adopt Administrative Government". The players can change the rule in the lobby. |
| `history/titles/awr_diwan_titles.txt` (AWR) | Diwan at game start: Seljuks, Fatimids, Ghaznavids and selected governors (75 titles). Holder dates checked against 1.21: not changed. |
| `common/on_action/awr_on_actions.txt` (AWR) | `on_game_start` -> `awr_diwan_game_start` -> `awr_diwan_setup_effect` |
| `common/character_interactions/zz_awr_diwan_iqta_overrides.txt` (`demand_admin_interaction`) | bug fix: `is_head_of_faith = yes` is a title trigger in 1.21; replaced with `faith.religious_head ?= this` (48 errors per game start) |
| `localization/replace/<language>/zz_awr_diwan_iqta_replace_l_<language>.yml` | `feudal_government_levy_contribution_mult` moved here from `zz_awr_diwan_iqta_l_<language>.yml`: the game reported a duplicate localization key; keys in `replace/` win without an error (issue #71) |
| `common/decisions/zz_awr_diwan_iqta_decisions.txt` (`iqta_claim_hereditary_rule_decision`, `ai_potential`) | one `# AWR` line: `NOT = { this = character:41706 }`. Effect: an AI Nizar (hot join) never takes "Establish Hereditary Rule" and stays a governor, so the chapter I influence goal stays reachable. A player Nizar can still take it. Issue #9 (decision 2026-12-09) |
| `common/scripted_effects/awr_diwan_effects.txt` (AWR) | noble families, governor trait, start treasury, and (new) the mark `iqta_diwan_realm` on the primary title, which Diwan's own conversion sets, so that the realm stays Diwan when its ruler changes (`iqta_diwan_realm_keep`) |

The old AWR changes to the Diwan decision and to `change_to_administrative_effect` are not necessary any more: the new
version does the same through the game rule and the `on_government_change` hook `iqta_administrative_becomes_diwan`.
The old event override file (`events/awr_diwan_event_overrides.txt`, petition events and `diarchy.1201`) and the full
copy of `gui/interaction_modify_vassal_window.gui` are removed: the new version brings its own petition events and does
not change `diarchy.1201` or the vassal window file.

Not changed (issue #9): the Diwan Authority war bans (`vassal_internal_wars_banned` at level 2,
`vassal_all_wars_banned_permanent` at level 3, `common/laws/zz_awr_diwan_iqta_diwan_laws.txt`). They are not hard-coded
law flags (vanilla `common/laws/_laws.info`, "Hardcoded Flags"); vanilla checks them only in the declare-war interaction
(`allows_declaring_war_against_target_trigger`, `war_declarer_needs_hook_on_liege`). Our scripted wars (`start_war` with
`awr_power_struggle_war`, `awr_turkish_revolt_war`) do not pass through that interaction. `awr_power_struggle_start_war_effect`
logs whether the war started.

## After a Diwan update
1. Download, then run `tools/diwan_copy.py` (adapt the paths at the top; rule table above).
2. Apply the AWR lines again: the game rule file, and the `# AWR` line in `iqta_claim_hereditary_rule_decision`.
3. Compare the full replacement files with the vanilla version of the same game patch.

## Test
1. `error.log`: no line for `zz_awr_diwan_`, `awr_diwan_`, `iqta_`.
2. Lobby: game rule "Diwan Adoption" shows "only by decision" as default.
3. 1066: only Seljuks, Fatimids and Ghaznavids (and the governors in the title history) are Diwan; Almoravids,
   Western Karakhanids, Volga Bulgaria, Soomras, Zirids stay Clan; Nizar (41706) is a governor; no Diwan letter at
   game start (`ep3_decisions_event.4060`).
4. A Clan king of Islamic faith: "Adopt Administrative Government" offers the Diwan.
5. The Caliphate situation starts (issue 009 decides how it fits Nizar).
