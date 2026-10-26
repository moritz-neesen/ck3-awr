# Aurora – revised start and chapter I (built 2026-10-25, not tested in game)

Plan and decisions: Claude doc "Aurora – Revised Chapter I". This file lists what is built and where.

## 1. The fall of Naples (`events/awr_naples_events.txt`, `common/scripted_effects/awr_naples_effects.txt`)
| Event | Who | Content |
|---|---|---|
| `awr_naples.1` The Oath | Sergios (player or AI), game start | creates Father Nikolaos (`global_var:awr_nikolaos`); Naples becomes a tributary of the Pope (`start_tributary`, `tributary_settled`) |
| `.2` Bedridden | Sergios, 8–12 days later | trait `incapable`; text in Aurora's voice |
| `.3` The Legate | Sergios, 6–10 days later | creates the legate Ottaviano (`global_var:awr_papal_legate`), regent via diarchy |
| `.4` The Deathbed | Sergios, 20–28 days later | Sergios dies; the player becomes Aurora (heir) |
| `.11` (hidden) | Aurora, 1 day later | the legate stays regent of the child heir |
| `.5` The Takeover | Aurora, 4–6 days later | Naples to the legate (vassal of the Pope); courtiers to the legate, Nikolaos to the Pope's court, only Irene stays; camp + pressed claim + story |
| `.6` The Flight | Aurora, 1 day later | 75 gold, Irene guardian, Hunted starts, travel pulse `awr_aurora.1` starts |

