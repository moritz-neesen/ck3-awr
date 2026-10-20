# Research: Nikephoros Botaneiates (Alin) – administrative government, becoming emperor (1.20.1.1)

## 1. Start situation
- Nikephoros (1740), 64, Strategos (governor) of the Theme of Antioch, administrative government, vassal of Konstantinos X.
- AWR fixes his values (`awr_vanilla_character_patches.txt`): ~19 martial, ~16 intrigue, ambitious/deceitful/brave/schemer.
- His house Botaneiates is a **noble family** (noble family title `d_nf_botaneiates`, "Botaneiates (Antioch)").
  Whether it counts as **powerful family** at start is computed by the game (powerful family rating) – check in game.
- Emperor Konstantinos X (1732): born 1006 (60), arbitrary/gluttonous/lustful, stewardship education 1.
  Vanilla history death 1067.5.22 is after the start date and not applied, but he is old.
- `e_byzantium`: succession law `acclamation_succession_law`, appointment `admin_emperor`
  (`common/succession_appointment/admin_emperor.txt`).

## 2. Ways to the throne

### A. Appointment at the emperor's death (candidate score)
`admin_emperor.candidate_score` – main factors:
| Factor | Value |
|---|---|
| Sum of all 5 skills × 2 | Nikephoros ≈ +106 |
| Age > 60 | −20 |
| Councillor / court position | +20 / +10 (+5) |
| Duchy-tier / kingdom-tier title | +10 / +20 |
| Perk **Dignitas** (diplomacy, Majesty) | +30 |
| Friend / best friend / ward of the emperor | + emperor's legitimacy level |
| Family or same house as emperor, spouse | + scaled by legitimacy |
| Powerful family rating | + |
| Popular opinion in the capital county | + |
| Faith and culture acceptance | − if bad |
| Born in the purple | +50 |
Plus **investment with influence** (up to the investment cap):
- `influence_candidacy_interaction` / `support_candidacy_interaction` ("Influence Candidacy"): spend influence for yourself or others.
- `harm_candidacy_interaction`: lower a rival's score.
- `request_appointment_support`: pay another character to invest for you.
- Scheme **Expand Power Base** (`expand_power_base`): raises investment cap and candidate score.
- Perks `loyalty_and_respect_perk` (military career score) and `ducal_conquest_perk` (civilian career score).

### B. Co-emperor
`request_co_emperor_interaction` ("Declare me Co-Emperor"): to the emperor; allowed if close/extended family
**or** house head of a powerful/dominant family that holds a noble family title (`valid_co_emperor_candidate_trigger`).
Emperor must not be at war, no active diarchy.

### C. Coup
- Scheme **Depose** (`depose`, political, secret, intrigue, 5 years cooldown): target = emperor.
  Requires: house head of a **powerful or dominant family**, not the same house as the emperor, adult.
  Success: the emperor is overthrown, the schemer takes the throne (`depose_desc_general`).
- Scheme **Claim Throne** (`claim_throne`): claim on the liege's primary title → claimant faction / war.
- **Grand Ambitions** (vanilla story `grand_ambitions_story_cycle`, `ep3_story_cycle_grand_ambitions_events.txt`):
  yearly admin event `grand_ambitions.0001` (weight 50 in `ep3_yearly_events_admin`, 50 % chance per year).
  Conditions: house head of powerful/dominant family, influence level ≥ 3, at least duchy tier, not top liege,
  emperor has legitimacy level < 4 and influence level < 4, not humble/content/loyal, ≥ 1 year after start.
  Two routes: claimant faction or depose scheme. Cooldown 20 years.

## 3. Power base (influence)
- Influence comes from being governor, estate buildings, alliance with a noble family house head (`game_concept_influence_desc`).
- Schemes: **Ingratiate Family** (opinion, friendship, influence), **Challenge Status** (steal influence and powerful family rating),
  **Elevate Governorship** (`found_despotate`: kingdom-rank governorship), Promote, Foster Legitimacy.
- Interactions: Request Governorship, Request Re-Appointment, admin confirmation decision.

## 4. Chapter goals – technical check
- **I · Purpur:** `has_title = title:e_byzantium` (or `h_roman_empire` after restoration).
- **II · Der Grenzwächter:** `d_palestine` completely controlled, or the Syrian duchies
  (`d_damascus d_aleppo d_antioch d_edessa d_homs d_lebanon d_palmyra`, from region `world_middle_east_jerusalem`).
  Conflict with Chaos (Nizar holds Jerusalem).
- **III · Theodosische Grenzen:** `retake_eastern_provinces_decision` (`dlc_decisions/ep3_decisions.txt` l. 392):
  holder of `e_byzantium`, administrative, completely controls `custom_theodosian_ere`
  (Syria-Palestine, Egypt, Cyrenaica, Greece, Thessalonika, …), 12 kingdoms as vassals or absent, 1000 prestige.
  Only marker: `flag:retake_eastern_provinces_decision` in global list `unavailable_unique_decisions` – no character.
- **Finale:** Roman finale (`awr_roman_finale_goal_trigger`).

## 5. Useful vanilla game concepts
`candidate_score, influence, investment_cap, governor, governorship, governor_efficiency, noble_family,
powerful_family, dominant_family, estate, co_emperor, appointment, military_career, civilian_career, theme,
admin_confirmation, scheme, claim, liege, title, realm, decision`

## 6. Powerful family rating (house_power_score)
Source: `common/script_values/07_ep3_values.txt` (`house_power_score`, scope = house), defines `NHouse`.
- Powerful: rating ≥ **40** (`POWERFUL_HOUSE_MINIMUM_POWER`) **and** among the top **5** noble families of the realm
  (`POWERFUL_HOUSE_MAX_COUNT`, the emperor's house does not count and is always powerful).
- Dominant: controls a large part of the realm (`dominant_family_threshold_value = 0.25`).

| Part | Value |
|---|---|
| Each house member in the realm | +3 |
| House head's influence level | +5 per level |
| Each house member on the emperor's council | +15 |
| House member is Favored Minister (court position) | +10 |
| House head does not follow the state rite | −25 |
| Estate building **Market** level 1–6 (`market_01`…`market_06`) | +10 … +60 |
| Estate building temple crypt 6 (catacombs) | + per dynasty prestige level |
| Estate located in the imperial capital (Constantinople) | +10 |
| House head has the **imperial** theme administration (`admin_theme_imperial`) | +10 |
| Perk **Heart of the Family** (`familial_familiar_perk`, diplomacy, Family tree) | +10 |
| Dynasty legacy "Power is a Ladder" (administrative legacy 3) | +15 |
| Mass arrests (decision) | −15 |
| Leads a confederation | +10 per member house |
| **Multiplier:** each governorship held by a house member | × (1 + 0.4 per governorship) |
| Imperial house | +100 (after the multiplier) |
| Status challenged by others | − 5 % per challenge |
| Lowborn | −100 |

Main levers for Nikephoros: more governorships for house members (multiplier), council seat (+15), market in the estate,
influence level, the perk, family members in the realm (marriages, children).
