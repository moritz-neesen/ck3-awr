# 021 - Nizar chapter II: test in game

- Status: open
- Type: test
- Priority: 3 (1 = first)
- Depends on: 019
- Source: `docs/plan_nizar_chapter2.md` (status: steps 1-3 built 2026-10-25, not tested)

Built, not tested in game: Turkish Guard and regent power 90, secret, scheme, story window, decisions, revolt war,
counter-move.

Technical risks that are still open (section 11 of the plan):
- Own secret type: criminal reason and hook on exposure.
- Clamp in our copy of `update_diarchy_swing_with_perspective_effect` (vanilla object not changed in 1.21).
- New regent search after `end_diarchy`: check that no new regent follows.
- Own scheme type (structure as `sway_scheme`) and its interaction.
- Fallback B for the revolt war (`add_defender`) is not built; way A is tested.

1.21: the secret notification effect `secret_exposed_notification_effect` changed (-1 +21), councillor positions
changed (+13 each), `male_only_law` +45. Read these diffs before the test.
