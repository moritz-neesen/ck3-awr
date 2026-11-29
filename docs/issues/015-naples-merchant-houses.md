# 015 - Test the Naples Takeover with the new merchant houses

- Status: open
- Type: test
- Priority: 3 (1 = first)
- Depends on: 002
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

Vanilla 1.21 has two landless merchant houses with the capital `c_napoli`:
`c_merchant_starting_ben_shefatiah_capua`, `c_merchant_starting_ben_paltiel_capua`
(`common/landed_titles/07_starting_merchant_families.txt`). Merchants are landless rulers with a domicile.

Check in game:
- Who is their liege, and what happens to them at the Takeover and the flight?
- Do `awr_naples_camp_cleanup_effect` and the events `awr_naples.*` meet them (courtier lists, vassal lists)?
- A house "ben Shabbetai" sits in Siracusa. Our caravan master Shabbetai has the same name; decide if we connect
  them (he could be of that house) or rename.
