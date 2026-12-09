# Research: the Diwan Caliphate and the other Diwan mechanics, against Nizar and the Fatimid crisis (#9)

Status: research 2026-12-09; decisions and build at the end ("Decisions (2026-12-09)").
Sources: our merged Diwan copy (`zz_awr_diwan_iqta_*`), `docs/diwan_readme_1.21.txt` (section "THE CALIPHATE", lines 328-376),
vanilla 1.21 text files, and the AWR files for Nizar and the Fatimid crisis.
Related: #20 (Nizar texts when he is not Caliph), #21 (chapter II test), #22 (Fatimid crisis test).

Short names in this document:
- "Caliph" = holder of `d_shiite` (in 1066: al-Mustansir, 3096).
- "S" = `common/situation/situations/zz_awr_diwan_iqta_caliphate_situation.txt`.
- "CE" = `common/scripted_effects/zz_awr_diwan_iqta_caliphate_effects.txt`.
- "CT" = `common/scripted_triggers/zz_awr_diwan_iqta_caliphate_triggers.txt`.
- "OA" = `common/on_action/zz_awr_diwan_iqta_on_actions.txt`.
- "EV" = `events/zz_awr_diwan_iqta_caliphate_events.txt`.

## 0. Main findings (one line each)

1. The Shiite Caliphate starts at game start for the Fatimids, in phase **Ascending** (al-Mustansir is independent, highest title `k_egypt`).
2. Only the Caliph and **independent landed** rulers of his faith take part. Nizar (governor) and Nasir (landless) are not participants while Nizar is a vassal.
3. The situation does **not** touch regency, diarchy swing, designated heir, succession, treasury, health or the famine.
4. When Nizar holds `d_shiite`, he becomes "the Caliph" of the situation automatically; our chapter II goal and the situation use the same title.
5. No real collision with our code. There are some possible collisions (section 3), all low or "test in game".
6. Nasir is of the **same faith** as the Caliph (`shia`, rite `imami`). Thus "Captive" never fits him; "Protected" would fit, but only a liege can be a protector in Diwan.
7. As Caliph, Nizar gets useful tools for chapters II-IV: Demand Submission (a hook on his own duke and count vassals), -75 % CB cost in the heartlands, Supreme phase after `e_arabia`.
8. Other Diwan mechanics that touch the crisis: Syphon Treasury takes from the Treasury (Nasir as regent), Diwan Authority can ban wars between vassals, AI "Establish Hereditary Rule" for a hot-join Nizar, heir petition (practically inert), Dawla legacy 1 (easier Dar al-Islam).
9. Nothing in Diwan makes Nizar unplayable. Hot join has two gaps, one from Diwan (AI hereditary rule) and one from our own code (`is_ai = no` in the imamate hook).

## 1. What the Caliphate situation is

### 1.1 Start
- One unique situation per Islamic Head-of-Faith title. Shiite: `iqta_caliphate_shiite` (S:439-858), `is_unique = yes` (S:469).
- Start: `iqta_game_start_caliphate` (OA:1171-1183) in `on_game_start_after_lobby` (OA:5-18) calls
  `iqta_caliphate_situation_start_all_effect` (CE:440-452). That calls `iqta_caliphate_situation_start_effect` (CE:372-437)
  for `d_shiite`. The situation starts when the title has a holder (CE:375-376).
- Start phase = the Caliph's standing at that moment (CE:379-417). Vanilla holder of `d_shiite` from 1036.6.13 is 3096
  (vanilla `history/titles/00_other_titles.txt`, `d_shiite`). He is independent; his highest title is `k_egypt`
  (`e_arabia` has no holder in 1066). Thus **the Fatimid Caliphate starts in "Ascending" at the 1066 start.**
- If `d_shiite` becomes vacant, the situation ends (CE:446-449, 454-459). If the title is destroyed (for example by the
  Dar al-Islam), it ends too (`iqta_caliphate_title_destroyed`, OA:1212-1214; CE:462-509).
