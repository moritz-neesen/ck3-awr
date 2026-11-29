# 014 - Use the Guelph and Ghibelline situation for Mathilde and Otto

- Status: open (decided, not built)
- Type: design
- Priority: 4 (1 = first)
- Depends on: -
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

## Decision (2026-11-29)
Keep the vanilla situation and use it for Mathilde and Otto.

## Facts
- `history/situations/gdp_guelphs_ghibellines_history.txt` starts `guelph_ghibelline` on 1059.4.13, phase
  `in_nomine_domini` (needs the Silk and Silver DLC, `has_gdp_dlc_trigger`). A history effect of 1059.8.23 uses
  Robert Guiscard (1128) and Pope Nicholas II (7940).
- Catalysts: excommunication of the emperor, antipope, lay investiture, papal election interference, Rome occupied,
  imprison / abduct / murder of the other party, wars between the parties.
- New schemes and events: `gdp_guelph_ghibelline_scheme.*`.

## Questions
- Which party do Mathilde, Otto, the Pope and Naples have at start? Does it fit `docs/research_mathilde.md` and
  `docs/research_otto.md`?
- Which chapter goals can use phases or catalysts of the situation?
- Do the catalysts "abduct / imprison" fire when a ruler captures Aurora for the Pope?
- All six players need the DLC, or the story must work without the situation.

## First step
Read the situation file and write a summary of phases, parties and outcomes here.

## Summary of the situation (2026-11-29, vanilla 1.21)
Files: `common/situation/situations/gdp_guelph_ghibelline_situation.txt`, `history/situations/gdp_guelphs_ghibellines_history.txt`,
`common/decisions/dlc_decisions/gdp/gdp_guelph_ghibelline_decisions.txt`, `game_start.txt` (lines about 2725-2745).
- Needs the Silk and Silver DLC (`has_gdp_dlc_trigger`, DLC031_EP5; the host has it). Started in history on 1059.4.13.
- Region: kingdoms k_italy, k_romagna, k_sardinia, k_bavaria, k_venice. Participants must have their realm (or
  domicile) in the region and be landed, merchant or republic. Groups: Guelph leader, Ghibelline leader, Guelph members,
  Ghibelline members, undecided, outsiders. Opposite groups: -30 opinion.
- 1066 start: Emperor Heinrich IV (1316) = Ghibelline leader, Pope Alexander II (2008) = Guelph leader; about 5
  Ghibelline members are picked at random. Robert Guiscard gets the new duchy of Calabria. Later Popes and Emperors take
  over the leader role on title gain (`title_on_actions.txt`).
- Phases: two prelude phases first ("Papal Resurgence" in 1066, then "Dictatus Papae"), then the real conflict
  ("Agitation", "Guelph Advantage", "Ghibelline Advantage", "Repose"). Phases move by catalyst points: antipope,
  excommunication of the Emperor, lay investiture, Pope-Emperor rivalry, Rome occupied, wars, imprison / murder / abduct
  / execute between parties (raise); Emperor crowned by the Pope, excommunication lifted, cross-party marriage (lower).
- Members get "involvement" for actions against the other side; there are own decisions, a "switch sides" scheme,
  a recruit-partisan interaction and a CB to displace a ruler of the other party.

## Our characters
- Mathilde (Tuscany, k_italy): inside the region, thus a participant (undecided or member). Historically the leading
  Guelph. Her chapter II "Canossa" (Pope as puppet) is about the same conflict.
- Otto von Meißen: outside the region (Meißen), thus not a participant unless he gets land in the region. His chapter IV
  "Investiture" (Pope as puppet) is about the same conflict; the Emperor is the Ghibelline leader.
- The Pope is the Guelph leader. Aurora's papal bull and the hunters are not part of the situation (Aurora is landless).
- Norbert (if Pope) becomes the Guelph leader.

## Proposals (decision needed)
1. Mathilde starts as a Guelph member (or leader-to-be) by script at game start.
2. Mathilde chapter II: add "Guelph Advantage" phase as an alternative goal to "Pope as puppet". This also solves the
   open race with Norbert (a player Pope cannot be her puppet).
3. Otto chapter IV: add "Ghibelline Advantage" phase as an alternative goal; or give him a way into the situation
   (he is outside the region).
4. Or keep the situation only as background, with no link to the chapters.

## Decision (2026-11-29)
Proposals 1-3 accepted: Mathilde is a Guelph member from game start; her chapter II also completes with the phase
"Guelph Advantage" (second way, beside the Pope as puppet); Otto's chapter IV also completes with "Ghibelline Advantage",
or he gets a way into the situation (to be designed; he is outside the region). Not built yet.
