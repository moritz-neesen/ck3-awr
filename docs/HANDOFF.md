# Handoff: AWR mod, state of 2026-12-09

For the next Claude Code session on the CK3 mod "Alle Wege führen nach Rom" (AWR).
Read this file first, then `.claude/skills/awr-implementation/SKILL.md`.

## 1. The user and how to work with him

- Moritz (GitHub `moritz-neesen`, Steam `darkwinggames`). Plays CK3 on a Linux laptop (Bazzite, Steam with Proton).
- **Language:** technical explanations in ASD-STE100 Simplified Technical English, with project vocabulary. Mod text is English and German.
- He decides the design. For a new feature: research first, ask the open questions (with options and a recommendation), then build. When he says "research only", change no mod files.
- He likes parallel work: one sub-agent per GitHub issue, each in its own git worktree (section 6).
- Report what you built, the decisions you took, and what he must test in the game. Nothing is tested in the game unless he says so.

## 2. Project

- CK3 multiplayer scenario, start 15.09.1066, six players, one goal: Rome. Each player has a chapter story (story cycle, chapter decisions, goals, finale; the first to finish the finale wins).
- Characters: Aurora (Moritz, custom character, daughter of Count Sergios of Naples), Mathilde (7757), Otto of Meissen (7060), Nikephoros Botaneiates (1740), Nizar (41706, Fatimid prince, Diwan governor of Jerusalem), Norbert von Salm (custom, adventurer, `awr_norbert`).
- Game version: **CK3 1.21.1.1**. 
- Planning documents (claude.ai, not in the repository):
  - Aurora plan (Claude Doc "Aurora – Plan"): https://claude.ai/artifact/NPWXvk3zLMuPDZ58GsnVr4
  - Scenario document: https://claude.ai/code/artifact/d21ea77d-85e1-4458-9b3c-bacfaa03ed12

## 3. Places

| What | Where |
|---|---|
| Repository | https://github.com/moritz-neesen/ck3-awr (now **public**; branch `main`) |
| Mod folder on the laptop (git clone) | `~/.local/share/Steam/steamapps/compatdata/1158310/pfx/drive_c/users/steamuser/Documents/Paradox Interactive/Crusader Kings III/mod/alle_wege_nach_rom` |
| Local launcher file | `…/Crusader Kings III/mod/alle_wege_nach_rom.mod` (name "Alle Wege führen nach Rom (dev)") |
| CK3 logs | `…/Crusader Kings III/logs/` (`debug.log`, `error.log`, `game.log`) |
| Console run scripts | `…/Crusader Kings III/run/` (copy with `./tools/sync_run.sh`; **empty after the reinstall on 2026-12-09, run it once**) |
| Game files | `~/.local/share/Steam/steamapps/common/Crusader Kings III/game` |
| Vanilla reference copies | `~/ck3_reference/1.20`, `~/ck3_reference/1.21` |
| Proton | `~/.local/share/Steam/compatibilitytools.d/Proton-CachyOS Latest` |
| Steam Workshop item | 3853569229, friends only: https://steamcommunity.com/sharedfiles/filedetails/?id=3853569229 |

`~` is `/var/home/mneesen` (Bazzite).

**Git on the laptop:** the laptop has no GitHub credentials. Because the repository is public, `git pull` works there; `git push` does not. Push from a session that has GitHub access (for example a cloud session), then `git pull` on the laptop. If the repository becomes private again, move commits with `git bundle` files.

On 2026-12-09 the game was reinstalled and the whole CK3 user folder was deleted (mod, saves, settings, launcher playsets). The mod was restored from GitHub; nothing was lost.

## 4. Skills

In the repository (`.claude/skills/`, Claude Code loads them; all six):
- `awr-implementation`: map of the 13 AWR systems, shared helpers, naming, work order for one issue, known traps, **tiger false alarms**. Read before any script change.
- `ck3-event-writing`: event text (title, description, options) in vanilla style, no LLM hallmarks, no game mechanics in event text.
- `ck3-ui-text`: decisions, tooltips, concepts, modifiers, traits, toasts, contracts.
- `ck3-overrides`: how to change vanilla content (file vs key, LIOS/FIOS, priorities, `replace/` for loc); list of AWR overrides in `docs/override_rules.md`.

- `ck3-script-reference`: the game's `script_docs` logs (effects, triggers, modifiers, on_actions, custom loc, data types) plus 53 wiki pages (CC BY-SA 3.0) and `scripts/lookup.py`. Check every effect and trigger name here.
- `ck3-release` (`/ck3-release`): Workshop release – checks, German patch notes, description update, upload with `tools/workshop_upload.sh` after the user's yes. Runs only on the laptop. To refresh the logs after a game update: console command `script_docs`, output in `…/Crusader Kings III/logs/` (steps in its SKILL.md).

