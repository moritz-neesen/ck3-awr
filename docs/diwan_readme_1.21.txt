DIWAN: REALMS OF GOVERNORS AND CLANS (Crusader Kings III 1.21) - internal government key iqta_government
========================================================================================================

IQTA, AN ADMINISTRATIVE GOVERNMENT BESIDE VANILLA CLAN
- common/governments/iqta_government_types.txt: iqta_government, an administrative government (governors, appointment,
  influence, noble families, estates, treasury, title men-at-arms) with clan character (house unity, Vizier, clan unity
  succession for the ruler; flags government_is_clan + government_is_iqta). Own icon and colour. No State Faith.
  Registered in common/defines/iqta_defines.txt (GOVERNMENT_TYPES). Vanilla Clan is untouched.
- How a realm becomes Iqta:
    * an independent Muslim / Arabic, Iranian, Turkic Clan realm of kingdom rank and up turns Iqta on its own (at game
      start, even at war; then checked quarterly, not while at war), exactly as if it had taken vanilla "Adopt Administrative
      Government" (convert_to_administrative_from_feudalism_effect); the decision is hidden for it
    * a vassal of an Iqta ruler who adopts administration, or is asked to (Demand Administrative Government), gets Iqta
      (vanilla change_to_administrative_effect is not overridden: whoever it makes Administrative under a Diwan liege,
      or as an independent Clan kingdom of those cultures, is moved to the Diwan right after - iqta_administrative_realm_to_diwan_effect
      for a whole converting realm, and the on_government_change hook iqta_administrative_becomes_diwan for single cases)
    * a Diwan realm stays a Diwan when it changes hands: a new ruler from outside (a claimant, a usurping regent, a
      courtier) whom the game makes vanilla Administrative takes the Diwan (iqta_diwan_realm_keep, on title gain and
      quarterly; the primary title carries the variable iqta_diwan_realm, or the realm still has Diwan vassals)
- Vassals follow by the vanilla rules (ep3_vassal_will_become_admin and their opinion): de jure, same-faith, willing
  Clan/feudal vassals become governors; the others keep their government.
