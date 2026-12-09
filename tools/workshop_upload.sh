#!/usr/bin/env bash
# Upload "Alle Wege führen nach Rom" to the Steam Workshop with SteamCMD.
#
# Run on the laptop (not in Claude's shell: SteamCMD needs Steam's own servers), in the mod folder:
#   ./tools/workshop_upload.sh            # upload the committed state (HEAD)
#   ./tools/workshop_upload.sh --dry-run  # only build the release copy and show the settings
# Options (any order):
#   --note-file FILE   change note from FILE (BBCode allowed) instead of the commit list
#   --description      also send tools/workshop_description.bbcode as the Workshop description
#   --no-prompt        fail instead of asking for the password (for agents: no saved login = stop)
# The skill .claude/skills/ck3-release writes the note and runs this script.
#
# First time: the script installs SteamCMD in ~/.local/share/steamcmd and asks you to log in once
# (password and Steam Guard code: you type them, the script never stores them; SteamCMD keeps a login token
# in ~/.local/share/steamcmd/home, separate from the Steam client).
# Settings (environment or tools/workshop.local, not in git):
#   STEAM_USER   your Steam account name (required)
#   VISIBILITY   only for the first upload: 0 public, 1 friends only, 2 private, 3 unlisted (default 1, friends only)
#
# What goes up: the committed files of HEAD (git archive), without .claude, docs, tools, tests and the
# git files. Uncommitted changes never go up: the script stops if the working tree is not clean.
# The Workshop item ID is in tools/workshop_id.txt (0 = not uploaded yet). After the first upload the
# script writes the new ID there and adds remote_file_id to descriptor.mod; commit both files.
set -euo pipefail

MOD_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$MOD_DIR"
DRY=0; NOTE_FILE=""; SEND_DESC=0; NO_PROMPT=0
while [ $# -gt 0 ]; do
	case "$1" in
		--dry-run) DRY=1 ;;
		--note-file) NOTE_FILE="$(realpath "$2")"; shift ;;
		--description) SEND_DESC=1 ;;
		--no-prompt) NO_PROMPT=1 ;;
		*) echo "Unknown option: $1"; exit 2 ;;
	esac
	shift
done
DESC_FILE=tools/workshop_description.bbcode
[ -f tools/workshop.local ] && . tools/workshop.local
VISIBILITY="${VISIBILITY:-1}"
APPID=1158310
ID_FILE=tools/workshop_id.txt
ITEM_ID="$(cat "$ID_FILE" 2>/dev/null || echo 0)"
STAGE="${XDG_CACHE_HOME:-$HOME/.cache}/awr_workshop/content"
VDF="${XDG_CACHE_HOME:-$HOME/.cache}/awr_workshop/item.vdf"
STEAMCMD_DIR="$HOME/.local/share/steamcmd"

# 1. Clean working tree
if [ -n "$(git status --porcelain --untracked-files=no)" ]; then
	echo "Uncommitted changes. Commit or stash them first (only the committed state goes up)."
	exit 1
fi
COMMIT="$(git rev-parse --short HEAD)"

# 2. Release copy
rm -rf "$STAGE"; mkdir -p "$STAGE"
git archive HEAD | tar -x -C "$STAGE"
rm -rf "$STAGE/.claude" "$STAGE/.px-toolkit" "$STAGE/docs" "$STAGE/tools" "$STAGE/tests" "$STAGE/.gitignore" "$STAGE/.gitattributes" "$STAGE/.pxignore"
# descriptor: no path, remote_file_id once the item exists
sed -i '/^path=/d;/^remote_file_id=/d' "$STAGE/descriptor.mod"
[ "$ITEM_ID" != "0" ] && printf 'remote_file_id="%s"\n' "$ITEM_ID" >> "$STAGE/descriptor.mod"

# 3. Change note: from --note-file, else the commits since the last upload (tag workshop-last), else the last commit
if [ -n "$NOTE_FILE" ]; then
	NOTE="$(cat "$NOTE_FILE")"
elif git rev-parse -q --verify refs/tags/workshop-last >/dev/null; then
	NOTE="$(git log --format='- %s' workshop-last..HEAD | head -40)"
else
	NOTE="$(git log -1 --format='- %s')"
fi
[ -z "$NOTE" ] && NOTE="- Rebuild of $COMMIT"
[ -z "$NOTE_FILE" ] && NOTE="Version $COMMIT"$'\n'"$NOTE"
NOTE="${NOTE//\"/\'}"   # VDF strings: no double quotes

