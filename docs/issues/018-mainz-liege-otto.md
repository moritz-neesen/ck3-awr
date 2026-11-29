# 018 - `c_mainz`: liege changed from `e_hre` to `d_et_mainz`

- Status: done
- Type: test
- Priority: 4 (1 = first)
- Depends on: -
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

Vanilla 1.21 history: `c_mainz` (holder 20256, ecclesiastical) now has the liege `d_et_mainz`, not `e_hre`.
`zz_awr_middle_europe_decisions.txt` and the Otto story use Mainz. Check that our triggers do not expect a direct
vassal of the emperor.

## Done (2026-11-29, no change needed)
Siegfried of Mainz (20256) holds `c_mainz`, `c_sayn` and `d_et_mainz` in 1.20 and 1.21; only the liege of `c_mainz`
in the title history is now his own `d_et_mainz` (same realm). `c_sayn` (with Wied, province 2690, our temple) is
unchanged. AWR uses `c_mainz` only as the capital of Norbert's camp title. Norbert's "Purchase Sacred Land"
conditions (2 counties, temple county outside the capital) still hold. No Otto trigger uses Mainz.
