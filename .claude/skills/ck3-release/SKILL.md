---
name: ck3-release
description: Release the AWR mod to the Steam Workshop – check the state, write German patch notes for the players, update the Workshop description if needed, and run tools/workshop_upload.sh after the user says yes. Use when the user says /ck3-release, "release", "upload to the Workshop" or "new Workshop version".
---

# ck3-release

Puts the committed state of "Alle Wege führen nach Rom" (AWR) on the Steam Workshop (item 3853569229, friends only).
The upload itself is `tools/workshop_upload.sh` (SteamCMD). This skill prepares it and runs it.

An upload changes what every player downloads, and in multiplayer all players must have the same version.
**Never upload without the user's explicit yes in this conversation** (step 6).

## 0. Where this runs

- The upload must run **on the user's laptop** (Bazzite), in the mod folder
  `~/.local/share/Steam/steamapps/compatdata/1158310/pfx/drive_c/users/steamuser/Documents/Paradox Interactive/Crusader Kings III/mod/alle_wege_nach_rom`.
  SteamCMD needs Steam's own servers; a cloud shell or the Cowork VM cannot reach them.
- If this session cannot run commands on the laptop, do steps 1–5, then give the user the exact commands for step 7.
- The login: SteamCMD keeps a token in `~/.local/share/steamcmd/home`. You never type or ask for the password or a
  Steam Guard code. Always run the script with `--no-prompt`; if it stops with a login error, tell the user to run
  `./tools/workshop_upload.sh` once in his own terminal (it then asks him), and stop.

## 1. Check the state

1. `git status` must be clean and the branch must be `main`, up to date with GitHub (`git pull` first).
   The script uploads only committed files. If there are changes, ask the user what to do; do not commit them on your own.
2. Find what is new: `git log --oneline workshop-last..HEAD` (tag `workshop-last` = the last upload; it exists only
   in the laptop clone). If the tag is missing, ask the user which commit was the last upload, or use the
   Workshop change history.
3. If nothing changed in the uploaded folders (everything except `.claude`, `docs`, `tools`, `tests`), tell the user
   that an upload would change nothing for the players, and ask whether to stop.
4. Ask whether a multiplayer session is running or planned before the players can update. An upload in the middle of
   a campaign forces all players to update before the next evening.

## 2. Validate

- Run ck3-tiger against the state of the last upload (`git worktree add /tmp/awr-last workshop-last`, run on both,
  compare by file + key + message). Only new findings count; false alarms are listed in the skill `awr-implementation`.
  If tiger cannot be built or run here, say so and go on.
- `python3 tools/check_loc.py`: keys that exist in only one language.
- BOM check: every `.txt` under `common/`, `events/`, `history/` and every `.yml` under `localization/` that changed
  must start with the UTF-8 BOM.
- Report real findings to the user before step 6. Do not fix them in this skill; offer to fix them first.

## 3. Save game compatibility

Look at the changed files and decide for the patch notes:
- **New game needed:** changes in `history/` (characters, titles, provinces), `common/landed_titles`, `common/bookmarks`,
  start effects in `on_game_start` / `on_game_start_after_lobby`, removed or renamed story cycles, removed variables
  or flags that running stories need, new rites or faiths that must exist at the start.
- **Existing saves work:** new events, text, decisions, effects that check their own state.
- **Unsure:** say so in the notes ("Mit altem Spielstand nicht getestet").

## 4. Patch notes

Write them to `/tmp/awr_release_note.txt` (not in the repository). Rules:
- **German**, for the players. Short. Steam BBCode is allowed (`[b]`, `[list]`, `[*]`). No Markdown.
- First line: `Version <short commit> – <date>`.
- Second line: compatibility from step 3 in bold, e.g. `[b]Spielstände: kompatibel[/b]` or `[b]Neues Spiel nötig[/b]`.
- Group by character (Aurora, Mathilde, Otto, Nikephoros, Nizar, Norbert), then "Alle" and "Fehlerbehebungen".
- Say what changes **in the game**, not in the code: no file names, no issue numbers, no effect names, no "refactor".
  Leave out internal work (docs, tools, tests, skills).
- Do not reveal story secrets of other players' characters (twists, hidden goals, the stranger's identity). Say
  "neue Ereignisse in Kapitel II" instead of the content.
- Use the commit messages and the closing comments of the GitHub issues as sources
  (`gh api repos/moritz-neesen/ck3-awr/issues/<n>/comments`).
- Steam limits a change note to about 8000 characters; stay far below.

## 5. Description

Read `tools/workshop_description.bbcode` (German BBCode, the Workshop page text). Update it only if the release
changes something it states: the characters, the requirements (game version in `descriptor.mod`, DLCs), included mods,
or how to play. Then the upload needs `--description`. Commit a changed description before the upload
(the script needs a clean tree): `git commit -m "Workshop description: …"` with the session's attribution lines.

## 6. Ask the user

Show the user, in one message:
- the version (commit) and the number of commits since the last upload,
- the tiger and loc results,
- the patch notes, exactly as they will appear,
- whether the description changes (show the changed lines),
- the command you will run.

Ask for an explicit yes. Change the notes as he asks. Without a yes, stop.

## 7. Upload

In the mod folder on the laptop:

```
./tools/workshop_upload.sh --dry-run --note-file /tmp/awr_release_note.txt [--description]
./tools/workshop_upload.sh --no-prompt --note-file /tmp/awr_release_note.txt [--description]
```

The dry run shows the file count and the settings; check that the item ID is 3853569229 (never 0 at this point).
The real run must end with `Success` and "Done: <commit> is on the Workshop." The script then moves the tag
`workshop-last` to HEAD.

## 8. After the upload

- Tell the user: the version is up; each player updates by restarting Steam or the launcher; for multiplayer
  everyone uses the Workshop version (never the local "(dev)" entry).
- If you committed a description change on the laptop: the laptop cannot push to GitHub. Tell the user, or push it
  from a session with GitHub access.
- Do not change GitHub issues in this skill.
