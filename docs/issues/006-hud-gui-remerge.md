# 006 - Merge `gui/hud.gui` with vanilla 1.21

- Status: open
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
