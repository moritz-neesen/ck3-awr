# 038 - Test scripts: Nikephoros

- Status: open
- Type: work
- Priority: 4 (1 = first)
- Depends on: 033
- Source: user request 2026-12-06

## Chapters (code: `awr_chapter_effects.txt`, `awr_chapter_triggers.txt`)
I · Das Haus Botaneiates (powerful family, held 36 months; counters `awr_powerful_months`, `awr_threat_months`) ·
II · Purpur (emperor in Constantinople; yearly rising chance of vanilla "Grand Ambitions") ·
III · Die heidnische Grenze (Seljuk empire gone, Theodosian borders) · IV · Finale.

## Jump points and actions
| Script | Effect |
|---|---|
| `awr_nik_powerful` | His house becomes a powerful family (house power above the define) |
| `awr_nik_months_35` | `awr_powerful_months` = 35: the chapter completes next month |
| `awr_nik_rise` / `awr_nik_threat` | Fire `awr_nikephoros.1` / `.2` now (cooldowns cleared) |
| `awr_nik_ambitions` | Fire vanilla `grand_ambitions.0001` now (its own checks apply) |
| `awr_nik_emperor` | He holds `e_byzantium` |
| `awr_nik_seljuks_gone` | Destroy the Seljuk empire; set the Theodosian marker modifier |

Shared scripts (033).
