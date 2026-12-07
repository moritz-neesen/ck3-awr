# 041 - Aurora: revisit contract spawning in Constantinople

- Status: open
- Type: design
- Priority: 4 (1 = first)
- Depends on: 024
- Source: user, playtest 2026-12-07 ("I leave it for now. Issue: revisit contract spawning")

## Observation
Near Constantinople the player saw many criminal contracts and two travel contracts. Our code made only three
(one Find Secret, two Transport VIP); the criminal contracts come from vanilla spawning.

## Causes found
- Vanilla makes criminal contracts 75 % less likely only while the camp has gold >= 0 (`laamp_contracts_weight_up_criminal_value`).
  In the work phase the purse is often empty or below 0.
- The camp purpose changes the mix (Brigands: criminal up; Explorers: transport, diplomacy, intrigue up).
  Our code sets no camp purpose for Aurora.
- Find Secret has a dagger icon, like intrigue and criminal contracts.

## Options (from the playtest discussion)
1. Leave vanilla as it is; recommend the camp purpose Explorers (decision 2026-12-07: leave it for now).
2. Spawn more of our quick contracts (for example up to 3 every 30 days instead of 60).
3. In the work phase, invalidate criminal contracts near Constantinople (`invalidate_contract`) – affects all adventurers.
