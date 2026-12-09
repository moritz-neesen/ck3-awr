# Plan: Nizar, Chapter II "The Power Struggle" (Der Machtkampf)

Status (2026-10-25): steps 1–3 built (Guard and power 90; secret, scheme, story window; decisions, revolt war, counter-move). Not yet tested in game. Replaces chapter II "The Throne of Cairo" in `docs/research_nizar.md`.
Vanilla references: CK3 1.20.1.1.

## 1. Premise

*The realm is run by the traitor Nasir al-Dawla. My father has become a useless puppet. Before I can oust the traitor, I must gather enough support.*

- Chapter II starts with the father still on the throne and Nasir as his entrenched regent.
- **Actor = Nizar (story owner), arena = the Fatimid realm.** All mechanics work while Nizar is a governor
  and also after he becomes Caliph (inheritance, war). If Nizar inherits while Nasir lives, Nasir stays regent
  (`awr_fatimid.6`, already built).
- Name in texts: Nasir's character scope (`[awr_nasir.GetFirstNameNicknamed]` or similar), not hard text.

### Chapter goals (checklist)
| Goal | Check |
|---|---|
| Nasir is removed | `character:awr_nasir_al_dawla` is dead **or imprisoned** |
| No regency | the Caliph's realm has no regency (any regent) |
| Nizar is Caliph | independent, `k_egypt` (or `e_arabia`) and `d_shiite` (already built) |

Reward on a successful ouster while the father lives: the father names Nizar his designated heir and hands him
the throne peacefully (abdication: `k_egypt`, `d_shiite` and the rest of his titles go to Nizar; the father stays
at court). This also completes the goal "Nizar is Caliph".

## 2. Nasir's position

### 2.1 Power fixed at 90
- No modifier can change diarchy power. Solution:
  - **Clamp:** zz copy (LIOS) of the vanilla scripted effect `update_diarchy_swing_with_perspective_effect`
    (all "Swing the Scales", refused dismissals and most events pass through it). One added block:
    if the diarch is Nasir, set the power back to 90.
  - **Safety net:** monthly check (story effect group): power ≠ 90 → set to 90.
- 90 is above 80 (`regency_cant_be_ended_above_this_point`: no vanilla dismissal) and below 95
  (`regents_can_try_to_overthrow_present_lieges`: no vanilla overthrow).
- Change in existing code: `awr_nasir_make_regent_effect` sets 90 instead of 100.

### 2.2 Modifier "Entrenched Regent" (visible on Nasir)
- Description: *"Cannot be removed by normal means."* Same text in the tooltip of `awr_fatimid.3` / `.6`.
- `monthly_income = 10` (decided): covers the trebuchets (vanilla 0.13 gold per stack per month, ×3 when raised;
  5 stacks ≈ 0.65 / 1.95 gold) and gives him money of his own for bribes and gifts.

### 2.3 Protection of the Guard (murder, abduction)
Tier modifiers by the number of Guard regiments left (swapped by the bribe decision):

| Guard regiments | `enemy_hostile_scheme_success_chance_add` | `enemy_hostile_scheme_success_chance_max_add` |
|---|---|---|
| 4 | −20 | −40 |
| 3 | −15 | −30 |
| 2 | −10 | −20 |
| 1 | −5 | −10 |
| 0 | – | – |

These modifiers protect against all hostile schemes against Nasir (murder, abduction, vanilla and ours).

## 3. The Turkish Guard as men-at-arms

Spawned armies cannot be reduced or disbanded by script (army scope only has `assign_commander` /
`remove_commander`). Men-at-arms regiments can: `create_maa_regiment`, `destroy_maa_regiment`,
`change_maa_regiment_size`, `number_maa_regiments_of_type` (vanilla model: Frankokratia hands Byzantine
regiments to the crusaders).

- **Own MAA type `awr_turkish_guard`:** copy of the horse archers (stack 100), name "Turkish Guard",
  `can_recruit = no`, **no upkeep**.
- **Nasir at game start** (decided; `awr_fatimid_crisis_setup_effect`): 4 regiments × 5 stacks = **2000 men**,
  plus trebuchets (5 stacks = 50, vanilla type, paid by the income modifier). With this army he counts as a
  powerful vassal from the start.
