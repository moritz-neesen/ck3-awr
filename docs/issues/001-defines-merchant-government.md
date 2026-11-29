# 001 - Add `merchant_government` to our GOVERNMENT_TYPES define

- Status: done (not tested in game)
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

## Done (2026-11-29)
`"merchant_government"` added before `"iqta_government"` in `common/defines/iqta_defines.txt`, marked `# AWR`.
Not yet tested in game (issue 019). Issue 007 replaces this file with the new Diwan version, which has the entry too.
