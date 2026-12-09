# Alle Wege führen nach Rom

CK3-Mod für unsere Multiplayer-Runde. Start am 15.09.1066, sechs Spieler,
ein Ziel: Rom. Jeder Spieler hat eine Kette von Kapiteln (Decisions), das
letzte Kapitel ist der Sieg. Die Planung steht im Szenario-Dokument:
https://claude.ai/code/artifact/d21ea77d-85e1-4458-9b3c-bacfaa03ed12

Getestet gegen CK3 **1.20.x** (By God Alone, "Crozier").

---

## WICHTIG für alle Mitspieler

Alle brauchen **exakt dieselbe Version** der Mod und dieselbe
Ladereihenfolge. Sonst gibt es beim Beitreten einen Checksummen-Fehler.
Am einfachsten: Workshop-Version abonnieren: https://steamcommunity.com/sharedfiles/filedetails/?id=3853569229 (nur für Steam-Freunde sichtbar).

---

## Lokale Entwicklung

Das Repo liegt unter `~/projects/alle_wege_nach_rom`. Der Launcher findet
es über eine `.mod`-Datei im Mod-Ordner des Proton-Präfix:

```
~/.local/share/Steam/steamapps/compatdata/1158310/pfx/drive_c/users/steamuser/Documents/Paradox Interactive/Crusader Kings III/mod/alle_wege_nach_rom.mod
```

Inhalt:

```
version="0.1.0"
tags={
	"Historical"
	"Events"
	"Decisions"
}
name="Alle Wege führen nach Rom"
supported_version="1.20.*"
path="Z:/var/home/mneesen/projects/alle_wege_nach_rom"
```

`Z:` ist in Wine/Proton die Wurzel `/` des Linux-Systems. Die `.mod`-Datei
gehört nicht ins Repo (siehe `.gitignore`), weil der Pfad bei jedem anders ist.

**Windows:** `path="C:/Users/<NAME>/.../alle_wege_nach_rom"` (Vorwärts-Schrägstriche).

---

## Struktur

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
- Workshop-Upload mit `./tools/workshop_upload.sh` (auf dem Laptop, SteamCMD; einmal mit `STEAM_USER` in `tools/workshop.local` anmelden). Lädt nur den committeten Stand hoch, ohne `.git`, `.claude`, `docs`, `tools`, `tests`; nur für Freunde sichtbar. Vorschaubild: `thumbnail.png` (`tools/make_thumbnail.py`).
- Englische Texte nach den Claude-Skills in `.claude/skills/`: `ck3-event-writing` (Events) und `ck3-ui-text` (Decisions, Tooltips, Konzepte, Modifier, Toasts, Contracts).
- Vanilla-Inhalte ändern (Datei, Key, Priorität): Skill `ck3-overrides`; Liste unserer Overrides in `docs/override_rules.md`.

## Enthaltene Mods

- **Diwan: Realms of Governors and Clans** von Hobo Sapien (Steam Workshop 3822970988, v1.0.0). Mit Einzelüberschreibungen und deutscher Übersetzung eingebaut, siehe `docs/diwan_merge.md`. Das Original nicht zusätzlich laden.
