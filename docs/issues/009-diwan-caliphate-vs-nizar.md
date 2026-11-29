# 009 - Diwan: new mechanics (Caliphate situation and others) for Nizar and the Fatimid crisis

- Status: in work (summary done, decisions open)
- Type: design
- Priority: 3 (1 = first)
- Depends on: 007
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

## Problem
The new Diwan has a Caliphate situation (`iqta_caliphate_situation`, catalysts, map titles, own window, flavorization
"Caliphate", 553 loc lines). It acts on the Fatimid caliph. Our Fatimid crisis (famine situation, Nizar's story,
`docs/fatimid_crisis.md`, `docs/plan_nizar_chapter2.md`) acts on the same realm and people.

## Questions
- What does the situation do to al-Mustansir, to the succession and to Nizar when he is or is not caliph?
- Does it collide with our truce, deposition and Turkish Guard events?
- Keep it, limit it, or use it as the base for Nizar chapter II?

## Related
The note "Nizar's texts for the case that he is not caliph" (`docs/plan_nizar_chapter2.md`).

## First step
Read `iqta_caliphate_*` files and the README part about the Caliphate; write a short summary here before a decision.

Merged 2026-11-29: issue 031 ("evaluate the new Diwan mechanics for the Nizar story") is part of this issue now.

Candidates (from `docs/diwan_readme_1.21.txt`, not yet read in detail):
- Caliphate situation (`iqta_caliphate_situation`): recognition, anti-caliphs, protectors and investiture.
- Diwan council (dawawin positions and tasks) for empire-rank Diwan rulers.
- Diwan Authority laws and their modifiers.
- Mamluks (households, lineage, battles, title naming).
- Dawla (dynasty legacy and perks), hereditary diploma.
- Heir petition, inheritance events, Shura and Mamluk succession laws.
- Harem and concubine market, Outsiders, Dhimma laws.
- Robes of honour (khil'a), Sultan naming.

## Summary of the Caliphate situation (2026-11-29, read in our copy of Diwan)
Files: `zz_awr_diwan_iqta_caliphate_situation.txt`, `..._caliphate_effects.txt`, `..._caliphate_events.txt`,
`..._caliphate_interactions.txt`; README section "THE CALIPHATE" (`docs/diwan_readme_1.21.txt`).
- One situation per Islamic Head-of-Faith title. For the Fatimids: `iqta_caliphate_shiite`, Caliph = holder of
  `d_shiite` (in 1066: al-Mustansir, 3096). It starts at game start (`iqta_game_start_caliphate`).
- Phase = the Caliph's standing, set by catalysts on title changes: Captive (held by a ruler of another faith),
  Protected (vassal of a ruler of his faith), Nominal (independent, duke or lower), Ascending (king), Supreme (emperor).
- Participants: only the Caliph and INDEPENDENT landed rulers of his faith (Recognised / Unrecognised / Lesser Amirs /
  Frontier Rulers). Vassals take no part. Thus Nizar (governor) and Nasir (landless) are not in it while the Caliph lives.
- What it does: independent rulers of his faith can seek his investiture (10 years: legitimacy, opinion; they send a
  tribute of about one year's income to the Caliph's personal gold, not to the treasury); he sends robes of honour to
  rising rulers (costs him 40/80 gold, from his gold); he can call defenders when attacked from outside his realm while
  Nominal; victory proclamations; "Captive" makes wars for him cheaper. Text flavour: his titles are called "Caliphate".

## Check against our code
- No overlap with the famine or the revolt: the Caliphate moves the Caliph's personal gold, while the revolt checks
  the treasury (`awr_famine_effects.txt`, `treasury <= 0`). The famine and Nasir events do not touch `d_shiite`.
- No change to diarchy, regency or designated heir in the situation. Diwan's other changes that touch Nizar:
  - `designate_heir_interaction`: only the Diwan top liege can designate. Our `awr_fatimid.4` designates by script: OK.
  - Grand Vizier seat (only in the Diwan council of an EMPIRE-rank Diwan ruler): held by the Vizierate diarch. Nasir is
    an entrenched regent, not a Vizierate diarch, and the Fatimids are kingdom rank (k_egypt): no effect. Check in game.
  - Vizierate: the ruler may Cede Authority to his Vizier (not used by us).
- When Nizar becomes Caliph (holds `d_shiite`), he joins as "the Caliph" and gets an intro letter
  (`iqta_caliphate_intro_for_player_effect`). Then investitures, robes and defenders are his tools.

## Proposals (decision needed)
1. Keep the Caliphate situation as it is (no conflict found).
2. For the later Nizar chapters (III "Dar al-Islam", IV "one Imam" + Rome): use the situation as a goal or a reward,
   for example "Supreme" phase (Caliph of empire rank), a number of Recognised rulers, or a victory proclamation.
3. Other Diwan mechanics (list above) as optional flavour: Mamluks for Nizar's army, robes of honour as chapter reward.
