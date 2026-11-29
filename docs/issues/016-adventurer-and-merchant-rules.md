# 016 - Adventurer rule changes and merchant governments in our triggers

- Status: open
- Type: work
- Priority: 3 (1 = first)
- Depends on: -
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

## Facts
- Adventurers are base game: `has_ep3_dlc_trigger` -> `has_playable_adventurer_dlc_trigger` in camp officers and
  decisions.
- `is_landless_adventurer` now also needs `is_landed = no` and `has_domicile = yes`.
- `landless_adventurer_government`: `council = no` removed; new flags `government_uses_landless_lifestyle_perks`,
  `government_uses_landless_or_trader_lifestyle_perks`.
- New governments with flags `government_is_merchant`, `government_is_republic`.
- `is_available` has a new merchant condition; `is_playable_character` lost `has_variable = laamp_transition`.
- Hotfix note (not in our code): adventurers keep their courtiers when they become landed.

## Check
- Does Aurora have a council now? Effect on Irene (guardian), the camp cleanup and the officer positions.
- `awr_hunted_apprehender_trigger` and the capture roll: can a merchant or a republic leader be asked? They can be
  Catholic and "landed" in a different way. Decide: in or out.
- Follower triggers that test holding types or rulers in Italy: merchants and republics (Venice, Amalfi, Gaeta).
- `ep3_laamp_apprehend_adventurer_cb` changed inside (generic `on_victory/on_defeat_aggressive_war_effect`); defeat
  still imprisons. Test one capture war from start to the handover event.
