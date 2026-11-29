# 006 - Merge `gui/hud.gui` with vanilla 1.21

- Status: done (not tested in game)
- Type: merge
- Priority: 2 (1 = first)
- Depends on: -
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

## Problem
`gui/hud.gui` is a full copy. Vanilla changed 810 lines. Our copy differs from 1.20 in 8 diff lines (3 AWR markers).
Our copy still uses removed names: `map_mode_1`..`map_mode_20`, `InGameBottomBar.ShouldShowBlocInHUD`,
`GetPlayer.GetLiege.GetDiarchy`, `county_development`.

## Fix
Take the 1.21 file and apply the AWR lines (story banner) again.

## Done when
The HUD shows the 1.21 map modes and trade elements, and the AWR story banner.

## Done (2026-11-29)
Three-way merge of the whole file, no conflict. `gui/hud.gui` is now vanilla 1.21.0 + our 5 header lines + the
3 lines of `awr_story_banner` (still the first element of `in_progress_systems`); 8 diff lines against vanilla 1.21.
Correction: `GetPlayer.GetLiege.GetDiarchy` is not removed; vanilla 1.21 still uses it (false hit of the token scan).
Not yet tested in game (issue 019).
