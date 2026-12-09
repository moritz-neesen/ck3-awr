# Fatimid crisis 1066 (Nizar's background)

Status: built on 2026-10-24, not tested in game.
Historical basis: `docs/research_diwan_realms.md`; "Mustansirite Hardship" (al-Shidda, 1065–1072), Nasir al-Dawla ibn Hamdan.

## Files
| File | Content |
|---|---|
| `common/scripted_effects/awr_fatimid_effects.txt` | `awr_fatimid_crisis_setup_effect` (called in `awr_on_game_start_after_lobby`) |
| `events/awr_fatimid_events.txt` | namespace `awr_fatimid`, events .1–.4, .10–.12 |
| `history/characters/awr_characters.txt` | `awr_nasir_al_dawla` (al-Husayn, house_hamdan, imami, martial 14, maimed) |
| `common/nicknames/awr_nicknames.txt` | `nick_awr_nasir_al_dawla` |
| `common/situation/situations/awr_famine.txt` | disaster "Die große Not" (situation) |
| `common/great_projects/types/awr_famine_projects.txt` | great project "Linderung der Not" |
| `common/scripted_effects/awr_famine_effects.txt`, `common/scripted_triggers/awr_famine_triggers.txt` | start, project planning, recovery check |
| `localization/*/awr_fatimid_l_*.yml` | texts DE/EN |

## Sequence
1. **Game start (after lobby), Caliph al-Mustansir (3096):** no debt (vanilla removes 1000 gold in 1060), treasury set to exactly 300 (means to dampen the famine),
   disaster "Die große Not" (`awr_famine`, see below),
   designated heir cleared. (No epidemic: removed after tests, too destructive.)
   Nasir al-Dawla: courtier of the Caliph, noble family title (duchy rank, `create_noble_family_effect`), marshal.
2. **When the Caliph's treasury is empty** (famine events, see below; 5–15 days later), **`awr_fatimid.1` (hidden):** Nasir starts a war with the AWR CB `awr_turkish_revolt_war` (`common/casus_belli_types/awr_wars.txt`;
   like vanilla `fp3_zanj_rebellion_war`, but white peace is possible – the vanilla CB forbids it; target title `d_cairo`) and gets 3000 men for this war only: 1500 horse archers,
   500 armored horsemen, 1000 mubarizun, 50 trebuchets (5 stacks), directly in Cairo (`c_cairo`). Nizar gets `.10`.
3. **`awr_fatimid.2` every 3 days (hidden, max. 3 years):** if Nasir controls Cairo (`county_controller`) or has
   war score ≥ 40 → `.3` for the Caliph.
4. **`awr_fatimid.3` (Caliph, one option):** white peace, always −200 gold (to Nasir)
   and −200 treasury, also into debt, prestige loss. Nizar gets `.11`.
   One day later, **`.5`** (hidden, after the war has ended – a diarch at war with his liege is invalid):
   entrenched regency (`regency`) with Nasir as diarch, swing 90 (fixed, see docs/plan_nizar_chapter2.md) (from 80 he cannot be removed, from 95 he may try to
   overthrow the Caliph, `regents_can_try_to_overthrow_present_lieges`). Not a vizierate: viziers may hold at most a
   barony, Nasir holds a duchy-rank noble family title. An existing diarchy is converted (`set_diarchy_type`), not ended.
   Only then Rasad goes to the court of Baghdad (leaving earlier makes her an invalid diarch → vanilla regent succession).
   Nasir keeps his Turkish Guard (men-at-arms since game start); only the extra war army (1000) disbands.
   The regency setup is the scripted effect `awr_nasir_make_regent_effect` (sets `global_var:awr_nasir_regent`).
6. **Change of Caliph (inheritance, war, Nizar):** `on_title_gain` for `k_egypt` → one day later `awr_fatimid.6`
   ("The Regent Remains", new Caliph): Nasir becomes his courtier and entrenched regent again (power 100), as long as
   he lives and is free. Nizar's chapter II needs his death and no regency.
