# 028 - Recheck the research documents against 1.21

- Status: open
- Type: work
- Priority: 4 (1 = first)
- Depends on: 014
- Source: `docs/research_mathilde.md` (written for 1.20.1.1), `research_otto.md`, `research_nikephoros.md`, `research_nizar.md`

The research documents describe vanilla content of 1.20. Known changes:
- Mathilde / Otto: Guelph and Ghibelline situation (issue 014), `c_mainz` (018), Rome split (011),
  `e_italy` title tree (-173 +320), crown authority laws changed.
- Nikephoros: section 6 "Powerful family rating (house_power_score)": the script value is now
  `administrative_house_power_score`; `house.house_power_score` is a code value. `e_byzantium` tree changed
  (-138 +292). `governor_efficiency` script value and `is_governor` trigger are removed (new: Realm Governor
  Efficiency in the new Diwan README; check the vanilla names).
- Nizar: `e_arabia` tree (+533), new Diwan.

Work: read each chapter goal check again with the 1.21 files and correct the documents.
