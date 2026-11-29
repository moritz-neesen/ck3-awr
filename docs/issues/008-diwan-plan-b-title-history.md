# 008 - Diwan: apply plan B again (title history, no automatic conversion)

- Status: done (not tested in game)
- Type: work
- Priority: 2 (1 = first)
- Depends on: 007
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

## Problem
The new Diwan converts independent Clan realms at game start and checks again each quarter
(`iqta_diwan_realm_keep`, `iqta_administrative_becomes_diwan`, conversion "even at war"). In AWR, Diwan comes from
title history: `history/titles/awr_diwan_titles.txt` (75 titles: Seljuks, Fatimids, Ghaznavids and selected
governors) plus `awr_diwan_setup_effect`. See `docs/diwan_merge.md` and `docs/research_diwan_realms.md`.

## Work
- Find the new conversion hooks and switch them off or limit them (the new version has a game rule file
  `iqta_game_rules.txt`; check if a rule already does this).
- Keep `convert_to_administrative_decision` with the option "Diwan".
- Regenerate `awr_diwan_titles.txt` against 1.21 history (32 of the 75 vanilla title entries changed, but only
  `change_development_level` -> `change_prosperity_level`).
- New government `iqta_desert_government`: decide if it is in or out.

## Done when
Test 3 of `docs/diwan_merge.md` passes: only Seljuks, Fatimids and Ghaznavids are Diwan in 1066, Nizar (41706) is a
governor, no Diwan letter at game start.

## Done (2026-11-29)
The new version has a game rule for this: `iqta_diwan_adoption`. AWR sets its default to `iqta_diwan_adoption_decision`
("kingdoms and empires, only by the Adopt Administrative Government decision"). With it, `iqta_game_start_adopt` and
the later checks convert nothing (`iqta_clan_realm_can_become_iqta_trigger` and `iqta_diwan_auto_adoption_trigger`
test the rule); the decision keeps the Diwan option.
- `awr_on_actions.txt`: `on_game_start` -> `awr_diwan_game_start` (was in the old Diwan on_action file).
- `awr_diwan_effects.txt`: also sets `iqta_diwan_realm` on the primary title of each Diwan ruler from the history.
- `awr_diwan_titles.txt`: not regenerated; the vanilla 1.21 holder dates of all 75 titles are the same as in 1.20, and
  the file has no development lines.
- `iqta_desert_government`: in (comes with the new version, also in its `GOVERNMENT_TYPES`); not examined in detail.
Not yet tested in game (issue 019).
