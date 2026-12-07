# Issues

One file for each issue. File name: `NNN-short-name.md`. Numbers are never used again.

Rules:
- Header fields: Status (`open`, `in work`, `done`, `dropped`), Type (`break`, `merge`, `work`, `design`, `test`),
  Priority (1 = first), Depends on.
- When an issue is done: set the status in the file and in this table, and add the commit hash at the end of the file.
- A decision of the user goes into the issue with its date.

## 1.21 compatibility (source: `docs/compat_1_21.md`)

| No. | Title | Type | Prio | Depends on | Status |
|---|---|---|---|---|---|
| [001](001-defines-merchant-government.md) | Add `merchant_government` to our GOVERNMENT_TYPES define | break | 1 | - | done |
| [002](002-naples-holder-date.md) | Naples: Sergios Valerian loses the county to vanilla Sergios V | break | 1 | - | done |
| [003](003-famine-situation-modifiers.md) | Fatimid crisis: famine situation uses removed modifier keys | break | 1 | - | done |
| [004](004-famine-effects-prosperity.md) | Fatimid crisis: famine effects use development | break | 1 | - | done |
| [005](005-remerge-small-overrides.md) | Merge four small `zz_awr_*` overrides with vanilla 1.21 | merge | 2 | - | done |
| [006](006-hud-gui-remerge.md) | Merge `gui/hud.gui` with vanilla 1.21 | merge | 2 | - | done |
| [007](007-diwan-merge-new-version.md) | Diwan: replace the old merged copy with the new version | decision: done / work: open | 2 | - | done |
| [008](008-diwan-plan-b-title-history.md) | Diwan: apply plan B again (title history, no automatic conversion) | work | 2 | 007 | done |
| [009](009-diwan-caliphate-vs-nizar.md) | Diwan: new mechanics (Caliphate situation and others) for Nizar and the Fatimid crisis | design | 3 | 007 | in work |
| [010](010-diwan-german-texts.md) | Diwan: German texts for the new version | work | 4 | 007 | open |
| [011](011-rome-split-both-counties.md) | Rome is split: treat `c_roma` and `c_roma_urbs` as Rome | work | 2 | - | done |
| [012](012-gold-in-line-with-vanilla.md) | Bring our fixed gold amounts in line with vanilla 1.21 | work | 3 | - | done |
| [013](013-aurora-softer-nerfs.md) | Aurora: softer sight-XP rule and softer gold nerfs | design | 3 | 012 | done |
| [014](014-guelphs-ghibellines-mathilde-otto.md) | Use the Guelph and Ghibelline situation for Mathilde and Otto | design | 4 | - | in work |
| [015](015-naples-merchant-houses.md) | Test the Naples Takeover with the new merchant houses | test | 3 | 002 | done |
| [016](016-adventurer-and-merchant-rules.md) | Adventurer rule changes and merchant governments in our triggers | work | 3 | - | done |
| [017](017-follower-gifts-vs-perks.md) | Follower gifts copy perk values that changed | design | 4 | 013 | done |
| [018](018-mainz-liege-otto.md) | `c_mainz`: liege changed from `e_hre` to `d_et_mainz` | test | 4 | - | done |
| [019](019-game-start-verification.md) | Game start check on 1.21 after the fixes | test | 2 | 001, 002, 003, 004, 005, 006, 007, 008 | done |


## Stories and other open work (collected 2026-11-29 from the documents and session notes)