- **First revolt (famine, chapter I):** Nasir raises his Guard; the war-bound spawned army shrinks to the
  difference (about 1000 men, no trebuchets), so the revolt keeps about 3000 men.
- `.5` no longer spawns the "Turkish Guard" army in Cairo. In peace the Guard is not visible on the map;
  the story window shows a counter.
- **Tested 2026-10-25:** `create_maa_regiment` works for Nasir (landless head of a noble family):
  500 horse archers + 50 trebuchets, military power 27600.

## 4. Support in the realm

### 4.1 Three groups of vassals (direct vassals of the Caliph)
| Group | Marker | Visible to Nizar |
|---|---|---|
| Loyal to Nizar | variable list `awr_pledged` on the story | always (character list) |
| Supporters of Nasir | secret `awr_secret_supports_nasir` | only when Nizar knows the secret |
| Neutral | neither | – |

### 4.2 The secret "Supporting Nasir al-Dawla"
- Own secret type (`common/secret_types`). Found by the spymaster's vanilla "Find Secrets".
- **Exposed:** Nizar gets an imprisonment reason on the vassal (criminal secret) and can use it as a hook.
- **Start of the chapter:** 3–5 random direct vassals get it (weighted: low opinion of Nizar, ambitious,
  Turkic culture).
- **Spread:** every 3 months, each neutral vassal with opinion of Nizar < 0 has 5 % chance
  (10 % if ambitious or greedy).

### 4.3 Measure: military strength
- `max_military_strength` of each vassal.
- **Real share** (for the ouster): strength of the loyal vassals ÷ strength of all direct vassals.
- **Display** (`tug_of_war_counter`, −100 … +100): loyal % − **known** Nasir supporters %.
  Hidden supporters are not shown – discovering them is part of the game.

## 5. Scheme "Enlist Support" (Nizar → a direct vassal of the Caliph)
- Political scheme, skill diplomacy, not secret. One target at a time; 3-year cooldown per target.
- **Success chance:** influence level, the target's opinion of Nizar, Nizar's diplomacy.
- **On success, one event with three outcomes:**

| Outcome | When | Result |
|---|---|---|
| a) Pledge | opinion ≥ 30, or loyal / honest / zealous of the same faith | joins `awr_pledged` at once |
| b) Negotiation | default; more likely with ambitious / greedy | options: treasury or gold, a county from Nizar's domain, influence, piety, use a hook on him |
| c) Supporter of Nasir | target has the secret | Nizar learns the secret. Options as in b), **double price**. If he refuses: secret exposed → imprisonment reason |

- **Failure:** the vassal declines, opinion −10.
- Built: `common/schemes/scheme_types/awr_enlist_support_scheme.txt`, interaction `awr_enlist_support_interaction`,
  events `awr_nizar.20`–`.23`. The outcome "pledge" also happens at influence level 4 or more.
  Price: 100 (duchy rank and up: 200), Nasir's man double. Threat option: 50 % (+2 per intrigue, craven +20, brave −20);
  on failure: as Caliph, Nizar exposes the secret (only if he has no imprisonment reason on the vassal yet);
  otherwise event `awr_nizar.24`: try to seize the vassal (50 %, ± prowess and intrigue). Failure: he escapes
  (opinion −40), 15 % chance of a war against Nizar (`awr_power_struggle_war`; defeat = attacker imprisoned).
- When Nizar's spymaster discovers the secret: 3–7 days later a variant of "Nasir's Man" (`awr_nizar.25` → `.23`).
- Duplicate imprisonment reasons: `awr_power_struggle_start_war_effect` removes vanilla's `declared_war_in_admin`
  when the defender is also the attacker's liege (otherwise two reasons from one war).

## 6. Nasir's counter-move (rare event)
- Yearly, 10 % chance while Nizar has loyal vassals: Nasir has one of them arrested on dubious grounds
  ("embezzlement" or "heresy"; the vassal leaves `awr_pledged`).
- Event for Nizar, options:
  - accept it;
  - protest at the Diwan: costs influence, frees the vassal;
  - "This is the last straw": starts the decision "Oust the Traitor" at once.
- Note: from power 60 vanilla gives the regent his own imprisonment interaction; our event comes on top, rarely.

## 7. Decisions

