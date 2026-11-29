# 015 - Test the Naples Takeover with the new merchant houses

- Status: done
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

## Done (2026-11-29, static check; the Takeover worked in the game test of issue 019)
- In 1066 only one of the two Naples merchant families exists: `c_merchant_starting_ben_paltiel_capua`, holder
  Binyamin ben Paltiel (Sephardi, rabbinic, from 1066.9.15). `ben_shefatiah` exists only in 867.
- He is an independent landless merchant (no liege in the history), not a courtier or vassal of Sergios. Thus the
  Takeover and `awr_naples_camp_cleanup_effect` do not touch him, and the capture roll never asks him (landless).
- "ben Shabbetai" (Siracusa) exists only in 867; no conflict with our caravan master Shabbetai in 1066.
- Idea for later (not planned): Binyamin ben Paltiel in Naples could be a contact of Shabbetai.
