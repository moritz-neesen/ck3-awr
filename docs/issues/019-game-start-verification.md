# 019 - Game start check on 1.21 after the fixes

- Status: open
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