- A new Head-of-Faith title (for example `h_dar_al_islam`, or a rite title such as `d_nizari`) gets a "spare" Caliphate
  one day after a Muslim gains it (OA:1294-1305, EV `iqta_caliphate.0030`, CE:776-906).
- Area: the whole map (S:472-479). Participation depends only on the group triggers.

### 1.2 Phases (the Caliph's standing)
Triggers in CT:18-59. All phases can go to all other phases (`future_phases`, takeover 100 points).

| Phase | Condition (CT) | Lines in S | Effects (parameters are display only; the script applies them elsewhere) |
|---|---|---|---|
| Captive | vassal (or guest) of a ruler of **another faith** (CT:18-30) | 564-626 | Rulers of his faith: -75 % CB cost against his liege ("Free the Caliph"). The captor takes 3/4 of investiture gifts (CE:81-96). |
| Protected | vassal (or guest) of a ruler of **his faith** (CT:32-44) | 628-667 | The liege always holds the investiture (CE:116-139) and takes 1/2 of the gifts (CE:97-109). |
| Nominal | independent, duchy or lower (CT:46-49) | 669-731 | Defenders: rulers of his faith can join when he is attacked from outside his realm (OA:1243-1261, CE:142-363). |
| Ascending | independent, kingdom (CT:51-54) | 733-793 | Demand Submission on rulers of his faith of duke rank and lower; -75 % CB cost in the "Restore the Empire" case; Unrecognised kings in range: -0.1 legitimacy/month, -5 same-faith opinion. |
| Supreme | independent, empire or higher (CT:56-59) | 795-855 | Demand Submission on kings and lower; -75 % CB cost for any heartlands title; Unrecognised: -0.2/month, -10. |

### 1.3 Catalysts
- `common/situation/catalysts/zz_awr_diwan_iqta_caliphate_catalysts.txt:3-7`: five empty catalysts, one per phase.
- `iqta_caliphate_situation_update_effect` (CE:512-568) fires the catalyst of the Caliph's current standing.
- It runs from `iqta_caliphate_situation_refresh` (OA:1201-1210) on `on_vassal_change` (OA:26-27), `on_title_gain`
  (OA:75-82) and `on_title_lost` (OA:134-138), and on faith change (OA:572-575). There is no pulse for the phase.
- On a phase start, player participants get the letter `iqta_caliphate.0011` (CE:586-599, EV:137).

### 1.4 Participant groups (S:481-561)
| Group | Condition | Lines |
|---|---|---|
| The Caliph | `title:d_shiite.holder = this` | 483-492 |
| Recognised | independent, county or higher, faith head = `d_shiite`, has or once had his investiture | 494-508 |
| Unrecognised | independent king or emperor, in his diplomatic range, never recognised | 510-525 |
| Lesser Amirs | independent duke or count, in range, never recognised | 527-543 |
| Distant Rulers | independent, out of range, never recognised | 545-560 |

All non-Caliph groups need `is_independent_ruler = yes` and `iqta_can_hold_caliphal_investiture_trigger` (landed, not
herder, adventurer, mercenary or holy order; CT:182-190). **Vassals and landless characters never take part.**
Each group's `on_join` gives a player the fullscreen intro `iqta_caliphate.0010` once (CE:571-582, EV:92-134).

### 1.5 What it does to the Caliph
- Title names: `iqta_caliph_naming_update_effect` (`common/scripted_effects/zz_awr_diwan_iqta_effects.txt:26-83`) sets a
  flag on the Caliph for the tier of his highest title. The flavorization (`common/flavorization/zz_awr_diwan_iqta_caliphate_flavorization.txt:8-36`,
  priority 500) then calls his kingdom or empire "Caliphate" (loc `iqta_caliphate_kingdom` = "Caliphate"). With our
  dynasty naming (`awr_fatimid_keep_dynasty_name`, `common/on_action/awr_on_actions.txt:250`) `k_egypt` shows as a
  "Fatimid Caliphate". A Caliph of duke rank gets `d_shiite` as primary title (effects file lines 60-82).