# 4. Item settings
mkdir -p "$(dirname "$VDF")"
{
	echo '"workshopitem"'
	echo '{'
	echo "	\"appid\"		\"$APPID\""
	echo "	\"publishedfileid\"	\"$ITEM_ID\""
	echo "	\"contentfolder\"	\"$STAGE\""
	echo "	\"previewfile\"	\"$STAGE/thumbnail.png\""
	echo "	\"changenote\"	\"$NOTE\""
	if [ "$ITEM_ID" = "0" ]; then
		echo "	\"visibility\"	\"$VISIBILITY\""
		echo "	\"title\"		\"Alle Wege führen nach Rom\""
	fi
	if [ "$ITEM_ID" = "0" ] || [ "$SEND_DESC" = 1 ]; then
		DESC="$(cat "$DESC_FILE")"; DESC="${DESC//\"/\'}"
		echo "	\"description\"	\"$DESC\""
	fi
	echo '}'
} > "$VDF"

echo "Release copy: $STAGE ($(find "$STAGE" -type f | wc -l) files, $(du -sh "$STAGE" | cut -f1))"
echo "Workshop item: $ITEM_ID (0 = new item)"
echo "Change note:"; echo "$NOTE" | sed 's/^/  /'
[ "$SEND_DESC" = 1 ] && echo "Description: $DESC_FILE is sent too."
[ "$DRY" = 1 ] && { echo "Dry run: nothing uploaded. Settings: $VDF"; exit 0; }

# 5. SteamCMD
: "${STEAM_USER:?Set STEAM_USER (your Steam account name), e.g. in tools/workshop.local}"
if [ ! -x "$STEAMCMD_DIR/steamcmd.sh" ]; then
	echo "Installing SteamCMD in $STEAMCMD_DIR ..."
	mkdir -p "$STEAMCMD_DIR"
	curl -sSL https://steamcdn-a.akamaihd.net/client/installer/steamcmd_linux.tar.gz | tar -xz -C "$STEAMCMD_DIR"
fi
LOG="$(mktemp)"
# First run: SteamCMD asks for password and Steam Guard code itself. Later runs use the cached login.
# Own HOME for SteamCMD: otherwise it shares ~/.steam with the Steam client, and the client overwrites its login token.
mkdir -p "$STEAMCMD_DIR/home"
PROMPT_OPT=(); [ "$NO_PROMPT" = 1 ] && PROMPT_OPT=(+@NoPromptForPassword 1)
HOME="$STEAMCMD_DIR/home" "$STEAMCMD_DIR/steamcmd.sh" "${PROMPT_OPT[@]}" +login "$STEAM_USER" +workshop_build_item "$VDF" +quit | tee "$LOG"

if ! grep -qi "success" "$LOG"; then
	echo "Upload failed (see the SteamCMD output above)."
	exit 1
fi
git tag -f workshop-last HEAD >/dev/null

# 6. First upload: save the new ID
if [ "$ITEM_ID" = "0" ]; then
	# SteamCMD writes the new ID back into the item file; the console output does not always show it
	NEW_ID="$(grep -oE '"publishedfileid"[[:space:]]+"[0-9]+"' "$VDF" | grep -oE '[0-9]+' | tail -1 || true)"
	[ "$NEW_ID" = "0" ] && NEW_ID=""
	[ -z "$NEW_ID" ] && NEW_ID="$(grep -oiE 'PublishedFileId[^0-9]*[0-9]+' "$LOG" | grep -oE '[0-9]+$' | tail -1 || true)"
	if [ -n "$NEW_ID" ]; then
		echo "$NEW_ID" > "$ID_FILE"
		sed -i '/^remote_file_id=/d' descriptor.mod
		printf 'remote_file_id="%s"\n' "$NEW_ID" >> descriptor.mod
		echo "New Workshop item: https://steamcommunity.com/sharedfiles/filedetails/?id=$NEW_ID"
		echo "Commit tools/workshop_id.txt and descriptor.mod now."
	else
		echo "Uploaded, but the new item ID was not found. Look in $VDF or on your Workshop page, and write it into $ID_FILE."
	fi
fi

# 7. Local launcher entry: mark the local copy as (dev), so it is not mixed up with the Workshop version
LOCAL_MOD="$MOD_DIR/../$(basename "$MOD_DIR").mod"
if [ -f "$LOCAL_MOD" ] && ! grep -q '(dev)' "$LOCAL_MOD"; then
	sed -i 's/^name="\(.*\)"$/name="\1 (dev)"/' "$LOCAL_MOD"
	echo "Local launcher entry renamed to \"… (dev)\". Use the Workshop version for multiplayer."
fi
echo "Done: $COMMIT is on the Workshop."
