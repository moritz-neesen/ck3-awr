# 008 - Diwan: apply plan B again (title history, no automatic conversion)

- Status: open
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