- Investiture (`iqta_seek_investiture_interaction`, `common/character_interactions/zz_awr_diwan_iqta_caliphate_interactions.txt:8`):
  independent rulers of his faith ask; it costs them piety and a gift of gold (one year's income, 25-300). The Caliph
  receives the gift as **gold**, not treasury (CE:70-113). Granting gives him legitimacy (README:355). The ruler gets
  `iqta_caliphal_investiture_modifier` for 10 years (`common/modifiers/zz_awr_diwan_iqta_caliphate_modifiers.txt:6-11`),
  a laqab if he has no nickname (CE:930-976), and a king or emperor becomes a "Sultan" (CE:56-63).
- Robes of honour (khil'a): when a ruler of his faith wins a crown by creation, usurpation, conquest, independence or
  faction (OA:1398-1415, not by inheritance or deposition) or converts (OA:1419-1428), the Caliph gets
  `iqta_caliphate.0065` (EV:497). Sending costs **gold**, at most 1/4 of his gold, 40 or 80
  (`common/script_values/zz_awr_diwan_iqta_values.txt:593-605`).
- Demand Submission: Diwan adds a branch to vanilla `fp3_demand_submission_interaction`
  (`common/character_interactions/zz_awr_diwan_iqta_caliphate_overrides.txt:35-53`). Accept = the Caliph gets a
  `caliphal_submission_hook` on the ruler (line 214). Decline = piety loss for the ruler. The recipient does not need to
  be independent. The AI picks only `neighboring_rulers` (lines 282-283).
- CB cost: `common_cb_cost_multiplier_core` override (`common/script_values/zz_awr_diwan_iqta_overrides.txt:868-940`):
  Captive -> his followers pay 25 % against his captor; Ascending -> he pays 25 % for external wars on titles in his de jure
  empire and in the heartlands (`e_arabia`, `e_persia`, `k_maghreb`, `k_tahert`, `k_africa`; CT:70-83), only against
  non-Muslims and unrecognised rulers; Supreme -> the same for any heartlands title.
- Victory proclamations (EV `iqta_caliphate.0040`-`.0042`, CE:1041-1054) and defenders (Nominal only).
- Yearly (OA:1231-1240): protector and tributaries keep their investiture; the "Unrecognised" maluses are refreshed.

### 1.6 Succession, anti-caliphs, protectors, investiture
- **Succession:** the situation does not change any succession. It only follows who holds `d_shiite`.
- **Anti-caliphs:** Diwan uses vanilla 1.21 "religious head challenger" (the antipope system). `iqta_defies_caliph_trigger`
  (CT:162-169) = Detractor trait, or is/sponsors/follows a challenger. Such a ruler cannot get investiture or robes
  (CE:7-11, 981-986) and loses his recognition each quarter (OA:1555-1564). Vanilla decision
  `declare_yourself_antipope_decision` (vanilla `common/decisions/dlc_decisions/pam/pam_antipope_decisions.txt:297`,
  title "Declare yourself Caliph" for Muslims) is shown for an administrative ruler of a temporal-head faith, but is valid
  only for an independent ruler (`top_liege = this`, line 403).
- **Protectors:** the liege of a Protected Caliph (CE:116-139).
- **Investiture loss:** on becoming a vassal, on faith change, on war against the Caliph (OA:1321-1347).

### 1.7 Map titles, flavorization, window
- Map titles: **empty stubs** in our copy (`common/landed_titles/zz_awr_diwan_iqta_caliphate_map_titles.txt`,
  `..._map_effects.txt`, `..._map_triggers.txt`: "removed (empty stub)"). No new map title exists.
- Flavorization: section 1.5; the Sultan style is in `common/flavorization/zz_awr_diwan_iqta_sultan_flavorization.txt`.
- Window: `gui/window_iqta_caliphate.gui` (S:441 `gui_window_name`). Our famine has its own window
  (`gui/window_awr_famine.gui`). Different situation types, different windows: no conflict.

## 2. Effect on the three people

### 2.1 al-Mustansir (3096)
- He is "the Caliph" from day one, in phase Ascending. As AI he gets no intro letter.
- He can grant investitures and robes, and get hooks by Demand Submission. All of this moves **gold**, never the
  treasury. The famine revolt checks the treasury (`common/scripted_effects/awr_famine_effects.txt:111-119`). No effect.
- -75 % CB cost in the heartlands (section 1.5) can make the AI Caliph a bit more willing to attack Sunni or Christian
  neighbours in `e_arabia`. This is ordinary vanilla risk, a little higher.
- No effect on his health (base health 7, `history/characters/awr_vanilla_character_patches.txt:127-146`), his regency,
  his designated heir or his treasury.
- If he becomes a vassal of a non-Shia ruler (for example the Seljuks or Nikephoros take Egypt), the Caliphate becomes
  Captive: all Shia rulers pay 25 % CB cost against the captor.

### 2.2 Nizar (41706)
| Case | Effect |
|---|---|
| Heir and governor (vassal) | Not a participant (all groups need independence or `d_shiite`). No modifier, no letter. A **player** Caliph could use Demand Submission on him; the AI Caliph does not (AI targets only `neighboring_rulers`). |
| Player, not Caliph, still a vassal | Same as above. He sees the situation only in the situation list, not as a participant. |
| Caliph (holds `d_shiite`) | Joins group "The Caliph" at once; fullscreen intro `iqta_caliphate.0010` once; `k_egypt` named "Caliphate". Phase Ascending (king) or Supreme (`e_arabia`). Tools: Demand Submission on his own duke and count vassals of his faith (hooks); -75 % CB cost in the heartlands; grant investitures (legitimacy, gold); robes; proclamations. If Nasir is still regent (inherited throne, `awr_fatimid.6`), nothing changes in the situation: a regent is not a liege. |
| Independent, not Caliph (claim war without `d_shiite`, independence) | Joins as Unrecognised (king) or Lesser Amir. As a king in range of an Ascending or Supreme Caliph: -0.1 or -0.2 legitimacy per month and -5 or -10 same-faith opinion until he seeks investiture. Can seek investiture (piety level 2+, gold gift). Can declare himself anti-caliph (vanilla); then he "defies the Caliph". |
| Holds the old Caliph as vassal or courtier | Caliphate becomes Protected; Nizar is the protector: standing investiture (renewed yearly) and half of all investiture gifts. This happens for an **AI** Nizar, because our imamate hook gives `d_shiite` only to a player (`awr_on_actions.txt:235-247`, `is_ai = no` at line 238). |

### 2.3 Nasir al-Dawla (`awr_nasir_al_dawla`)
- Never a participant: he is landless (CT:182-190 needs `is_landed = yes`).
- His regency does not change the phase: Captive and Protected need a liege or a host (CT:18-44). A regent is neither.
- He is of the same faith as the Caliph (`history/characters/awr_characters.txt:148`, rite `imami`; vanilla rite `imami`
  has `faith = shia`). Thus even an AWR rule "regent counts as holder" would give Protected, not Captive.
- The revolt war (`awr_turkish_revolt_war`, `common/casus_belli_types/awr_wars.txt:5`) does not call defenders: the
  Caliph is Ascending, not Nominal, and Nasir is inside his realm (OA:1243-1250). It does not cost Nasir an
  investiture: he has none (OA:1338-1347).

## 3. Collisions with our code

| Our part | Result | Reason (file:line) |
|---|---|---|
| Famine situation `awr_famine` | **None** | Different situation and window. The famine checks the treasury (`awr_famine_effects.txt:111-119`); the Caliphate moves only gold (CE:86-111; values file 593-605). The revolt fires once (global var, lines 140-157). |
| Truce (`awr_fatimid.3`, white peace) | **None** | Diwan's war hooks act only for a Nominal Caliph or a recognised attacker (OA:1243-1261, 1338-1347). |
| Deposition (`awr_nizar.30`, `depose = yes`, `events/awr_nizar_events.txt:405-436`) | **Possible, minor** | Diwan Authority carry-over: `iqta_diwan_authority_usurped` (OA:303-323) fires when a title is taken from a living holder. Nizar keeps the level less one, never below 1. In 1066 the level is at most 1 (README "At game start ... Delegated Authority at most"), so normally no change; later a message "Diwan Authority has fallen" can appear. The situation phase updates correctly; no robes event (deposition is not a "rising ruler" transfer, OA:1400-1410). |
| Turkish Guard, regency, power 90, diarchy clamp (`awr_fatimid_effects.txt:106-129, 183-193`; `common/scripted_effects/zz_awr_diarchy_scripted_effects.txt`) | **None** from the Caliphate. **Possible** from other Diwan objects | The Caliphate has no diarchy code. Diwan overrides three vanilla diarch interactions (README "VANILLA CONTENT CHANGED"): Syphon Treasury pays from the **Treasury** (`zz_awr_diwan_iqta_effects.txt:7-19`), Subsidise Authority and Adjust Bureaucracy work for Diwan Authority. Vanilla entrenched regency unlocks Syphon Treasury and Subsidise at swing 0 (vanilla `00_regencies.txt`, `regency`). Thus Nasir (AI regent) can drain the Caliph's treasury and change Diwan Authority. None of them changes the swing; the clamp stays valid. |
| Nasir's secret and scheme (`awr_secret_supports_nasir`, `awr_enlist_support`) | **None** (synergy) | Diwan has no secret or scheme objects for this. As Caliph, Nizar can get hooks by Demand Submission; the Enlist Support negotiation already offers "use a hook". |
| Revolt war and power-struggle war (`awr_wars.txt:5, 93`; `awr_power_struggle_start_war_effect`, `awr_nizar_effects.txt:217`) | **Possible, test** | Diwan Authority level 2 has the hard-coded flag `vassal_internal_wars_banned` (`common/laws/zz_awr_diwan_iqta_diwan_laws.txt:174`), level 3 `vassal_all_wars_banned_permanent` (line 275). The level rises with the share of counties under the Diwan: from 1 to 2 after about 5 years (target two levels away), then 10 years more (README "DIWAN AUTHORITY"). Thus chapter II (about 1068-1075) can fall into level 2. Unknown: does the flag stop a scripted `start_war` between Nasir and Nizar? The test 2026-10-25 (way A) was before the 1.21 Diwan. |
| `awr_nizar.36`, imamate follows the throne (`events/awr_nizar_events.txt:611-636`; `awr_on_actions.txt:235-247`) | **None** | Diwan's `on_title_gain` (OA:75-82) only refreshes the situation and names. If Diwan's rising-ruler check runs before our `get_title = title:d_shiite`, the old Caliph gets `iqta_caliphate.0065` 7 days later; the event trigger (EV:521-530) needs him to be Caliph still, so it does not fire. Harmless. |
| Chapter I goals (`awr_chapter_triggers.txt:402-434`) | **None** from the Caliphate. **Possible** from other Diwan objects | Influence goal: an AI Nizar can take "Establish Hereditary Rule" (`common/decisions/zz_awr_diwan_iqta_decisions.txt:5-140`, AI every 6 months) and become Clan (no influence). Palestine goal: Mamluk "paid in land" can replace the weakest Frontier or Military governor (`events/zz_awr_diwan_iqta_outsiders_events.txt:207-260`, `events/zz_awr_diwan_iqta_mamluk_events.txt:249-318`); Nizar (martial about 19) is very unlikely the weakest. |
| Chapter II goals (`awr_chapter_triggers.txt:437-491`) | **None** | The goal "holds `d_shiite`" is the same test as the Caliph group (S:490). No-regency and Nasir goals are untouched. |
| Chapter III goals (`awr_chapter_triggers.txt:494-512`) | **None** (synergy), one **possible** side effect | Ascending and Supreme give -75 % CB cost for heartlands wars against unrecognised Muslims (Sunni Seljuks count as unrecognised by the Shiite Caliph) and non-Muslims. Side effect: if Nizar holds the Abbasid Caliph (`d_sunni` holder) as vassal or guest, the Sunni Caliphate is Captive and all Sunni rulers pay 25 % CB cost against Nizar. |
| Chapter IV and finale (`awr_dar_al_islam_finale_goal_trigger`, lines 515-526; `events/awr_victory_events.txt`) | **None** | The Diwan copy of `create_dar_al_islam_decision` (`common/decisions/zz_awr_diwan_iqta_dar_al_islam_decision.txt:40-53`) only removes the share of Islamic counties for a dynasty with Dawla legacy 1. Our goal accepts `h_dar_al_islam` (line 452). The Shiite Caliphate ends when `d_shiite` is destroyed; a spare Caliphate starts for `h_dar_al_islam`. Victory events have no Diwan reference. |

## 4. The other Diwan mechanics

| Mechanic | Touches Nizar or the crisis? | How |
|---|---|---|
| Diwan council (dawawin), Grand Vizier, Notables | Not now | Only for an independent Diwan ruler of **empire** rank (README "Diwan council", "Grand Vizier", "Notables of the Diwan"), or a king with Dawla legacy 4. The Fatimids are kingdom rank. The Grand Vizier seat is only for a Vizierate diarch; Nasir is a regency diarch. Chapter III (`e_arabia`): Nizar gets the council and Notables (-40 opinion without a seat). |
| Diwan Authority laws | Yes | Level follows the county share, max 1 at start, about +1 per 5-10 years. Level 2 bans wars between vassals (section 3). A lost liberty faction or civil war lowers it. Nasir as regent can lower it (Adjust Bureaucracy) or speed it up (Subsidise). `can_designate_heirs` from level 1 (laws file line 77). Deposition and claim war: carry-over minus 1 (section 3). |
| Mamluks (trait, Mamluk Elite, coup, succession, Purchased Outsiders) | Indirect | Nasir and his Guard are not Mamluks. The AI Caliph (king) can buy Mamluks every 2 years if he has 2x the price in gold (unlikely in the famine). A bought Mamluk can take the weakest Frontier or Military governorship. A Mamluk coup needs a Mamluk Amir with titles: not present. |
| Dawla legacy (Fatimid dynasty 589) | Yes, later | Only the dynast picks; AI weight x10 for Diwan (`common/dynasty_perks/zz_awr_diwan_iqta_dawla_perks.txt:4-29`). Level 1: Dar al-Islam without the county share (helps chapter IV). Level 2: unlocks the Shura law (can change who inherits `k_egypt`). Level 4: council for kings. Level 5: Mamluk Elite without the trait. |
| Hereditary diploma (Dawla 3) | No | Heirs of **invested** rulers inherit the investiture (OA:1474-1489). The Caliph does not hold his own investiture. |
| Iqta (governors, provinces, tax decrees, hereditary rule) | Yes | Nizar is a Diwan governor (`history/titles/awr_diwan_titles.txt:275-285`). Influence and the Enlist Support scheme depend on it. "Establish Hereditary Rule" makes a governor Clan; AI governors take it by the Japanese House Fief AI. A player Nizar only by his own choice. |
| Heir petition (`iqta_heir_petition_yearly`, OA:1493-1531) | Possible, very unlikely | 15 % a year, needs a consort of the Caliph who is the mother of an adult son who is not the heir. 3096 has no spouse in vanilla history and no son with a named mother. It can only start after an in-game marriage, and then the son must be adult. It could then replace the designated heir set by `awr_fatimid.4` or `awr_nizar.30`. |
| Inheritance events (divided house) | Possible | When a Diwan ruler dies, heirs who get part of his land as vassals may turn Clan (README "A divided ruling house"). Relevant only if Nizar inherits only a part. |
| Robes of honour, Sultan naming, laqab | Flavour | For independent rulers; Nizar as independent king or as Caliph. |

## 5. Can Nizar become unplayable, or are his chapters blocked?

- **Unplayable:** no. The Caliphate never imprisons, kills, unlands or vassalizes anyone. It only adds modifiers, hooks,
  letters and CB costs. Other Diwan objects also do not remove Nizar, except the unlikely Mamluk governor replacement.
- **Chapters blocked by the Caliphate:** no. Chapter II needs `d_shiite`; the situation follows that title and does not
  move it.
- **Hot join (Nizar starts as AI):**
  - The story is created for him even as AI (`awr_on_actions.txt:44-49`); chapters advance only for a player
    (`common/story_cycles/awr_story_nizar.txt:261`), chapter flavour only for a player (line 176).
  - Diwan risk: an AI Nizar may take "Establish Hereditary Rule" and become Clan before the player joins. Then he has no
    influence: chapter I goal `influence_level >= 3` cannot be met, and the chapter II scheme loses its influence
    factor. Cost for him: 500 + 250 x domain size prestige, plus gold; AI base -25 plus the House Fief weights
    (`common/scripted_modifiers/zz_awr_diwan_iqta_scripted_modifiers.txt:5`). Probability: low, not zero.
  - Our own gap (not Diwan): `awr_nizar_imamate_follows_throne` needs `is_ai = no` (`awr_on_actions.txt:238`), and
    `awr_nizar.36` fires only for a player (`awr_nizar_effects.txt:335`). An AI Nizar who takes `k_egypt` does not get
    `d_shiite`. The old Caliph then stays Caliph as Nizar's vassal or courtier (Protected). The chapter II goal stays
    open until Nizar gets `d_shiite` in another way.
  - Vanilla (not Diwan, already in #21): an entrenched regent at swing 40+ can revoke titles, at 60+ imprison vassals
    (vanilla `00_regencies.txt`, `regency`). This can hit Nizar at power 90.

## 6. Options

### Option A: keep the situation as it is
Choices:
1. Keep it unchanged; add the checks of section 7 to #21 and #22.
2. Keep it, and add one story-window line in chapter II/III that shows the Caliphate phase (read-only, no new rule).
3. Keep it, and mention the Caliph tools (Demand Submission, heartlands CB) in the chapter II/III "How" texts.

Recommendation: **A1 now, A3 with #20.** Reason: no real collision; the tools already help Nizar.

### Option B: limit it
Choices:
1. Guard the heir petition: no petition for 3096 while Nizar's story is in chapter I or II (one AWR line in
   `iqta_hp_ruler_trigger`, `common/scripted_triggers/zz_awr_diwan_iqta_heir_petition_triggers.txt:5`).
2. Block AI "Establish Hereditary Rule" for 41706 (one AWR line in the AI part of
   `iqta_claim_hereditary_rule_decision`), to protect a hot-join Nizar.
3. Remove the Caliph branch of Demand Submission against his **own** vassals (not recommended: it is a useful tool for
   a Caliph Nizar).
4. Turn the situation off for `d_shiite` (not recommended: loses flavour, needs changes to several Diwan files).

Recommendation: **B2 only, and only if hot join is a real plan; B1 not needed now.** Reason: B1 risk is near zero
without a consort; B2 protects the chapter I goal. Every B choice changes a Diwan file: list it in `docs/diwan_merge.md`
("AWR changes to Diwan") so that a Diwan update keeps it.

### Option C: use it as the base for chapter II
Choices:
1. Goal "Caliph" stays `d_shiite`; add a second accepted state "**Protector of the Imam**": Nizar is independent, holds
   `k_egypt`, and the `d_shiite` holder is his vassal or courtier (Caliphate phase Protected). This also covers the AI
   and hot-join gap and the "brother is Caliph" case.
2. "**Anti-caliph**" branch for the not-Caliph case: when Nizar is independent and not Caliph, a story event points to
   vanilla "Declare yourself Caliph" (the historical Nizari schism). Diwan then treats him as defiant (no investiture).
3. Reward or goal flavour from Diwan: on chapter II completion, robes of honour text or the laqab; chapter III goal
   line "Caliphate Supreme".
4. Nasir's regency as a Caliphate phase: an AWR rule that shows "Protected" while Nasir is regent. Flavour only, because
   the protector effects need a landed liege (CE:116-139, CT:182-190).

Recommendation: **C1, built together with #20; C2 as optional later content; not C4.** Reason: C1 fixes a real gap
with a small trigger change and matches the situation's own rules.

### Effect on #20, #21, #22
- **#20 (texts when Nizar is not Caliph):** the text cases are: (a) Nizar is Caliph; (b) father is Caliph; (c) a
  brother is Caliph and independent; (d) Nizar is independent and holds the Caliph (Protected, option C1);
  (e) Nizar is an anti-caliph (option C2). Use `[GetTitleByKey(...).GetName]`, not fixed words: Diwan renames the
  Caliph's highest title to "Caliphate".
- **#21 (chapter II test), add:** phase stays Ascending while Nasir is regent; no intro letter for Nizar as governor;
  after `awr_nizar.30` Nizar gets the intro letter and the Caliph group; check for a "Diwan Authority has fallen" message;
  test the power-struggle war at Diwan Authority level 2 (`vassal_internal_wars_banned`); watch whether AI Nasir uses
  Syphon Treasury or Adjust Bureaucracy.
- **#22 (Fatimid crisis test), add:** both windows (famine and Caliphate) open without errors; the revolt war does not
  call Caliphate defenders; the Caliph's gold stays at 0 or more (robes need gold; investiture gifts add gold);
  the treasury after the regency (Syphon Treasury takes from it).

## Decisions (2026-12-09)
1. **Keep the Caliphate situation unchanged** (option A1 and A3). Test points of section 6 are in
   `docs/plan_nizar_chapter2.md` (for #21) and `docs/fatimid_crisis.md` (for #22). The Caliph's tools are in Nizar's
   "How" texts: Demand Submission in chapter II (`awr_nizar_chapter_2_how`), heartlands war cost and the Supreme phase
   after `e_arabia` in chapter III (new key `awr_nizar_chapter_3_how`). Titles by `GetTitleByKey(...).GetName`.
2. **Protect an AI Nizar (hot join)** (option B2 and the own gap): one `# AWR` line in the `ai_potential` of
   `iqta_claim_hereditary_rule_decision` (recorded in `docs/diwan_merge.md`); `awr_nizar_imamate_follows_throne` and the
   call of `awr_nizar.36` no longer need `is_ai = no`. Option C1 ("Protector of the Imam") is not built now.
3. **Our wars and the Diwan Authority war ban:** no change to Diwan needed. `vassal_internal_wars_banned` is not a
   hard-coded law flag (vanilla `common/laws/_laws.info`); vanilla tests it only in `declare_war_interaction`
   (`allows_declaring_war_against_target_trigger`, `war_declarer_needs_hook_on_liege`). Our wars start by `start_war`
   from script and do not pass through that interaction; their CBs are `valid_to_start = { always = no }` anyway.
   `awr_power_struggle_start_war_effect` now logs whether the war started (open point 1 below is the in-game check).

## 7. Open points (test in game)
1. Does `vassal_internal_wars_banned` stop a scripted `start_war` between two vassals of the same liege?
2. Does `depose` move `d_shiite` to the designated heir under Diwan 1.21 (tested before the re-merge)?
3. Does a non-participant player see the Caliphate in the situation list?
4. Order of `on_title_gain` handlers (AWR `awr_on_actions.txt` vs Diwan `zz_awr_diwan_iqta_on_actions.txt`): only
   cosmetic (section 3, `awr_nizar.36`).
