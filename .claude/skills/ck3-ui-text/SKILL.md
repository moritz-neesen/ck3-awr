---
name: ck3-ui-text
description: Write or review Crusader Kings III interface text (decisions, effect and trigger tooltips, game concepts, modifiers and traits, toasts and task contracts) in the vanilla style; English localization for the AWR mod or any CK3 mod.
---

# CK3 interface text (English)

Use this skill for every localization string that is not event prose: decisions, the short lines in tooltips, game concepts, modifiers, traits, notifications and task contracts. Event titles, descriptions and options belong to the skill "ck3-event-writing". English only; German is out of scope.

In the AWR repository, `docs/conventions.md` also applies (German texts, story window, status lines, own concepts).

The goal is the same as for events: a player cannot tell our text from vanilla. Interface text has a second goal: the player must understand the mechanic at a glance.

All numbers come from vanilla 1.21 (`game/localization/english/`), measured over the whole game: 564 decisions, 10,264 `custom_tooltip` texts, 3,712 trigger texts, 1,025 game concepts, 2,020 modifiers, 379 traits, about 6,300 toast titles and the task contracts. When in doubt, grep 3–5 vanilla strings of the same kind and match them.

## 1. Rules for all interface text

### 1.1 Who speaks

| Text | Voice |
|---|---|
| Decision description, decision confirm button | the character, first person ("I", "we") |
| Decision tooltip, effect tooltip, trigger text, toast | the game to the player: "you"/"your" for the player, scopes or third person for everyone else |
| Game concept, modifier, trait | the encyclopedia: third person ("A … is", "This character …") |

Do not mix voices within one string.

### 1.2 Case and punctuation

| Text | Case | End |
|---|---|---|
| Names (decision, modifier, trait, concept, contract, notification title) | Title Case | no punctuation |
| Tooltips, trigger texts, toast result lines, decision tooltips | sentence case | **no full stop** (92 % of vanilla tooltips have none); a full stop only when the line has two sentences |
| Descriptions (decision, concept, modifier, trait, contract) | sentences | full stop |
| Decision confirm | sentence case | `!` is common, a full stop is rare |

Tooltips almost never end in `!` (about 3 % of toast lines, for a real surprise) and never in `?`; the game reports, it is not excited.

### 1.3 Markup

- **Concept links:** `[county|E]`, `[vassals|E]` (the plural alias). Link a game term the first time it appears in a string, not again. About 60 % of vanilla tooltips and most concept texts have at least one link. Lower-case `|e` is a link that does not start a sentence with a capital; vanilla uses both, `|E` is the default.
- **Values:** `#V 5#!` for a neutral number or name, `#P +10#!` good for the player, `#N -10#!` bad for the player. Numbers without a thousands comma: `#V 4000#!`. Durations: `#V 5 years#!`.
- **Other codes:** `#weak …#!` for a remark in brackets, `#EMP …#!` for one or two words of emphasis, `#X …#!` for a warning, `#F …#!` for italic flavour text. Close every code with `#!`.
- **Names via scopes:** `[ROOT.Char.GetShortUIName]` in tooltips, `[x.GetTitledFirstName]` for a ruler, `[x.GetFirstNameNoTooltip]` after the first mention; `|U` at the start of a sentence. Game objects by key: `[GetTitleByKey('c_bianzhou').GetName]`, `[GetTrait('conqueror').GetName( GetNullCharacter )]`, `[GetMaA('horse_archers').GetName]`, `[GetModifier('x_modifier').GetNameWithTooltip]`. Check that a concept exists before you link it (`common/game_concepts/`); not every game object has one.
- **Never hard-code a pronoun** that a scope can give (`[x.GetHerHis]`, `[x.GetSheHe]`). In a modifier or trait description write "this character" instead.
- **Reuse, don't repeat:** `$other_key$` inserts another string. Use it when a confirm button repeats the decision name or two tooltips share a phrase.
- **Lists:** `\n$EFFECT_LIST_BULLET$` in tooltips, `\n$BULLET_WITH_TAB$` in concept texts.

### 1.4 Hallmarks of bad interface text

- **Marketing tone:** "Embark on…", "Unlock the power of…", "Forge your destiny", "a legendary journey". Vanilla names a mechanic plainly.
- **Redundant openers:** "This decision allows you to…", "This modifier represents…". Say what happens.
- **Effects in prose:** text that restates what the automatic tooltip already lists ("+2 Prowess"). Write a `custom_tooltip` only when the effect is hidden, scripted or confusing.
- **Abstract names:** "Echoes of Destiny", "The Weight of Legacy". A name points at a thing or a state: "Off the Main Roads", "Messy Library".
- **Event prose in a tooltip:** a tooltip is one fact, not a scene.
- **Inconsistent terms:** call one thing by one name in every string (for example always "camp", never "camp", "band" and "company" for the same thing). Use the vanilla word when vanilla has one.
- **LLM hallmarks in descriptions** (decision, concept, modifier, trait and contract descriptions; the same list as in "ck3-event-writing"). One hit in a 15-word modifier description is already too much.
  - **Words and phrases:** tapestry · testament to · delve · palpable · resonate · intricate · unspoken · visage · unwavering · profound · a dance of · a symphony of · the weight of (as a metaphor) · echoes of · whispers of (as a metaphor) · the air (is) thick with · a sense of · something shifts · more than just · a reminder that · the journey (as a metaphor for life).
  - **"Not X, but Y" contrasts that add nothing** ("not a title, but a promise"). Use a contrast only when someone really expected X.
  - **Triplets everywhere** ("brave, wise and kind"). Use three items only when the content is a list.
  - **Ending on a moral or a summary** ("…and nothing will ever be the same.").
  - **Aphorisms** as the last line of a decision description ("Alone, I am a rumour. Together, we are a storm.").
  - **Abstract nouns doing the work** (destiny, legacy, fate, hope) where an object or an act should.
  - **Over-balanced sentences** and rhetorical questions.

