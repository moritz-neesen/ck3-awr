# 033 - Test scripts: common base for all characters

- Status: in work (built 2026-12-06, not tested in game)
- Type: work
- Priority: 3 (1 = first)
- Depends on: -
- Source: user request 2026-12-06 ("test commands to skip through steps and phases quickly")

## What exists
Console scripts in the CK3 user folder `Documents/Paradox Interactive/Crusader Kings III/run/` (console: `run <file>`).
They are **not in the repository**, and some are out of date:

| Script | Effect | Problem |
|---|---|---|
| `awr_goto_1` … `awr_goto_5` | Jump to chapter N of the own story (no event, no toast; finale counter 0) | No Nizar. Aurora: sets only the chapter number, no flags (for example `awr_aurora_escaped`), so the chapter goals and events do not match |
| `awr_next` | Complete the current chapter (event, toast, reward) | No Nizar; Aurora has 6 chapters now (finale = 6) |
| `awr_hold` | Finale counter to 120 months | No Nizar |
| `awr_win` / `awr_unwin` | Win at once / remove the stored winner | Aurora uses chapter 5 as finale (now 6); no Nizar |
| `awr_naples_skip` | Naples: jump to the deathbed (`awr_naples.4`) | - |
| Fatimid crisis, famine, Nizar ch. II, Saxony, guard/MAA/war tests | see 037 and 036 | - |

Debug output: `awr_log_effect` (`AWR:` lines in `debug.log`).

## Decision needed: run scripts or debug decisions
- **Run scripts** (exist): no mod code, invisible in normal games. Need the console (debug mode) and the file names.
- **Debug decisions** (`is_shown = { debug_only = yes }`): a click in the decision window, with tooltips. Need mod code and loc.
Proposal: keep run scripts for one-off jumps; add debug decisions only for the steps that a tester uses often.

**Decision 2026-12-06 (user):** build the run scripts first, the debug decisions on top of them.
Structure that follows from it:
- All test logic is in scripted effects in the mod: `common/scripted_effects/awr_test_effects.txt`, one effect per step
  (`awr_test_<name>_effect`). They use only mod and vanilla effects, so the repository has all the logic.
- A run script is one line: `awr_test_<name>_effect = yes`. The run scripts stay thin and need no update when the logic changes.
- Later, a debug decision (`is_shown = { debug_only = yes }`) calls the same effect. No second copy of the logic.

## Work
1. Move the scripts into the repository (`tools/run/`), with a sync note (copy to the CK3 `run/` folder) or a small sync script.
2. Shared scripts for all six characters: `awr_goto_N`, `awr_next`, `awr_hold`, `awr_win` (add Nizar and Norbert; Aurora finale = 6).
3. New shared scripts:
   - `awr_state`: write all AWR flags, variables and the story state of the player to the log.
   - `awr_refill`: gold, prestige, piety, provisions to useful values.
4. A list of all scripts with one line each in `docs/testing.md` (or in this issue's successor).
5. Rule: a `goto` script sets the **same state** that the normal play gives at that point (flags, variables, followers),
   not only the chapter number. Each character issue (034–039) lists the states.

Character issues: 034 Aurora, 035 Mathilde, 036 Otto, 037 Nizar and the Fatimid crisis, 038 Nikephoros, 039 Norbert.

## Built 2026-12-06
- `common/scripted_effects/awr_test_effects.txt`, `events/awr_test_events.txt`, `tools/run/` (one-line scripts), `tools/sync_run.sh`,
  `docs/testing.md` (list of all scripts).
- Shared: `goto` 1–6, `next`, `hold`, `win`, `unwin`, `state`, `refill` – now with Nizar; Aurora finale = 6.
- The old scripts of the Fatimid crisis, Nizar and Otto are copied into `tools/run/` unchanged (036, 037 move them into effects).
- Open: test in game; then mark done.
- 2026-12-06 (user: "turn the existing ones into debug decisions"): one debug decision **AWR Test Menu**
  (`common/decisions/awr_test_decisions.txt`) opens event menus `awr_test.10` – `.15` with all existing scripts
  (one decision per script would fill the decision list with more than 40 entries). Loc: `awr_test_l_*.yml`.
