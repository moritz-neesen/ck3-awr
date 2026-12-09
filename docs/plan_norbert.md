# Norbert (Lukas) – phase 1: rule check and open questions (#25)

Status: research only (2026-12-09). No script is written yet. Vanilla = CK3 1.21.1.1 text files
(`scratchpad/tiger/game121/game`), script_docs from the `ck3-script-reference` skill.
Paths below are relative to the vanilla `game/` folder, unless they start with the mod folder name.

## 1. Summary

The plan in #25 works in 1.21 in its frame, but with four changes:

1. **Two DLCs carry the whole path.** "Purchase Sacred Land" needs *Roads to Power* (`has_ep3_dlc_trigger`).
   "Request Cardinalate", papal candidacy for a player, both "Mend the Great Schism" decisions (in effect) and
   "Proclaim the Kingdom of Heaven" need *By God Alone* (`has_pam_dlc_trigger`). `has_dlc_feature` checks the host.
2. **Request Cardinalate is a hard "no" without a hook.** The Pope's AI acceptance has no opinion term. Base -50.
3. **Chapter VI and the finale need a phase of the Christian Church situation** (`the_christian_church`). At the
   1066 start the phase is "Reform" (`reform_phase`). Mending needs Conversion, Crusade or Concord. The Kingdom of
   Heaven needs the Crusade phase only.
4. **Chapter VI makes the finale harder.** Mending folds the Orthodox faith into the Catholic faith as a rite.
   The Kingdom of Heaven needs half of all counties of the faith in the realm. After the mending, that is half of
   Catholic plus former Orthodox counties.

Also: Jerusalem (`c_jerusalem`) belongs to Nizar (41706) at the start. Rome is held by the Pope at the start.

## 2. Rule check (vanilla 1.21)

