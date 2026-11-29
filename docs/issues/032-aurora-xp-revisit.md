# 032 - Aurora: revisit the sight-XP rule after playtesting

- Status: open
- Type: design
- Priority: 3 (1 = first)
- Depends on: 024
- Source: user, 2026-11-29

## Goal (user)
Aurora should gain a lot of experience on her travels, so that at the end of her story she is a threat on the level
of Genghis Khan.

## Current rule (issue 013, `common/scripted_effects/zz_awr_travel_effects.txt`)
| Visited sights | Vanilla 1.21 | Aurora while landless |
|---|---|---|
| under 10 | full XP | full XP |
| 10 | / 2 | full XP |
| 20 | / 3 | / 1.5 |
| 30 | / 4 | / 1.5 |
| 40 | / 5 | / 2 |
| 60 | / 5 | / 2.5 |
| 80 | / 5 | / 3 |
Once she is landed, the vanilla rule applies.

## To do after the playtest (issue 024)
- Count the sights she visits by the end of the chase (Chapter II) and of India, and the lifestyle XP and perks she
  has at that time.
- Compare with the target: a ruler who can carry a Great Conqueror / Genghis-Khan-like campaign at the end of her story
  (skills, perks, traits; see `docs/aurora_chapter1.md` and the scenario document for her later chapters).
- Then decide: keep, soften further (higher thresholds, smaller divisors, no reduction at all for her), or give
  XP through other sources (follower gifts, chapter rewards, visions).
