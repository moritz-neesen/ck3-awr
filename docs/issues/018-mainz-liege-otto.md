# 018 - `c_mainz`: liege changed from `e_hre` to `d_et_mainz`

- Status: open
- Type: test
- Priority: 4 (1 = first)
- Depends on: -
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

Vanilla 1.21 history: `c_mainz` (holder 20256, ecclesiastical) now has the liege `d_et_mainz`, not `e_hre`.
`zz_awr_middle_europe_decisions.txt` and the Otto story use Mainz. Check that our triggers do not expect a direct
vassal of the emperor.