| # | Rule | File and line | Result | Plan still works? |
|---|---|---|---|---|
| R1 | Adventurer gold vs. cost of "Purchase Sacred Land" | `common/character_interactions/06_ep3_laamp_interactions.txt:869` (cost); `common/script_values/07_ep3_values.txt:1218` (`purchase_land_county_cost_value = 200`, was 400); `common/script_values/00_basic_values.txt:1184` (`major_piety_value = 250`) | Cost = 250 piety + 100 gold (200 × 0.5). With the option "offer double gold" 200 gold (+80 acceptance). 1.21 contract gold is 15/20/25 (`mod/docs/compat_1_21.md:126`). Thus 100 gold = about 5 contracts. | Yes. The cost fell with the income. |
| R2 | Conditions of "Purchase Sacred Land" | same file `:651–1200` | `is_available`: landless adventurer government. `is_shown` (`:694`): **`has_ep3_dlc_trigger`** (Roads to Power; all other adventurer interactions use the base-game `has_playable_adventurer_dlc_trigger`), recipient landed, no noble-family government. Valid (`:791`): actor independent (`top_liege = this`), `piety_level >= 3`, not Gallowsbait; recipient `is_contact_of` actor (= on the Roll of Patrons, loc `game_concept_contact_list`), not at war, no strong hook on actor; same faith (rite does not matter); recipient holds 2+ counties; one county with a temple outside his capital; target holder is AI; laamp diplo range; not exiled. Cooldown 10 years per recipient. After acceptance `ep3_laamps.0103` (`events/dlc/ep3/ep3_laamp_events.txt:1936`) changes the government to the faith's theocratic type (Catholic: `ecclesiastical_government`, flags `government_is_theocracy`, `government_is_ecclesiastical`; `common/governments/02_theocratic_government_types.txt:78`). AI acceptance: opinion, -30 always, -2 × (prosperity level + buildings) of the county, +20 × piety level (+60 at level 3), +80 double gold, +160 hook, +60 offer hook, +80 vassal obligations, -50 if the county is in the duchy of his capital. | Yes, if the host has Roads to Power. |
| R3 | Siegfried of Mainz (20256) as seller after #18 | `history/titles/k_east_francia.txt:196` (`c_mainz`, 1059: holder 20256, liege `d_et_mainz`); `history/titles/ce3/00_ecclesiastical_titles.txt:3098` (`d_et_mainz`, 1066 liege `e_hre`); `history/titles/k_lotharingia.txt:2930` (`c_sayn`, holder 20256); `c_frankfurt` and `c_erbach` go to 1316 / 167537 on 1066.1.1; `history/characters/franconian.txt:18438` (Franconian, Roman rite, Arrogant, learning 2). Mod: `history/provinces/awr_provinces.txt` (Wied 2690 = `b_wied` in `c_sayn`, church holding). | He holds exactly 2 counties: `c_mainz` (capital) and `c_sayn` (temple at Wied, outside the capital). `c_sayn` is in `d_lower_lorraine`, `c_mainz` in `d_west_franconia`: no -50. Same culture as Norbert: no language malus. He is a vassal of the emperor; his highest tier is duchy, so Norbert becomes **his vassal** (`PURCHASE_SACRED_LAND_PROPOSAL_LIEGE`). | Yes. Risk: if Siegfried loses a county or dies (history death 1084), the next archbishop must meet the same rule. |
| R4 | "Request Cardinalate" (`request_clerical_elector_title_interaction`) | `common/character_interactions/01_puppet_interactions.txt:2285`; `common/scripted_triggers/pam_scripted_triggers.txt:3357` (`pam_can_hold_cardinalate_trigger`), `:3376` (`pam_can_receive_cardinalate_trigger`); `common/script_values/pam_values.txt:8881` (cost); `common/scripted_modifiers/00_religion_scripted_modifiers.txt:3285`, `:3896` | `is_available`: **`has_pam_dlc_trigger`** (By God Alone). Shown: `is_clergy = yes`, faith has clerical electors, theocracy / holy order government (or unlanded), not antipope, not already a cardinal, recipient = Head of Faith. Valid: adult ruler, not imprisoned, not excommunicated, not at war with the Pope, fewer than 70 cardinals. Cost: 1,000 piety, -100 per piety level above the Pope, +250 per level below. Cooldown 10 years. **AI acceptance:** base -50; +25 higher piety level than the Pope; -25 different rite (-50 if heretical divergence); -25 piety level 0; +15 Celibate; +15 Devoted; +25 same culture; +40 dynasty legacy; +100 weak hook; strong hook = auto-accept; -100 rival, -500 nemesis. No opinion term. Other ways: the Pope appoints (`appoint_cardinal_interaction`, `common/character_interactions/pam_interactions.txt:4684`); AI archbishops can name themselves (`events/dlc/pam/pam_clergy_events.txt:450`). | Partly. Norbert reaches about -10 without a hook. The chapter needs a hook on the Pope or a scripted help. `is_clergy` for a theocratic ruler made by purchase: a vanilla comment says "PAM archbishops often fail the is_clergy org match" (`pam_scripted_triggers.txt:661`). **Test in game.** |
| R5 | How a player becomes Pope in 1.21 | `common/succession_election/00_pam_clerical_elective.txt`; `common/script_values/pam_values.txt:425–1400`; `common/scripted_modifiers/00_elective_successions_scripted_modifiers.txt:3855–4700` | The Pope (`k_papal_state`) is elected by the cardinals (`same_faith_clerical_electors`, the Pope excluded). Candidates: one cardinal each for "the Pious", "the Populist", "the Powerful" (`one_candidate_per_set`); a player can stand openly as Powerful or Populist (`pam_place_first_as_powerful_effect`, `common/scripted_effects/pam_effects.txt:11743`). **A player is no candidate without By God Alone.** Pious score: piety level, virtues, learning, learning education, scholar/mystic XP, zealous, celibate (fits Norbert). +100 for the main rite. Elector votes: opinion, piety, learning, Latin, age, traits in common, forced vote by hook, **-75 for a candidate of another rite** (`:4137`). | Yes, as a cardinal with By God Alone. Goal trigger: `has_title = title:k_papal_state` (or `faith.religious_head = this`). |
| R6 | Guelph and Ghibelline situation (#14) on the Pope | `common/on_action/title_on_actions.txt:2256–2293`; `common/situation/situations/gdp_guelph_ghibelline_situation.txt` | A new Pope becomes Guelph leader while the situation is in a prelude phase. If the Pope is also Emperor, the situation ends. Catalysts raise conflict on antipope, excommunication of the emperor, interference in the papal election, Rome occupied. The situation does not change the election itself. | Yes. Norbert-Pope is the natural Guelph leader; Otto (Emperor) the Ghibelline. Good drama; no rule conflict. |
| R7 | "Mend the Great Schism Through Diplomacy" | `common/decisions/dlc_decisions/pam/pam_decisions.txt:3157`; `common/script_values/pam_values.txt:9426–9508`; `common/situation/situations/pam_christian_situation.txt:822, 1483, 1531, 1714`; `history/situations/pam_the_christian_church_history.txt` | Shown: **By God Alone**, Christian, playable, not adventurer, schism happened (true from 1054.7.16, `common/on_action/game_start.txt:2720`), once per game, both faiths have counties and a head. Valid: **the situation group has `the_christian_church_mending_the_schism_active`** (phases Conversion, Crusade, Concord; 1066 = Reform); Norbert is Head of Faith **or head of his rite** or has the HoF as theological puppet; kingdom tier or higher; piety level 4; faith holds 1+ holy site; Orthodox head is friend, lover, hooked or puppet; all duchy-tier "clerical main power" rulers (count up to 5) and all "clerical secondary power" rulers are friend, lover, hooked or puppet. The conquest version (`common/decisions/80_major_decisions_roman.txt`) is empire tier, piety level 5, five patriarchal counties, and also needs the situation phase. | Yes, but only in a fitting church phase. Without By God Alone neither version can become valid. |
| R8 | "Proclaim the Kingdom of Heaven" | `pam_decisions.txt:2711`; `pam_scripted_triggers.txt:1566–1596`; `pam_values.txt:8248`; `pam_christian_situation.txt:1502` | Shown: holds a head-of-faith title, Christian, situation exists, not yet created, **By God Alone**. Valid: **Crusade phase** (`the_christian_church_can_create_kingdom_of_heaven`); complete control of `c_jerusalem`; 3 holy-site baronies in the realm; no character of the faith with a higher piety level; a hook on every independent emperor-tier ruler of the faith; **half of all counties of the faith** in the realm; not at war, not excommunicated. Cost 1,000 piety. Creates `h_kingdom_of_heaven` (`events/dlc/pam/pam_kingdom_of_heaven_events.txt`). | Yes, but very hard. Mending (VI) first makes "half the faith" larger (Orthodox counties join the faith, `common/scripted_effects/00_major_decisions_scripted_effects.txt:832`). |
| R9 | Rome split (#11) for the finale | `history/titles/k_romagna.txt:2321` (`c_roma`), `:2933` (`c_roma_urbs`); mod `common/scripted_triggers/awr_chapter_triggers.txt:142` (`awr_holds_rome_trigger`) | Both counties have the same papal holders; the Pope holds both at the start. Use `awr_holds_rome_trigger` (both counties in the realm). | Yes. Norbert as Pope starts with Rome; Mathilde, Otto, Nikephoros, Aurora and Nizar all need Rome for their finales. |
| R10 | Jerusalem at the start | `history/titles/k_jerusalem.txt:532` | `c_jerusalem` holder 41706 = **Nizar (player)**. | Yes; a crusade against a player. Intended PvP? (see Q8.) |
| R11 | Mod bug found | mod `history/characters/awr_characters.txt:45` | Norbert becomes an adventurer only with `has_dlc_feature = roads_to_power`. Vanilla 1.21 uses `has_playable_adventurer_dlc_trigger` (`history/characters/easteregg_non_developers.txt:285`). | Fix in the build. |
| R12 | Piety level 3 (chapter I) | `common/defines/00_defines.txt:154` | `LEVELS_PIETY = { 1000 1500 2500 4500 8500 ... }`; Norbert has Zealous, Mystic, Flagellant. | Yes. Exact start level: test in game. |
| R13 | Conflict with Mathilde II / Otto IV | mod `awr_chapter_triggers.txt:46` (`awr_pope_puppet_trigger`) | A player Pope cannot be a puppet; they need a strong hook, lover or friend on him. | Yes, as planned (race). |

### 2.1 A rite of his own (coordinator request)

Vanilla 1.21: rites are sub-units of a faith (`common/religion/rite_types/`). `roman_rite` is the Catholic main
rite (`founder = k_papal_state`). Other Catholic rites: `ambrosian_rite` (`00_rite_types.txt:179`, founder
`d_et_milano`), `beneventan_rite` (`:212`), `insular_celtic`, `mozarabic_church`, `carolingian_christianity`.
A rite has `founder` (its first head of rite), `faith`, `convert`, `create`, `tenets`, `tenet_selection_pair`
(with `requires_dlc_flag = by_god_alone` and a fallback), `doctrines`, `cultures` (`_rite_types.info`).

**(1) Rite checks in Norbert's path**

| Step | Rite check | Effect of a non-main Catholic rite |
|---|---|---|
| Purchase Sacred Land | `faith = scope:actor.faith` only | None. |
| Request Cardinalate | `clerical_petition_to_authority_acceptance_modifier` (`00_religion_scripted_modifiers.txt:3905`) | -25 acceptance (-50 if the rite's divergence reaches the heresy threshold). Can still hold the seat (`pam_can_hold_cardinalate_trigger` checks the faith). |
| Papal election (candidate) | `pam_papal_candidate_mainline_rite_value` (`pam_values.txt:425`); `pam_papabile_barred_by_lay_clergy_trigger` (`pam_scripted_triggers.txt:7362`) | Loses +100 papabile score in all three sets. Barred only if his rite has lay clergy (`doctrine_theocracy_lay_clergy`). |
| Papal election (votes) | `00_elective_successions_scripted_modifiers.txt:4137` | -75 from every elector who is not of his rite (unless the dead Pope shared it). Cardinals of his own rite vote normally. |
| Mend the Schism (diplomacy) | `this = rite.head_of_rite` is an alternative to Head of Faith | Positive: as head of his own rite he can mend the schism **without being Pope** (Catholic Pope must still be friend, lover, hooked or puppet). |
| Kingdom of Heaven | faith checks only (head-of-faith title, piety highest in the faith) | None, but he must be Pope. |
| Risk: heresy bull | `pam_declare_rite_heresy_decision` (`pam_decisions.txt:3788`), `pam_rite_can_be_declared_heresy_trigger` (`pam_scripted_triggers.txt:2982`); effect `detach_rite_to_new_faith` (`pam_effects.txt:6843`) | The Pope (zealous: lower bar) can declare any non-main rite a heresy (cost 250 piety, cooldown 5 years). The rite then becomes **its own faith**: Norbert leaves Catholicism, and every "same faith" step fails. |

**(2) How rites spread in 1.21**

- Characters: `sway_courtier_to_my_rite_interaction`, `sway_vassal_to_my_rite_interaction`,
  `sway_ruler_to_my_rite_interaction` (`pam_interactions.txt:3108, 3337, 3761`). Actor must be a clergy ruler
  (`pam_is_clergy_ruler_trigger`) or Head of Faith; 5-year cooldown per target; diplo range.
- Counties: a county flips to the rite of its holder when he is of the same faith
  (`common/on_action/title_on_actions.txt:3439`), then spreads (`common/on_action/county_on_actions.txt`,
  `religion_on_actions.txt:1491`).
- Faith pulse: `faith_rite_growth_pulse` → `events/religion_events/rite_growth_events.txt` (new rites appear when a
  faith is below its target rite count).
- Tenet `tenet_mendicant_preachers`: local conversion and a travel option to proselytize; sway acceptance.
- Script: `create_rite_from_type = { type = <key> convert = yes }` (founder = Norbert = head of rite),
  `create_dynamic_rite`, `set_character_rite_with_conversion`, `set_county_rite`, `set_can_convert_to_rite`,
  `set_rite_enabled`, `change_rite_divergence`, `add_rite_tenet` (all in script_docs).
- Opinion: `same_rite_opinion` and `same_faith_different_rite_opinion` exist as modifiers
  (`common/modifiers/12_pam_modifiers.txt:1234`, `03_dlc_fp2_modifiers.txt:1079`); no global base value between
  rites was found.

**(3) Candidate tenets**

| Tenet | Mechanics (1.21) | DLC |
|---|---|---|
| `tenet_mendicant_preachers` (`tenet_types/00_tenet_types.txt:1321`) | +20 % travel speed, +2 trade route length, conversion by preaching (local and while travelling, activity guests), sway acceptance, pilgrimage decision, voluntary adventurer life (`unlock_voluntary_laampdom_faith`), alms. | Base; some name/flavour variants need By God Alone. |
| `tenet_vows_of_poverty` (`:1928`) | No "seek indulgences", modest luxury, hostelry charity, humble host personal tenet, voluntary adventurer life; -20 % jewelry and silk production in counties. | Base. |
| `tenet_mortification_of_the_flesh` (`00_pam_tenets.txt:2616`) | +15 % piety gain, +15 % stress loss, "mortify the flesh", scars count as holy, revel bonus, no fulfillment loss in epidemics. Fits Flagellant. | By God Alone. |
| `tenet_asceticism` (`00_tenet_types.txt:2889`) | +10 % piety gain, +15 % spiritual fulfillment, meditation, luxury forbidden/modest, inappetetic bonus, voluntary adventurer life. | Base. |
| `tenet_anachoresis` (`00_pam_tenets.txt:2499`) | +10 % travel speed, +10 % spiritual fulfillment, meditation bonus, cave hermit, mystic trait. | By God Alone (fallback in Ambrosian: asceticism). |
| `tenet_apostolic_succession` (`00_pam_tenets.txt:1139`) | +0.1 monthly legitimacy, legitimacy per theocratic vassal, bishop and papal legitimacy, opposition to antipopes, influence on papabile; Christian only. Already a Roman-rite tenet. | By God Alone. |
| `tenet_pentarchy` (`00_tenet_types.txt:1590`) | Fervor per holy site held, prosperity in holy sites, pilgrim circuit. Fits Jerusalem/Rome finale. | Base. |
| `tenet_confession` (`00_pam_tenets.txt:1249`) | -10 % tyranny, +15 % dread decay, scheme secrecy (+10 own, -15 enemy), confess-sins decision, priests learn secrets, better indulgence acceptance. | By God Alone. |

## 3. How the other five figures are built (pattern for Norbert)

| Part | File (mod) | Pattern |
|---|---|---|
| Story cycle | `common/story_cycles/awr_story_<figure>.txt` | `icon`/`background` per chapter, `visualization` (custom string `AWR_STORY_<FIGURE>_INFO`, `character` portraits from story variables, `decisions` list, `basic_counter` for `awr_hold_months`), `on_setup` (`awr_chapter = 1`, `awr_goal_days = 0`, `awr_story_add_owner_effect`, display effect), `on_owner_death` → `awr_story_owner_death_effect`, monthly `awr_story_track_finale_effect = { FINALE = n GOAL = … }`, 30-day auto-complete per chapter (60 days). Nizar adds flavour effect groups with one-time markers. |
| Goal triggers | `common/scripted_triggers/awr_chapter_triggers.txt` | `awr_<figure>_chapter_<n>_goal_trigger`, each goal in `custom_tooltip`; finale = goal trigger + `awr_finale_hold_trigger = { TYPE = … }`; Rome = `awr_holds_rome_trigger`. |
| Complete effects | `common/scripted_effects/awr_chapter_effects.txt` | `awr_<figure>_chapter_<n>_complete_effect` → `awr_chapter_complete_effect = { TYPE CHAPTER NEXT EVENT TOAST PRESTIGE }` + `awr_story_<figure>_update_display_effect`; finale → `awr_finale_complete_effect`. |
| Decisions | `common/decisions/awr_chapter_decisions.txt` | One per chapter, group `awr_chapters`, `is_shown` = player + chapter, `is_valid` = goal trigger (finale also `awr_finale_open_trigger`), AI never. |
| Chapter text | `common/customizable_localization/awr_chapter_custom_loc.txt` | `Awr<Figure>ChapterGoal` (one text per chapter) and `Awr<Figure><Goal>Line` (✔/⚠ lines). Loc keys `awr_<figure>_chapter_<n>_head/_goal/_how/_info`, `_decision`, `_decision_desc`, `_decision_confirm`, `_decision_tooltip`, `_goal_tt`, `awr_chapter_toast_<figure>_<n>` in `localization/*/awr_chapter_l_*.yml`. |
| Chapter events | `events/awr_chapter_events.txt` | `awr_chapter.N` per figure (Aurora 1–5, Mathilde 11–13, Nikephoros 21–23, Otto 31–34, Nizar 41–43). Norbert: **51–56**. |
| Victory | `events/awr_victory_events.txt` | `triggered_desc` per `story_type` and founder/heir in `awr_victory.1`/`.2`. |
| Start | `common/on_action/awr_on_actions.txt:24–50` | `character:<id> ?= { awr_create_chapter_story_effect = { TYPE = … } }`. Norbert: `character:awr_norbert`. |
| Visions | `events/awr_vision_events.txt` (Aurora: `.1` holy site, `.2` sign to a missing follower), called with a cooldown flag and `random` from `awr_aurora_travel_effects.txt:166`. Nizar has flavour events (`awr_nizar.37–.41`) from an effect group, not visions. | Norbert: own namespace `awr_norbert` (new file), called from his story cycle. |
| Tests | `common/scripted_effects/awr_test_effects.txt` (`awr_goto_*`, `awr_next`, `awr_state` by story type), `tools/run/`, `docs/testing.md`, `tests/` | Add Norbert to the shared scripts (#39, #33). |

### Files for Norbert

New: `common/story_cycles/awr_story_norbert.txt`, `events/awr_norbert_events.txt` (visions, flavour),
`common/scripted_effects/awr_norbert_effects.txt`, `common/scripted_triggers/awr_norbert_triggers.txt`
(vision targets), `localization/{english,german}/awr_norbert_l_*.yml`, `tools/run/awr_norbert_*.txt`,
`tests/awr_norbert_tests.txt`; if a rite is chosen: `common/religion/rite_types/awr_rite_types.txt` + loc.
Changed (small separate blocks): `awr_chapter_triggers.txt`, `awr_chapter_effects.txt`,
`awr_chapter_decisions.txt`, `awr_chapter_custom_loc.txt`, `awr_chapter_l_*.yml`, `awr_chapter_events.txt`,
`awr_victory_events.txt` (+ loc), `awr_on_actions.txt`, `awr_test_effects.txt`, `docs/testing.md`,
`history/characters/awr_characters.txt` (R11).

## 4. Decisions I would take (no question needed)

1. **Goals test the result, not the vanilla button.** III = landed Catholic theocratic ruler (any way); IV = holds
   a cardinal seat (`exists = clerical_elector_title`); V = Pope; VI = `flag:flag_mended_great_schism` in
   `unavailable_unique_decisions` and done by his story line (pattern `awr_story_line_did_trigger`, own global var
   set on `on_` decision or by checking he is HoF/head of rite at the time); finale = `h_kingdom_of_heaven` held +
   `c_jerusalem` + `awr_holds_rome_trigger`, 10 years.
2. **Chapter II goal:** a Catholic bishop who meets the seller rule of R2 is on his Roll of Patrons. Siegfried is the
   vision target. If no Siegfried contract exists at chapter II start, create one (`create_task_contract`,
   pattern `awr_tribe_contracts.txt`), employer Siegfried, location Mainz.
3. **No regression.** A chapter, once done, stays done (as for the other five). Only the finale counter resets.
4. **Seven chapter decisions + auto-complete after 60 days** (chapters I–VI); the finale only by decision.
5. **Chapter events `awr_chapter.51–.56`**, toasts `awr_chapter_toast_norbert_1–6`, prestige 200/300/400/500/600/700
   (piety instead? see Q6).
6. **Visions are `character_event`s in namespace `awr_norbert`**, portrait = the real target (Siegfried, the Pope,
   the oldest cardinal, the Orthodox patriarch, the Emperor), text in images; the chapter decision tooltip repeats
   the hint; Lunatic: wilder `triggered_desc`; Flagellant: option "scourge yourself" (stress loss, health risk as
   vanilla flagellant).
7. **Fix R11** (`has_playable_adventurer_dlc_trigger`). The key `d_laamp_awr_norbert_adj` (#71 comment) is now in
   `localization/*/awr_characters_l_*.yml`; check the tiger run.
8. **Story owner after death:** as the others (`awr_story_owner_death_effect`). A celibate cleric has no player heir
   in most cases. While he is AI, the story goes to his primary heir if one exists; otherwise it ends.

## 5. Open questions for the user

**Q1 – DLC.** Does the host own *Roads to Power* and *By God Alone*? Without them R2, R4, R5, R7, R8 fail.
- A: Host owns both → build as planned. *Recommended if true; the 1.21 papal system is the content.*
- B: Missing one → AWR fallback decisions (own "buy the county from Siegfried", own cardinal and papacy events).
  Large extra work.
- C: Missing one → Norbert is not playable in this campaign.

**Q2 – Chapter IV (cardinal): the Pope says "no" without a hook.**
- A: Keep vanilla; the vision and tooltip say "get a hook on the Pope" (schemes, favours). *Recommended: honest,
  vanilla tools.*
- B: At chapter IV start an AWR event gives a weak hook on the Pope (e.g. a sin of the curia that Norbert sees in a
  vision). Easier, story-driven.
- C: Goal accepts any way to a cardinal seat, plus an AWR fallback decision after 10 years in the chapter.

**Q3 – Chapter VI and finale need a church phase (Reform at start).**
- A: Keep vanilla; the story window shows the current phase and which catalysts push to Crusade/Concord.
  *Recommended: the crusade to Jerusalem is the story.*
- B: An AWR decision for Norbert as Pope that adds catalyst points toward the Crusade phase (e.g. "Preach the
  Cross").
- C: Do not use the vanilla decisions; AWR goal triggers without the phase condition.

**Q4 – Order of VI and finale (mending makes "half the faith" larger).**
- A: Keep order VI then finale; accept the harder finale.
- B: Swap: VI = Kingdom of Heaven, finale = mending + Jerusalem + Rome held 10 years.
- C: VI and the finale foundation in any order: chapter VI = "one of the two", finale = "both" + hold.
  *Recommended: same difficulty for any route, no trap.*

**Q5 – Finale hold.** "Jerusalem and Rome 10 years" after KoH.
- A: KoH (held hegemony) + `c_jerusalem` + both Rome counties, 120 months. *Recommended: same as others.*
- B: Only Jerusalem and Rome, KoH once (story line did it).

**Q6 – Balance.**
- A: No extra start gold; reward per chapter as the others (prestige 200–700). *Recommended: 100 gold = 5
  contracts fits the 1.21 economy.*
- B: Start gold 50 and chapter rewards in piety (a preacher), e.g. 100/150/200/300/400/500.

**Q7 – Number of visions.**
- A: One vision at each chapter start (7) + one clearer vision after 5 years without progress per chapter (6).
  *Recommended: the plan as written; 13 events.*
- B: Only the 7 start visions.
- C: 7 + 6 + random small signs (like Aurora's `.2`).

**Q8 – Jerusalem is Nizar's at start.** Intended PvP?
- A: Yes, keep. *Recommended: the six stories already cross (Rome).*
- B: The chapter VI/finale vision points to the holder of Jerusalem by name, so both players see the clash.
  (Can go with A.)

**Q9 – A rite of his own.**
- A: No own rite; Norbert stays Roman rite. *Recommended for the papal path: no -100 papabile, no -75 per
  elector, no heresy-bull risk.*
- B: Own rite (e.g. "Barefooted Rite", base `create_rite_from_type`, tenets mendicant preachers + mortification
  of the flesh / asceticism) created by an event in chapter I or II; accept the papal malus; cardinals of his rite
  vote normally, so he must spread it to cardinals. Story-rich, much harder; heresy bull can throw him out of the
  faith (then every later step fails).
- C: Own rite, but at chapter V (Pope) he makes it the main rite (`set_main_rite`) or folds it into Roman rite.
  Needs a check that `set_main_rite` keeps the papacy and cardinals intact.
- D: Own rite only as flavour (tenets as personal tenets or a modifier), no real rite object.

**Q10 – Purchase from a vassal.** Norbert becomes Siegfried's vassal (Siegfried is duchy tier). Chapter III goal
"prince-bishop":
- A: Landed theocratic ruler is enough. *Recommended: Request Cardinalate needs no independence.*
- B: Also independent or holds a duchy-tier ecclesiastical title (`d_et_*`).

## 6. Test in game (later)

`is_clergy` after Purchase Sacred Land; start piety level; Siegfried's acceptance value; Request Cardinalate
acceptance with and without a hook; papal election with Norbert as cardinal; church phase change; Mend and KoH
tooltips.

## 7. Decisions by the user (2026-12-09) and the build (phase 2)

### 7.1 Decisions
1. All players own Roads to Power and By God Alone. R11 is fixed (`has_playable_adventurer_dlc_trigger`).
2. Cardinal: vanilla. The chapter IV vision, the hint tooltip and the story window say that he needs a hook on the Pope.
3. Church phase: vanilla. Chapters VI and VII show the current phase and what he waits for (`AwrNorbertChurchPhaseLine`).
4. Chapter VI: "Mend the Great Schism" **or** "Proclaim the Kingdom of Heaven". Finale: both, plus Jerusalem and both
   Rome counties held 10 years (`awr_finale_open_trigger`, toast and jump script as #70).
5. Own rite from the start: `awr_pauperes_christi` (EN "The Poor of Christ", DE "Die Armen Christi"), risk accepted.
6. Heresy: recant (back to the Roman rite, his rite closes) or defy (heresiarch; take Rome by force, then the rite returns).
7. Finale hold as in 5.4 A; no extra start gold; prestige 200–700; 7 chapter visions plus a clearer vision after 5 years
   without progress; the Jerusalem clash with Nizar stays and the finale vision names the holder; chapter III = landed
   theocratic ruler, independence not needed.
8. Preaching contracts (split into six kinds on 2026-12-09, section 7.7; pattern of the tribe contracts, #64), results by success level: exceptional (every situation the
   good way) = the lord converts; success = random: the county or 2–4 of the lord's courtiers; failure = nobody.
9. Contracts by chapter: I villages in Swabia, Bavaria, Franconia (main piety source); II Diocese of Mainz (each success
   wins a canon; an exposed simoniac canon makes the bishop need him); III the land of the vision prince (a converted or
   shamed lord enters the Roll of Patrons). From chapter III he is landed: rite spread by the vanilla sway interactions.
   If he lacks the gold, a converted lord can give him church land (AWR decision).
10. Visions point to a place (I–II: a contract appears) or, from chapter III, to the target of an interaction.
11. Converts become followers: knight, canon, merchant (3).
12. Heresy pressure with By God Alone rules (section 7.3). Chapter V: reform against simony, small.

### 7.2 What was built
| Part | File |
|---|---|
| Rite type (faith `catholic`, `create = no`, created at game start by `create_rite_from_type`, founder Norbert, his camp converts) | `common/religion/rite_types/awr_rite_types.txt`, `awr_norbert_rite_setup_effect` |
| Story, chapters I–VI, finale VII, counters (sermons, canons, cardinals of his rite, divergence, finale), portraits of the vision targets | `common/story_cycles/awr_story_norbert.txt` |
| Goal triggers, seller rule, preaching areas, heresy pressure | `common/scripted_triggers/awr_norbert_triggers.txt` |
| Effects (chapters, visions targets, heresy, preaching contracts, followers, gift of land, obedience, simony reform) | `common/scripted_effects/awr_norbert_effects.txt` |
| 7 chapter decisions + gift of land, obedience ("Kiss the Fisherman's Ring"), simony reform | `common/decisions/awr_norbert_decisions.txt` |
| Story window lines | `common/customizable_localization/awr_norbert_custom_loc.txt` |
| Contracts of the Poor of Christ (six kinds, 7.7) | `common/task_contracts/awr_norbert_contracts.txt`, values `common/script_values/awr_norbert_values.txt`, modifier `common/modifiers/awr_norbert_modifiers.txt` |
| Camp purpose "Preachers" (7.7) | `common/laws/awr_norbert_laws.txt`, `common/customizable_localization/zz_awr_ep3_custom_loc.txt` |
| Interaction "Preach Your Rite" (7.4) | `common/character_interactions/awr_norbert_interactions.txt` |
| Events: visions .1–.7, clearer vision .10, heresy .20/.21, contracts .30–.46 and .50–.54, pulse .100 | `events/awr_norbert_events.txt` |
| Texts EN/DE | `localization/*/awr_norbert_l_*.yml` |
| Shared: start hooks, victory texts, test effects | `common/on_action/awr_on_actions.txt`, `events/awr_victory_events.txt`, `common/scripted_effects/awr_test_effects.txt` |
| Tests | `tools/run/awr_norbert_*.txt`, `awr_goto_7.txt`, `awr_finale_norbert.txt`, `tests/awr_norbert_tests.txt`, `tests/awx_norbert_tests.txt`, `docs/testing.md` |

Chapter flow: the vision of chapter N+1 is the event of completing chapter N (`EVENT = awr_norbert.N+1`); chapter I's
vision comes 3 days after the game start. Story variables: header of `awr_norbert_effects.txt`.

### 7.3 Heresy pressure (By God Alone rules)
- An AI Pope issues the bull (`pam_declare_rite_heresy_bull_decision`, `bulls_decisions.txt`) only for a rite that passes
  `pam_rite_can_be_declared_heresy_trigger` (divergence from the main rite above `faith.heresy_threshold`, above 4/5 of
  it for a zealous Pope) **and** whose head he dislikes (`dislikes_character_trigger`: opinion ≤ 25, rival, grudge …).
  Base AI weight 100 (+25 zealous, −30 cynical).
- AWR uses exactly these two rules: `awr_norbert_heresy_risk_trigger`. The window shows divergence, limit and the
  Pope's opinion (counter tooltip) and a status line.
- Loud actions (an exposed simoniac, a converted lord): the Pope −10 opinion, and the vanilla catalyst
  `catalyst_heresy_dangerous_rite` of the Christian Church (`pam_heresy_push_catalyst_effect`).
- Gesture of obedience: decision `awr_norbert_obedience_decision` (piety + 15 gold, cooldown 3 years): the Pope +30
  opinion. A pilgrimage or any other vanilla opinion gain works the same way. No other AWR state.
- Recant or defy hooks onto the vanilla declaration: the monthly story check sees the rite under a new faith
  (`awr_norbert_rite_heretical_trigger`) and fires `awr_norbert.20`.

**Divergence at game start (question a).** The engine computes `divergence(faith.main_rite)`; it cannot be read
offline. Estimate from the defines (`TENET_STATUS_DIVERGENCE = { 15 15 30 5 -5 }`) and doctrine values: tenets
mendicant preachers (unknown to the Catholic faith, 15) + vows of poverty (permitted, 5) + mortification (permitted, 5)
= 25; the three Roman core tenets he does not hold add up to 45 more if the engine counts them; alcohol forbidden 15,
diet about 2.5–5; clerical marriage and monasticism about 0. Range: **about 45 to 90** against a threshold of about
65 (`RITE_DIVERGENCE_HERETICAL_THRESHOLD`, changed by Catholic doctrines) or about 52 for a zealous Pope.
**It may be above the limit from day one.** Then only the Pope's opinion protects him, and a stranger's opinion is
≤ 25. Check on the first load: `run awr_norbert_divergence.txt`.
If it is above the limit, the proposal (tenets unchanged): replace `special_doctrine_alcohol_forbidden` (15) with
`doctrine_alcohol_permitted` (0); if that is not enough, `special_doctrine_meat_forbidden` with
`special_doctrine_meat_forbidden_temples` (meat forbidden for the clergy only).

### 7.4 Sway interactions (from chapter III)
- A prince-bishop passes `pam_is_clergy_ruler_trigger` (flags `government_is_theocracy`/`government_is_ecclesiastical`).
- Reach of a clergy actor (`pam_rite_sway_clergy_reach_trigger`): his flock (vassals, his clerical region), peer
  prelates (actor archbishop or higher with piety level ≥ 3; recipient holds a clerical region title), his liege chain
  (piety level ≥ 4), neighbours. As Pope (Head of Faith) the whole faith.
- Cardinals are ordinary rulers; many hold a clerical region and are reachable through the prelate lane once he holds
  an archbishopric. Before that only neighbours and his liege chain.
- **AWR interaction "Preach Your Rite"** (`awr_norbert_preach_rite_interaction`, DE "Euren Ritus predigen",
  `common/character_interactions/awr_norbert_interactions.txt`; first built as "Preach to the Cardinal", made generic on
  the user's decision of 2026-12-09): only for the player owner of `awr_story_norbert` from chapter III; targets any
  Catholic ruler of another rite who is landed or holds a cardinal's seat; **never** the Pope, an antipope
  (`religious_head_or_challenger`) or any head of faith (`primary_title.is_head_of_faith`); no diplomatic range; hidden
  while he is Pope (the vanilla sway reaches the whole faith then); needs `pam_is_clergy_ruler_trigger`.
  A copy of `sway_ruler_to_my_rite_interaction`: cost `pam_sway_ruler_to_my_rite_cost_value`, cooldown 5 years per
  target, the four send options, hook auto-accept, the full vanilla `ai_accept` (a distant prelate still gets -75 prelate
  and -60 distant prelate, an independent secular ruler of higher rank -60), AI reply 1–5 days, own notification letter.
  Accept: `pam_sway_to_rite_on_accept_effect` (as vanilla) and the window refreshes (`awr_norbert_rite_won_effect`).
  Decline: vanilla (-10 opinion of the target) plus `awr_norbert_loud_action_effect` (Pope -10 opinion, heresy
  catalyst). The vanilla interaction is unchanged; a target in vanilla reach shows both (separate cooldowns). The
  cardinal counter in the window and the chapter IV hint stay; the hints of chapters III–V and the IV vision name it.
  Test: `run awr_norbert_cardinal.txt`.

### 7.5 Open points after the build
- `is_clergy` after Purchase Sacred Land (Request Cardinalate needs it): test in game.
- The gift of land calls vanilla `purchase_land_interaction_effect` directly; tiger warns about `scope:defender` and
  `scope:capital_county` in vanilla branches that do not run for a county gift. Test the government change and the camp.
- Divergence value at start (7.3).

### 7.6 Norbert as AI first (hot join)
- At the start the rite is created and his story is made whether he is AI or a player (only `is_alive`), as for the
  other figures. The contract pulse also runs from the start.
- Gated by `is_ai = no`: chapter auto-completion and decisions, the chapter I vision (comes 3 days after a player takes
  him over, `awr_vision_1_shown`), the clearer vision counter, the heresy event, the preaching contracts, the extra
  decisions. While he is AI the story waits in chapter I.
- AI loses his camp (lands somewhere, or the camp is destroyed): no more preaching contracts (`is_landless_adventurer`);
  the chapter goals still work, a player continues from chapter I with landed goals possibly already met (they complete
  after 60 days).
- AI Norbert dies: `awr_story_owner_death_effect` gives the story to his primary heir if one exists, else it ends. The rite remains with its followers
  and counties; nobody plays the story. The pulse stops (`character:awr_norbert` is dead).
- The Pope declares the rite a heresy while Norbert is AI: he stays in the new faith; when a player takes over, the
  monthly check fires `awr_norbert.20` (recant or defy).

### 7.7 Contract kinds and camp purpose (user decisions, 2026-12-09)
**Six contract kinds** instead of one preaching contract with mixed situations (`common/task_contracts/awr_norbert_contracts.txt`).
Same frame for all: chapters I–III, only the player owner, chapter areas as before (southern Germany, Diocese of Mainz,
the vision prince's land), host = a parish priest, arrival event, situations with the good way (skill roll, a follower or
brother helps), the easy way (gold, piety or prestige) and the bad way (offence, end), result by score
(critical = every situation the good way). Every success counts for the chapter I counter (`awr_sermons`) and, in
chapter II, wins a canon (`awr_canons`).

| Kind (key) | Arrival · situations | Reward (critical / success / failure) |
|---|---|---|
| Preach in the Town (`preach`) | `.30` · 2–3 of `.31` market, `.36` disputation, `.40` the lord's table | the lord converts / county or 2–4 courtiers; piety (chapter I double), follower chance, host joins / nobody, lord angry |
| Expose a Prelate (`expose`) | `.50` · `.32` the bought priest, `.41` the account books | secret **and** manipulation hook / a secret of the prelate he does not know, else a hook; Pope -10 and heresy catalyst (`awr_norbert_loud_action_effect`); chapter II/III the prelate enters the contact list (chapter II also the vision bishop, as before) / prelate -30 opinion. The prelate is the Catholic theocratic holder of the county (`awr_norbert_prelate_trigger`); no prelate in the area → no offer |
| Penance Procession (`penance`) | `.51` · `.33` the procession, `.42` the scourges | -40 stress, major piety, prestige / -40 stress, medium piety / small stress loss, 50 % wound (`increase_wounds_no_death_effect`, whipping); easy way of `.42`: 25 % wound |
| Give to the Poor (`poor`) | `.52` (pays 20 gold) · `.34` bread, `.43` the leper house | major piety, medium renown / medium piety, minor renown / minor piety. Offered only with 20 gold; accepting needs it |
| House of Canons (`canons`) | `.53` · `.35` a house for brothers, `.44` the rule | county modifier `awr_norbert_canons_county_modifier` (permanent: +5 popular opinion, prosperity growth) and the canon follower (else the host joins) + piety/prestige / the same with less piety / the brothers scatter |
| Beg for Alms (`alms`) | `.54` · `.45` the church door, `.46` the merchant's purse | 40 gold / 25 gold, small piety / medium prestige loss. Weight doubled below 100 gold (Purchase Sacred Land) |

Pulse (`awr_norbert.100`): every 30 days one new offer of a kind that is not open, while fewer than 2 offers are open.
Weights: preach 30, expose 15 (×2 in chapter II), penance 15 (×2 flagellant), poor 15, canons 10 (×2 from chapter II),
alms 20 (×2 below 100 gold). The visions of chapters I and II and the clearer vision offer a preaching contract.

**Camp purpose "Preachers"** (`camp_purpose_awr_preachers`, DE "Prediger", `common/laws/awr_norbert_laws.txt`): a new
law key in the vanilla group `camp_purpose` (no copy of the group or of `00_realm_laws.txt` needed, see
`docs/override_rules.md`). Only for Norbert or the owner of his story (`awr_norbert_purpose_owner_trigger`); set without
cost at game start, also while he is AI (`awr_norbert_camp_purpose_effect` in `awr_norbert_game_start_effect`).
Flags: more learning and diplomacy contracts (`laamp_contracts_weight_up_learning`, `_diplomacy`), unlocks Scribes,
Ascetics and Nightly Debates, `awr_preachers_camp_purpose` (pulse every 20 days, up to 3 offers open). Leader title as
the Scholars (flavourisation variable). One single-key override: `GetAdventurerType` (custom loc), so the government
text names the purpose. Open: no law icon in the mod (copy vanilla `camp_purpose_scholars.dds` to
`gfx/interface/icons/laws/camp_purpose_awr_preachers.dds`); the vanilla building tooltips say "must be Scholars".

Tests: `run awr_norbert_contract_<kind>.txt`, `awr_norbert_purpose.txt`; `tests/awr_norbert_tests.txt`
(`awr_norbert_camp_purpose`), `tests/awx_norbert_tests.txt` (`awx_norbert_alms_spawn`).
