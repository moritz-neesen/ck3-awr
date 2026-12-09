# Alle Wege führen nach Rom

CK3-Mod für unsere Multiplayer-Runde. Start am 15.09.1066, sechs Spieler,
ein Ziel: Rom. Jeder Spieler hat eine Kette von Kapiteln (Decisions), das
letzte Kapitel ist der Sieg. Die Planung steht im Szenario-Dokument:
https://claude.ai/code/artifact/d21ea77d-85e1-4458-9b3c-bacfaa03ed12

Für CK3 **1.21.1.1**. Alle Spieler brauchen die DLCs **Roads to Power** und **By God Alone** (Norberts Geschichte).

---

## WICHTIG für alle Mitspieler

Alle brauchen **exakt dieselbe Version** der Mod und dieselbe
Ladereihenfolge. Sonst gibt es beim Beitreten einen Checksummen-Fehler.
Am einfachsten: Workshop-Version abonnieren: https://steamcommunity.com/sharedfiles/filedetails/?id=3853569229 (nur für Steam-Freunde sichtbar).

---

## Lokale Entwicklung

Das Repo ist direkt in den Mod-Ordner des Proton-Präfix geklont (seit dem Neuinstallieren am 09.12.2026):

```
~/.local/share/Steam/steamapps/compatdata/1158310/pfx/drive_c/users/steamuser/Documents/Paradox Interactive/Crusader Kings III/mod/alle_wege_nach_rom
```

Daneben liegt die Launcher-Datei `mod/alle_wege_nach_rom.mod` mit dem Inhalt von `descriptor.mod` plus

```
path="C:/users/steamuser/Documents/Paradox Interactive/Crusader Kings III/mod/alle_wege_nach_rom"
```

Der Launcher schreibt den Pfad selbst in diese Form. Nach dem ersten Workshop-Upload heißt der Eintrag
„Alle Wege führen nach Rom (dev)“. Für Multiplayer-Abende immer die **Workshop-Version** nehmen, nie beide in einer Playlist.
Die `.mod`-Datei gehört nicht ins Repo (siehe `.gitignore`).

Aktualisieren: `git pull` im Mod-Ordner (das Repo ist öffentlich; Pushen geht vom Laptop aus nicht, siehe `docs/HANDOFF.md`).
Test-Skripte für die Konsole: `./tools/sync_run.sh` kopiert `tools/run/*.txt` nach `…/Crusader Kings III/run/` (Konsole: `run <datei>`).
Übersicht für die Arbeit mit Claude: `docs/HANDOFF.md`, Skills in `.claude/skills/`.

---

## Struktur

Kurzüberblick; die vollständige Karte der Systeme steht im Skill `awr-implementation`.

| Ordner | Inhalt | Checkliste |
|---|---|---|
| `history/characters` | Norbert, Sergios, Aurora (Custom), Overrides | 3, 4 |
| `history/provinces` | Wied (2690) mit Tempel-Holding | 4 |
| `history/titles` | Neapel an Sergios | 4 |
| `common/dna_data`, `common/dynasties`, `common/coat_of_arms` | Aussehen, Dynastien, Wappen aus `.ck3ruler` | 3 |
| `events` | Startevent, Aurora-Events, Visionen, Kapitel- und Sieg-Events | 5–9 |
| `common/on_action` | Spielstart, Holding-Besuch, 30-Tage-Puls | 5–8 |
| `common/scripted_triggers` | Ein Trigger je Kapitel (Decision und Prüfung nutzen denselben) | 7 |
| `common/decisions` | Kapitel- und Sieg-Decisions | 7, 9 |
| `localization/german`, `localization/english` | Texte | 10 |

---

## Regeln

- Scriptdateien (`.txt`) und Lokalisierung (`.yml`) in **UTF-8 mit BOM**.
  Ohne BOM ignoriert CK3 YML-Dateien kommentarlos.
- Overrides von Vanilla-Dateien liegen im selben Unterordner wie im Spiel.
  Eigene Dateien bekommen das Präfix `awr_`, damit sie nicht kollidieren.
- Möglichst keine ganzen Vanilla-Dateien kopieren. Jede Kopie blockiert
  künftige Paradox-Änderungen. Wenn doch: im Dateikopf vermerken, woher.
- Workshop-Upload mit `./tools/workshop_upload.sh` (auf dem Laptop, SteamCMD; einmal mit `STEAM_USER` in `tools/workshop.local` anmelden). Lädt nur den committeten Stand hoch, ohne `.git`, `.claude`, `docs`, `tools`, `tests`; nur für Freunde sichtbar. Vorschaubild: `thumbnail.png` (`tools/make_thumbnail.py`), Workshop-Text: `tools/workshop_description.bbcode`. Mit Claude Code: `/ck3-release` (Prüfung, Patch Notes, Upload).
- Englische Texte nach den Claude-Skills in `.claude/skills/`: `ck3-event-writing` (Events) und `ck3-ui-text` (Decisions, Tooltips, Konzepte, Modifier, Toasts, Contracts).
- Effekte, Trigger, Modifier, on_actions nachschlagen: Skill `ck3-script-reference` (script_docs-Logs von 1.21 und Wiki-Seiten).
- Vanilla-Inhalte ändern (Datei, Key, Priorität): Skill `ck3-overrides`; Liste unserer Overrides in `docs/override_rules.md`.

## Enthaltene Mods

- **Diwan: Realms of Governors and Clans** von Hobo Sapien (Steam Workshop 3822970988, v1.0.0). Mit Einzelüberschreibungen und deutscher Übersetzung eingebaut, siehe `docs/diwan_merge.md`. Das Original nicht zusätzlich laden.
