# Aurora – revised start and chapter I (built 2026-10-25, not tested in game)

Plan and decisions: Claude doc "Aurora – Revised Chapter I". This file lists what is built and where.

## 1. The fall of Naples (`events/awr_naples_events.txt`, `common/scripted_effects/awr_naples_effects.txt`; prologue since #44)
The player is Sergios for about one year; he starts healthy (no `cancer`, health 7, modifier `awr_sergios_hale_modifier`). Aurora is born 1055.5.1 (11 at the start, 12 at the flight). There is no oath and no tributary: the takeover is a conspiracy.

| Event | Who | Content |
|---|---|---|
| `awr_naples.1` (hidden) | Sergios (player or AI), game start | creates Father Nikolaos (`global_var:awr_nikolaos`) and his secret lover Agnese (`global_var:awr_nikolaos_lover`, courtier, lover relation with the vanilla `secret_lover`); schedules `.20`–`.28` and `.2`, each in its own window from the start |
| `.20`–`.28` A Year with Her Father | Sergios, days 20–315 (one every ~5 weeks) | The Old Map, Lux Lucit in Tenebris, The Harbour, The Judgement (var `awr_father_judgement` on Aurora: `fair`/`harsh`/`mercy`), The Falcon, The Pope's Envoy, The Priest at Dawn (flag `awr_saw_nikolaos_secret`), The Emperor's Coin (artifact for Aurora, flag `awr_emperors_coin`), The Cough |
| `.2` The Diagnosis | Sergios, days 345–375 | trait `cancer`; `awr_physicians_care_modifier` (+6 health) keeps him alive until the murder. Hidden: the Pope's men blackmail Nikolaos with his lover and learn that Sergios is dying (`awr_naples_nikolaos_blackmail_effect`: the Pope learns the secret and gets a `strong_blackmail_hook` on him; global var `awr_nikolaos_blackmailed`, flag `awr_nikolaos_sold_sergios`) |
| `.3` Last Rites | Sergios, 20–30 days later | trait `incapable`; Father Nikolaos hears his confession |
| `.4` The Legate | Sergios, 1 day later | creates the legate Ottaviano (`global_var:awr_papal_legate`) and his man Corrado (`global_var:awr_legate_man`) at Sergios' court |
| `.5` The Murder | Sergios (text in Aurora's voice), 1–2 days later | Corrado smothers Sergios (`death_murder`, killer Corrado); Aurora is the only witness (flag `awr_witnessed_murder`); the player becomes Aurora. The same night Nikolaos vanishes: pool character in Jerusalem (flag `awr_nikolaos_penitent`, global var `awr_nikolaos_vanished`) until he joins her there (`awr_follower.5`) |
| `.6` The Tunnel | Aurora, next morning | Irene leads her out through a tunnel; sunrise, "Follow the light" |
| `.7` The Takeover | Aurora, same day | Naples (county and duchy) to the legate, vassal of the Pope; courtiers to the legate (Agnese too), Nikolaos is gone, only Irene stays; camp + pressed claim + story |
| `.9` (hidden) | Aurora, 1 day later | flight effect: 40 gold, Irene guardian, Hunted starts, travel to Benevento |
| `.8` The Riders | Aurora, 1 day later, on the road | they hide under a bridge; always succeeds |

If Sergios dies before `.5`, `on_death` (`awr_naples_sergios_died`) starts `.7` for Aurora (the legate is created there if needed).
Characters: `awr_irene` (history, in Sergios' court).

## 2. Hunted (`common/scripted_effects/awr_hunted_effects.txt`, `events/awr_hunted_events.txt`)
- Monthly (story effect group, chapters I and II while flag `awr_hunted`): tier `var:awr_hunted_tier` by `squared_distance` from Rome: < 160000 strong (4), < 810000 medium (3), < 1690000 weak (2), else east (1). In the realm of the holder of e_byzantium (`awr_hunted_in_byzantium_trigger`) the tier is east (1) unless she is in the strong band (#47). 0 only with the rumour (`awr_hunted.8`).
- Modifiers `awr_hunted_strong/medium/weak_modifier`, `awr_hunted_east_modifier` ("Hunted: The Pope's Gold", `common/modifiers/awr_hunted_modifiers.txt`): display only (no contract penalties since 2026-10-26; `zz_awr_laamp_triggers.txt` removed).
- **Papal bull** (`awr_hunted_bull_effect`, at The Flight): letter `awr_hunted.10` to every Catholic player ruler.
- **Apprehension** (`awr_hunted_apprehend_roll_effect`, each province her camp passes through (`on_domicile_moved`), after a start pause: 20 days from The Flight, or 7 days from **Which Way?** (`awr_road.9`, `awr_hunted_chase_begins_effect`). No roll at sea (no county). The **first** attempt is certain (flag `awr_apprehend_first` → 100 %; the AI ruler gets +200 on "Seize her!"), since 2026-11-30):
  county holder of her location, Catholic (east tier: any faith, #47), landed, adult, not at war with her (may be at war elsewhere), no truce/family/friend/lover, a Catholic AI needs opinion of the Pope ≥ 0,
  each ruler once per 5 years. Chance per province: strong 12 %, medium 6 %, weak 2 %, east 1 %; if the top liege of the county is a player, he is asked, always (100 %); ×0.75 duke, ×0.5 king, ×0.25 emperor.
  90-day cooldown on Aurora. Ruler gets `awr_hunted.20` (players too); "Seize her!" → Aurora starts vanilla
  `ep3_laamp_apprehend_adventurer_cb` against him (as with vanilla eviction; defeat = imprisoned). Var `awr_apprehender` on Aurora.
- `awr_hunted.21` (Aurora): if Leon is in camp, `spawn_army` of `awr_valerian_guard` (10 men, `common/men_at_arms_types/awr_maa_types.txt`), tied to the war.
- **Off the Main Roads** (`awr_back_roads_modifier`): travel speed −25 %, camp travel speed −25 %, from The Flight until her location is in the realm of the holder of e_byzantium (pulse) or Hunted ends.
- **Escape** (`awr_hunted_escape_check_effect`, 2-day pulse): she must stay 30 days in a row outside the realm of the hunter's top liege (`var:awr_apprehend_realm`, set at war start) in a safe haven (`awr_hunted_safe_haven_trigger`: top liege of her location not Catholic, or opinion of the Pope < 20). Counter `var:awr_escape_days`, reset on return or in a Pope-friendly realm (toasts). Then `end_war = invalidated`, `awr_hunted.22` (Aurora), `awr_hunted.23` ("Escaped", ruler).
- Event chance per month: strong 8 %, medium 4 %, weak 2 %, east 1 %; 120-day cooldown; each event once. Tiers 2–4: the 8 papal events `.1`–`.8` (`awr_hunted_pick_west_event_effect`). East tier: own events (`awr_hunted_pick_east_event_effect`): `.40` A Generous Host, `.41` A Latin in the Market, `.42` The Toll Bridge; a bad outcome ends the capture cooldown (`awr_hunted_word_spreads_effect`).
- East tier texts: `awr_hunted.20`, `.21` and `.30` have an `_east` desc (a lord who wants the Pope's gold, not a papal hunter). A non-Catholic ruler asked in `.20` gets flag `awr_pope_gold_hunter` (5 years); with it he may also sell her to the Pope (`awr_aurora_captured_on_action`, `.30`). "Have her taken quietly" only while she is in `world_europe`.
- `awr_hunted.8` (rumour of her death): tier −1 for a year.
- **End (#47):** in Jerusalem (`awr_hunted_range_check_effect`, each province: county c_jerusalem → `awr_hunted_end_effect`, toast "The Hunt Is Over"); fallback with chapter I (`awr_aurora_chapter_1_complete_effect`, which now also ends in Jerusalem, #48) and chapter II.

## 3. Followers (`awr_follower_triggers.txt`, `awr_follower_effects.txt`, `events/awr_follower_events.txt`)
| Key | Event | Where | Position (appointed when possible) |
|---|---|---|---|
| soldier | `awr_follower.1` Leon | Benevento (guided); otherwise castle anywhere in Italy | Second; Valerian Guard in apprehension wars; 5–10 days later `awr_camp.20` Learn to Fight: Leon or Irene as guardian (Leon unlocks Practice with Leon) |
| caravan | `.2` Shabbetai | first stop, Bari or Ancona (guided); otherwise any holding in Italy | Caravan Master |
| soldier | `awr_follower.1` Leon | Benevento (guided); otherwise castle anywhere in Italy | Second; Valerian Guard in apprehension wars; 5–10 days later `awr_camp.20` Learn to Fight: Leon or Irene as guardian (Leon's lessons come in either case, see "Camp events") |
| caravan | `.2` Shabbetai | harbour (guided); otherwise any holding in Italy | Caravan Master |
| merchant | `.3` Farrukhzad | road (#53): 15 % per new province in Persia (`world_middle_east_persia`) and India (`world_india`); certain in Kollam (`c_venadu`) | Quartermaster |
| scholar | `.4` Rodelinda | place (#53): Baghdad (`c_baghdad`, House of Wisdom) | Personal Physician |
| chaplain | `.5` Nikolaos (same character if alive) | place (#53): Jerusalem (`c_jerusalem`) | Camp Priest |
| smuggler | `.6` Dobroslav | coastal city in k_croatia, 50 % | Head Porter |
| bard | `.7` Peire | road (#53): 15 % per new province from Jerusalem to Egypt (`ghw_region_jerusalem`, `ghw_region_egypt`); certain in Alexandria | Master Bard |
| huntsman | `.8` Vardan (Armenian, akritas) | road (#53): 15 % per new province in Anatolia (`ghw_region_anatolia`) and Syria (7 duchies); certain in Antioch (`c_antiocheia`) | Huntsman |
| rider | `awr_quest.27` (Kaifeng, #59); fallback `awr_steppe.1` | always last: Kaifeng, after the China tour. Fallback: first nomad county, only after the chase (`awr_quest_done`) and only if no Rider exists (`awr_steppe_nomad_meeting_trigger`) | Head Groom |

Flags on Aurora: `awr_follower_<key>_joined`; story counter `awr_followers` (0–9).
Hooks: settlement visit (`zz_awr_laamp_decisions.txt`), first POI visit (`zz_awr_visiting_poi_effect.txt`).
Follower windows (#53, plan 3.4): `awr_follower_window_effect`, called from `awr_aurora_step_effect` for each province the camp enters (`on_domicile_moved`, also as a child; vanilla `on_travel_plan_movement` is adult-only). One follower per step: first the fixed stops (place followers, certain stop of a road follower), then, in a new province on the journey, a 15 % roll for a road follower of that region. It fires without delay, so the follower is in the camp before the chase stop event (1 day later) picks its speaker. Settlement visits and first POI visits also check the fixed stops.

## 4. Gifts until 16 (`common/scripted_effects/awr_aurora_travel_effects.txt`)
Active while the follower holds his position and Aurora is under 16 (`awr_follower_perks_active_trigger`).
- Each province the camp passes through: `on_domicile_moved` → `awr_domicile_moved_on_action` → `awr_aurora_step_effect` (also for a child; vanilla `on_travel_plan_movement` is gated to adult rulers). It runs: follower windows (#53), first nomad county (Steppe Rider), new province → `awr_aurora_province_effect` (Far and Wide, High-stakes Bartering, Steppe Rider XP, Huntsman chance, Just One More Hill, signs), escape check, capture roll, end of Off the Main Roads.
- Travel pulse `awr_aurora.1` every 2 days keeps what does not need movement: Been There flag, escape check, Off the Main Roads, Hagia Sophia fallback.
- Arrival (`on_travel_plan_arrival`): Finally There; Storyteller = prestige equal to provinces of the journey (max 40).
- First POI visit: See How It's Done, Visiting Churches, Destination (+50 prestige), Journey, Worldly Knowledge (capitals and grand cities: each follower +1 random skill), vision.
- Been There, Done That: flag `awr_perk_been_there` + overridden vanilla values (`zz_awr_poi_values.txt`).

## 5. Visions and signs (`events/awr_vision_events.txt`)
- `awr_vision.1`: first visit of any Christian holy site except Rome, chapter II. Texts for Jerusalem, Constantinople, Santiago, three general ones.
- `awr_vision.2`: 2 % per new province in chapter I, 180-day cooldown, points to a missing follower.

## 6. Chapter II goal (#54)
`awr_aurora_chapter_2_goal_trigger` = the light has led her to the end of its road (`awr_quest_done_trigger`, flag `awr_quest_done`), set by `awr_quest_end_effect` at the last stop (Kaifeng, #59); the effect also completes chapter II (`awr_chapter.1` is hidden, the scene is the Kaifeng event). No follower or POI goal. Story window: one line `AwrAuroraLightLine` with the next stop and the image the light showed for it (or what she heard), one text per step (`awr_aurora_light_<step>`, file `awr_quest_window_l_*.yml`); the counters "Wonders of the World Seen" and "Followers in Your Camp" stay as information.

## 7. Removed
`awr_start.1/.2/.3/.20`, `awr_start_effects.txt` (legacy flow), `awr_follower.90`, fixed follower order and 90-day pause.

## 8. Tests
1. New game as Sergios: the year events `.20`–`.28`, then `.2` → `.8` without game over; after `.9` the camp holds only Irene; the legate holds Naples as the Pope's vassal.
2. Contracts near Rome vs. Constantinople (Hunted strong vs. weak).
3. Each follower in his region (console `trigger_event awr_follower.N` for text checks).
4. Gifts: gold/piety/prestige at POIs with and without the follower in position; Head Porter needs a Baggage Train.
5. Jerusalem: vision; chapter I completes with 9 followers and 50 points; Hunted modifier disappears.

## Guided first journey (awr_road)

After The Flight the camp travels by itself (`events/awr_road_events.txt`, `common/scripted_effects/awr_road_effects.txt`):

1. Naples → Benevento (papal city). On arrival: **The Notice on the Church Door** (`awr_road.1`, the papal bull read aloud)
   → **Hands on Me** (`awr_road.8`, bounty hunters; a grey soldier fends them off) → Leon joins (`awr_follower.1`, Benevento text).
2. Next day: **Which Way?** (`awr_road.9`):
   - South: "As far from Rome as the roads go" → Bari (c_bari); far from Rome, but the land road to Ragusa is longer.
   - North: "We do what they least expect" → Ancona (c_ancona); close to Rome, shorter road on.
3. (removed: castle stop and The Next Harbour)
4. On arrival: Caravan Master Shabbetai (`awr_follower.2`), camp rests 3 days; 4–7 days later **A Friend in Ragusa** (`awr_follower.20`, max. 3 asks). If Shabbetai is already in the camp, `awr_road.4` fires `.20` directly.
5. **Over land** to a coastal city in Ragusa (fallback: Croatia), through Catholic lands, so the Hunted rolls run in every province (`awr_road_overland_effect`). Waypoints keep the planner off the sea (it takes a sea route only when it saves at least 45 days): from southern Italy Ancona → Treviso → Modrus → Zadar → Ragusa; from elsewhere in Italy without Ancona; outside Italy straight. On arrival: Dobroslav (`awr_follower.6`, certain; 25 gold bribe; he brings 500 provisions, `awr_smuggler_provisions_value`, just enough for Constantinople). His gift works only after **Tales by the Fire** (`awr_follower.22`, 60–120 days).
6. 3–5 days later: **Beyond the Pope's Reach** (`awr_road.6`; Dobroslav, or Irene if he did not come) → Dobroslav's ship to Constantinople by way of Corfu and Naxos (island waypoints, so the planner does not walk through Thessaloniki; `awr_road_ship_byzantion_effect`). On departure the camp gets provisions up to at least 1000 (`awr_road_byz_provisions_floor_value`; playtest 2026-12-01: 0 provisions at Thessaloniki).
7. On arrival: **The Great Church** (`awr_road.7`): prayer in the Hagia Sophia, first vision, Chapter I ends, Hunted ends.
4. On arrival: Caravan Master Shabbetai (`awr_follower.2`), camp rests 3 days; 4–7 days later **Contacts in Dalmatia** (`awr_follower.20`, max. 3 asks).
5. Ship to a coastal city in Ragusa/Croatia. On arrival: Dobroslav (`awr_follower.6`, certain; 25 gold bribe; he brings 500 provisions, `awr_smuggler_provisions_value`, just enough for Constantinople). His gift works only after **Tales by the Fire** (`awr_follower.22`, 60–120 days).
6. 3–5 days later: **Beyond the Pope's Reach** (`awr_road.6`; Dobroslav, or Irene if he did not come) → travel to Constantinople. On departure the camp gets provisions up to at least 1000 (`awr_road_byz_provisions_floor_value`; playtest 2026-12-01: 0 provisions at Thessaloniki).
7. On arrival: **The Great Church** (`awr_road.7`): prayer in the Hagia Sophia, first vision: an empty tomb in a city on a hill (Jerusalem; the option tooltip names it). Sets flag `awr_aurora_escaped` (= vision seen). Then the veiled stranger's first appearance (`awr_stranger_appear_effect = { LINE = hagia_sophia }` → `awr_stranger.1`). Chapter I goes on; Hunted goes on (east tier) until Jerusalem (#48).
   Fallback: the travel pulse fires `awr_road.7` whenever she is in Constantinople during Chapter I.
8. 5–8 days later: **An Empty Purse** (`awr_road.10`, speaker Dobroslav, else Leon, else Irene; since 2026-11-30). The light points to Jerusalem, but gold and provisions are gone:
   - "Then we work first": flag `awr_byz_work`; if fewer than 3 contracts are free near Constantinople (`awr_byz_near_trigger`, 300 px; AI rulers up to king tier, each added to her contacts first: vanilla `valid_laamp_basic_trigger` allows employers above count tier only as contacts), up to 3 new quick contracts
     without a scheme (transports, construction, train commanders, increase control, find secret; all `laamp_base_*` are scheme contracts and take too long) from rulers with a capital near the city (`awr_byz_spawn_contracts_effect`).
     Hidden check every 15 days (`awr_road.12`): 100 gold and 2500 provisions (`awr_byz_purse_ready_trigger`) or a year (365 days), and no contract active → **The Road South** (`awr_road.11`);
     else new contracts if needed (at most every 60 days; transports weight 5 each, other types 10 each). `.11`: the planner option to Jerusalem (see "Each departure" below), or "A little longer" (6 more months).
   - "We go now": the planner option to Jerusalem at once (see "Each departure" below).
9. Arrival in c_jerusalem (after `awr_road.7`, also without the events above; `awr_quest_step_effect`): Hunted ends (toast "The Hunt Is Over", #47), next day **The City on the Hill** (`awr_road.15`, speaker Leon, else Irene): flag `awr_aurora_jerusalem`, **Chapter I ends**; the veiled stranger at the door of the Holy Sepulchre (`LINE = jerusalem`), and a day later the murky vision `awr_quest.1` (chapter II, the chase).

Flag `awr_road_guided` on Aurora while the chain runs. If the player cancels a travel or declines, the chain ends; Leon and Shabbetai still wait anywhere in Italy.


## Chapters (since 2026-10-26)

Names since #48 (EN / DE): 1 The Hunt / Die Jagd (goal: flag `awr_aurora_jerusalem`, set in `awr_road.15` in Jerusalem; story line names Jerusalem after the Hagia Sophia) · 2 The Light / Das Licht (50 POI points + 9 followers, until #54) ·
3 The Oath / Der Schwur · 4 The Horde / Die Horde · 5 The Empire / Das Imperium · 6 Finale: The Dawn – Pax Mundi / Die Morgenröte – Pax Mundi. Chapter IV (#65): gather the tribes (#64), defeat the Murder-Khan in single combat, become a conqueror (`awr_aurora_chapter_4_goal_trigger`); it ends in `awr_horde.17` (`awr_horde_rewards_effect`). Goal of V is still the old one.
Old names: On the Run, Following the Light, An Army to My Name, The Throne of Grass, Now they bow to me, Finale: Pax Mundi.
1 On the Run (goal: flag `awr_aurora_escaped`, set in `awr_road.7`) · 2 Following the Light (50 POI points + 9 followers) ·
3 The Oath (goal: flag `awr_oath_sworn`, set in `awr_oath_complete_effect` after "Muddy Water", `awr_oath.2`; entry point `awr_oath_start_effect`, #63) · 4 The Horde (war, challenge and single combat: `events/awr_horde_events.txt`, `awr_horde_effects.txt`; casus belli `awr_khan_vengeance_war`, #65) · 5 Now they bow to me · 6 Finale Pax Mundi.
Hunted runs from The Flight until Jerusalem (chapters I and II). Visions (except Constantinople) and signs on the road only in Chapter II.

## Rest

`awr_rest_start_effect = { DAYS = n }` sets flag `awr_resting`. While it is set, `on_travel_plan_start` (`awr_rest_on_action`)
delays every new travel by 3 days and shows a toast. No override. Used after Shabbetai joins (3 days).

## Followers: offers and opinion

- Each follower event (`awr_follower.1`–`.8`) sets `awr_follower_<key>_offered` for 30 days in `immediate` and checks it in `trigger`,
  so several POIs on the same day (Constantinople) start only one offer.
- On joining, every follower except Leon gets `awr_follower_joined_opinion` (+35) towards Aurora (`awr_follower_joined_effect`; the rider through `awr_steppe_rider_join_effect` in Kaifeng, or in `awr_steppe.1`).
  Leon becomes her friend when she chooses him as guardian (`awr_camp.20`).

## Camp events: Leon's lessons and Vardan's hunts (since 2026-12-09, #55)

The decisions "Practice with Leon" and "Hunt with Vardan" are gone. The events come by themselves
(`awr_camp_events_check_effect` in `awr_camp_effects.txt`, places in `common/scripted_triggers/awr_camp_triggers.txt`):
- When: on arrival (50 %) and in the pulse `awr_aurora.1` (2 % every 2 days). Per follower at most every 120–180 days
  (flags `awr_leon_lesson_cooldown`, `awr_vardan_hunt_cooldown`), together at most one every 30 days (`awr_camp_event_cooldown`).
- Not while imprisoned, incapable, at war, in the convent, or hunted with tier 3 or 4 (medium or strong: Italy, Catholic Europe).
  Weak or no hunt (Balkans, Constantinople, the East) allows them.
- Leon: a chain of 12 lessons, in order `awr_camp.11`, `.13`, `.12`, `.21`–`.29`, no longer bound to `awr_leon_teaches`.
  Variable `awr_leon_lessons` on Aurora = lessons done (for the single combat, #65). After 12 Leon has nothing more to teach.
- Vardan: 13 hunts (`.1`–`.3`, `.31`–`.40`), each by place (terrain or region). Flag `awr_hunt_done_<key>` per hunt;
  when no hunt is left for the current place, all flags are cleared and the pool starts again.
  The Bear (`.31`) wounds Vardan (`wounded_1`, if he is not wounded yet).
- Test: `run awr_aurora_camp.txt` clears the cooldowns and picks an event at once.

## Kidnapping, handover, convent (since 2026-11-18)

- `awr_hunted.20` option "Have her taken quietly": vanilla `abduct` scheme against Aurora (`start_scheme`), owner gets flag `awr_valerian_kidnapper`.
  Players always; AI only with intrigue ≥ 12, one of schemer/deceitful/ambitious/callous/arbitrary, and no abduct/murder scheme against her yet.
- `awr_hunted_range_check_effect` (each province, on_action `on_domicile_moved`; only while flag `awr_kidnap_target` is set): outside `world_europe` these schemes end (`awr_hunted.31` to the owner);
  outside Christian lands Aurora loses the forced `devoted` (Nun) trait (flag `awr_forced_nun`).
- Capture while Hunted (`on_imprison` → `awr_aurora_captured_on_action`, war defeat or abduction): a Catholic imprisoner gets `awr_hunted.30`; others keep her as a normal vanilla prisoner.
  Only option "Send her to Rome" (no keeping her: prevents endless imprisonment by other players). +500 gold and favor hook only if the Pope of the bull (`global_var:awr_bull_pope`, set in `awr_hunted_bull_effect`) is alive;
  Aurora → `awr_convent_effect`: released, Nun trait, camp moved to Rome, flag `awr_in_convent` (every new travel is aborted, `awr_convent_travel_on_action`), `awr_hunted.32`.
- Decision `awr_flee_convent_decision` (180-day cooldown): success chance `awr_convent_escape_chance_value` = 20 % + 8 % per follower in camp, max 90 %.
  Success `awr_hunted.33` (travel allowed, 60 days without capture attempts); failure `awr_hunted.34` (stress).

## The chase for the light (Chapter II, since 2026-11-18)

`events/awr_quest_events.txt`, `common/scripted_effects/awr_quest_effects.txt`, loc `awr_quest_l_*.yml`.

- Start: first time her camp enters c_jerusalem after the Hagia Sophia (`awr_quest_step_effect` in `awr_aurora_step_effect`): `awr_road.15` (end of chapter I) and the stranger, then `awr_quest.1` murky vision
  (bush that burns, light over water, kings of stone, road of torches, round city, fire that never dies) → 3–5 days → `.2` Reading the Light.
- Stops, each its own trip, decoded one image at a time: `.3` Sinai (c_sinai, vision) → `.4` Alexandria (Pharos, vision) → `.5` Giza (Pyramids, omen)
  → `.6` Hijaz (c_mecca, boundary stones, pilgrims) → `.7` Baghdad (round city, scholars) → `.8` Yazd (fire temple, vision of India)
  → India round trip: `.9` Multan (fallen sun temple) → `.10` Varanasi (lamps on the Ganges) → `.11` Bodh Gaya (c_gaya, vision) → `.12` Nalanda (c_magadha)
  → `.13` Thanjavur (c_cholamandalam) → `.14` Adam's Peak (c_sripatha, vision at dawn) → `.15` Kollam (c_venadu, Saint Thomas Christians) → `.16` Ellora (c_devagiri)
  → `.17` Somnath (raised again, parallel to Naples; flag `awr_quest_india_done`) → next evening `.18` Bells at Sunset: the second murky vision
  (ship with bat-wing sails, man of stone in three rivers, painted faces, stone that speaks of the light, white horse with books, city of lamps,
  wall and sea of grass, Rome and the woman at the head of riders; speaker Farrukhzad, flag `awr_quest_second_vision`) (#56).
  If the guilty Nikolaos is in camp (`awr_quest_nikolaos_can_confess_trigger`: `global_var:awr_nikolaos_blackmailed`, follower with flag
  `awr_nikolaos_sold_sergios`; a replacement Nikolaos has no secret): the veiled stranger (line `somnath`), next day `.19` The Price:
  forgive (`awr_nikolaos_forgiven`), use him (Aurora learns his secret and gets a strong hook; `awr_nikolaos_turned`) or send him away
  (leaves the camp, loses `awr_follower_chaplain`; `awr_nikolaos_sent_away`); flag `awr_nikolaos_confessed` on Aurora.
  Then `.20` The Road by Sea: departure to Guangzhou (`c_guangzhou_1`, `awr_quest_step` 21).
- China tour (#57, C2; step = event number): `.21` Guangzhou (c_guangzhou_1, junks with bat-wing sails; Farrukhzad) → `.22` Leshan (c_jiazhou,
  the Giant Buddha; omen: the stone eyes open and look north-west; Rodelinda) → `.23` Dunhuang (c_shazhou, painted caves, the sealed library,
  Tangut riders; omen: the painted woman of light at the head of horsemen, the veiled stranger shown in the event itself with line `dunhuang`,
  flag `awr_stranger_seen_dunhuang`; Farrukhzad, else Vardan) → `.24` Chang'an (c_jingzhao, the stele of the Luminous Religion; Nikolaos)
  → `.25` Luoyang (c_henan, White Horse Temple, Longmen, the leaf from Bodh Gaya; Rodelinda, else Nikolaos) → `.26` Kaifeng (c_bianzhou,
  the city of lamps, "an empire at noon"; Peire; flag `awr_quest_china_done`). Each stop except Kaifeng has the departure options (#50).
  Kaifeng, the Steppe Rider (C4, #59): the option of `.26` calls `awr_quest_kaifeng_effect` → 3–5 days → `.27` Horses from the North
  (she asks about the wall; a young horse dealer at the north gate is the Rider; `awr_steppe_find_or_create_rider_effect` reuses
  `var:awr_steppe_rider` if he is alive and free, else creates him, Mongol and Tengri outside nomad land; he joins as follower,
  `awr_steppe_rider_join_effect`) → 3–7 days → `.28` The Sea of Grass (he asks her to come north to his father's camp; one line about the
  Murder-Khan if he lives) → `awr_quest_end_effect` (chapter II ends) and `awr_road_north_start_effect` (`awr_road_north_effects.txt`,
  flag `awr_road_north`): hand-off to D2 (#62), which replaces its body; until then it starts the old language scheme (`awr_steppe.2` in
  21–35 days). If the Rider is gone before `.28`, the chase ends quietly (`on_trigger_fail`).
  Story window: `awr_aurora_light_21`–`_26`.
- Each departure (since 2026-12-09, #50; plan 3.2): one option, "[planner], plan our road to [stop]", and "Not yet" (target stays; the stop fires when she gets there herself).
  The planner option opens the travel planner with the straight route; the player adds sights by hand. The automatic scenic route
  (flag `awr_quest_scenic`, `awr_quest_add_waypoints_effect`, corridor values) is removed.
  Planner (`awr_quest_planner_effect` in the event's `immediate`, scope `awr_planner`; text only, the travel leader is not changed):
  Shabbetai if he is Caravan Master; else by the stop (`awr_plan_dest`): Nikolaos at a holy site of any faith, Farrukhzad in Persia
  (`world_middle_east_persia`), India (`world_india`) or on the sea road (start and stop both coastal), Peire at a court (capital of a duke or higher);
  else Leon; else Irene. Without anyone: "I will plan the road to … myself." Stop names: custom loc `AwrQuestDestName` (`awr_quest_custom_loc.txt`).
- Vars on Aurora: `awr_quest_step` (event number of the next stop), `awr_quest_target` (county). Speakers: Nikolaos / Rodelinda / Shabbetai / Farrukhzad / Vardan / Peire if in camp, else Leon, else Irene (`awr_quest_speaker_either_effect` tries two followers first).
- Generic visions skip Jerusalem, Sinai and Alexandria.

## Followers do not die in battle (since 2026-12-07)
Decision of the user (playtest: Leon died in the first hunt war). `awr_follower_protected_trigger` (`awr_follower_triggers.txt`):
a follower (flags `awr_follower_*`, `awr_steppe_rider`) in the court of the owner of Aurora's story, while the story is in chapter 1–5
(chapter V ends with "Become the Greatest of All Khans").
- `common/combat_phase_events/zz_awr_combat_phase_events.txt`: copies of vanilla `knight_killed` and `commander_killed`, `is_valid` blocks them.
- `common/scripted_effects/zz_awr_health_effects.txt`: copy of vanilla `increase_wounds_effect`; the third wound does not kill them
  (battle, hunt, duel – every caller of this effect).
- Still possible: wounds, maimed, incapable, capture; a berserker's kill (`knight_berserker_attack`, `knight_become_berserker`), single combat,
  murder, old age and illness.
- Overrides of vanilla objects: merge again after vanilla updates.

## Travel events wait for the end of a journey; travel planner (since 2026-12-07)
- "An Empty Purse" (`awr_road.10`, via hidden `.13`), "The Road South" (`.11`) and "Reading the Light" (`awr_quest.2`, via hidden `.14`)
  do not fire while the camp travels: `awr_travel_event_effect` sets a flag (`awr_pending_road_10`, `_road_11`, `awr_pending_quest_2`);
  the event fires one day after the arrival (`awr_aurora_arrival_effect`) or, after a cancelled journey, at the next 2-day pulse.
- Departures of the chase (`awr_quest_travel_effect`) open the travel planner for players, as the guided first journey does:
  route, caravan master, travel options. The route starts straight; sights are added by hand (#50).
- Test 2026-12-07: a loop (`every_in_list`) inside `start_travel_plan` does not work. error.log: "Failed to read 'every_in_list'
  for 'start_travel_plan'"; the rest of the block is then read as unknown effects. More than one `destination` line works (vanilla).

## Small camp, small appetite (Issue #51, since 2026-12-09)

Fewer people use fewer provisions. Aurora gets one character modifier with `provisions_use_mult`, by the number of people
in her camp (`awr_camp_size_value`: she herself, her courtiers and guests). Start values: up to 4 people −50 %
(`awr_camp_size_1_modifier`, "Few Mouths to Feed"), 5–8 −35 % (`_2`, "A Small Camp"), 9–12 −20 % (`_3`, "A Modest Camp"),
13–16 −10 % (`_4`, "A Growing Camp"), more: none. Without a camp (for example landed): none. All chapters.
- Script: `awr_camp_size_update_effect` (`common/scripted_effects/awr_camp_size_effects.txt`), modifiers in
  `common/modifiers/awr_camp_size_modifiers.txt`.
- Recount (`common/on_action/awr_camp_size_on_actions.txt`): at travel start, in each province of a journey, and one day
  after a courtier or guest joins or leaves (hidden event `awr_camp_size.1`). A death in the camp is counted at the next journey.
- Not tested in game yet.

## Work where you are (Issue #52, since 2026-12-09)

The general version of the work phase in Constantinople, at any stop after chapter I (flag `awr_aurora_escaped`).
- Offer: when the camp arrives at a destination (`on_travel_plan_arrival`, also a stop inside a journey) with less than
  500 provisions or less than 25 gold (`awr_work_provisions_low_value`, `awr_work_gold_low_value`), **Lean Days**
  (`awr_work.1`) comes 3 days later, only if the camp has not moved on (so a station of the chase fires first).
  Not during the Constantinople phase (`awr_byz_work`), not during a contract, not within 90 days after "We press on"
  (`awr_work_declined`).
- Vanilla `ep3_laamps_provisions.1080` ("zero provisions"): option **b** (take a break, land only) aborts the journey;
  `on_travel_plan_abort` with the plan variable `1080_no_provisions_stop` or empty provisions → `awr_work.1` the next day,
  also within the 90 days. Option **c** (at sea, to the nearest coast) ends in an arrival → the normal check.
  No override of the vanilla event.
- "We stay and earn our bread": flag `awr_work`, variables `awr_work_days`, `awr_work_province`. Quick contracts within
  300 px of the camp (`awr_work_spawn_contracts_effect`, same types and employers as Constantinople, at most every 60 days).
  Hidden check every 15 days (`awr_work.2`): the work place follows the camp when it is not travelling and has no contract;
  100 gold and 2500 provisions or half a year (180 days), no contract, not travelling → **Back on the Road** (`awr_work.3`):
  go (on to the next station of the chase if one is set and the camp is not there) or "A little longer" (6 more months).
  If the camp travels without a contract, the work ends silently (and no offer for 90 days).
- "We press on with what we have": no offer for 90 days; after the 1080 abort the camp travels on to the next station
  (`var:awr_quest_target`), if there is one.
- Values: `common/script_values/awr_work_values.txt` (numbers also in `awr_work_l_*.yml`). Not tested in game yet.
