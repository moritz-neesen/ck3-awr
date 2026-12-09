# AWR conventions for texts and scripts

## Texts (localization)
- English style rules with vanilla numbers: skills `ck3-event-writing` (events) and `ck3-ui-text` (decisions, tooltips, concepts, modifiers, toasts, contracts) in `.claude/skills/`.
- Every key exists in German **and** English, with a real translation in each language (also titles, chapter and event names).
  Exceptions: proper names, Latin ("Pax Mundi", "Omnes viae Romam ducunt", mottos) and pure script expressions.
  Check: `python3 tools/check_loc.py`
- Use game concepts (blue hover tooltips) in all player-facing texts: tooltips, story texts, decision texts.
  - Prefer vanilla concepts: `[primary_heir|E]`, `[dynasty|E]`, `[head_of_faith|E]`, `[strong_hook|E]`, `[realm|E]`, `[decision|E]`, …
    List: `game/common/game_concepts/*.txt`, names in `game_concept_<key>`.
  - Other word form: `[Concept('matrilineal','matrilineare')|E]`.
  - Own concepts only if vanilla has none: `common/game_concepts/awr_game_concepts.txt`.
- Do not show technical words such as "points" to the player.
- Title names from the game: `[GetTitleByKey('e_italy').GetName]`. Vanilla decision names: `$unify_italian_empire_decision$`.
- Status lines: `@check_icon! #P …#!` (good), `@warning_icon! #X …#!` (problem).

## Files
- UTF-8 with BOM. Own files start with `awr_`, overrides of vanilla objects with `zz_awr_` (see `override_rules.md`).

## Text style (perspective and address)
Follows vanilla (checked in 1.20.1.1, for example `grand_ambitions.0001`, `story_cycle_martial_lifestyle_warhorse_desc`, `CID_LIEGE`, `HOSTAGE_STORY_PRACTICAL_INFORMATION_STRING`).

| Text | Perspective | German | English |
|---|---|---|---|
| Event texts (`desc`, titles, options) | Narrative, first person of the character. No game concepts, no `#V` numbers, no hints. | ich / mein | I / my |
| Hints for events | In a `custom_tooltip` on the option | Ihr / Euer / Euch (capitalised) | you / your |
| Story description and chapter goal (first sentence) | First person of the character | ich / mein | I / my |
| Story window: hints, rules, status lines, labels, counter tooltips | Second person, as vanilla | Ihr / Euer / Euch (capitalised) | you / your |
| Decisions: tooltips, goal conditions | Second person, as vanilla | Ihr / Euer / Euch (capitalised) | you / your |
| Game concepts, modifiers, traits | Third person, as vanilla ("A … is", "This character …"); "you" only for a rule that addresses the player | er / sie / dieser Charakter | this character |
| Direct speech in events | As the speaker would talk: servants and subjects use "Ihr" to the character, lovers may use "du" | | |

Never address the player with "du" in German UI texts.

## German game concepts: grammar
`[concept|E]` always shows the fixed vanilla text (mostly nominative singular), for example
`hook` = "Druckmittel" (neuter), `strong_hook` = "Starkes Druckmittel", `lover` = "Affäre" (feminine),
`nomad` = "Nomade", `the_great_steppe` = "Große Steppe", `powerful_family` = "mächtige Familie".
Check gender and case of the concept text in `localization/german` before you write the article.
If the sentence needs another form, use `[Concept('key','gebeugte Form')|E]`,
for example `einer [Concept('powerful_family','mächtigen Familie')|E]`.


## Story window text (chapter stories)

Every chapter text (`awr_<figure>_chapter_<n>_info`) has the same structure:
1. `_head`: `#T Chapter N · Name#!` (finale: `Chapter N · Finale: Name`).
2. `_goal`: one sentence that says WHAT the chapter wants, in first person. No flavour (the story description has it) and no "how".
3. One checklist line for each goal, ✔ (`@check_icon! #P …#!`) or ⚠ (`@warning_icon! #X …#!`), from a custom loc `Awr…Line` in `common/customizable_localization/awr_chapter_custom_loc.txt`. Shared lines: `AwrLineRome`, `AwrLineNaples`, `AwrLineRomanEmperor`, `AwrLineDarAlIslam`, `AwrLinePope`, `AwrLineSeljuk`.
4. `_how` (optional): hints, under a bold heading ("Hint", "Roads to …"). It never repeats the goals.
- Numbers only in one place: if a counter in the window shows the progress, the line has no number.
- The auto-completion note (60 days; Nikephoros I: 3 years) is in the decision tooltip `_decision_tooltip`, not in the window.
- The finale ends with `#weak You always complete the finale yourself. Whoever does it first wins the game.#!`
- Story descriptions: 2–3 sentences of flavour.
- Portraits and counters only for goals of the current chapter.
