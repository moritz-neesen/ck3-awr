# 007 - Diwan: replace the old merged copy with the new version

- Status: open
- Type: decision: done / work: open
- Priority: 2 (1 = first)
- Depends on: -
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

## Decision (2026-11-29)
Replace the old merged copy (Diwan 1.0.0 for CK3 1.20) with the new Workshop version (3822970988, for 1.21).

## Facts
- New version: 326 files, 1544 objects that we do not have. Of our 502 Diwan objects: 90 same, 59 changed, 353 gone
  (338 are old title-holder flavorization; 390 new entries replace them).
- It uses `zzz_` single overrides and marks its changes `# IQTA MOD` (1336 markers). Full file replacements only:
  `gui/window_character.gui`, `gui/window_succession_change_law.gui`.
- The old copy has 27 objects that are out of date against vanilla 1.21 and uses removed names. These all go away
  with the replacement, thus do not port them.
- `gui/interaction_modify_vassal_window.gui` (our full copy from the old Diwan) is not necessary any more: the new
  version uses `gui/00_iqta_types.gui`.
- The new version also hooks `on_death`, `on_combat_end_winner`, `quarterly_playable_pulse`. We append to the same
  on_actions; both work together.

## Work
1. Remove the old Diwan files (`iqta_*`, `zz_awr_diwan_*`, `awr_diwan_*`, `00_awr_diwan_types.gui`, loc files).
2. Copy the new files. Decide the naming: keep the original names (easy later updates) or our `zz_awr_diwan_` prefix.
3. Check load order: `zzz_` files must win against our `zz_awr_*` files where both touch one object.
4. Update `docs/diwan_merge.md`.

Follow-up issues: 008 (plan B), 009 (Caliphate situation), 010 (German texts).

Note: the new `iqta_defines.txt` already has `merchant_government`; it replaces the quick fix of 001.
