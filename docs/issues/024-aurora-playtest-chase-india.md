# 024 - Aurora: test the chase, India, kidnap and convent in game

- Status: open
- Type: test
- Priority: 3 (1 = first)
- Depends on: 019
- Source: `docs/aurora_chapter1.md` (header: "not tested in game"); playtests up to Constantinople

Tested by the user: start, flight, guided first journey, followers up to Constantinople. Kidnap scheme "seemed to
work" on a different machine.

Not tested:
- Capture attempts after the fix of 2026-11 (flag set in the event `immediate`; per-province roll with
  `on_domicile_moved`; 100 % for a player top liege).
- The harder escape (30 days in a safe haven outside the realm of the top liege).
- Handover to Rome, convent, decision to flee, loss of the Nun trait outside Christian lands.
- The chase: Jerusalem, Sinai, Alexandria, Giza, Hijaz, Baghdad, Yazd; haste and scenic route (waypoints, no limit).
- India: Multan, Varanasi, Bodh Gaya, Nalanda, Thanjavur, Adam's Peak, Kollam, Ellora, Somnath.
- Vardan on the road in Anatolia; hunting and practice decisions with their toasts; "Learn to Fight".

Then update the header of `docs/aurora_chapter1.md`.