## 2. Decisions

Keys: `x_decision` (name), `_desc`, `_tooltip`, `_confirm`. Rarer: `_effect_tooltip`, `_toast`.

| Part | Vanilla median | Range | Form |
|---|---|---|---|
| Name | 3 words | 2–5 | Title Case; usually starts with a verb: Restore, Found, Establish, Adopt, Recruit, Form, Seek, Visit, Call |
| Description | 30 words | 15–50; 1–2 paragraphs | first person (68 %), why the character wants this; the period and the place in concrete words |
| Tooltip | 8 words | 3–14 | sentence case; either an imperative for the player ("Hire a local artisan to create an [artifact|E] for you") or the result ("The Swiss Confederation will be founded.") |
| Confirm | 3 words | 1–6 | the character's own words when the player clicks: "Send the herald", "War to the pretenders!", "Start the search!" |

- The description gives a reason, not the rules. The requirements show in the trigger texts, the results in the effect tooltip.
- A short one-paragraph `#F …#!` description in italics fits a ritual or a personal act.
- The confirm button never says only "Confirm" or "OK"; it is the last word of the character.
- AWR chapter decisions keep their pattern: name `Chapter IV: The Horde`, description in first person, confirm a short claim ("The grass is mine").

**Example (AWR, chapter IV):**
- Name: `Chapter IV: The Horde`
- Desc: `The Murder-Khan burned the camp and killed Leon. His riders still hold the grass between here and the wall, and I have a few dozen followers and borrowed horses. The tribes have lost sons to him too.` — 36 words, first person, concrete; no aphorism at the end.
- Tooltip: `Gather the tribes, defeat the [awr_murder_khan|E] (our own concept) and become a [GetTrait('conqueror').GetName( GetNullCharacter )]`
- Confirm: `Ride out`

## 3. Effect tooltips and trigger texts

### 3.1 Effect tooltips (`custom_tooltip`)

What the player sees under a decision, an event option or a contract.

- **Length:** median 8 words, range 4–15. One fact per line; more facts in a bullet list.
- **Form:** present tense or "will"; starts most often with the subject: "You…", "Your…", "[x.GetShortUIName|U]…", "The…", "All…", "Every…".
- **Content:** what changes in the game, in game words, with links and values: `Every [courtier|E] gains #P 15#! [opinion|E] of you`. Not why, not how it feels.
- **Hidden effects:** say only what the player needs to plan ("A band of [GetMaA('horse_archers').GetName] joins your [camp|E]"), not the script ("Creates a regiment of size 3").
- **Results of a random roll:** sentence case, short, as a fact: "The animal escapes", "You find nothing".

### 3.2 Trigger texts (`custom_description`, `custom_tooltip` in a trigger)

What the player sees as a requirement, with the green tick or the red cross.

- **Write the condition as a statement that is true when met:** `You hold [GetTitleByKey('c_bianzhou').GetName]`, `At least #V 7#! [children|E]`, `Your [faith|E] does not forbid …`. The game adds the tick or the cross. "You must …" is rare in vanilla (about 1 %); use it only for a rule that cannot be phrased as a state.
- **Length:** median 8 words, range 4–16.
- **One trigger, one line.** For "any of" or "all of", a heading line and `$EFFECT_LIST_BULLET$` items.
- **Goal lines of the AWR story window** are trigger texts: `You have at least #V 4000#! [GetMaA('horse_archers').GetName] [men_at_arms|E]`.

## 4. Game concepts

Files: `common/game_concepts/*.txt` (key, `alias` for plural and possessive, `parent`) and loc keys `game_concept_<key>`, `game_concept_<key>_desc`, one name key per alias.

| Part | Vanilla median | Range | Form |
|---|---|---|---|
| Name | 2 words | 1–3 | Title Case; singular; the alias keys carry plural and possessive |
| Description | 39 words, 2 paragraphs | 15–80 words, 1–4 paragraphs | third person; definition first |
| Links | 5 per text | | link the related concepts so the player can click on |

