# 019 - Game start check on 1.21 after the fixes

- Status: done
- Type: test
- Priority: 2 (1 = first)
- Depends on: 001, 002, 003, 004, 005, 006, 007, 008
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

After the break, merge and Diwan issues (001-008):
1. `error.log`: no line for `awr_`, `iqta_`, `zz_awr_`.
2. `database_conflicts.log`: one "Overriding entry" line for each intended override, no other.
3. World history creation does not crash (all files have exactly one BOM).
4. 1066 start: Sergios Valerian holds Naples; Aurora's flight starts; the famine situation is active with modifiers.
5. Title trees `e_italy`, `e_byzantium`, `e_arabia` got new counties and baronies: ride the first journey
   (Benevento, Ravenna or Sicily, Dalmatia, Constantinople) one time and check the harbour selection.

## Run 1 (2026-11-29, game start to the map, Naples 1066)
First start used the wrong playset (no mods). Second start: AWR mounted, the Workshop Diwan not.
- All AWR overrides load (`database_conflicts.log`: the five `zz_awr_*` objects of 005 and the Diwan overrides).
  No error of the old 1.21 breaks.
- AWR errors, fixed the same day:
  - `awr_flee_convent_decision`: script values as `random_list` keys ("Unexpected token"), thus events
    `awr_hunted.33/.34` were orphaned. Older bug. Now `0 = { modifier = { add = <value> } }` (vanilla `harm_events.txt`).
  - New 1.21 duchy `d_napoli`: vanilla Sergios V held it without land. Decision of the user: Sergios Valerian is
    duke too (`awr_titles.txt`, 1053.4.2); the Takeover gives the duchy to the legate as well; Aurora gets a pressed
    claim on both; the papal bull text says "Duke of Naples".
- Diwan's own errors (also in the Workshop download, not from our copy): modifiers
  `iqta_diwan_authority_military_3_modifier` and `..._vassal_modifier` not defined; textures
  `maintab_tax_jurisdictions.dds` and `iqta_diwan_soundtrack_list.dds` missing; 68 data errors in the replaced
  game concepts `kurultai` / `yurt_buildings` (use `GetPlayer` in the main menu); custom loc scope errors.
- Warnings only: about 12 AWR variables "set but never used" (read in loc or not yet by script).
- Still to check in game: the rest of the list above (Naples holder, flight, famine, first journey).

## Run 2 (2026-11-29)
- Convent decision and Sergios/`d_napoli` errors gone from `error.log`.
- Famine works: in Cairo the tooltips show "Disaster: The Great Hardship" for popular opinion (-10) and total tax (-20 %);
  prosperity growth shows a county line of -13.0 % (the -25 % of the famine together with other county modifiers).
  Nizar's group is "Concerned" (no modifiers, by design).
- Missing loc on the situation button: phase names need the key `<situation>_<phase>_situation_phase`; added
  (commit dde8e27). Older gap, not from 1.21.
- Remaining missing loc in `error.log`: "Jahwarid Company", "Urbini Company" (merchant company names, origin not
  checked).
- Naples (run 3): Sergios Valerian holds `d_napoli` and `c_napoli` ("Duchy of Napoli", 2 titles, feudal), regent active,
  Aurora primary heir. He is now called "Doux Sergios VI": the duchy counts the vanilla dukes Sergios I-V before him,
  and Greek culture names a duke "Doux".
- Caliph (run 3): Fatimid treasury shows "Disaster: The Great Hardship -25 %" on monthly income. Treasury 300 at start.
- Aurora (run 3, user): start, Takeover, flight, Chapter I, Leon joins: works ("seems to be working fine");
  `debug.log` shows story created, Takeover, flight, Hunted active, first POI counted, soldier joined.
- New error from a later session: Diwan `demand_admin_interaction` uses `is_head_of_faith` on a character (48 lines);
  fixed in our copy, noted in `docs/diwan_merge.md`.
- Open, not part of the game start: missing loc "Jahwarid Company" / "Urbini Company"; Diwan's own errors (see run 1).
