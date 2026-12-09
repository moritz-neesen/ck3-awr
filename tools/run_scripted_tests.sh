#!/usr/bin/env bash
# Run CK3 scripted tests without the launcher (Linux, Steam with Proton).
# Usage: tools/run_scripted_tests.sh [max_seconds]
# Starts CK3 through Steam with -debug_mode -nographics -handsoff -scripted_tests (as pdx-test-runner does for
# Victoria 3), waits for the results, stops the game and prints the result lines.
# The playset that the launcher used last is loaded; it must contain AWR.
set -u
MAX=${1:-600}
DATA="$HOME/.local/share/Steam/steamapps/compatdata/1158310/pfx/drive_c/users/steamuser/Documents/Paradox Interactive/Crusader Kings III"
LOG="$DATA/logs/debug.log"
RES="$DATA/tests.txt"
pgrep -f 'ck3.exe' >/dev/null && { echo "Close CK3 first."; exit 2; }
rm -f "$RES"
START=$(date +%s)
steam -applaunch 1158310 -debug_mode -nographics -handsoff -scripted_tests >/dev/null 2>&1 &
echo "Started CK3, waiting up to $MAX s ..."
while :; do
	sleep 10
	NOW=$(date +%s); T=$((NOW-START))
	if [ -f "$RES" ] && grep -q '^\[' "$RES"; then sleep 10; break; fi
	if [ -f "$LOG" ] && [ "$(stat -c %Y "$LOG")" -ge "$START" ] && grep -q 'scripted tests' "$LOG"; then sleep 5; break; fi
	[ "$T" -ge "$MAX" ] && { echo "Timeout after $T s."; break; }
done
pkill -f 'ck3.exe' && echo "Stopped CK3."
echo "== tests.txt"; [ -f "$RES" ] && grep -E '^\[' "$RES" | grep -iE 'awr|FAIL' || echo "(no tests.txt)"
echo "== debug.log"; [ -f "$LOG" ] && grep -iE 'scripted tests|ScriptedTests|awr_' "$LOG" | tail -20
echo "== error.log (scripted_tests)"; grep -i 'scripted_tests' "$DATA/logs/error.log" 2>/dev/null | tail -10