- **First sentence = definition:** "A $game_concept_rival$ is a $game_concept_relation$ indicating life-long resentment…" Half of vanilla concepts start "A/An/The X is…".
- **Name the concept itself with `$game_concept_x$`, not `[x|E]`** (a link to itself is useless). 54 % of vanilla concepts do this.
- Then: how it works, then one exception or consequence. No history lesson, no flavour paragraph.
- Address the player as "you" only for a player-facing rule (20 % of vanilla).
- **Make a concept only for a term that appears in many strings** (for example "Wonder of the World", "Murder-Khan"). A term used once needs no concept; explain it in its own tooltip.

**Example (AWR):**
- `game_concept_awr_wonder_desc`: `A $game_concept_awr_wonder$ is a [point_of_interest|E] that counts toward Aurora's chase. Each one counts only once, on the first visit.\n\n[awr_great_wonders|E] count double. Single wall sections, old battlefields and places of rest do not count.`

## 5. Modifiers and traits

### 5.1 Modifiers

Keys: `x_modifier`, `x_modifier_desc`.

| Part | Vanilla median | Range | Form |
|---|---|---|---|
| Name | 2 words | 2–4 | Title Case; a state or a label: "Scholarly Confidence", "Delayed Taxes", "Moose-Slayer" |
| Description | 14 words | 9–21; 1–2 sentences | third person, ends with a full stop |

- **Start with the scope:** "This character…", "This county…", "This holding…", "The soldiers of this…" (68 % start with "This").
- **Say why the character has it**, in past or present: "This character slew a moose so rabid that the commonfolk believed it a troll."
- A dry one-liner instead is allowed now and then: "It's not hubris if it's true."
- **No effects in the description;** the game lists them under it. Exception: a scripted effect that the game cannot show, in a separate line `\n#weak …#!`.
- **Steps of one modifier** (weak, normal, strong) get their own names, not a bracket suffix: "Thin Guard", "Protected by the Guard", "Watched by the Whole Guard".

**Examples (AWR):**
- `Off the Main Roads` — `This character keeps off the roads where the Pope's hunters wait.`
- `Chosen of the Light` — `The nomads saw the light strike the Murder-Khan. To them, heaven chose this character.`

### 5.2 Traits

Keys: `trait_x`, `trait_x_desc` (third person, "This character…", median 14 words, 7–24), `trait_x_character_desc` (the same sentence with `[ROOT.GetCharacter.GetFirstNameNoTooltip]` and scope pronouns). Write both; vanilla has the character version for 74 % of traits.

## 6. Notifications, toasts and task contracts

### 6.1 Toasts and messages

Median 4 words, range 2–7. Two kinds:

- **Notification title**, Title Case, a noun plus a past participle, or a short headline in the present: "Secret Learned", "Levies Prepared for Battle", "Hunt Inspires [x.GetFirstNameNoTooltip]". Use it for news that the player did not click for ("Leon Joins the Camp").
- **Result line**, sentence case, present tense, no full stop: "You find nothing", "[x.GetFirstNameNoTooltip] sends you reeling". Use it right after a player action (a hunt, a duel, a contract step).

The description under a toast is one sentence or one effect line, median 6 words.

### 6.2 Task contracts

Keys: `x_contract` (name), `x_desc_title` (the address line), `x_desc` (the offer).

| Part | Form | Vanilla examples |
|---|---|---|
| Name | 1–3 words, Title Case; a job or a short call | "Escort Emissary", "Treasure Hunt", "Stand With Us", "Press My Claims" |
| Address line | how the employer calls the adventurers; ends with a comma, or a short cry with `!` | "Reliable mercenaries,", "Clever venturers,", "Heed our plight!" |
| Offer | 1–2 sentences, third person about the employer (`[TaskContract.GetEmployer.GetTitleAsNameNoTooltip]`), what is needed and what is paid | "A precious pet of the … needs protection on the road." |

**Example (AWR, tribe contract, plan 3.6):**
- Name: `Ride with the Tribe`
- Address: `Rider from the west,`
- Offer: `The elders of the [TaskContract.GetEmployer.GetHouse.GetBaseName] have heard what the Murder-Khan did to the Rider's kin. They will not swear to a stranger, but they will share their fire with one.`

The situations inside a contract are events; write them with "ck3-event-writing".

## 7. Process

1. Find the kind of string (sections 2–6) and grep 3–5 vanilla strings of the same kind and scope (for example `grep -rh "_decision_confirm:" localization/english | shuf -n 10`).
2. Write the name last for decisions and modifiers, first for concepts (the concept name is the term itself).
3. Count words against the table of the section.
4. Check voice (1.1), case and end punctuation (1.2), links on the first mention, `#…#!` closed, scopes instead of names and pronouns (1.3).
5. Check the hallmarks (1.4). Read the tooltip as a player who has not read the plan: is the mechanic clear?
6. Check that every term is the same as in the other strings of the mod.

## 8. Reviewing existing text

Report per string: key, kind, word count against the range, voice, case and end punctuation, missing or double links, hard-coded names or pronouns, hallmark hits (quoted). Then give a corrected version. Keep the meaning and the mechanics; change only the wording.