### 7.1 "Oust the Traitor"
- Shown to Nizar while Nasir is regent. Cooldown 3 years.
- **Real share ≥ 66 %:** Nasir is arrested and imprisoned. The regency ends; his Guard regiments are destroyed.
  If the father still rules: event "The Imam steps down" – he names Nizar heir and abdicates in his favour.
- **Below 66 %:** Nasir rises up (own CB, like `awr_turkish_revolt_war`):
  - attackers: Nasir + **all** holders of the secret (now revealed);
  - defenders: Nizar + all loyal vassals (`awr_pledged`, `add_defender`);
  - Nasir raises his remaining Guard; Nizar has his bribed regiments;
  - **the regency must be ended by script** (tested: vanilla does not remove a regent who is at war with his
    liege). The revolt event runs `end_diarchy` on the Caliph; one day later a check ends any new regency
    that vanilla may have chosen (`succession = yes`);
  - **Nizar wins:** Nasir and the attackers are imprisoned;
  - **Nasir wins:** regent again (power 90), loots 200 treasury, Nizar humiliated (prestige, opinion).
- **Risk to test:** when the regency ends, vanilla may look for a new regent (`succession = yes`).
  If yes, end it at once in the same effect.

### 7.2 "Bribe the Turkish Guard" – expensive and lossy
- Cost in Nizar's treasury (gold if none): **300, +100 for each earlier bribe** (300 / 400 / 500 / 600 = 1800 for all four).
- Cooldown 1 year.
- **Nasir loses a whole regiment** (500 men, `destroy_maa_regiment`).
- **Nizar gets only 200–300 men** (2–3 stacks, random: the rest desert or go home), **with normal upkeep**:
  - All bribed men go into **one** regiment "Turkish Defectors" (own MAA type: horse archer values, vanilla upkeep,
    not recruitable). The first bribe creates it, later bribes enlarge it (`change_maa_regiment_size`).
  - **Men-at-arms limit, just enough:** Nizar normally has limit 3 (Wali +3, Egyptian +2, Diwan −2). The first bribe
    gives him a modifier with `men_at_arms_limit = 1` for this one regiment, so his own free slots stay his own.
    Only when the regiment is full (vanilla maximum, 6 stacks for Nizar) does the next bribe open a second
    regiment with one more slot. The modifier goes when the defector regiments are gone.
- Protection tier of Nasir drops by one.
- **Risk:** 20 % chance that Nasir notices: he has one loyal vassal arrested (event from 6).
- Result after four bribes: Nasir has no Guard; Nizar has 800–1200 horse archers (in one or two regiments) for 1800 treasury
  plus monthly upkeep – strong, but paid for.

