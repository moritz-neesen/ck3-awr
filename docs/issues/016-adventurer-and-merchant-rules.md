# 016 - Adventurer rule changes and merchant governments in our triggers

- Status: done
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

## Done (2026-11-29, static check)
- AWR code has no `has_ep3_dlc_trigger` of its own (the one in `zz_awr_laamp_decisions.txt` came with issue 005).
- `is_landless_adventurer` (now also `is_landed = no`, `has_domicile = yes`): our uses (`awr_famine_projects.txt`,
  `= no` for project contributors) stay correct.
- Capture roll: `awr_hunted_apprehender_trigger` needs `is_landed = yes`, and the roll takes the rulers of the
  province Aurora passes. Thus merchants (landless) are never asked; landed republics (patricians, Catholic) can be
  asked. Kept so; the apprehend CB has no government limit (`allowed_for_character = {}`).
- The papal bull letter (`awr_hunted.10`) also goes to Catholic merchant players (`is_ruler = yes`). Harmless
  (flavor only); kept.
- Holding types used by the follower triggers (castle, city, church) still exist in 1.21.
- Left for the game test (issue 024): does Aurora's camp now have a council (`council = no` removed from
  `landless_adventurer_government`), and does it change Irene, the officers or the camp cleanup?