5. **3–5 weeks later, `awr_fatimid.4` (Caliph, one option):** `set_designated_heir` al-Majid (3098). Nizar gets `.12`
   (stress, −30 opinion of al-Majid).

## Nasir's Turkish Guard (since 2026-10-25)
- Game start (`awr_nasir_create_guard_effect`): 4 regiments `awr_turkish_guard` (own MAA type, horse archer values,
  no cost, not recruitable) × 5 stacks = 2000, plus 5 stacks of trebuchets; modifier "Master of the Turks" (+10 gold/month).
- Protection tiers `awr_guard_protection_1..4_modifier` by number of Guard regiments.
- First revolt: he raises the Guard himself; the war-bound spawned army is only 1000 (500 horse archers, 500 mubarizun).
- As regent: power fixed at 90 (`awr_nasir_regency_clamp_effect`, called from the zz copy of
  `update_diarchy_swing_with_perspective_effect` and quarterly); modifier "Entrenched Regent".

## Test (console)
- `run awr_fatimid_revolt.txt` – start the revolt now; `run awr_fatimid_vizier.txt` – event .3; `run awr_fatimid_heir.txt` – event .4.
- Check: Nasir exists in Cairo with title "Nasir al-Daula", noble family, marshal; no war errors in `error.log`;
  army of 3000 and 50 trebuchets in Cairo; regent (power 90) one day after .3; al-Majid designated after .4; Caliph's gold ≥ 0.
- Open points: can a landless noble family head be marshal? Does `start_war` work for him (he is a landless ruler)?

### Tests from the Diwan Caliphate research (#9, for #22)
Background: `docs/research_caliphate.md`, sections 3 and 6.
1. Both situation windows (famine `awr_famine` and the Caliphate) open without errors in `error.log`.
2. The revolt war (`awr_turkish_revolt_war`) does not call Caliphate defenders (the Caliph is Ascending, not Nominal).
3. The Caliph's gold stays at 0 or more (robes of honour cost gold, investiture gifts add gold).
4. The Caliph's treasury after the regency starts: does AI Nasir use Syphon Treasury (Diwan pays it from the treasury)?
5. Heir petition (`iqta_heir_petition_yearly`): does not change the heir set by `awr_fatimid.4` (no consort expected).

## Test log
- 2026-10-24, test 1: Cairo occupied, `.3` fired, but `end_war = white_peace` failed (Zanj CB forbids white peace) and `set_diarch`
  failed (diarch still at war). Fixed with own CB and `.5`. Also: no flavorization for Nasir's landless noble family title
  (`x_nf_…`) → `common/flavorization/awr_flavorization.txt`.
- 2026-10-24, test 2: `set_diarch` still invalid – Nasir's noble family title is duchy rank, viziers may hold at most a barony.
  `end_diarchy` started the vanilla succession (Nizar regent, then an AI vizier). Fixed: no noble family title, temporary
  revolt title instead, `set_diarchy_type = vizierate` on an existing diarchy instead of ending it.
- 2026-10-24, decision: noble family title kept, Nasir becomes entrenched regent instead of vizier (event texts keep the
  historical word "Wesir").
- 2026-10-24, test 3: no script errors, but Rasad's exile in `.3` (before `.5`) invalidated her as diarch → vanilla regent
  succession (Nizar). Fixed: exile moved to `.5`, after `set_diarch`.
- 2026-10-24, test 3: title name of Nasir's family title still missing. Diwan's duchy entries check the holder's own government
  (`ignore_top_liege_government`). Fixed: `change_government = iqta_government` for Nasir after the family title, plus
  fallback entries (priority 1, `special_title = noble_family`) in `common/flavorization/awr_flavorization.txt`.