### 7.3 Nasir falls in another way (built)
- Nasir dies (murder, battle, age) or someone imprisons him while chapter II runs: the same result as a
  successful ouster (regency ends, Guard disbanded, the father abdicates in Nizar's favour). Hook: `on_death`
  and `on_imprison` → `awr_nasir_removed_elsewhere_effect`. The global variable `awr_nasir_fallen` makes sure
  that this happens only once.
- Nasir wins the revolt war: regent again, 200 gold, Nizar loses prestige (`major_prestige_loss`), his loyal
  vassals are disappointed (−20 opinion).
- Another Fatimid is Caliph when Nasir falls (the father died first): no abdication; event `awr_nizar.36`
  gives Nizar a pressed claim on `k_egypt`; the Imamate follows when he takes the throne.
- Defector slots: monthly check removes `awr_defector_slot_1/2_modifier` when the regiments are gone.

## 8. Story window, chapter II
- Text: heading, goal sentence, the three goal lines.
- `tug_of_war_counter` "Support in the realm" (−100 Nasir … +100 Nizar, known information).
- `basic_counter` "Turkish Guard (regiments)" 0–4.
- `character` Nasir.
- `character_list` "Loyal to you" (`awr_pledged`), `character_list` "Known supporters of Nasir".
- Decisions: chapter decision, "Oust the Traitor", "Bribe the Turkish Guard".

## 9. Changes to built parts
- `.5` / `awr_nasir_make_regent_effect`: power 90; MAA Guard instead of the spawned army; "Entrenched Regent" modifier.
- `.6` "The Regent Remains": text stays; tooltip "cannot be removed by normal means".
- Chapter II texts, goals and display in the story (old "Throne of Cairo" texts are replaced).

## 10. Open questions
1. (Decided: after a successful ouster, the father names Nizar heir and abdicates in his favour.)
   Decided: the abdication also follows when Nizar wins the revolt war – if the war can be fought between
   Nizar and Nasir while Nizar is not yet Caliph. Two ways, to be tested:
   - **A (chosen, tested 2026-10-25):** Nasir declares the revolt war directly on Nizar (own CB). Works inside
     the same realm; the Caliph gets a crime (imprisonment reason) on Nasir for a war inside an administrative realm.
   - **B (fallback):** Nasir declares the war on the Caliph as in the first revolt, and Nizar joins as a defender
     (`add_defender`); his loyal vassals too. Victory counts for Nizar if he took part.
   In both ways the father abdicates in Nizar's favour after the victory.
2. (Decided: 66 % of the vassals' military strength for the peaceful arrest.)
3. (Decided: yes – all vassals in `awr_pledged` join the war on Nizar's side automatically, as defenders.)
4. (Decided: the system is only active for Nizar as a player. Under an AI Caliph, e.g. al-Majid, Nasir rules
   until his death.)

## 11. Technical risks (test early)
- ~~MAA for a landless administrative character~~ – works (test 1).
- ~~War between Nasir and Nizar inside the realm~~ – works (test 2).
- ~~Regent at war with his liege is removed by vanilla~~ – **no** (test 3): end the regency by script.
- Own secret type: criminal reason and hook on exposure.
- Clamp in the zz copy of `update_diarchy_swing_with_perspective_effect`.
- New regent search after `end_diarchy` (vanilla's own dismissal uses `end_diarchy` too; check that no new regent follows).
- Own scheme type (structure as `sway_scheme`) and its interaction.

### Tests from the Diwan Caliphate research (#9, for #21)
Background: `docs/research_caliphate.md`, sections 3 and 6.
1. The Shiite Caliphate (`iqta_caliphate_shiite`) stays in phase Ascending while Nasir is regent (a regent is not a liege).
2. Nizar as governor gets no Caliphate intro letter and is in no participant group.
3. After `awr_nizar.30` (abdication) Nizar holds `d_shiite`, gets the intro letter `iqta_caliphate.0010` once and is in
   the group "The Caliph"; `k_egypt` keeps the Fatimid dynasty name.
4. After the deposition: does a "Diwan Authority has fallen" message appear (`iqta_diwan_authority_usurped`)? Expected
   only above level 1.
5. Power-struggle war at Diwan Authority level 2 (`vassal_internal_wars_banned`): set the law on the Caliph
   (console or `add_realm_law_skip_effects = diwan_authority_2`), then start the war (ouster with less than 66 %, or
   `awr_nizar.24`). `debug.log` must show `AWR: Machtkampf-Krieg begonnen`, not `FEHLER: ...`.
6. Watch whether AI Nasir as regent uses Syphon Treasury or Adjust Bureaucracy (Diwan versions).
7. Chapter II "How" text: the line on Demand Submission shows the current name of `d_shiite` (flavorized).
8. Hot join (Nizar AI): he never takes "Establish Hereditary Rule"; when he takes `k_egypt` (also as AI), he gets
   `d_shiite` (`debug.log`: `AWR: Imamat folgt dem Thron`), and `awr_nizar.36` gives him the pressed claim on
   `k_egypt` also as AI.
9. Chapter III "How" text: as Caliph with `e_arabia` the phase is Supreme, and Demand Submission is offered on a
   king of his faith.

## 12. Effort (rough)
| Part | Files |
|---|---|
| MAA type, modifiers, clamp | `common/men_at_arms_types`, `common/modifiers`, zz scripted effect |
| Secret | `common/secret_types` + spread pulse |
| Scheme | `common/schemes/scheme_types`, interaction, 2–3 events |
| Decisions, revolt CB | `awr_chapter_decisions` or own file, `awr_wars.txt`, 4–5 events |
| Story window, texts DE/EN | story cycle, custom loc, localization |

## Later (after Aurora)

- Nizar's texts assume that his brother is caliph. Adapt them for the case where Nizar is NOT caliph,
  e.g. lines such as "he signs his own decrees in my father's name". (Note from Moritz, 2026-10-26.)
