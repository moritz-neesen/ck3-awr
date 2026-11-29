# 014 - Use the Guelph and Ghibelline situation for Mathilde and Otto

- Status: open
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
