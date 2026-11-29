# 004 - Fatimid crisis: famine effects use development

- Status: open
- Type: break
- Priority: 1 (1 = first)
- Depends on: -
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

## Problem
`common/scripted_effects/awr_famine_effects.txt`:
- lines 167, 171: `development_level > 0`
- line 193: `change_development_level = -$DEV$`

Both names are removed. 1.21: `prosperity_level`, `change_prosperity_level`.

Text: `AWR_FAMINE_IMPACT_EFFECTS` (`awr_fatimid_l_english.yml:81`, `awr_fatimid_l_german.yml:81`) says
"development loss" / "Entwicklungsverlust".

## Open point
The size of `DEV`: compare the prosperity scale of 1.21 with the old development scale (vanilla history still uses
the same numbers, for example Naples 20, thus the scale is probably the same; verify).

## Done when
A famine event lowers prosperity in an Egyptian county, and both texts use the vanilla 1.21 word.