- 2026-10-24, test 4: still no title name. The family title is Nasir's only (primary) title, and Diwan names realms after the
  dynasty (`dynasty_named_realms`) – that needs a tier name for a landless family title, which no entry gives; fallback
  entries did not help (removed). Fixed: `set_can_be_named_after_dynasty = no` on his family title (as vanilla does for
  the Zanj title), so the title's own name "Hamdanid Family" is used.
- 2026-10-24: epidemic removed (too destructive, even at minor).
- 2026-10-24: Caliph started with −200 treasury (vanilla debt entry of 1060 apparently hits the Diwan treasury). Fixed: like the gold,
  a negative treasury is raised to 0; a treasury above 50 is lowered to 50.

## Disaster "Die große Not" (`awr_famine`)
Own situation, built like vanilla `natural_disaster_flood` (`tgp_natural_disaster.txt`, no DLC check in the files).
- Start at game start (`awr_famine_start_effect`), directly in phase **impact** (famine).
  Famine: about every two months an event for the Caliph (`events/awr_famine_events.txt`, .1–.3): −2 development in a
  county of the area and 40 % chance of "Malnourished" (`malnourished_modifier`, −0.5 health, 5 years) for a courtier of its
  holder; option a (AI always) pays up to 50 treasury: −1 development, 15 %. When the treasury is empty, the unpaid troops
  revolt (`awr_famine_trigger_revolt_effect`). The famine changes to **recovery** with Nasir's regency (`awr_fatimid.5`), or
  after 2 years at most (then the revolt is triggered as fallback).
  Own window `gui/window_awr_famine.gui`: a copy of the vanilla disaster window (`window_tgp_natural_disaster`) with own
  phase keys `awr_famine_warning` (unused) / `awr_famine_impact` / `awr_famine_recovery` (names "Niedriger Nil" /
  "Hungersnot" / "Linderung" instead of the shared vanilla "Impact"), own effect and recommendation texts, modifiers
  also visible in the famine phase. Shows severity (`var:severity` = 2) and fatalities (`var:fatalities` = 0).
  Not unique (`is_unique = no`: a unique situation cannot set its centre); access via `global_var:awr_famine_situation`.
  After game updates, compare the window with the vanilla file.
  Area: all de jure counties of `k_egypt`, plus Nizar's realm (so that he sees the disaster: the vanilla window shows
  only participants); centre Cairo. Map effect "drought". Participant groups: `affected_ruler` (the Caliph),
  `concerned` (vassals without a county in `k_egypt`, e.g. Nizar: no modifiers, no events), `affected_vassal`.
  Famine events only pick counties de jure in `k_egypt`.
- No random impact events, no death rolls. While active (both phases):
  independent rulers in the area (the Caliph): −25 % income, −25 % levies, −10 vassal opinion, −25 % control growth;
  all participants' domain counties: −20 % tax, −25 % development growth, −10 county opinion.
- End: great project complete, or after **6 years** (variable `awr_famine_timer`, checked monthly in recovery).
- Great project **"Linderung der Not"** (`great_project_awr_famine`), planned for the Caliph in Cairo on joining.
  Contributions from the recovery phase on, by the owner and his vassals (e.g. Nizar):
  | Contribution | Required | Cost (gold, or treasury if the contributor has one) |
  |---|---|---|
  | Seize hoarded grain from merchants (key `granaries`) | yes | 250 |
  | Repair dykes and canals | yes | 250 |
  | Buy grain from Byzantium | yes | 200 |
  | Soup kitchens in Cairo | yes | 200 |
  Rewards (vanilla effects): owner legitimacy; governors influence and governance (+ more for optional ones);
  others prestige and piety. When all four (900 in total) are funded, construction takes 90 days; then the disaster ends
  and the owner gains medium legitimacy.

- `run awr_famine_start.txt` – start the disaster (if none is running); `run awr_famine_end.txt` – end it.
- `run awr_famine_event.txt` – famine event for the Caliph now; `run awr_famine_broke.txt` – empty his treasury (revolt follows within a month).
