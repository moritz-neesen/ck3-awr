# Nizar (Chaos): chapter story "Der Erbe des Imams" / "The Imam's Heir"

Status: built 2026-10-25. Chapter I and the chapter II ouster/war/abdication tested in game. Character: vanilla 41706 (Abu Mansur al-Nizar), Diwan governor of Jerusalem.

## Start situation
- The Great Hardship (famine situation, `docs/fatimid_crisis.md`).
- The Caliph's mother Rasad is the power behind the throne.
- The Turkish troops grow restless (missing pay → Nasir al-Dawla's revolt).

## Chapters

| # | Name (DE / EN) | Goals (triggers in `common/scripted_triggers/awr_chapter_triggers.txt`) |
|---|---|---|
| I | Chaos im Kalifat / Chaos in the Caliphate | Famine over: `global_var:awr_famine_situation` no longer exists (project done or time out). `influence_level >= 3`. He holds every de jure county of `d_palestine` himself (vanilla: Jerusalem, Gaza, Jaffa). |
| II | Der Machtkampf / The Power Struggle | Independent, holds `k_egypt` or `e_arabia`, and holds `d_shiite` (Imam; after the Dar al-Islam `h_dar_al_islam`). No active regency (`regency`, `temporary_regency`, `nomad_regency`). Nasir al-Dawla is dead or imprisoned. Mechanics: `docs/plan_nizar_chapter2.md`. |
| III | Befehlshaber der Gläubigen / Commander of the Faithful | Holds `e_arabia` (no holder in 1066, must be created). `c_baghdad` in the realm. `awr_seljuk_empire_gone_trigger`. |
| IV | Finale: Dar al-Islam | Holds `h_dar_al_islam` (any way) + Rome in the realm, 10 years without a break. |

Chapters I–III close by decision, or automatically after the goal is true for 60 days. The finale only by decision.
The texts do not mention the conflict with Nikephoros (on purpose).

## Events of the later chapters (once each, `awr_nizar.36`–`.41`)
| Event | When | Result |
|---|---|---|
| .36 The Imamate Was Promised to Me | Nasir falls while another Fatimid (brother) is Caliph | pressed claim on `k_egypt`; `d_shiite` follows when Nizar takes `k_egypt` (`on_title_gain`) |
| .37 A Letter from Baghdad | chapter III, 25 %/month | pressed claim on `d_baghdad`; piety, or gold for the dais |
| .38 The Khutba in Baghdad | `c_baghdad` in the realm (III or IV) | piety or prestige |
| .39 The Sultan's Envoys | chapter III after .37, 5 %/month | refuse (prestige, Sultan −30) or 5-year truce |
| .40 Letters from Palermo | chapter IV, 10 %/month | pressed claim on `d_sicily`, or gold for piety |
| .41 The Imam in Rome | `c_roma` in the realm (IV) | prestige, or piety and dread |

Caliph al-Mustansir (3096): base health 7 (history override), so that he usually lives through chapter II.

## Story window
- Counters: counties of Palestine (I), share of `e_arabia` de jure counties in the realm (III), finale months.
- Portraits: the Caliph (II, while not Nizar), Nasir al-Dawla (II, while alive), the Seljuk sultan (III).
- Chapter II: support counter, Guard counter, lists "Loyal to you" and "Known supporters of Nasir" (shown when not empty).
- One icon per chapter (bread, Turkish helmet, turban with crescent, eight-pointed star).
- Goal lines with ✔/⚠ per goal (custom loc `AwrNizar*Line`).

## Files
`common/story_cycles/awr_story_nizar.txt`, Nizar sections in `awr_chapter_triggers.txt`, `awr_chapter_effects.txt`,
`awr_chapter_decisions.txt`, `awr_chapter_custom_loc.txt`, `events/awr_chapter_events.txt` (`awr_chapter.41`–`.43`),
`events/awr_victory_events.txt`, `localization/*/awr_chapter_l_*.yml`, `awr_victory_l_*.yml`; created in `awr_on_game_start_after_lobby`.

## Tests
1. Game start as Nizar: story in the situations list and banner; chapter I lines show; counter 1/3.
2. Console: run `awr_famine_end.txt` → famine line turns ✔.
3. Influence level: check that the influence line works for a Diwan governor.
4. Chapter II: `run awr_nizar_ch2.txt`; tests in `docs/plan_nizar_chapter2.md`.
5. Chapter III: counter for `e_arabia`; `error.log` free of `every_de_jure_county` errors.
