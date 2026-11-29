# 003 - Fatimid crisis: famine situation uses removed modifier keys

- Status: open
- Type: break
- Priority: 1 (1 = first)
- Depends on: -
- Source: `docs/compat_1_21.md` (scan 2026-11-29, CK3 1.20.1 -> 1.21.0)

## Problem
`common/situation/situations/awr_famine.txt`, in both phases:

| Removed | Lines | 1.21 |
|---|---|---|
| `tax_mult = -0.2` | 136, 143, 178, 185 | `all_tax_mult` |
| `development_growth_factor = -0.25` | 137, 144, 179, 186 | `prosperity_growth_factor` |
| `county_opinion_add = -10` | 138, 145, 180, 187 | `popular_opinion_add` |
| `monthly_county_control_growth_factor = -0.25` | 133, 175 | `monthly_control_change_mult` |
| icon `county_modifier_development_negative.dds` | 127, 169 | `county_modifier_prosperity_negative.dds` |

## Open point
Popular opinion has the range -4..+4 in 1.21. `-10` must become about -1 or -2. Look at a vanilla 1.21 disaster
modifier (`tgp_natural_disaster`) for the usual size before we set the number.

## Done when
No "unknown modifier" line for `awr_famine` in `error.log`; the famine modifiers show in the county tooltip.