Conventions: `docs/conventions.md`. Script and loc files are UTF-8 **with BOM**. Commit messages end with the attribution lines that the session gives.

## 5. Validation

- **ck3-tiger** (https://github.com/amtep/ck3-tiger): the release lags behind the game. Build from `main` with cargo (it supports 1.20.1 and works for 1.21 with some false alarms). Run:
  `ck3-tiger --game <game folder> --json <mod folder> > tiger.json`
  Compare with a run on `main` before your change (by file + key + message); only new findings in your files count. Tiger needs more than 3 GB RAM. False alarms: see the awr-implementation skill (for example `awr_log_effect` "does not need macro arguments", `house_power_score`, `change_prosperity_level`, `holder` in `create_dynamic_title`, strict-scope warnings in vanilla `01_event_backgrounds.txt` and in the Diwan files, which change between runs).
- **Scripted tests** (`tests/`, format `game/tests/_tests.info`): they run only with the console command `scripted_tests <pattern>` in a loaded game; no start option runs them. Keys `awr_*` are read-only checks; keys `awx_*` change the game state (use a test save). On 2026-12-09 `scripted_tests awr` **froze the game** (no log line, no output); the cause is unknown. A test with one vanilla test (`scripted_tests add_character_flag`) would show whether the runner or our tests cause it. The user deferred all test automation. `tools/awr_test_watch.sh` (ydotool, console key Shift+Alt+C) exists for later.
- **In-game jumps:** `tools/run/*.txt` (one line each, `run <file>` in the console, CK3 with `-debug_mode`). Rows in `docs/testing.md`.

## 5a. Optional tools: Paradox Modding Toolkit (pxtk and VS Code)

By JDeffner, GPL-3.0. Two parts:

- **`pxtk` (CLI and MCP server, `pxtk-cli` 0.2.1 on npm, October 2026):** works without VS Code. Install it on the laptop itself, not in the Cowork VM (the language server indexes vanilla and needs memory): Node 22.22.2 or newer, then `npm install -g pxtk-cli@0.2.1` (or `pnpm add -g`). The repository has `.px-toolkit/pxtk.json` (game ck3; the game is found through Steam). Useful for AWR:
  - `pxtk logs checkpoint --output .px-toolkit/before-playtest.json` before a playtest, then `pxtk logs --since .px-toolkit/before-playtest.json --json`: only the new `error.log` lines, grouped with counts and source location (for #40 and every playtest).
  - `pxtk conflicts --json`: which files and keys of AWR collide with the other mods of the playset (Grand Journeys, Sightseer, Hearsay) and which one wins. Add them with `--input` in load order.
  - `pxtk loc check --language german`, `pxtk loc sync --source-language english --language german`: missing German keys as empty entries with the English text as comment (#10).
  - `pxtk search`, `pxtk inspect <name> --kind <kind> --examples`, `pxtk impact <name> --kind <kind>`: who defines and who calls a name, with vanilla examples.
  - `pxtk image convert <png> --to dds`: icons and pictures as DDS.
  - MCP for Claude Code, from the mod folder: `claude mcp add --transport stdio --scope local paradox-toolkit -- pxtk mcp --config "$PWD/.px-toolkit/pxtk.json"`.
  - **Do not use `pxtk validate` for now:** with a tiger that warns about CK3 1.21 it marks the run "unsupported" and refuses baselines. Use the tiger comparison of the awr-implementation skill (section 4).
  - Writers (`create`, `loc set`, `rename`, `edit`, `import`) preview first and apply only with `--write --expect <previewToken>`.
- **VS Code extension "Paradox Modding Toolkit" (`JDeffner.px-toolkit`, 0.6.0 of 2026-11-25, beta, supports CK3 1.21):** scope-aware completion, diagnostics for silent failures (BOM, braces, loc headers), tiger integration, a visual GUI editor, an event graph with an inspector and an event simulator, a coat-of-arms designer, an error.log watcher, and a Workshop panel that uploads **through the running Steam client** (no password, no SteamCMD; description, visibility and change notes as files). Linux use of the Workshop panel is not tested by us. It is a tool for the user in his editor; `tools/workshop_upload.sh` stays the release way for now.

## 6. How the work was done (parallel agents)

For each issue: `git worktree add -b issue-<N>-<key> <dir> main`, one sub-agent per worktree, with a brief:
read the issue (`gh api repos/moritz-neesen/ck3-awr/issues/<N>`; GraphQL is blocked in cloud sessions, use REST) and the skills; keep to the files of the issue; small separate blocks in shared files (on_actions, shared loc, `awr_test_effects.txt`); EN and DE text; tiger against the `main` baseline; commit on the branch, do not push.
The lead then merges the branches into `main` (conflicts were mostly in `docs/testing.md`, `awr_test_effects.txt` and chapter loc: keep both sides, check the braces), runs tiger, pushes, comments on the issue (what was built, decisions, what to test), adds the label `not tested in game` and closes the issue.
Issue dependencies: REST `POST /issues/{n}/dependencies/blocked_by`; sub-issues: `POST /issues/{n}/sub_issues`. Streams for parallel work: #69.

## 7. Done in this session (all merged, none tested in the game)

- **Aurora** (plan sections 6/7, issues #44–#66 except #62): longer prologue, Nikolaos' secret, guided first journey, Hunted to Jerusalem (new east tier), chapter I ends in Jerusalem, follower gifts, one planning option, camp size, work where you are, follower windows, chapter II goal and story window, camp events (Leon, Vardan), the veiled stranger, Somnath vision and confession, China tour, Kaifeng and the Steppe Rider, steppe news, the Murder-Khan, the oath, tribe contracts, war and single combat, chapter V events.
- **Norbert** (#25): chapters I–VI and finale, own rite "Pauperes Christi" (Mendicant Preachers, Vows of Poverty, Mortification of the Flesh; no meat, no alcohol), visions, heresy (recant or defy), six contract kinds, own camp purpose "Preachers", interaction "Preach Your Rite" (no religious heads). Decisions and open points: `docs/plan_norbert.md`.
- **Finale** (#70): all finales checked; one restoration of the Roman Empire per game is intended; Aurora's Great Khaganate stays.
- **Tiger findings** (#71), **Nizar and the Diwan Caliphate** (#9, `docs/research_caliphate.md`): Caliphate kept; AI Nizar protected; no war exemption needed.
- **Hot join:** stories start for AI characters; an AI owner without a player heir passes the story to his primary heir.
- **Workshop:** `tools/workshop_upload.sh` (SteamCMD, friends only, committed state only, own SteamCMD home so the login token stays), `thumbnail.png` (`tools/make_thumbnail.py`). Upload runs only on the laptop by the user. A GitHub Action was discussed and rejected for now (Steam Guard).

## 8. Open work

Open issues on 2026-12-09 (priority 1 = first):
- **#40 Performance (prio 2):** the user saw a slow game. Measure (days per minute with and without parts), sort repeated lines in `error.log`, make `awr_log_effect` cheap. More on_actions and pulses were added since.
- **#62 Aurora D2:** road north and massacre. Replace the body of `awr_road_north_start_effect` (`common/scripted_effects/awr_road_north_effects.txt`) and call `awr_oath_start_effect` at the end. After that: #67 test scripts (blocked by #33), #68 docs.
- **#20 Nizar texts when he is not Caliph** (unblocked by #9; five text cases; use title names, Diwan renames titles).
- **In-game tests:** #24 (Aurora chase, India, kidnap, convent; the road changed since), #21 (Nizar chapter II), #22 (Fatimid crisis), #27 (chapter system in multiplayer). New test points from #9 are in `docs/plan_nizar_chapter2.md` and `docs/fatimid_crisis.md`.
- **Design after playtest:** #41 (contract spawning; now affects every work phase of #52), #32 (sight-XP rule).
- **Test scripts:** #33–#39, #43 (epic).
- **Other:** #30 (scenario check list, steps 10–12: localization check, single tests, Workshop and a session with all), #28 (research documents vs 1.21), #14 (Guelphs and Ghibellines for Mathilde and Otto), #10 (German Diwan texts, 204 of 5633 lines).
- **Norbert, first load:** run `awr_norbert_divergence`. If the divergence of his rite is above the heresy threshold, change "alcohol forbidden" to "alcohol permitted" (keep the tenets). Check "Request Cardinalate" after "Purchase Sacred Land", the land gift, the contracts, the heresy flow.
- **Decided, no work:** Mathilde, Otto and Nikephoros keep only their chapter frame (no new story events).

## 9. First steps for the new session

1. `git pull` and read this file, `.claude/skills/awr-implementation/SKILL.md` and `docs/conventions.md`.
2. Check that the six skills load (section 4) and that tiger can be built.
3. Ask the user which item of section 8 comes first.
