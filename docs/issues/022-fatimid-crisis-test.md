# 022 - Fatimid crisis: test in game and close the open points

- Status: open
- Type: test
- Priority: 3 (1 = first)
- Depends on: 003, 004, 019
- Source: `docs/fatimid_crisis.md` (status: built 2026-10-24, not tested after test 3)

Test with the run files (`awr_fatimid_revolt.txt`, `awr_fatimid_vizier.txt`, `awr_fatimid_heir.txt`) after the 1.21
fixes. Check list is in the document: Nasir in Cairo with title and noble family, army 3000 + 50 trebuchets, regent
with power 90 one day after `.3`, al-Majid designated after `.4`, the Caliph's gold not below 0.

Open points:
- Can a landless noble family head be marshal?
- Does `start_war` work for him (he is a landless ruler)?

1.21: `trebuchet` has a new trigger (not for merchants), `mubarizun` and `horse_archers` got `control_value`,
`on_declared_war` changed (+16), `peasant_war` CB changed (-29 +17; `awr_wars.txt` references it).
