# Test scripts

Issue 033 (base), 034 (Aurora). Built 2026-12-06, **not tested in game yet**.

## How it works
- All test logic is in `common/scripted_effects/awr_test_effects.txt` (one effect per step, `awr_test_<name>_effect`).
  Helper events: `events/awr_test_events.txt` (namespace `awr_test`).
- Each script in `tools/run/` is one line that calls one effect.
- Copy the scripts into the CK3 folder `run/`: `sh tools/sync_run.sh` (overwrites files with the same name, deletes nothing).
- In the game (debug mode), open the console and enter `run <file>`, for example `run awr_goto_2.txt`.
  The scripts run for the player character.
- Check the result: `run awr_state.txt`, then search `AWR: Test: state` in `debug.log`. The values are under
  "Saved event targets" (`awr_dbg_*`).
- In the game, also: decision **AWR Test Menu** (`awr_test_menu_decision`, only with `-debug_mode`). It opens a menu
  (`awr_test.10` – `.15`) with the same effects: chapters, Aurora jumps and actions, followers, chase stops, Naples, state, refill.

## Shared scripts (all stories: Aurora, Mathilde, Nikephoros, Otto, Nizar)
| Script | Effect |
|---|---|
| `awr_goto_1` … `awr_goto_7` | Jump to chapter N of the own story (no event, no toast, counters 0). Aurora from chapter 2: state after chapter I (escaped, Jerusalem reached, Hunted ended) |
| `awr_next` | Complete the current chapter (event, toast, reward). On the finale: victory |
| `awr_hold` | Finale counter to 120 months |
| `awr_finale_aurora`, `_mathilde`, `_nikephoros`, `_otto`, `_nizar`, `_norbert` | Finale with its real goal (#70): finale chapter, foundation (Aurora: `global_var:awr_gok_reformed`; Mathilde, Nikephoros, Otto: `h_roman_empire`; Nizar: `h_dar_al_islam`; Norbert: the vanilla modifiers for the mended schism and the Kingdom of Heaven, plus `c_jerusalem`), both Rome counties (`c_roma`, `c_roma_urbs`) and for Aurora `c_napoli` in the realm (missing titles go to the player), counter 119. Within a month: counter 120, toast "Victory Within Reach", the finale decision is valid; take it: `awr_victory.1` for you, `awr_victory.2` for the other players. At once: `awr_hold` |
| `awr_win` / `awr_unwin` | Win at once (sets `global_var:awr_victor`) / remove the stored winner |
| `awr_state` | Write the story state (and Aurora's flags and values) to the log |
| `awr_refill` | +500 gold, +500 prestige, +300 piety, provisions to full |
| `awr_naples_skip` | Naples: skip the year with her father; diagnosis now, then Last Rites → Legate → Murder → Flight (player = Sergios) |

Finale chapters: Aurora 6, Mathilde 4, Nikephoros 4, Otto 5, Nizar 4, Norbert 7.

Player joins later (hot join): each story is created for the character also while it is AI; progress waits for a player. If the AI owner dies, the story goes to the player heir, else to the primary heir of the AI owner, else it ends (`awr_story_owner_death_effect`). Test: start without a player on Nikephoros, `kill` him in the console, then take over his heir: the story must be there.

## Norbert (#25)
Built 2026-12-09, **not tested in game**. Play Norbert (`awr_norbert`); host needs Roads to Power and By God Alone.
| Script | Effect | When |
|---|---|---|
| `awr_norbert_goal_1` | Chapter I; piety level 3 (piety experience) and 2 sermons: completes within 60 days, or take the decision | any time |
| `awr_norbert_goal_2` | Chapter II; Siegfried of Mainz (20256) in the Roll of Patrons | any time |
| `awr_norbert_goal_3` | Chapter III; piety level 3, +300 piety, +250 gold, Siegfried in the Roll of Patrons. Then use "Purchase Sacred Land" on Siegfried (county Sayn, temple at Wied). For the gift of land: spend the gold below 100 and convert a contact lord first | as adventurer |
| `awr_norbert_goal_4` | Chapter IV; +1500 piety and a favour hook on the Pope. Then "Request Cardinalate" (needs a theocratic government) | after chapter III |
| `awr_norbert_goal_5` | Chapter V; makes him a cardinal (vanilla `grant_cardinal_title_effect`) | landed |
| `awr_norbert_goal_6` | Chapter VI; makes him Pope (title only, no election), the Christian Church to the Crusade phase, piety | any time |
| `awr_norbert_goal_7` / `awr_finale_norbert` | Finale: modifiers for both deeds, Jerusalem and both Rome counties, counter 119 | any time |
| `awr_norbert_vision_1` … `_7`, `_10` | The chapter vision N now; 10 = the clearer vision of the current chapter | any time |
| `awr_norbert_preach` | A "Preach in the Town" contract now, in the area of the chapter (I Swabia/Bavaria/Franconia, II Diocese of Mainz, III the vision prince's land) | chapters I–III, adventurer |
| `awr_norbert_contract_expose`, `_penance`, `_poor`, `_canons`, `_alms` | A contract of that kind now in the chapter area (gold for "Give to the Poor" is added). Accept it: arrival `.50`–`.54`, two situations (`.32`/`.41`, `.33`/`.42`, `.34`/`.43`, `.35`/`.44`, `.45`/`.46`), then `.38`/`.39` with the text of the kind. Rewards: expose = a secret of the prelate or a manipulation hook (all good: both), Pope -10 opinion, in chapter II/III the prelate enters the contact list; penance = -40 stress and piety, failure 50 % wound; poor = 20 gold at arrival, piety and renown; canons = county modifier "House of Canons" and the canon follower (else the host joins); alms = 25 gold (all good: 40), failure: prestige loss. "Expose" needs a theocratic Catholic ruler holding a county in the area; the log says so if there is none | chapters I–III, adventurer |
| `awr_norbert_purpose` | Camp purpose "Preachers" (if missing) and one pulse now. Check: the purpose window shows "Preachers" only for Norbert, its effects text, the buildings Scribes, Ascetics and Nightly Debates can be built; the pulse comes every 20 days and up to 3 offers of different kinds are open (without the purpose: 30 days, 2 offers) | adventurer |
| `awr_norbert_preach_win`, `_critical` | Complete the running visit (any kind): success / exceptional (every situation the good way) | during a visit |
| `awr_norbert_heresy` | The Pope declares Pauperes Christi a heresy (vanilla effect); within a month `awr_norbert.20` (recant or defy) | rite exists |
| `awr_norbert_divergence` | Write the rite's divergence, the heresy limit (normal and zealous Pope) and whether a bull is possible now to the log | any time |
| `awr_norbert_cardinal` | "Preach Your Rite" on a cardinal: chapter IV (if lower), +1000 piety, the cooldown against every cardinal removed, a strong hook on one Catholic cardinal of another rite (log: `awr_test_cardinal_hooked`). Open a distant cardinal: the interaction is shown without range limit; with the hook option he accepts (rite changes, counter "Cardinals of Your Rite" rises); without it vanilla acceptance; a refusal costs -10 opinion of the target and -10 of the Pope. Also check: any distant landed Catholic ruler of another rite shows the interaction; the Pope, an antipope and the heads of other faiths never do | landed theocrat (after chapter III) |

Scripted tests: `tests/awr_norbert_tests.txt` (read-only: rite, story, Siegfried can sell, camp purpose "Preachers"), `tests/awx_norbert_tests.txt` (creates a preaching and an alms contract).

## Aurora
| Script | Effect | When |
|---|---|---|
| `awr_aurora_harbour` | Leon comes (if missing), the hunt runs (7 days head start), camp to Ancona; after 3 days `awr_road.4` (Shabbetai, then A Friend in Ragusa and the land road) | Chapter I, after the flight |
| `awr_aurora_ragusa` | Leon and Shabbetai come (if missing; +25 gold), camp to Ragusa; after 3 days `awr_road.5` (Dobroslav, then his ship to Constantinople) | Chapter I |
| `awr_aurora_byz` | Leon, Shabbetai, Dobroslav come (if missing; +25 gold), camp to Constantinople; after 3 days the Hagia Sophia (vision of Jerusalem, then the veiled stranger) | Chapter I |
| `awr_aurora_work` | Chapter II (completes chapter I if needed), camp to Constantinople, "An Empty Purse" | any time |
| `awr_aurora_jerusalem` | State after the Hagia Sophia (flag `awr_aurora_escaped`, no event), camp to Jerusalem: The City on the Hill (`awr_road.15`, chapter I ends), the veiled stranger, next day `awr_quest.1` (#48) | Chapter I |
| `awr_aurora_quest_1` | Camp to Jerusalem: the chase starts (`awr_quest.1`) | any time |
| `awr_aurora_quest_3` … `_17` | The stop is the next target, camp jumps there, the stop fires | any time |
| `awr_aurora_quest_21` … `_26` | China tour (#57): Guangzhou, Leshan, Dunhuang (stranger in the event), Chang'an, Luoyang, Kaifeng; as above. `_26` leads to the Steppe Rider (#59: `awr_quest.27` in 3–5 days, `.28` in 3–7 more, chapter II ends) | any time |
| `awr_aurora_light_end` | End of the chase now (#54): chapter II (completes chapter I if needed), then `awr_quest_end_effect` (flag `awr_quest_done`, chapter II ends quietly, toast, +300 prestige). No Kaifeng scene and no Rider (use `_26` for that) | any time |
| `awr_aurora_somnath` | Nikolaos (global_var) becomes the guilty follower in camp (blackmailed, `awr_nikolaos_sold_sergios`), confession and stranger reset; camp to Somnath: `.17` → `.18` second vision → stranger → `.19` confession → `.20` the road by sea (#56) | any time |
| `awr_aurora_capture` | Capture attempt now: no pause, certain roll (the county holder must be a valid hunter) | Chapter I |
| `awr_aurora_hunted_event` | One Hunted event now | Chapter I |
| `awr_aurora_hunted_east` | Hunted, east tier: camp to Constantinople, tier 1, one east event now (`.40`–`.42`) (#47) | any time |
| `awr_aurora_contracts` | Spawn contracts near Constantinople now | any time |
| `awr_aurora_work_here` | Work where you are (#52): chapter II, provisions set to 100, "Lean Days" (`awr_work.1`) where the camp is now; log `AWR: Test: Aurora, Arbeiten, wo wir sind` | any time |
| `awr_aurora_kidnap` | The holder of her county starts an abduction scheme against her | any time |
| `awr_aurora_convent` | Handover to the Pope: convent in Rome | any time |
| `awr_murder_khan` | The Murder-Khan appears now (normally when Aurora reaches India) and declares war on the Liao with 5,000 men (#61) | any time |
| `awr_murder_khan_liao_falls` | The Liao fall at once: their empire is destroyed and the Khan gets Mongolia (#61) | after `awr_murder_khan` |
| `awr_steppe_news` | All steppe moments (Turkish riders, horse fair, Tangut riders) and the news of the Murder-Khan (rumour, burned cities, refugees, fall of the Liao), one per day; spawns the Khan if needed (#58) | news: chapter II or III |
| `awr_aurora_follower_<key>` | The follower offers to join (his event): soldier, caravan, merchant, scholar, chaplain, smuggler, bard, huntsman | any time |
| `awr_aurora_camp_size` | Recount the camp now, set the provisions modifier (#51); log `AWR: Test: Lagergröße` (`awr_dbg_camp_size`, `awr_dbg_provisions`) | any time |
| `awr_aurora_stranger`, `awr_aurora_stranger_west` | The veiled stranger appears where Aurora is and says one line (`awr_stranger.1`; Hagia Sophia or chapter V line). Other lines: `awr_test_aurora_stranger_effect = { LINE = <key> }` in the console (keys in `awr_stranger_effects.txt`) | any time |
| `awr_aurora_camp` | Clear the camp event cooldowns and pick one of Leon's lessons or Vardan's hunts now (needs Leon or Vardan in the camp; not at war, not hunted strongly) | any time |
| `awr_aurora_oath` | The oath now, without the massacre (#63): chapter III (if earlier), a Steppe Rider (if none), then "Anda" (`awr_oath.1`, blood brothers) and "Muddy Water" (`awr_oath.2`, the followers swear; camp purpose Swords-for-Hire; chapter III ends). Entry point for #62: `awr_oath_start_effect` | any time |
| `awr_aurora_tribes` | Chapter IV, tribe contracts (#64): the state after the oath without its events (flag, camp purpose Swords-for-Hire, chapter IV), then a tribe contract near the camp now (a new chief in the pool there). Accept it in the contract window; the camp rides there, then the arrival (`awr_tribe.1`) and 2–3 situations (`awr_tribe.10`–`.23`) follow, every 3–6 days; the end is `awr_tribe.2` (300 or 400 horse archers) or `awr_tribe.3` (the tribe stays away for a year). New tribes come every 30 days while none is open (`awr_tribe.100`) | landless camp |
| `awr_aurora_engineers` | The special contract "The Engineers" near the camp now (normally once, after the first tribe and when the Khan's war on the Liao has started); three fixed situations (`awr_tribe.41`–`.43`), reward 30 siege towers | landless camp |
| `awr_aurora_tribe_join` | One tribe joins at once: 300 horse archers, counts toward the 4,000; at 4,000 soldiers the flag `awr_tribes_gathered` and the on_action `awr_tribes_gathered` (for #65). Log `AWR: Stämme: …`; scripted tests `scripted_tests awx_tribe` | landless camp |
| `awr_aurora_horde` | Chapter IV, the war (#65): the state after the oath, horse archers up to 4,000, then the flag and on_action `awr_tribes_gathered`; 3 days later "The Horde Rides" (`awr_horde.1`) starts the war against the Murder-Khan (spawns him if needed). At +30 war score "He Will Not Fight" (`awr_horde.10`), then the single combat `.11`–`.14`, the omen `.15`, the fealty `.16` and the rewards `.17` (chapter IV ends). Log `AWR: Horde: …` | landless camp |
| `awr_aurora_challenge` | The challenge at once (`awr_horde.10`, next day), with a war started without the call if none runs. Set `var:awr_leon_lessons` first (e.g. `set_variable = { name = awr_leon_lessons value = 12 }`) to test the clean win; 0 gives the bloody one | landless camp |

The flight itself: start as Sergios, `awr_naples_skip`, then play the takeover.

### Aurora, chapter V: conquest events and destiny beats (#66)
| Script | Effect | When |
|---|---|---|
| `awr_aurora_conquest` | Marks all ten places as visited, then fires the conquest event of each place whose county is already in her realm (once per place) | chapter V or VI |
| `awr_aurora_conquest_rome` | The Rome event (`awr_conquest.11`) now, without holding Rome. Other places: `awr_test_aurora_conquest_event_effect = { EVENT = awr_conquest.<1–11> }` in the console | any time |
| `awr_aurora_destiny_1` … `_8` (no `_4`) | One destiny beat now, without its condition and cooldown. Beat 4 is the stranger: `awr_aurora_stranger_west` | any time |

Normal flow: visits are flagged on each province of her camp (`awr_visited_<place>`); a conquest fires on title gain or in the quarterly pulse when the county is in her realm in chapter V or VI. Beats come from the quarterly pulse, at most one every 730 days (flag `awr_destiny_cooldown`); "The Road to Rome" comes when she declares a war that targets Naples or Rome. State in `debug.log`: `AWR: Kapitel V: …`. Scripted tests: `tests/awr_chapter5_tests.txt`.

## Old scripts (not yet in the new structure; 036, 037)
`awr_famine_*`, `awr_fatimid_*`, `awr_nizar_ch2`, `awr_saxony`, `awr_test_guard`, `awr_test_maa`, `awr_test_war_nizar`,
`awr_test_war_regent`. See `docs/fatimid_crisis.md` "Test (console)".
