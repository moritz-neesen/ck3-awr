# Research: Otto von Meißen (7060) – chapter goals (1.20.1.1)

## Start
- Vanilla `history/characters/franconian.txt`: dynasty 216 (Weimar), three daughters (Oda 1056, Adelheid 1057, Kunigunde 1058), wife Adela (106605, born 1040).
  History makes him ill on 1066.1.1 (`contract_disease_effect`). The death entry 1067.1.1 lies after the start date.
- AWR: `male_only_law` at game start (`awr_on_game_start_after_lobby`). Primary heir is then a male of dynasty Weimar (Aribo, 20235, born 1030), not a daughter.

## Chapter II – Prince-Elector
- `establish_the_electorate_of_saxony_decision` (`80_major_decisions_middle_europe.txt`) is **disabled** in vanilla (`always = no`, "stability issues in the HRE").
- Vanilla valid: full control of d_meissen, d_lausitz, d_anhalt, d_thuringia; k_sorbia held or not existing; ≥ 12 counties in `custom_polabia` with own or Emperor's culture; the Emperor may take it.
- AWR uses the Anno 1066 version: players only, direct vassals of the Emperor only, no Polabia culture, hook ladder by the Emperor's crown authority.
- The decision gives `k_saxony` but **no elector status**. Electors = global list `hre_elector_list`, set once in `game_start.txt`
  (c_cologne, c_mainz, c_trier, d_bohemia, d_east_franconia, d_ostmark, d_angria). Rebuilt only by "Restore the HRE".
  Elector priority in `01_princely_elective.txt`: +75 for holders of list titles.
- AWR: `awr_saxony_elector_effect` replaces d_angria with k_saxony in the list and refreshes `hre_elector_1…7` on e_hre.
- Chapter goal: holds any title in `hre_elector_list` (other routes count too).

## Chapter III – The Crown
- `force_vote_in_succession_election_interaction` ("Stimmen abringen"): any usable hook on an elector.
- `force_join_faction_interaction`: strong hook, same liege, actor already in the faction.
- Claims in elector scoring (`00_elective_successions_scripted_modifiers.txt`): strong claim +30, weak claim +15.
- Claims on e_hre: `hof_ask_for_claim_interaction` (Head of Faith, piety), `claim_throne_interaction` (perk `meritocracy_perk` or struggle).
- Help event `awr_otto.1` "Digging for Dirt": modifier `awr_digging_for_dirt_modifier` (10 years), +15 to
  `spymaster_find_secrets_secret_discovery_chance` (override) and faster hostile schemes.

## Chapter IV – Investiture
- Same trigger as Mathilde chapter II: `awr_pope_puppet_trigger` (AI Pope: `external_theological_agent_puppet`; player Pope: strong hook, lover or friend).
- `influence_papal_vote_interaction`: high piety level; hook, gold or piety on a cardinal.

## Finale – Holy and Roman
- General Roman finale (`awr_roman_finale_goal_trigger` + 120 months).
- Vanilla `restore_roman_empire_holy_decision`: primary title e_hre, max prestige level, independent, the 15 duchies.
