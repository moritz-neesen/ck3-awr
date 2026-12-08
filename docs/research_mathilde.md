# Research: Mathilde von Tuszien (7757) – vanilla content and chapter goals (1.20.1.1)

## 1. Vanilla content that acts on Mathilde

| Content | Where | When | What it does |
|---|---|---|---|
| History 1065.1.1 | `history/characters/italian.txt` | Start | Refunds perks and gives 11 learning perks (theologian, …), +750 piety, +1 piety level, modifier `matilda_of_canossa_modifier`, alliance with Gottfried the Bearded (11030) through her betrothed (20248), languages latin/french/high german, friend of her mother Beatrix (7755). |
| Birth entry flags | same | Start | `has_scripted_appearance`, `do_not_generate_starting_family` (no random siblings or children). |
| `matilda_of_canossa_modifier` | `common/modifiers/00_bookmark_modifiers.txt` | permanent | +25 opinion of the head of faith, −10 % church holding build time and cost, +1 domain limit. |
| **`bookmark.1066`** "Matilda's Marital Dilemma" | `events/bookmark_events.txt` | **every game start** (`on_game_start_after_lobby`, `game_start.txt` l. 5438) for 7757 if alive, AI or player | 4 options, see below. |
| `bookmark.1067` "Whispers of Witchcraft" | same | 1–5 years after start | (a) herbalist trait, witch secret (criminal), intrigue focus; (b) +500 piety, +2 learning, learning XP. |
| Achievement variable | `game_start.txt` l. 4020 | Start | No effect with mods. |

### `bookmark.1066` options
Betrothed: Gottfried der Bucklige (20248), house Wigeriche, **health 2** (dies soon). His father is Gottfried the Bearded (11030).

| Option | Effect | Consequence for chapter I ("heir of her own dynasty") |
|---|---|---|
| a "one more sin" | Patrilineal marriage + murder scheme on Gottfried with massive success bonus | Children of the marriage belong to his house. After his death: new matrilineal marriage needed. |
| b "avoid him" | Betrothal broken, modifier `abandoned_marriage_modifier` (+4 stewardship, +20 % domain tax), −50 opinion from both Gottfrieds for 30 years | Free for a new matrilineal marriage. |
| c "sway with the Pope" | −100 piety, **matrilineal marriage** with Gottfried, −20 opinion from his father | Children belong to house Canossa → chapter I needs only a child. Gottfried has health 2, so there is little time. |
| d "accept my lot" | Patrilineal marriage | Children belong to his house. Chapter I blocked until he dies or a divorce. |

**Consequence:** the vanilla event is already the natural start of chapter I. We do not need to change it.
If we want to, 1.20 allows an override of only this event with `id_override_priority` (see the skill `ck3-overrides`).

## 2. Chapter goals – technical check

### I · Die Erbin – primary heir of her own dynasty
- Trigger (Mathilde scope): `primary_heir ?= { dynasty = root.dynasty }` (or `house = root.house`, stricter).
- No conflict with vanilla.

### II · Canossa – Pope as puppet
- 1.20 puppet system (`common/puppets/types/pam_puppet_types.txt`): type **`external_theological_agent_puppet`** ("Clerical Ruler Puppet").
  It is set by the interaction `make_external_clerical_puppet_interaction` (`common/character_interactions/00_puppet_interactions.txt`).
- Conditions:
  - Mathilde: adult, at least count, not mercenary or herder, rite with temporal theocracy or monasticism (Catholic: yes), PAM DLC. Only one puppet of this type at a time.
  - Pope (recipient): ruler and clergy, same faith, not incapable, **`is_ai = yes`**, no other puppeteer.
  - Leverage: for a kingdom-tier recipient (the Pope holds `k_papal_state`) a **strong hook** is needed. Other ways: good relationship (friend, lover, …), he is her prisoner, her house head, or her vassal.
  - Cooldown 10 years per recipient.
- Trigger: `puppet:external_theological_agent_puppet ?= faith.religious_head`.
- The puppet is checked daily and is removed if it becomes invalid (for example a new Pope).
- **Conflict with Norbert (Lukas):** if Norbert is Pope, he is a player (`is_ai = no`), so Mathilde cannot make him her puppet.
  Chapter II is a race: Mathilde must finish it before Norbert becomes Pope (his chapter V).
  Alternative goals for this case are a design decision.

### III · Italia – empire of Italy, then "Unify Italy"
`unify_italian_empire_decision` (`common/decisions/80_major_decisions_roman.txt` l. 1078):
- shown: at least duke, heritage latin (Italian: yes), capital in `world_europe_south_italy` (Tuscany: yes).
  Not shown when Italy was already unified **or any Roman Empire was restored** (`flag_restored_roman_empire`) or the Carolingian Empire was reformed.
- valid: very high prestige level, **holds `e_italy`**, completely controls `world_europe_south_italy` and `custom_roman_illyricum`,
  **independent (`top_liege = this`)**, not at war.
- `e_italy` has no holder in 1066. Mathilde is a vassal of the HRE, so she must become independent first.
- Trigger: global variable list `unavailable_unique_decisions` contains `flag:flag_unified_italian_empire`.

### Finale · Omnes viae Romam ducunt
- `restore_roman_empire_italian_decision` (l. 203) is shown **only after "Unify Italy"** and needs `e_italy`.
- All three variants share the flag `flag_restored_roman_empire`. If Alin (Byzantium) or the HRE variant is first,
  Mathilde's chapter III and finale are no longer possible. This race is part of the design.

## 3. Other notes
- Her mother Beatrix (7755) lives at her court until 1070. Gottfried the Bearded (11030) is allied through the betrothal.
- House rule "10 years no attack by Robert and Aurora": this could be scripted at game start as a truce
  (`add_truce_both_ways`, to be checked), or stay a house rule.