If Sergios dies before `.4`, `on_death` (`awr_naples_sergios_died`) starts `.11` and `.5` anyway.
Characters: `awr_irene` (history, in Sergios' court), Sergios without trait `ill` (health 6).

## 2. Hunted (`common/scripted_effects/awr_hunted_effects.txt`, `events/awr_hunted_events.txt`)
- Monthly (story effect group, chapter I): tier by `squared_distance` from Rome: < 160000 strong, < 810000 medium, < 1690000 weak, else none.
- Modifiers `awr_hunted_strong/medium/weak_modifier`: contract success −20/−10/−5, contract phase +15/+10/+5 days.
- Strong tier: rulers with opinion of the Pope ≥ 20 offer no contracts (`zz_awr_laamp_triggers.txt`).
- Event chance per month: strong 8 %, medium 4 %, weak 2 %; 120-day cooldown; each of the 8 events once.
- `awr_hunted.8` (rumour of her death): tier −1 for a year. Hunted ends with chapter I (`awr_hunted_end_effect`).

## 3. Followers (`awr_follower_triggers.txt`, `awr_follower_effects.txt`, `events/awr_follower_events.txt`)
| Key | Event | Where | Position (appointed when possible) |
|---|---|---|---|
| soldier | `awr_follower.1` Leon | castle in k_sicily (settlement visit) | Second; guardian |
| caravan | `.2` Shabbetai | any holding in d_apulia | Caravan Master |
| merchant | `.3` Farrukhzad | Silk Road POI or city in k_persia / k_khorasan | Quartermaster |
| scholar | `.4` Rodelinda | c_byzantion (POI or settlement) | Personal Physician |
| chaplain | `.5` Nikolaos (same character if alive) | holy site or temple in k_jerusalem | Camp Priest |
| smuggler | `.6` Dobroslav | coastal city in k_croatia, 50 % | Head Porter |
| bard | `.7` Peire | capital-POI castle in k_france / k_aquitaine / k_burgundy | Master Bard |
| huntsman | `.8` Botond | forest/taiga holding in k_hungary, 50 % | Huntsman |
| rider | `awr_steppe.1` | first nomad county | Head Groom |

Flags on Aurora: `awr_follower_<key>_joined`; story counter `awr_followers` (0–9).
Hooks: settlement visit (`zz_awr_laamp_decisions.txt`), first POI visit (`zz_awr_visiting_poi_effect.txt`).

## 4. Gifts until 16 (`common/scripted_effects/awr_aurora_travel_effects.txt`)
Active while the follower holds his position and Aurora is under 16 (`awr_follower_perks_active_trigger`).
- Travel pulse `awr_aurora.1` every 2 days (vanilla movement effects run only for adult rulers): new province → `awr_aurora_province_effect` (Far and Wide, High-stakes Bartering, Steppe Rider XP, Huntsman chance, Just One More Hill, signs).
- Arrival (`on_travel_plan_arrival`): Finally There; Storyteller = prestige equal to provinces of the journey (max 40).
- First POI visit: See How It's Done, Visiting Churches, Destination (+50 prestige), Journey, Worldly Knowledge (capitals and grand cities: each follower +1 random skill), vision.
- Been There, Done That: flag `awr_perk_been_there` + overridden vanilla values (`zz_awr_poi_values.txt`).

## 5. Visions and signs (`events/awr_vision_events.txt`)
- `awr_vision.1`: first visit of any Christian holy site except Rome, chapter I. Texts for Jerusalem, Constantinople, Santiago, three general ones.
- `awr_vision.2`: 2 % per new province in chapter I, 180-day cooldown, points to a missing follower.

## 6. Chapter I goal
`awr_aurora_chapter_1_goal_trigger` = 50 POI points (`awr_aurora_poi_goal_trigger`) and all nine followers (`awr_aurora_followers_goal_trigger`). Story window: counter "Followers in Your Camp", goal line `AwrAuroraFollowersLine`.

## 7. Removed
`awr_start.1/.2/.3/.20`, `awr_start_effects.txt` (legacy flow), `awr_follower.90`, fixed follower order and 90-day pause.

## 8. Tests
1. New game as Sergios: `.1` → `.6` without game over; after `.6` the camp holds only Irene; the legate holds Naples as the Pope's vassal.
2. Contracts near Rome vs. Constantinople (Hunted strong vs. weak).
3. Each follower in his region (console `trigger_event awr_follower.N` for text checks).
4. Gifts: gold/piety/prestige at POIs with and without the follower in position; Head Porter needs a Baggage Train.
5. Jerusalem: vision; chapter I completes with 9 followers and 50 points; Hunted modifier disappears.

## Guided first journey (awr_road)

After The Flight the camp travels by itself (`events/awr_road_events.txt`, `common/scripted_effects/awr_road_effects.txt`):

1. Naples → Benevento (papal city). On arrival: **A Close Call** (`awr_road.1`).
   - South: "As far from Rome as the roads go" → castle on Sicily (d_sicily, fallback c_messina).
   - North: "We do what they least expect" → castle in Lombardy (d_lombardia, fallback c_pavia).
2. On arrival at the castle: Old Soldier Leon (`awr_follower.1`), on both routes.
3. 2–4 days later: **The Next Harbour** (`awr_road.3`), Leon suggests the nearest coastal city in Italy → travel.
4. On arrival: Caravan Master Shabbetai (`awr_follower.2`), camp rests 3 days; 4–7 days later **Contacts in Dalmatia** (`awr_follower.20`, max. 3 asks).
5. Ship to a coastal city in Ragusa/Croatia. On arrival: Dobroslav (`awr_follower.6`, certain; 50 gold bribe). His gift works only after **Tales by the Fire** (`awr_follower.22`, 60–120 days).
6. 3–5 days later: **Beyond the Pope's Reach** (`awr_road.6`; Dobroslav, or Irene if he did not come) → travel to Constantinople.
7. On arrival: **The Great Church** (`awr_road.7`): prayer in the Hagia Sophia, first vision, Chapter I ends, Hunted ends.
   Fallback: the travel pulse fires `awr_road.7` whenever she is in Constantinople during Chapter I.

Flag `awr_road_guided` on Aurora while the chain runs. If the player cancels a travel or declines, the chain ends; Leon and Shabbetai still wait anywhere in Italy.


## Chapters (since 2026-10-26)

1 On the Run (goal: flag `awr_aurora_escaped`, set in `awr_road.7`) · 2 Wandering the World (50 POI points + 9 followers) ·
3 An Army to My Name · 4 The Throne of Grass · 5 Now they bow to me · 6 Finale Pax Mundi.
Hunted runs only in Chapter I. Visions (except Constantinople) and signs on the road only in Chapter II.

## Rest

`awr_rest_start_effect = { DAYS = n }` sets flag `awr_resting`. While it is set, `on_travel_plan_start` (`awr_rest_on_action`)
delays every new travel by 3 days and shows a toast. No override. Used after Shabbetai joins (3 days).
