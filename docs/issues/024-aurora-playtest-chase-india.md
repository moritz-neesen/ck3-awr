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
- Playtest 2026-11-30: no capture attempt on the whole road to Constantinople. Cause: the 45-day start pause covered most
  of the Italian land leg, and there is no roll at sea. Fix: pause 20 days (7 days after **Which Way?**), first attempt certain.
  Test: one attempt on the land leg to Sicily or Ravenna; the AI seizes; the war and the escape work.
- Dobroslav's 500 provisions: enough to reach Constantinople, but only just.
- After the Hagia Sophia: **An Empty Purse** (`awr_road.10`), contracts near Constantinople (spawn, count, types valid for
  Byzantine employers), check every 15 days (`awr_road.12`), **The Road South** (`awr_road.11`), travel to Jerusalem, `awr_quest.1` on arrival.
- The harder escape (30 days in a safe haven outside the realm of the top liege).
- Handover to Rome, convent, decision to flee, loss of the Nun trait outside Christian lands.
- The chase: Jerusalem, Sinai, Alexandria, Giza, Hijaz, Baghdad, Yazd; haste and scenic route (waypoints, no limit).
- India: Multan, Varanasi, Bodh Gaya, Nalanda, Thanjavur, Adam's Peak, Kollam, Ellora, Somnath.
- Vardan on the road in Anatolia; hunting and practice decisions with their toasts; "Learn to Fight".

Then update the header of `docs/aurora_chapter1.md`.
