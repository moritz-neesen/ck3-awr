# 025 - Norbert (Lukas): build the story (chapters, visions, story cycle)

- Status: open
- Type: work
- Priority: 3 (1 = first)
- Depends on: 011, 016, 018
- Source: scenario document "Alle Wege führen nach Rom – CK3-Szenario" (section "Lukas – Norbert von Salm", step 8 of its check list); `docs/research_mathilde.md:43`; `docs/research_chapter_system.md:110`

Corrected 2026-11-29: the first version of this issue said that no plan exists. That was wrong. The plan is in the
scenario document; only the code is missing.

## What exists in the mod
- Character `awr_norbert` (`history/characters/awr_characters.txt`): house Salm, born 1041.6.6, Franconian, Roman rite;
  Zealous, Ambitious, `lunatic_1` (not inherited), Flagellant, `lifestyle_mystic`, `lifestyle_scholar`,
  `education_learning_4`. Fixed look (`awr_norbert_dna`, portrait modifier with the linen cloth).
- Start as a landless adventurer with a camp in Mainz: title `d_laamp_awr_norbert` "Barfüßige Prediger" /
  "Barefooted Preachers", coat of arms `awr_salm`.
- History help for chapter III: Wied (province 2690) has a temple holding, so that Archbishop Siegfried of Mainz
  (20256) fulfils the condition of "Purchase Sacred Land".

## What does not exist
No story cycle (`awr_story_norbert`), no chapter triggers, no chapter decisions, no events, no visions, no texts.
All other five players have these.

## Plan (from the scenario document)
| Chapter | Goal | Vision at the start |
|---|---|---|
| I · Exi de terra tua | Piety level 3 | A voice sends him barefoot onto the road. |
| II · Die Stimme im Dom | Contract for a bishop done (Mainz preferred), bishop on the Roll of Patrons | A shepherd with a golden staff is in need. |
| III · Das Land der Heiligen | Prince-bishop by "Purchase Sacred Land" | A prince who loves silver more than stones gives away an altar. |
| IV · Der rote Hut | Cardinal ("Request Cardinalate") | A cloak in the colour of blood waits in Rome. |
| V · Servus Servorum Dei | Pope | A chair without a lord, seventy voices in the dark. |
| VI · Die zwei Lungen | Schism mended ("Mend the Great Schism Through Diplomacy") | A body that breathes with one lung; the brother in the East. |
| Finale · Regnum Dei | "Proclaim the Kingdom of Heaven", Jerusalem and Rome held for 10 years | A city of gold, guarded by a lion; an emperor kneels. |

Visions (step 8 of the check list, open): each vision selects a real target by script (ruler, bishop, cardinal); the
text stays in images, the portrait shows the real person; the tooltip of the chapter decision repeats the hint; after
5 years without progress a clearer vision; Lunatic makes the visions wilder, Flagellant gives a penance option against
stress. The visions are never mechanically false.

Checked rules in the document (for 1.20):
- "Purchase Sacred Land": independent adventurer, piety level 3, not Gallowsbait; 250 piety plus gold; the seller is
  on the Roll of Patrons, Catholic, holds 2 or more counties and one county with a temple outside his capital.
- "Request Cardinalate" (`request_clerical_elector_title_interaction`): only for a cleric ruler with theocracy or
  holy order government, thus from chapter III on. Acceptance values are in the document.
- Conflict with Mathilde: if Norbert is Pope he is a player, thus Mathilde cannot make him her puppet. Her chapter II
  is a race against his chapter V.

## 1.21: check before the build
- Adventurers are base game; gold is about one quarter (cost of "Purchase Sacred Land").
- `c_mainz` now has the liege `d_et_mainz` (issue 018): does Siegfried still fulfil the seller conditions?
- Rome is split (issue 011): the finale "Rome held" uses both counties.
- Guelph and Ghibelline situation (issue 014) acts on the Pope and on papal elections (chapter V).
- The interactions and decisions named above were checked for 1.20 only. Read them again in 1.21.

## Work
1. Recheck the rules in 1.21. 2. Chapter triggers and decisions I-VI and the finale. 3. Story cycle and story window.
4. Visions with script targets. 5. Texts German and English.
