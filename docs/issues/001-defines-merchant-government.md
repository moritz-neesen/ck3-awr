# 001 - Add `merchant_government` to our GOVERNMENT_TYPES define

- Status: open
- Type: break
- Priority: 1 (1 = first)
- Depends on: -
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

## Problem
`common/defines/iqta_defines.txt` replaces the vanilla list `NGovernment.GOVERNMENT_TYPES`. Vanilla 1.21 added
`"merchant_government"` at the end. Our list does not have it.

## Fix
Add `"merchant_government"` before `"iqta_government"`. The new Diwan file also has `"iqta_desert_government"`;
that entry comes with issue 007.

## Done when
`error.log` has no government-type error at game start, and merchant houses exist in 1066.
