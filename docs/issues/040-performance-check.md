# 040 - Performance: check the code for anything that slows the game

- Status: open
- Type: work
- Priority: 2 (1 = first)
- Depends on: -
- Source: user, playtest 2026-12-06 ("the game has slowed down remarkably")

## Already found and fixed (2026-12-06)
- **Error spam while a window is open.** `awr_byz_spawn_contracts_effect` and two test effects used local variables
  in `while` and `if` limits. The game builds tooltips again and again while an event or decision is visible, and each
  time it wrote 3 errors to `error.log` (1,248 + 720 + 528 + 528 lines in one session). Writing errors is slow.
  Fix: list `awr_byz_created` and `while = { count = 12 }`; test effects without local variables (`STATION` parameter).
- **Contracts:** up to 3 new contracts every 15 days (see commit 52b01e7); now at most every 60 days.

## Candidates to check
| Area | What runs | How often |
|---|---|---|
| Debug log | `awr_log_effect` writes `debug_log_scopes = yes` (all scopes) for each AWR line; `debug.log` was 3.6 MB | each logged step |
| Debug mode | `-debug_mode` itself makes the game slower (vanilla checks, tooltips) | always in tests |
| Aurora | `on_domicile_moved` → `awr_aurora_step_effect` (followers, POI, Hunted roll, quest) | each province of travel |
| Aurora | travel pulse `awr_aurora.1` | every 2 days |
| Aurora | scenic route: `every_province` with distance values (`awr_quest_add_waypoints_effect`) | each scenic departure |
| Contracts | `every_ruler` near Constantinople | at most every 60 days |
| Stories | 5 story cycles, monthly and 30-day effect groups (Nikephoros: house power score, rivals) | monthly |
| Fatimid crisis | famine situation, `awr_fatimid.2` | every 3 days (max. 3 years) |
| Diwan | 322 files: own on_actions, situations (Caliphate), monthly effects, `iqta_diwan_authority_modifiers_refresh_effect` (errors in `error.log`) | monthly / yearly |
| Errors | any other repeated line in `error.log` | - |

## Method
1. Same save, same speed: measure days per minute (a) with AWR, (b) with AWR but without the Diwan files (test copy),
   (c) vanilla 1.21. Without `-debug_mode` for the measurement.
2. Sort `error.log` by file and line (`grep -o 'file: .* line: [0-9]*' | sort | uniq -c | sort -rn`); fix each repeated error.
3. Make `awr_log_effect` cheap: no `debug_log_scopes` by default, or switch the log off with a game rule / global variable.
4. Check each candidate above: run only when needed (flags, chapter, player only), smaller loops, `any_` before `every_`.