- An Iqta ruler who falls below kingdom rank becomes Clan again (vanilla admin_change_government_effect).
- Diwan council: an independent Diwan ruler of empire rank (iqta_diwan_council_trigger) has his own council, on the
  pattern of the Celestial ministry; kings and vassals keep the vanilla council. Every task sits on one seat of its own
  skill, and every seat has a default task (* default):
    Chancery (Chancellor): Foreign Affairs*, Domestic Affairs, Integrate Title
    Treasury (Steward): Collect Taxes*, Promote Culture, Accept Culture, Convince De Jure Territory
    Military Affairs (Marshal): Organize Levies*, Train Commanders, Lead Troops
    Postal Service (Spymaster): Disrupt Schemes*, Support Schemes, Find Secrets
    Court Chaplain (vanilla names): Religious Relations*, Conversion, Explore Cultures
    Public Security: Manage Royal Guards*, Increase Control (both from the Marshal)
    Judiciary: Justify Rule*, Fabricate Claim (from the Chaplain)
    Audit & Inspection: Manage Talent*, Bestow Royal Favor (from the Chancellor)
    Royal Domains: Support Great Projects*, Develop County (from the Steward)
  All seats are open in the Diwan council. Vanilla tasks are never locked; the Celestial Lead Troops and Explore Cultures
  are locked behind Diwan Authority (Delegated, Established), shown faded.
  The vanilla seats are renamed for him (common/council_positions/zzz_iqta_overrides.txt); the four new seats are in
  common/council_positions/iqta_dawawin_positions.txt; tasks in common/council_tasks/iqta_dawawin_tasks.txt and
  zzz_iqta_overrides.txt. Window: fixed Islamic court backgrounds per seat (only the Chaplain's follows his faith); a 2x5 grid with the Confidant, "Core Ministries" and "Specialized Departments".
- Indian Diwan council: a Muslim Diwan ruler of Indo-Aryan or Dravidian heritage (iqta_indian_diwan_council_trigger)
  names his seats after the Delhi Sultanate offices: Wazir, Dabir-i-Mumalik, Mushrif-i-Mumalik, Mustaufi-i-Mumalik,
  Ariz-i-Mumalik, Barid-i-Mumalik, Kotwal, Qazi-ul-Quzat, Wakil-i-Dar (<seat>_indian keys).
- Grand Vizier: a seat of its own on top of the Diwan council (iqta_grand_vizier, common/council_positions/
  iqta_dawawin_positions.txt); the vanilla Vizier seat is off in the Diwan council and otherwise untouched. Only the
  Vizierate diarch holds it and he cannot be changed; the spouse stays Confidant beside him (councillor_spouse_valid_position,
  common/scripted_triggers/zzz_iqta_overrides.txt). Default: Assist Ruler (iqta_task_gv_assist_ruler, a copy of vanilla
  task_vizier_default with its own icon; he gains 1 Scales of Power swing a month, up to 80). His tasks (iqta_dawawin_tasks.txt),
  unlocked by his Scales of Power swing (shown faded until then): Supervise Court Positions (always; +aptitude, as the
  Seneschal's Improve Court), Supervise Tax Collectors (20; +aptitude), Supervise Governors (40; +Governor Efficiency),
  Supervise the Council (60; +2 seat skill). Each month a chance that one official raises a skill up to the Grand Vizier's
  own, as the Court Tutor's Improve Others. Overrides: general_aptitude_bonus, tax_collector_aptitude_score
  (common/script_values/zzz_iqta_overrides.txt); Supervise Governors gives the ruler Realm Governor Efficiency (1.21
  calculates governor efficiency in code). The Vizierate also lets the ruler Cede Authority
  (common/diarchies/diarchy_types/zzz_iqta_overrides.txt). No new Notables.
- Wars by Diwan Authority (common/casus_belli_types/zzz_iqta_overrides.txt, iqta_da_* triggers), independent empire
  rulers only (Diwan kings keep the Clan wars and get no Expansion; Diwan governors always wage the administrative wars and
  never the Clan ones; Clan vassals keep their own): an empire-level Diwan ruler wages Clan Invasion only at Autonomous Emirs, Duchy Conquest below Established
  Administration, County Conquest below Centralized Governance; Expansion from Delegated Authority, Naval Expansion from
  Established Administration. Listed in the Diwan Authority law tooltips (empires only, IqtaDcLaw).
  Seize Peripheral Duchy (admin_barbarian_conquest_cb) targets a Diwan realm only when it is an empire.
- Notables of the Diwan: vanilla Powerful Vassals are 5 at empire rank for every government, so an empire-level Diwan
  ruler also has Notables, the next strongest vassals (vanilla Powerful Vassal rank, with its rubber banding), one per
  Diwan seat beyond the vanilla five (4): -40 opinion of the liege without a council position,
  as a Powerful Vassal (government opinion_of_liege), a marker modifier, the Powerful Vassal fist on his portrait (gui/00_iqta_portraits.gui), the
  vanilla-style "expects a Council Position" alert (common/important_actions/iqta_important_actions.txt), and a message
  to the player when one is named
  (common/scripted_effects/iqta_council_effects.txt, iqta_diwan_notables quarterly). The Diwan Authority law tooltips
  list the Celestial tasks each level unlocks.
- Estate memory: a Diwan character's estate buildings are recorded quarterly and on losing a title
  (common/scripted_effects/iqta_estate_memory_effects.txt); if he becomes Clan the record is kept (and passes to his
  heir), and when he or the heir is Diwan again the new estate is rebuilt as it was (finished vanilla buildings only).
- The vanilla decision to leave administration (Adopt Clan Ways / Feudalism) is hidden for Diwan rulers and governors
  (06_ep3_admin_decisions.txt); governors use Establish Hereditary Rule instead.

GOVERNORS AND CLAN HOUSES
- Governors use the Diwan provinces (group iqta_admin_vassal, common/subject_contracts/contracts/iqta_themes.txt and
  groups/iqta_contract_groups.txt), copies of the vanilla administrations with the same flags, rethemed with game art
  (gfx/interface/icons/iqta_province_types; big buttons cut from vanilla illustrations, small text icons for
  Military, Frontier, Naval and Metropolitan from the author's own art):
    Balanced, Metropolitan (Civilian: tax +10%, vanilla +50%), Military (levies +70%, vanilla +75%), Frontier, Naval,
    Princely (vanilla Imperial, renamed; same rules: the liege must hold an empire title, one among his vassals)
  Base governor contribution 60% tax / 30% levies (vanilla Administrative 75% / 30%).
- Diwan has the vanilla Clan tax jurisdictions (tax_slot_type = clan_tax_slot) for Clan vassals and governors alike; the
  decree stacks on the province, and any province may take any decree (vanilla rules only)
  (the eight decrees are overridden one by one in common/tax_slots/obligations/zzz_iqta_overrides.txt: a flag and a
  display hook each; values and rules are vanilla):
  Tax share of a governor's income: Muqata/Maguh 48-66%, Basic 60-78%, Zakat up to 90% (Metropolitan/Princely); he always keeps 10%.
- GUI type hbox_vassal_contract_button (gui/00_iqta_types.gui): the Modify Administration button also shows for Diwan governors.
- GUI type vbox_contract_result_info (gui/00_iqta_types.gui): the Diwan contract shows the subject's administration, tax
  jurisdiction decree, collector and combined tax and levies, with a Change button for his tax jurisdiction; it also
  shows the Tax he pays.
- GUI type domicile_location_icon (gui/00_iqta_types.gui): a Diwan family's estate has its own map icon.
- GUI type bottom_left_button_row (gui/00_iqta_types.gui): the estate button shows a Diwan estate icon.
- clan_tax_slot (common/tax_slots/types/zzz_iqta_overrides.txt): hooks that record each taxpayer's collector and decree for that display.
- Clan vassals keep their lands and government under an Iqta ruler. Clan and Feudal vassals pay the vanilla
  Administrative tax and levy penalty (-50%), eased by Diwan Authority: none at Autonomous Emirs, -17% at Delegated
  Authority, -33% at Established Administration, the full -50% at Centralized Governance.
- Factions: Clan vassals of an Iqta ruler may create and join dissolution factions (vanilla bars them against any
  administrative ruler; common/factions/00_nation_fracturing_faction.txt). Governors keep the vanilla Byzantine rules.
- Hereditary rule, a copy of Ritsuryo / Soryo (All Under Heaven):
    * Establish Hereditary Rule (decision, common/decisions/iqta_decisions.txt, as "Establish House Fief"): the governor
      becomes Clan (losing his estate and noble family), and so do the Diwan governors below him. Costs 500 + 250 x domain prestige and 50 x domain gold; his estate must stand in his own lands; no
      descendant of his may serve as a governor; not under the highest Diwan Authority (level 3). Without permission it is a crime
      against his liege and, as in Japan, the top ruler (each: -25 opinion with imprisonment and banishment reasons).
      AI: a mirror of Japan's House Fief AI (checked every 6 months, by county, duchy and kingdom governors alike; estate moved for it; era clock -150 before 900,
      -75 until 950, +75 from 1050, +150 from 1150; distance, men-at-arms, gold, military power, Clan allies and
      neighbours, military/frontier administration push; opinion of liege, house head and bloc hold back).
    * Permission is asked through the vanilla Petition Liege (royal court visit), as the Japanese House Fief petition:
      "Hereditary Rule Permission" (common/decisions/30_activity_decisions.txt and
      events/activities/petition_liege_activity/petition_liege_events.txt, vanilla copies; it is the house_fief
      petition). Granted, it lasts ten years: establishing is no crime and his titles cannot be revoked while it lasts
      (petition_liege_house_fief_allowed_flag, 00_revoke_title_interaction.txt). As Ritsuryo, the ruler is less willing
      when the petitioner is stronger.
- Grant Hereditary Rule (common/character_interactions/iqta_interactions.txt, after Grant Independence): the Diwan top
  ruler (not a vassal king) lets one of his governors become Clan with his permission (no crime).
  Auto-accepted, +30 opinion and the ruler gains a favour hook on him, 10-year truce both ways (keeps him out of factions against you),
  he cannot be asked back into the Diwan while the permission lasts, house unity gain if of the ruler's house (loss if not), never used by the AI; the governor's Diwan governors below him become Clan too.
- Puppet action (common/puppets): a puppeteer can have his puppet Diwan ruler Grant Hereditary Rule (5-year cooldown).
- Demand Administrative Government on a Clan house works as in Japan. Accepting the demand only opens talks: the house's
  letter follows (iqta_enforce.0002, a copy of vanilla ep3_interactions_events.0005: accept / favour / gold / refuse), and if it
  asks a favour or gold the ruler must agree in a second letter (iqta_enforce.0003, a copy of ep3_interactions_events.0001;
  vanilla ep3_interactions_events.0002 for gold). War (iqta_demand_iqta_cb, "Enforce the Diwan", a copy of
  japan_demand_administrative_cb) comes when the house turns the demand down outright, or when the ruler refuses the favour it asks: victory confiscates the house's lands to the ruler; defeat costs the ruler
  prestige and, if he waged it himself, one level of Diwan Authority (or his titles at the lowest).
  Fellow Clan houses of the ruler may stand with the refusing house (iqta_enforce_rally_clans_effect, after the vanilla
  call of a vassal who refused imprisonment): AI houses that are friends/lovers of it, or hate the ruler, join at once;
  players get iqta_enforce.0001 ("You will not stand alone!" / "You are the traitor!"). Joiners give the ruler a reason
  to revoke their titles (only the refusing house loses its lands on victory). The AI counts likely joiners before demanding.

DIWAN AUTHORITY (common/law_groups/00_iqta_law_groups.txt, common/laws/iqta_diwan_laws.txt)
- A change of dynasty keeps it: each Diwan's primary title remembers its ruler's level (quarterly, title variable
  iqta_da_level). Whoever takes that title from a living holder and makes it his primary title (a claimant faction, a
  usurper, a conqueror) keeps the level less one, never below 1 (on_title_gain; applied a day later by hidden event
  iqta_authority.0100, or when a Clan usurper's realm turns Diwan); announced by the usual Diwan Authority fallen message. An heir keeps
  his predecessor's level by vanilla law inheritance.
- Every change is announced the same way ("Diwan Authority has risen / fallen" in the message feed). The Diwan's own
  moves send it themselves; any other law change (the Vizier, a lost Liberty demand or civil war, another mod's
  change_realm_law_level or add_realm_law) is caught by the laws' own on_pass / on_after_pass
  (iqta_diwan_authority_law_passed_effect), so no vanilla object needs changing for it.
- Iqta's own authority laws in place of Administrative Authority, with their own names:
    0 Autonomous Emirs, 1 Delegated Authority, 2 Established Administration, 3 Centralized Governance
  A copy of Administrative Authority, except for vassal wars, which follow Japan's Ritsuryo bureaucracy:
    1 - wars between vassals still allowed (Administrative Authority bans them)
    2 - only wars between vassals banned (Administrative Authority bans all vassal wars)
    3 - all vassal wars banned (as Administrative Authority); governors cannot establish hereditary rule
- It cannot be changed by hand: it follows the Diwan's size, the share of the realm's counties held by the ruler
  himself or under his Diwan governors: 25% Delegated Authority, 50% Established Administration, 75% Centralized Governance.
  Checked every quarter for independent Diwan rulers (iqta_diwan_authority_share_check, iqta_diwan_authority_set_effect):
  - it moves one level every 10 years, 5 years when the allowed level is two away, 2.5 years when three away (40 / 20 / 10
    quarters, iqta_diwan_authority_rise_quarters; var iqta_diwan_authority_progress; var iqta_diwan_authority_dir
    1 up / -1 down) towards the level the share allows, up or down; the count resets when the share matches the
    level again or the direction turns. One level at a time. A liberty faction or civil war still lowers it at once.
  - all in the message feed (common/messages/iqta_messages.txt), no event popups: when a rise or fall starts, and the change
    itself with a line of flavour, its own sound (Royal Court grandeur level-up rising, level-down
    falling) and a tooltip listing what has happened. Not when a Diwan is formed. A Diwan court position lost to a fall is announced in the feed.
    The laws panel shows where it is heading.
  At game start Diwan rulers begin at Delegated Authority at most (iqta_diwan_authority_game_start_effect).
  Vassal realms follow their liege's law.
- A divided ruling house loosens the Diwan (events/iqta_inheritance_events.txt, on_title_gain_inheritance): when a Diwan
  ruler dies, his heirs who inherit part of his lands as vassals of the new ruler become Clan houses if the ruling house
  is Antagonistic; if Competitive, each chooses (iqta_inheritance.0002; the AI by the Establish Hereditary Rule weights);
  choosing Clan is then a crime against the new ruler (and the top ruler), as seizing hereditary rule.
  No crime; the new ruler gets a message. Shown on the house unity stages (clan_house_unity in
  common/house_unities/zzz_iqta_overrides.txt, two text-only parameters added).
- A player governor granted hereditary rule through Petition Liege sees it as the story "Permission for Hereditary
  Rule" (10-year countdown, the Establish Hereditary Rule decision), started from petition_liege_0201 in
  common/on_action/iqta_on_actions.txt (appended, not overridden).
- Character memories (common/character_memory_types/iqta_memories.txt, 100 years): established hereditary rule,
  inheritance taken as Clan.
  Check with any_memory = { has_memory_type = <key> }.
- Diwan court positions (common/court_positions/types/iqta_court_positions.txt): the current vanilla Court Poet, Court
  Scholar and Chief Eunuch copied exactly (same aptitude, salary, modifiers, effects, AI), only gated by Diwan Authority;
  kept separate so culture unlocks of the vanilla ones are untouched. Nobody holds a Diwan position and its vanilla twin:
  the Diwan Poet and Scholar are full-time jobs like theirs, and the two eunuch posts exclude each other. Kingdom rank and up:
  Diwan Poet from Delegated Authority, Diwan Scholar from Established Administration, Diwan Eunuch at Centralized Governance.
  When Diwan Authority falls below a position's level its holder is removed at once (iqta_diwan_court_positions_check_effect,
  counted as an invalidation, not a dismissal). Eunuchs are bought through Favor Purchased Outsiders (Eunuchs).
  Each has every task of its vanilla twin: Write Poetry (own copy) and the two chronicler tasks for the Poet, Guard the
  Family for the Scholar, Fuel the Rumour Mill and Ear to the Ground for the Eunuch.
- Military burden by Diwan Authority: the Diwan government carries vanilla Administrative's effects (levies -25%,
  knights -5, men-at-arms upkeep +50%, limit and cap -2, mercenaries +200%, building costs +50%, titles -50%;
  the top liege also men-at-arms upkeep +150% and recruitment +100%). Diwan Authority eases them for every Diwan ruler at
  his realm's level (hidden laws iqta_diwan_rulers_N; the top liege's extra costs iqta_diwan_military_N in
  common/laws/iqta_diwan_hidden_laws.txt): Autonomous Emirs eases all of it (plays like Clan); Delegated Authority two
  thirds (levies +17%, knights +3, upkeep -33%, limit and cap +1, mercenaries -133%, building costs -33%,
  titles +33%; top liege upkeep -100%, recruitment -67%); Established Administration one third (levies +8%, knights +2,
  upkeep -17%, limit and cap +1, mercenaries -67%, building costs -17%, titles +17%; top liege upkeep -50%, recruitment
  -33%); Centralized Governance nothing: exactly vanilla Administrative. No vassal limit bonus. Accolades -1 stays at every
  level (the government's). Clan and Feudal vassals: tax and levies -50% as vanilla Administrative, eased +50/+33/+17%.
- Diwan Authority, as Japan's Ritsuryo bureaucracy: all vassals pay +10% tax and levies at Established Administration and
  +25% at Centralized Governance (vassal_*_contribution_mult 0.1 and 0.15; the law group is cumulative, modifiers stack); at Centralized Governance the ruler
  can also designate his heir. (Seize Autonomy was removed for now; a backup is kept outside the mod.)
- The Diwan Authority panel (Laws tab, gui/00_iqta_types.gui), all vanilla art except the four level pictures:
  header with the Diwan Authority emblem (gfx/interface/icons/laws/iqta_diwan_authority_emblem.dds: the vanilla Scale of
  Power, a crescent and star in place of the crown); the current level's picture and name over its scene; the status
  on the succession banners (Rising, Falling, Stable) with the 10-year countdown; the four levels as medallions over
  their sections of a Diwan-against-Clans bar (war-score bar; 25/50/75% marks; the target level glows green or red),
  with the Diwan, Clan and Other shares (loc keys IQTA_DA_*; script values iqta_diwan_authority_trend,
  iqta_diwan_authority_progress_pct, iqta_clan_county_share_pct).
- The laws screen (GUI type vbox_my_realm_laws_top in gui/00_iqta_types.gui) shows Diwan Authority as information instead of buttons:
  the levels as icons (current one lit; each tooltip says how it is reached), how it shifts, the Diwan's counties and share, and the counties needed for each level
  (law group flag iqta_auto_authority; other governments unchanged).
- The vanilla Liberty Faction works against Diwan rulers as elsewhere: its demand or war, and a lost civil war, lower
  Diwan Authority by one level (change_authority_effect), which then climbs back with the Diwan's size (10 years a
  level). Losing an Enforce the Diwan war costs prestige only.
