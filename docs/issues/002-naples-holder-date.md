# 002 - Naples: Sergios Valerian loses the county to vanilla Sergios V

- Status: done (not tested in game)
- Type: break
- Priority: 1 (1 = first)
- Depends on: -
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

## Problem
Vanilla 1.21 moved the holder entry of `c_napoli` from `1053.1.1` to `1053.4.1` (and `968.1.1` to `969.1.1`).
Our entry in `history/titles/awr_titles.txt` is `1053.1.2`, which is now earlier than vanilla. Thus Sergios V (20498)
is count in 1066.

## Fix
Change our date to `1053.4.2` and update the comment in the file.

## Done when
`awr_sergios` holds `c_napoli` at game start.

## Done (2026-11-29)
`history/titles/awr_titles.txt`: date `1053.1.2` -> `1053.4.2` (one day after the vanilla 1.21 entry), comments updated.
Not yet tested in game (issue 019).
