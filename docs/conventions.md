# AWR conventions for texts and scripts

## Texts (localization)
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