- Vizier: Adjust Bureaucracy works for Diwan: he may lower Diwan Authority one level at any time (it then climbs back
  with the Diwan's size), and raise it one level only while the Diwan is already large enough for that level and
  working towards it (it skips the rest of the 10-year wait). change_authority_effect does the same for every caller.
- Vizier: Subsidise Authority works for Diwan at any level, but only while the Diwan is already large enough for the
  next level (it skips the rest of the wait).
- Demand Administrative Government costs half from Established Administration up (admin_change_vassal_gov_cheaper), as
  under Japan's Ritsuryo and vanilla Administrative.
- The laws panel backdrop changes with the level: desert settlement, market, Diwan hall, throne room (vanilla art).
- The Province War and Province Border laws are kept as iqta_province_war_law / iqta_province_border_law. The vanilla Provincial
  Laws section only shows under Administrative Authority, so the Laws tab shows them in the vanilla Provincial Laws section (vbox_my_realm_laws_body).
- Cheaper title troops at levels 2-3 (admin_title_troop_command_cost_value in common/script_values/zzz_iqta_overrides.txt).
- No vassal limit bonus (vanilla Administrative gets +100 from the government and +100/+100/+200 from Administrative
  Authority): Diwan has the same vassal limit as Clan (rank only).

FAVOR PURCHASED OUTSIDERS (common/decisions/iqta_outsiders_decisions.txt, events/iqta_outsiders_events.txt)
- A Diwan decision beside the vanilla Favor Skilled Outsiders (untouched, own 25-year cooldown, gold instead of prestige,
  by tier). Kingdom rank and up. Three choices, each open only while one of its cultures holds lands under a foreign
  ruler within diplomatic range (the tooltip shows which origins are open):
    Eunuchs          East African, Bantu, Byzantine heritage         eunuchs (the "black" eunuchs of the Nile, Horn and Zanj
                     (key iqta_po_aghawat)                           coast, the "white" of the Greeks); intrigue, stewardship
    Saqaliba         West, East, South Slavic heritage               officials and guards, some eunuchs; stewardship, prowess
    Mamluk Warriors  Turkic heritage, Georgian, Alan (no Circassian   aged 16-22, the Mamluk trait; martial and prowess
                     culture in the game), Armenian
  As vanilla: two batches (three servants, or two better ones), from the nearest culture of that origin and the next
  nearest (by distance to the buyer's capital);
  +80 opinion and a loyalty hook on the batch taken; the vassal scandal at half vanilla's weight; turning them all
  away returns the gold. All arrive in their buyer's faith.
- Mamluk trait (common/traits/iqta_traits.txt): from vanilla Varangian, Adventurer and Nomadic Philosophy (martial,
  prowess, +10 with fellow Mamluks, influence, men-at-arms upkeep -10% (Seasoned -25%, Amir -50%), no culture dislike, cheaper and easier hybrid
  cultures). A Mamluk ruler can recruit Mamluk Elite (common/men_at_arms_types/iqta_mamluk_maa.txt, a
  variation of Heavy Horse Archers at their cost); his first land comes with one regiment free, his household
  (iqta_mamluk_household, on_title_gain). A Mamluk is more likely to join factions against his liege, as vanilla Disloyal (flag join_factions_more),
  and remembers the master who bought him (var iqta_mamluk_master, weighed by the Mamluk Military Coup).
- Mamluk ranks (the iqta_mamluk trait's XP track, as vanilla Blademaster: name and starred icon follow it,
  gfx/interface/icons/traits/iqta_mamluk_1-3.dds = the trait art + vanilla _stars_1-3):
    Ghulam (0)            the trait as above
    Seasoned Mamluk (40)  +10% prestige, +1 martial, +1 prowess; the Promote Distinguished Mamluk decision (common/decisions/iqta_mamluk_decisions.txt,
                          25-year cooldown, needs a Mamluk Elite regiment): one horseman (one soldier fewer) becomes a Ghulam at his court,
                          +60 opinion, a loyalty hook, his master
    Mamluk Amir (100)     a further +1 martial, +1 prowess, +5% dynasty renown; may lead the Mamluk Military Coup
  XP (common/scripted_effects/iqta_mamluk_effects.txt): yearly (random_yearly_everyone_pulse) his best office -
  regent 6, governor 5, councillor or landed 4, court position 3 - plus 3 for a year commanding an army or riding as a
  knight in a war; each battle won +3 as commander, +1 as knight (on_combat_end_winner), lost +1 as commander. About 7 years to Veteran and 17 to Amir in office and at war.
  The governor appointment bonus grows with rank: +30 / +40 / +50.
- Mamluk Military Coup (common/factions/iqta_factions.txt, after the vanilla Liberty Faction; events/iqta_mamluk_events.txt;
  iqta_mamluk_coup_war in common/casus_belli_types/iqta_wars.txt): led by a Mamluk Amir, joined only by Mamluks who hold
  a title (landed or a family title), against any liege; Diwan Authority plays no part. Its demand: the liege buys them
  off - a strong favour hook for the leader, a favour hook from every member, a 10-year truce, -200 prestige - or
  refuses, and the coup goes to war. Victory: the lead Amir takes every landed title of the liege (vanilla
  setup_claim_cb, as a claimant faction) and decides his fate, execution or the dungeon (iqta_mamluk.0010). Defeat:
  as any lost faction revolt. AI: opinion as the Liberty Faction, plus a liege who is not his master +25 (his master -50),
  a child or incapable liege +25, a Mamluk liege -15, ambitious/arrogant/content/humble.
- Mamluk Succession (common/laws/iqta_mamluk_succession_laws.txt, a title succession law, index 40;
  common/succession_election/iqta_mamluk_elective.txt): an election among Mamluks - adult direct vassals and councillors
  of the ruler with the Mamluk trait (first generation only; their sons are not Mamluks). A designated heir (Designate
  Heir at Centralized Governance) is the only candidate; with no Mamluk to choose, the ruler's close family. Electors:
  the ruler and his adult Mamluk vassals, an Amir's vote double (max 10). AI votes: himself, a brother of the same
  master (+25), rank (Seasoned +40, Amir +80), martial x2, opinion /2, the ruler's pick (+15). Put on the lead Amir's
  primary title when a Mamluk Military Coup wins; a Mamluk ruler of duchy rank and up may also adopt it.
  A primary title under it is renamed "Mamluk <name>" (Sultanate of Mamluk Egypt): fixed name keys for every vanilla
  duchy, kingdom and empire (localization/english/iqta_mamluk_titles_l_english.yml, generated; adjective "Mamluk
  <adjective>"), picked by customizable localization IqtaMamlukTitleKey and set with vanilla set_title_name_dynamic,
  so the name survives saving and loading (iqta_mamluk_title_naming_effect: on coup victory via hidden event
  iqta_mamluk.0011, on title gain, quarterly; titles created in play keep their names; not if the title already has a
  custom name). It takes back its own name when it leaves Mamluk Succession (var iqta_mamluk_named).
- A Mamluk's due (iqta_mamluk.0020, iqta_mamluk_land_demand_check_effect): once a year an unlanded AI Mamluk at a Diwan
  court who has waited 3 years asks for land (one demand per court a year). The ruler gives him the weakest Frontier or
  Military governorship (as Paid in Land, when there is one), pays half a batch's price for 5 more years, or refuses:
  he and every unlanded Mamluk of the court take -40 opinion (iqta_mamluk_denied_opinion), and he asks again in 3 years.
- Mamluks paid in land: after a Mamluk batch is bought, the best Mamluk can be granted land instead of the gold (the
  price is returned): the weakest Frontier or Military governorship (lowest martial; not a Mamluk, not of a dominant
  family; the governor removed as by vanilla Retire Governor, with his and his house's resentment; same administration).
  No such governor: no event. The AI takes the land unless a faction is near an ultimatum or the governor is 5+ martial the better soldier.
  Mamluks also get +30 appointment score for Frontier and Military governorships (appointment_score_governor,
  common/script_values/zzz_iqta_overrides.txt).
- AI (iqta_po_need_*_value in common/script_values/iqta_values.txt): every 2 years (kings and up), with 2x the
  price in gold (war or peace), and no faction near an ultimatum (the scandal is otherwise ignored, or it would never buy).
  It buys what it needs most: weak or missing councillor +40, each empty or poorly filled court position it could fill
  +20, each realm gap +30, a Competitive / Antagonistic house +15 / +30 (Mamluks and Saqaliba).
    Eunuchs   Spymaster; Diwan Eunuch, Chief Eunuch, Cup-Bearer
    Saqaliba  Steward; Seneschal, Bodyguard; weak civil governors (Balanced, Metropolitan)
    Mamluks   Marshal; Master of the Horse, Master of the Hunt, Champion; weak Frontier or Military governors,
              under half its knights, a hostile neighbor

VIZIER
- Vanilla role (tax jurisdictions etc.); Syphon Treasury pays from the Treasury under Diwan. His cut, embezzlement
  and the levy event are vanilla (gold).

CALIPHATE NAMING
- iqta_caliphate_flavorization.txt + iqta_caliph_naming_update_effect: a Caliph's highest titles are flavoured "Caliphate".
- iqta_diwan_flavorization.txt: Diwan naming. Highest title keeps its cultural name (map shows the dynasty name, as Clan); vassal kingdoms held by Diwan governors are "Diwan of X"; Diwan governors at duchy tier use the cultural Administrative equivalent from the top liege: Arabic and Berber Wālī of the Wilāyah, Iranian Vālī of the Vilāyah (vanilla spellings), Turkic Vali of the Vilayet, Indo-Aryan and Dravidian Muslim Muqti of the Iqta (Delhi Sultanate), other Muslim Wali of the Province, else Governor of the Province. Clan vassals keep Clan names.

DHIMMA LAWS (common/law_groups/00_iqta_law_groups.txt group iqta_dhimma_law, common/laws/iqta_dhimma_laws.txt)
- Muslim Diwan realms only (required_government_flag government_uses_diwan_authority; potential: Muslim). Shown in the
  realm Laws grid (flag church_policy); the change window shows the law icons and its own Powerful Vassal line.
- Encouraged Conversion (default) and Protected Dhimma. Protected Dhimma is the starting law for faiths that tax
  non-believers (tenet_tax_nonbelievers or special_doctrine_jizya); it may be adopted by those faiths, Pluralistic
  faiths, or tolerant cultures (less_likely_to_force_conversion, Religion Blending, Religious Hospitality). It stays
  when the realm no longer qualifies (no automatic fallback). Cost: vanilla church authority piety; 20-year cooldown;
  not at war. No opinion, tax or levy effects.
- Protected Dhimma, about a different RELIGION (not faith or rite), for Muslim lieges of the realm. The law text shows
  three groups (Governors, Clan vassals, Other vassals), also as icons with tooltips under the law buttons of the change
  window (gui/00_iqta_change_law.gui, type overrides of 1.21 window_change_law.gui):
    All counties of another religion in the realm: County Conversion Speed -25% for Muslim conversion
      (court_chaplain_conversion_factors override, common/script_values/zzz_iqta_overrides.txt).
    All non-Muslim vassals (governors too): Demand Conversion cannot be used on them.
    Non-Muslim vassals except governors: counties they hold cannot be converted; Demand Administrative Governance cannot be
      used on them; their titles cannot be revoked without a revocation reason (this also relaxes the "never" of a Clan
      Jizya tax jurisdiction); in a holy war their titles are vassalized instead of seized (as Pluralistic).
    Non-Muslim vassals except governors and Clans: Vassal Opinion +20 (opinion modifier iqta_dhimma_protected_opinion);
      the hidden contract term
      iqta_dhimmi_rights (Tax +40%, Levies -40%, Monthly Prestige -0.25), added to the Feudal, Japanese Feudal, Republic,
      Theocracy, Tribal, Nomad, Herder, Mandala and Wanua contract groups (common/subject_contracts/groups/
      zzz_iqta_contract_groups_overrides.txt). Vanilla Jizya Status is hidden for them (jizya_special_rights override).
      Clans pay through the vanilla Jizya tax jurisdiction.
  Set and lifted by iqta_dhimma_rights_refresh_effect (common/scripted_effects/iqta_effects.txt) when the law changes, and
  when a vassal changes liege, faith or government, inherits or gains a title (iqta_dhimma_* in iqta_on_actions.txt).
  Muslim-held land stays convertible. Triggers: iqta_dhimma_protected_county_trigger, iqta_dhimma_protected_ruler_trigger,
  iqta_dhimma_privileged_vassal_trigger, iqta_dhimma_obligated_vassal_trigger (common/scripted_triggers/iqta_triggers.txt).
- Encouraged Conversion: counties held by non-Muslim rulers can be converted; Demand Conversion can be used on
  non-Muslim vassals.

THE CALIPHATE (common/situation/situations/iqta_caliphate_situation.txt, common/scripted_effects/iqta_caliphate_effects.txt,
common/character_interactions/iqta_caliphate_interactions.txt)
- One unique situation per Islamic Head of Faith title (Sunni, Shiite, Masmudi, Muwalladi, and spares linked to other
  Head of Faith titles), over the whole map. Its phase is the Caliph's standing: Captive (held by a ruler of another
  faith), Protected (held by a ruler of his faith), Nominal (independent, duchy rank or lower), Ascending (kingdom),
  Supreme (empire).
- Groups: the Caliph; Recognised (independent rulers of his faith with his investiture); Unrecognised (independent kings
  and emperors in his diplomatic range without it); Lesser Amirs (independent dukes and counts in range without it);
  Frontier Rulers (beyond his range). Only landed rulers take part: not herders, landless adventurers, mercenary
  companies or holy orders (iqta_can_hold_caliphal_investiture_trigger).
- Seek Investiture: an independent landed ruler of the Caliph's faith asks for it (no diplomatic range needed). It lasts
  10 years and is worth the same whatever the Caliph's standing, as a vanilla coronation is worth the same whoever
  crowns (+150 legitimacy once, +15% legitimacy gain, +0.2 monthly legitimacy, +8 same-faith opinion); a king or emperor invested becomes a Sultan (Arabic, Turkic, and Indo-Aryan or Dravidian Muslims; iqta_sultan_flavorization.txt, priority 160/165, above cultural titles). The Caliph's protector
  and his tributaries of his faith hold it as of right.
  The petition sends a tribute (haml) of a year's income (at least 25/50/100/150 gold for a count/duke/king/
  emperor, at most 300); a player invested receives the Caliph's diploma as a letter (iqta_caliphate.0050). The AI offers
  to become the Caliph's tributary only when it needs him (iqta_offers_caliph_tribute_trigger): much weaker than he is,
  not ambitious, arrogant or stubborn, and at war, short of legitimacy, or a zealot who loves him.
- Robes of honour for rising rulers: when a ruler of the Caliph's faith whom he has never recognised wins a crown
  (creates, usurps or conquers a kingdom or empire, or breaks free with one: iqta_rising_ruler_khilah, on_title_gain;
  never on inheritance, election or appointment) or, as a king or emperor, adopts the Diwan (iqta_new_diwan_khilah_effect
  with the vanilla Lawgiver modifier), the Caliph is asked whether to send him robes of honour (iqta_caliphate.0065, once
  per ruler; costs the Caliph 40 gold for a king, 80 for an emperor, at most a quarter of his treasury: iqta_khilah_cost_value). Sent: he is recognised for life under that
  Caliphate, as by the investiture (never Unrecognised again), with prestige once and a fading opinion of the Caliph, and
  the Caliph is readier to invest him (+25). Robes for the Caliph's defenders and for a victory proclamation recognise
  too. No lasting modifier. Refused: he is
  Unrecognised until he seeks the investiture.
- What the Caliph gains: granting investiture gives him legitimacy (minor; medium for a king or emperor) besides the
  tribute, sending robes minor prestige, a victory proclamation minor piety.
- Defending a Nominal Caliph: when he is attacked from outside his realm (not by his vassals, nor in a civil war),
  whatever the casus belli, rulers of his faith within his diplomatic range may come to his defence, as in a defensive
  holy war (players by letter, the AI by chance, likelier for those he has recognised: iqta_caliph_call_defenders_effect).
  Against a Muslim attacker they are invited rather than called (a gentler letter; the AI half as likely).
  Joining gives nothing by itself: only those with at least a tenth of the defending side's war contribution, in a war
  that is won, receive piety, the Caliph's opinion, robes
  of honour, the investiture (renewed if it has run out) and the Banners of the Caliph (10 years); a little piety on a
  white peace (iqta_caliph_defenders_war_end_effect).
- Victory proclamations: a ruler recognised by the Caliph who wins a war over a king or emperor
  not of Islam (iqta_bashair_al_fath_attacker / _defender, at the war's end, at most once in 5 years) may send the
  Caliph a proclamation, with a share of the spoils or without. The Caliph answers with an honorific title (laqab) and
  his banners, with robes of honour, or with no more than an acknowledgement (iqta_caliphate.0040-0042).
- The chancery terms (khutbah, sikkah, khil'ah, tiraz, alwiyah, haml, laqab) are shown in flavour colour with a tooltip
  of their meaning (IQTA_TERM_* keys in iqta_caliphate_l_english.yml).
- The investiture is lost on becoming a vassal, on leaving the Caliph's faith, or on declaring war on the Caliph
  (iqta_investiture_lost_vassal / _faith / _war, iqta_caliphal_investiture_lost_effect, with a toast).
- Unrecognised ends for life with the first investiture from that Head of Faith title (variable iqta_recognised_by_hof,
  iqta_once_recognised_by_caliph_trigger): such a ruler stays among the Recognised when the 10 years run out, without the
  investiture's bonus, and may renew it. Only war on the Caliph ends it; a Caliph of another faith has not recognised him.
- A Captive Caliph makes wars for him cheaper.

VANILLA CONTENT CHANGED (no vanilla file is replaced except one event file)
Diwan changes single vanilla objects, never whole files, except events/activities/petition_liege_activity/
petition_liege_events.txt (events cannot be overridden one by one). Each overridden object is the CURRENT vanilla object
(checked against the game) with its edits marked "# IQTA MOD"; a compatibility patch only has to carry those lines.
Two CK3 rules apply: script objects are "last loaded wins", so they sit in zzz_iqta_overrides.txt files; GUI types are
"first loaded wins", so they sit in gui/00_iqta_types.gui. A mod conflicts with Diwan only if it changes the same object.

common/character_interactions/zzz_iqta_overrides.txt
  - diarch_subsidise_crown_authority_interaction, diarch_adjust_bureaucracy_interaction: work for Diwan (Diwan Authority
    is raised only while the Diwan is large enough for the next level; the adjust options check its levels).
  - diarch_syphon_treasury_interaction: the four "add_gold = syphon_treasury_gold_gain_*" lines call
    iqta_syphon_payout_effect (the Vizier takes from the Treasury under Diwan).
  - revoke_title_interaction: one trigger_else_if (+ trigger_else): a Clan house permitted hereditary rule is protected
    as a Japanese house fief is; one custom_tooltip: Protected Dhimma (no revocation without a revocation reason).
  - demand_admin_interaction: custom_tooltips (houses granted hereditary rule are not asked back; Protected Dhimma
    vassals are not made governors); a Head of Faith is not drawn into the Diwan; on_send sends iqta_enforce.0002 to a
    Clan house of a Diwan ruler; one else_if in on_decline (war, as in Japan).
  - grant_titles_interaction: Desert Nomads grant pastures as the Nomadic do; a title taken by Enforce the Diwan is not
    granted to a Clan house for 20 years.
  - designate_heir_interaction: only the Diwan top liege designates (Centralized Governance), cheaper by Diwan Authority.
common/customizable_localization/zzz_iqta_overrides.txt
  - GetGovernmentAuthority (one entry: Diwan Authority); GetGovernmentIcon, GetGovernmentTypeIcon (one entry each: the
    Diwan icon, before Clan).
common/decisions/dlc_decisions/ep_3/zzz_iqta_overrides.txt
  - petition_liege_decision: one petition option (Hereditary Rule), its tooltip and effect branch.
  - convert_to_administrative_decision: two is_shown lines (not for Diwan rulers, nor for Muslim / Arabic, Iranian,
    Turkic Clan kingdoms, which turn Diwan on their own).
  - convert_to_feudalism_from_administrative_decision: one is_shown line (not for Diwan characters).
common/factions/zzz_iqta_overrides.txt
  - nation_fracturing_faction: one NOR block in each of can_character_create, can_character_join, is_character_valid.
common/house_unities/zzz_iqta_overrides.txt
  - clan_house_unity: one text-only parameter each in antagonistic and competitive.
common/laws/zzz_iqta_overrides.txt
  - single_heir_succession_law, single_heir_succession_law_youngest, single_heir_dynasty_house,
    acclamation_succession_law: one line each (Diwan uses the Clan gate).
  - the five clan_*_partition_succession_law: "iqta_clan_unity_succession_allowed_trigger = yes" added to their
    conditions (Diwan governors stay on appointment).
common/puppets/types/zzz_iqta_overrides.txt
  - external_ruler_puppet: one action added (puppet_action_iqta_grant_hereditary_rule).
common/script_values/zzz_iqta_overrides.txt
  - common_cb_cost_multiplier_core: a Caliph held by a ruler of another faith - rulers of his faith pay less to fight for him.
  - court_chaplain_conversion_factors: Protected Dhimma slows Muslim conversion in the realm by 25% (one if block).
  - admin_title_troop_command_cost_value: realm_law_use_diwan_authority accepted next to the imperial one.
  - appointment_score_governor (07_appointment_values.txt): one block, +30 for a Mamluk on a Frontier/Military governorship.
common/scripted_effects/zzz_iqta_overrides.txt
  - change_authority_effect: one branch, diwan_authority (lowers one level; raises one only while the Diwan's size allows it).
  - give_noble_family_title_effect: one case, Diwan noble families keep the Diwan government.
  - on_declared_war_play_music: a Diwan player of Turkic, Iranian, Arabic or Berber heritage who declares a war hears
    his own war theme in place of the war-declared cue.
common/scripted_triggers/zzz_iqta_overrides.txt
  - court_position_does_not_already_have_a_job_trigger: two lines (the Diwan Poet and Diwan Scholar are full-time jobs).
  - chief_eunuch_validity_trigger: one line (not also the Diwan Eunuch).
  - councillor_spouse_valid_position: the Diwan council keeps the spouse (Confidant) beside the Grand Vizier.
    The vanilla Confidant rule (can_be_vizier_councillor_trigger: the Vizier or a spouse) is no longer overridden.
  - mpo_can_recruit_nomad_maa_trigger, mpo_can_recruit_nomad_heavy_cavalry_maa_trigger: no steppe horse units for
    Desert Nomads.
  - task_conversion_valid_county_trigger, valid_demand_conversion_conditions_trigger: Protected Dhimma (one
    custom_tooltip each).
  - religious_cb_holder_under_target_can_be_vassalized: Protected Dhimma (dhimmi vassals are vassalized in a holy war).
common/casus_belli_types/zzz_iqta_overrides.txt
  - clan_invasion_war, duchy_conquest_cb, county_conquest_cb, expansion_cb, naval_expansion_cb,
    admin_barbarian_conquest_cb: Wars by Diwan Authority (one trigger_if each, see above).
common/council_positions/zzz_iqta_overrides.txt
  - councillor_chancellor, _steward, _marshal, _spymaster: Diwan names in the Diwan council; councillor_vizier: off in the
    Diwan council (it has the Grand Vizier).
common/council_tasks/zzz_iqta_overrides.txt
  - task_bestow_royal_favor, task_fabricate_claim, task_develop_county, task_manage_guards, task_increase_control,
    task_kurultai_culture_1: moved to their Diwan seats in the Diwan council.
common/court_positions/types/zzz_iqta_overrides.txt
  - yurtchi_court_position, cherbi_court_position, yeke_jarquchi_court_position: not for Desert Nomads.
common/decisions/dlc_decisions/ep_3/zzz_iqta_overrides.txt
  - fp3_become_clan_government_decision: not when the house head rules a Diwan.
common/diarchies/diarchy_types/zzz_iqta_overrides.txt
  - vizierate: the ruler may Cede Authority to his Vizier.
common/men_at_arms_types/zzz_iqta_overrides.txt
  - kheshig (not for Desert Nomads), light_footmen and bowmen (Desert Nomads may recruit them).
common/traits/zzz_iqta_overrides.txt
  - lifestyle_scholar: the Quran icon for Muslims (art only).
common/court_positions/tasks/zzz_iqta_overrides.txt
  - chronicler_promote_legend_realm, chronicler_espouse_legend, physician_guard_family,
    court_jester_court_position_task_fuel_the_rumour_mill, food_taster_court_position_task_ear_to_the_ground: the Diwan
    Poet / Scholar / Eunuch added to court_position_types (they share these tasks with their vanilla twins).
common/tax_slots/obligations/zzz_iqta_overrides.txt
  - the eight decrees: one flag and one on_added line each (display only).
common/tax_slots/types/zzz_iqta_overrides.txt
  - clan_tax_slot: one line in on_tax_collector_hired / _fired, plus on_vassal_assigned / on_vassal_removed (display).
gui/00_iqta_types.gui
  - coa_realm_tiny / _small / _medium / _big / _huge (shared/coat_of_arms.gui): the crown texture line only:
    Diwan rulers wear turbans instead of crowns (Clan rulers keep vanilla crowns) (gfx/interface/coat_of_arms/iqta_turban_strip_*.dds, laid out as vanilla
    crown_strip_*.dds). Baron brown (no gem), count green (ruby), duke blue with a silver star and crescent (ruby), king
    crown red with one ivory plume (emerald), emperor purple with golden plumes (ruby), hegemon black with red plumes
    (sapphire). Art from the vanilla Clan government icon and the Diwan government icon.
  - vbox_my_realm_laws_top: two visible= conditions skip the Diwan Authority law group, plus the Diwan Authority panel.
  - vbox_my_realm_laws_body: one vbox_my_realm_laws_top at the start, for Diwan rulers (their laws top scrolls with the
    other laws; the top itself is hidden for them through a block in vbox_my_realm_laws_top).
  - vbox_council_layout (window_council.gui): the Diwan council, a 2x5 grid of the dawawin and the Confidant with
    Islamic backgrounds; the vanilla council and the Celestial ministry for everyone else.
  - hbox_vassal_contract_button: one visible= condition also accepts the iqta_admin_vassal contract group.
  - vbox_contract_result_info: the Diwan obligations block, and one visible= condition (Tax line for a Diwan liege).
  - domicile_location_icon (map_icon_layer.gui): one visible= condition on the estate map icon, plus a second icon
    (gfx/interface/icons/map_icons/iqta_map_icon_estate_diwan.dds) shown for a Diwan player.
  - bottom_left_button_row (hud.gui): the estate and potential-estate buttons each get a second icon
    (gfx/interface/icons/flat_icons/iqta_estate_diwan.dds) shown for a Diwan player; one visible= on the vanilla icon.
common/defines/iqta_defines.txt
  - NGovernment GOVERNMENT_TYPES: the full vanilla list plus iqta_government. A define list is replaced whole, so another
    mod that adds a government must list iqta_government too (and Diwan's list lacks theirs): the last loaded list wins.
localization/replace/english/iqta_replace_l_english.yml (vanilla text keys reworded)
  - government_is_clan, iqta_special_rights_tax_collector, petition_liege.0101.t.house_fief,
    petition_liege.0101.desc.house_fief, petition_liege_house_fief_allowed,
    clan_antagonistic_partition_succession_law_effects, clan_competitive_partition_succession_law_effects.
events/activities/petition_liege_activity/petition_liege_events.txt (whole file, vanilla copy)
  - petition_liege.9000, .9001, .0101: the Japanese house-fief checks also accept a Diwan governor (one OR each);
    one line passing the house_fief petition type.

Cultural titles for Diwan rulers no longer edit vanilla flavorization: common/flavorization/iqta_clan_titles_flavorization.txt
holds Diwan copies of every vanilla title entry that lists clan_government (same priorities and rules, iqta_government
only), with localization pointing to the vanilla names (localization/english/iqta_flavor_l_english.yml).

NOMADIC CLAN (with the vanilla game rules "Extra Nomadic Region: Arabia" / "Sahel" / "Horn of Africa")
- Whoever vanilla makes Nomadic in those regions takes the Nomadic Clan government instead
  (common/governments/iqta_desert_government_types.txt): a copy of vanilla Nomadic (same holdings, herd, obedience,
  fertility, raiding, supply and attrition rules, tributaries and nomad wars), with flag government_is_iqta_desert.
- Way of the Desert (iqta_desert_way, common/traits/iqta_traits.txt) replaces vanilla Way of the Nomad for them and their
  dynasty in Nomadic Clan realms: the same tolerance and culture benefits, no steppe horse units, no Introduce Heir;
  children of a parent with it inherit it (iqta_desert_way_birth); a Nomadic Clan ruler with Way of the Nomad from a
  steppe parent takes it yearly (iqta_desert_way_yearly). Converted rulers keep a nomadic title (iqta_desert_nomad_keep_title).
  Also anyone who takes the Nomadic government there later, or moves his capital there (on_government_change,
  on_title_gain: iqta_desert_nomad_convert). Steppe nomads elsewhere stay vanilla.
- No steppe horse units: mpo_can_recruit_nomad_maa_trigger and mpo_can_recruit_nomad_heavy_cavalry_maa_trigger
  (zzz scripted trigger overrides) and Kheshig (zzz men-at-arms override). Torch Bearers and cultural and regional
  units (camels, Abudrar...) as vanilla.
- No Yurtchi, Cherbi or Yeke Jarquchi (zzz court position overrides); no Nerge hunt (common/activities/activity_types/
  hunt.txt, the WHOLE vanilla file with one line added).
- Settled vassals are Clan or Tribal, never Feudal. Titles: Arabic, Berber or tribal (iqta_desert_titles_flavorization.txt).
- Their realms wear the adventurer banner (realm frames copied as iqta_desert_government_*) and the veiled desert
  turban in tier colours (iqta_desert_turban_strip_*.dds, coa_realm GUI types).
- Character window: an Arab tent instead of the Mongol yurt (gfx/interface/illustrations/scripted_illustrations/
  ingame.txt, the WHOLE vanilla file with one block added to character_view_bg). Like vanilla Nomads they build
  nothing (buildings = no). No Paiza Office in the tent (paiza_yurt_01, zzz domicile building override).
- Map: nomadic holdings of Arab, Berber, Middle Eastern and African cultures show their region's vanilla tribal holding
  (tents) instead of the Mongol yurt camp (common/buildings/holding_buildings/00_nomad_buildings.txt, the WHOLE vanilla file).
  Nomadic Clan heirs inherit nomadic holdings (common/holdings/00_holdings.txt, the WHOLE vanilla file, small).
- The council button reads Council, not Kurultai (GetCouncilWindowTitle override).
- War theme: "Before the Sand Settles" (music/iqta_before_the_sand_settles.ogg, -23 LUFS) for a Nomadic Clan player.
- A settled ruler made Nomadic by taking a vassal's nomadic camp title keeps his government; the camp title is
  destroyed (iqta_settled_ruler_stays_settled). It runs once per ruler (character flag iqta_settling_now, 1 day), so the
  restoration cannot set itself off again; if the game will not allow the Diwan, he becomes Clan. Only rulers camped on a nomadic holding become a Nomadic Clan.
- Council backgrounds (kurultai_hbox, vbox_council_layout GUI types): a desert camp, an Arab tent and a desert
  campfire instead of the steppe yurt scenes, for a Nomadic Clan player.
- Texts: Majlis for Kurultai and Tent for Yurt, for a Nomadic Clan player only
  (localization/replace/english/iqta_desert_replace_l_english.yml; the vanilla texts are kept as iqta_vn_ keys).
- WHOLE vanilla files replaced: common/situation/situations/game_extra_nomads_arabs.txt, _sahel.txt and _horn.txt (Desert
  Nomads take part as the Nomadic do). Single objects: grant_titles_interaction (Desert Nomads grant pastures to
  courtiers), start_tributary_interaction_effect (Nomadic tributary contracts).
- Light footmen and bowmen (men_at_arms_types overrides): Nomadic Clans may recruit them.
- Tent camp art: the Nomadic Clan's domicile shows a desert camp instead of the steppe yurts: the vanilla adventurer camp's
  desert background, Bedouin tents for the main tent (iqta_desert_main_01-03) and desert plots. Each yurt building has a
  first asset for iqta_desert_government (WHOLE-FILE copy of common/domiciles/buildings/00_yurt_buildings.txt, which also
  keeps the Paiza Office closed to them) and the yurt domicile type is overridden (common/domiciles/types/zzz_iqta_overrides.txt).
- Enforce the Diwan and refused liege demands: Nomadic Clans of the realm may stand with the house (iqta_enforce_clan_eligible_trigger).
- Diwan Authority: the Diwan government bears the full vanilla Administrative military burden. Below Centralized
  Governance the top liege alone has part of it lifted (iqta_diwan_military_N: all of it at level 0, two
  thirds, one third, none at level 3). The laws' opinions and vassal contributions are iqta_diwan_rulers_N,
  on every Diwan ruler at that level, as vanilla's reach governors. The law tooltips split the effects into All Diwan
  Rulers / Top Liege / Diwan Vassals. These effects are held as hidden laws (iqta_diwan_rulers_N, iqta_diwan_military_N,
  common/laws/iqta_diwan_hidden_laws.txt), not character modifiers; iqta_modifiers.txt keeps display copies for the tooltips.
- WHOLE vanilla file replaced: data_binding/mpo_macros.txt (IsNomad counts the Nomadic Clan, for the vanilla Nomad screens).

COMPATIBILITY
- Start a new game.
- Mods that change the objects above need a patch (carry the "# IQTA MOD" lines into their version); everything else
  is compatible.
- Load order: place Diwan after mods that change those objects, so its zzz_ overrides win; a compatibility patch goes
  after both. GUI types load the other way (first wins): a UI mod that changes the same GUI types needs a patch.
- Mods adding a government: merge the GOVERNMENT_TYPES define (above).
- Total conversions and mods replacing whole vanilla files listed above are not compatible.

DIWAN WAR THEMES (music/in_game/iqta_music.txt, music/*.ogg - the author's own pieces)
- A played Diwan ruler hears his heritage's war theme: Turkic "Sultans of the Steppe", Iranian "Legacy of Persia", Indo-Aryan "Sultan al-Hind",
  Arabic "By Allah Alone", Berber "Raiders of the West". As a cue on war declaration (iqta_diwan_war_music on
  on_war_started, iqta_diwan_war_music_effect), as vanilla plays its Norse and steppe war cues, and as a war mood
  track while at war (6-month cooldown).

COMPATIBILITY PATCHES
- Consolidation of Power: Feudal Rework (Workshop 3658422542): use the separate "Diwan + Consolidation of Power
  Compatibility Patch", loaded after both mods.

PERIODIC CHECKS
- Only continuous change is checked periodically: Diwan Authority (the realm's share of counties) and the Notables of the
  Diwan, quarterly; the tax collector display, yearly (no on_action fires when a collector is reassigned). Everything
  else runs on the event that causes it: Clan realms turning Diwan (game start; a day after a title gain, faith or
  culture change, or the end of a war), the Diwan realm kept on title gain, caliph naming (title changes, faith
  conversion), Mamluk title naming (title gain; the law's on_pass / on_revoke), Diwan Authority remembered by the primary
  title (each change), estate memory (building completed, title lost, government change, game start), Mamluk lineage
  (birth; game start), the hereditary permission story (yearly countdown; ends on leaving the Diwan), the Diwan council
  seats (Diwan Authority change, title loss, government change). Old saves are not supported.

HEREDITARY RULE SAFEGUARDS
- An AI Clan house that joins the Diwan under a Diwan liege, by any road, cannot seize hereditary rule again for ten years
  (iqta_new_governor_grace, on_government_change: vanilla demand_admin_accepted_ai_block, which vanilla sets only when
  Demand Administrative Government itself is accepted, not after the talks or a hook).
- Council names: the seats carry officeholder titles (Chief Secretary, Treasurer, Army Inspector, Postmaster General, Judge
  of Grievances, Keeper of the Domains, Auditor General, Chief of Police); the Diwan council cards show the departments
  (IQTA_DEPT_*, block "iqta_position_name" in the copied widget_councillor_item, gui/00_iqta_types.gui).

GAME RULE (common/game_rules/iqta_game_rules.txt)
- Diwan Adoption: Kingdoms and Empires (default; Clan realms of kingdom rank and up take the Diwan on their own), Empires
  Only, By Decision Only (none on its own; Adopt Administrative Government gives the Diwan), Disabled (vanilla Clan and
  Administrative). iqta_diwan_tier_allowed_trigger, iqta_diwan_auto_adoption_trigger (common/scripted_triggers/iqta_triggers.txt).

LEAVING THE DIWAN
- An independent Diwan ruler may take the vanilla Adopt Feudalism decision (convert_to_feudalism_from_administrative_decision,
  vanilla costs and requirements; not in the first years after taking the Diwan). By vanilla's rule a realm that is not
  Clan-minded turns Feudal; a Clan-minded one (Muslim, or Arabic, Iranian or Turkic: ep3_is_clan_inclined_trigger) turns
  Clan, and may take the decision under any Diwan Adoption game rule but the default (where it is hidden). The primary title is marked iqta_diwan_abandoned: the realm no longer takes the Diwan on its
  own, only by the Adopt Administrative Government decision (which clears the mark). Governors keep Establish Hereditary Rule.