| No. | Title | Type | Prio | Depends on | Status |
|---|---|---|---|---|---|
| [020](020-nizar-texts-not-caliph.md) | Nizar: adapt texts for the case that he is not caliph | work | 4 | 009 | open |
| [021](021-nizar-chapter2-test.md) | Nizar chapter II: test in game | test | 3 | 019 | open |
| [022](022-fatimid-crisis-test.md) | Fatimid crisis: test in game and close the open points | test | 3 | 003, 004, 019 | open |
| [023](023-aurora-chase-after-india.md) | Aurora: continue the chase after India | design | 4 | - | open |
| [024](024-aurora-playtest-chase-india.md) | Aurora: test the chase, India, kidnap and convent in game | test | 3 | 019 | open |
| [025](025-norbert-story.md) | Norbert (Lukas): build the story (chapters, visions, story cycle) | work | 3 | 011, 016, 018 | open |
| [026](026-aurora-plan-doc-sync.md) | Aurora: bring the plan documents up to date | work | 4 | - | open |
| [027](027-chapter-system-open-tests.md) | Chapter system: two open test points | test | 4 | 019 | open |
| [028](028-research-docs-recheck-1-21.md) | Recheck the research documents against 1.21 | work | 4 | 014 | open |
| [029](029-repo-housekeeping.md) | Repository housekeeping: stale git files and the to-delete folder | work | 4 | - | open |
| [030](030-scenario-doc-open-steps.md) | Scenario document: open steps 9 to 12 and its check list | work | 4 | 019, 025 | open |
| [031](031-diwan-mechanics-for-nizar.md) | Evaluate the new Diwan mechanics for the Nizar story | design | 4 | 009, 020 | dropped (in 009) |
| [032](032-aurora-xp-revisit.md) | Aurora: revisit the sight-XP rule after playtesting | design | 3 | 024 | open |

## Test scripts (2026-12-06)

Console scripts (`run <file>`) to jump to steps and phases. Some exist in the CK3 `run/` folder, outside the repository (see 033).

| No. | Title | Type | Prio | Depends on | Status |
|---|---|---|---|---|---|
| [033](033-test-scripts-base.md) | Test scripts: common base for all characters (repository, shared scripts, state dump) | work | 3 | - | in work |
| [034](034-test-scripts-aurora.md) | Test scripts: Aurora (Naples, chapter I, Constantinople, chase, later chapters) | work | 3 | 033 | in work |
| [035](035-test-scripts-mathilde.md) | Test scripts: Mathilde | work | 4 | 033, 014 | open |
| [036](036-test-scripts-otto.md) | Test scripts: Otto | work | 4 | 033, 014 | open |
| [037](037-test-scripts-nizar-fatimid.md) | Test scripts: Nizar and the Fatimid crisis | work | 3 | 033, 009 | open |
| [038](038-test-scripts-nikephoros.md) | Test scripts: Nikephoros | work | 4 | 033 | open |
| [039](039-test-scripts-norbert.md) | Test scripts: Norbert | work | 4 | 033, 025 | open |

## Performance (2026-12-06)

| No. | Title | Type | Prio | Depends on | Status |
|---|---|---|---|---|---|
| [040](040-performance-check.md) | Performance: check the code for anything that slows the game | work | 2 | - | open |

## Playtest follow-ups (2026-12-07)

| No. | Title | Type | Prio | Depends on | Status |
|---|---|---|---|---|---|
| [041](041-revisit-contract-spawning.md) | Aurora: revisit contract spawning in Constantinople | design | 4 | 024 | open |

## Order (2026-11-29)

| Step | Issues | Reason |
|---|---|---|
| 1. Breaks | 001, 002, 003, 004 | small changes; after them the mod starts clean on 1.21 |
| 2. Merges | 005, 006 | out-of-date copies of vanilla objects |
| 3. Diwan | 007, 008 | large change; do it before the game start check |
| 4. Game start | 019 | after steps 1 to 3 |
| 5. Map and rules | 011, 016, 018, 015 | Rome, adventurer and merchant rules, Mainz, Naples |
| 6. Balance | 012, 013, 017 | gold, Aurora, follower gifts, in this sequence |
| 6b. Test scripts | 033, 034, 037 | base first, then the two stories in test; 035, 036, 038 with their tests, 039 with 025 |
| 7. Tests | 022, 024, 032, 021, 027 | Fatimid crisis, Aurora (then her XP rule), Nizar, chapter system |
| 8. Design | 009, 020, 014, 028 | Caliphate and Nizar's texts, then Guelphs and Ghibellines and the research documents |
| 9. New content | 025, 023 | Norbert, then the chase after India |
| 10. Last | 010, 026, 030, 029 | German Diwan texts, documents, scenario steps, housekeeping |

Note: 007 replaces the fix of 001 (the new Diwan `iqta_defines.txt` already has `merchant_government`).
001 is only the quick fix so that the mod starts before 007.
