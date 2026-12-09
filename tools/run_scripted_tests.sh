#!/usr/bin/env bash
# Run CK3 scripted tests without the launcher (Linux, Steam with Proton).
# Usage: tools/run_scripted_tests.sh [max_seconds]
# Starts ck3.exe with Proton (no launcher) and -debug_mode -nographics -handsoff -scripted_tests (as pdx-test-runner does for
# Victoria 3), waits for the results, stops the game and prints the result lines.
# The playset that the launcher used last is loaded; it must contain AWR.
set -u
MAX=${1:-300}
# Game options; override with ARGS="..." tools/run_scripted_tests.sh
# Results 2026-12-09: -handsoff starts an observer game from the bookmark; -scripted_tests runs nothing;
# -automated_test runs a timed performance test (logs/timed_performance_test.log), no scripted tests.
# -run_console_action=scripted_tests: "Unknown command" (it runs before a game is loaded, then exits).
# Conclusion: CK3 runs scripted tests only from the console in a loaded game. Use tools/awr_test_watch.sh.
ARGS=${ARGS:--debug_mode -nographics -run_console_action=scripted_tests}
DATA="$HOME/.local/share/Steam/steamapps/compatdata/1158310/pfx/drive_c/users/steamuser/Documents/Paradox Interactive/Crusader Kings III"
LOG="$DATA/logs/debug.log"
RES="$DATA/tests.txt"
pgrep -f 'ck3.exe' >/dev/null && { echo "Close CK3 first."; exit 2; }
rm -f "$RES"
START=$(date +%s)
# Start ck3.exe directly with Proton; "steam -applaunch" would open the Paradox launcher.
# Steam must run (DLC check). The enabled mods come from dlc_load.json (last launcher playset).
STEAM_ROOT="$HOME/.local/share/Steam"
COMPAT="$STEAM_ROOT/steamapps/compatdata/1158310"
GAME="$STEAM_ROOT/steamapps/common/Crusader Kings III"
PROTON_DIR=$(grep -m1 -o '^/.*/files/' "$COMPAT/config_info" 2>/dev/null | sed 's#/files/$##')
[ -x "$PROTON_DIR/proton" ] || { echo "Proton not found (config_info: $(sed -n 2p "$COMPAT/config_info" 2>/dev/null)). Set PROTON_DIR."; exit 2; }
pgrep -x steam >/dev/null || { echo "Start Steam first."; exit 2; }
echo "Proton: $PROTON_DIR"
( cd "$GAME/binaries" && SteamAppId=1158310 SteamGameId=1158310 STEAM_COMPAT_DATA_PATH="$COMPAT" \
  STEAM_COMPAT_CLIENT_INSTALL_PATH="$STEAM_ROOT" "$PROTON_DIR/proton" run ./ck3.exe \
  $ARGS >/tmp/awr_ck3_run.log 2>&1 & )
echo "Started CK3 with: $ARGS"
echo "Waiting up to $MAX s ..."
while :; do
	sleep 10
	NOW=$(date +%s); T=$((NOW-START))
	if [ -f "$RES" ] && grep -q '^\[' "$RES"; then sleep 10; break; fi
	if [ -f "$LOG" ] && [ "$(stat -c %Y "$LOG")" -ge "$START" ] && grep -qiE 'Ran [0-9]+ out of|ScriptedTests\.' "$LOG"; then sleep 5; break; fi
	pgrep -f 'ck3.exe' >/dev/null || { echo "CK3 exited after $T s."; break; }
	[ $((T % 60)) -lt 10 ] && echo "  $T s: $(grep -c . "$LOG" 2>/dev/null) log lines$(grep -q 'generate game state' "$LOG" 2>/dev/null && echo ', game started')"
	[ "$T" -ge "$MAX" ] && { echo "Timeout after $T s."; break; }
done
pkill -f 'ck3.exe' && echo "Stopped CK3."
echo "(Proton output: /tmp/awr_ck3_run.log)"
echo "== *_testoutput.xml (JUnit, written by the game)"; find "$DATA" -maxdepth 2 -name "*_testoutput.xml" -newermt "@$START" -exec ls -la {} \; -exec grep -oE "<testsuite [^>]*>|<testcase [^>]*name=\"awr[^\"]*\"[^>]*>|<failure[^>]*>" {} \; 2>/dev/null | head -40
echo "== tests.txt"; [ -f "$RES" ] && grep -E '^\[' "$RES" | grep -iE 'awr|FAIL' || echo "(no tests.txt)"
echo "== debug.log"; [ -f "$LOG" ] && grep -iE 'Ran [0-9]+ out of|ScriptedTests|failed at|awr_(aurora|sergios|player)' "$LOG" | tail -20
echo "== error.log (scripted_tests)"; grep -iE 'scripted_tests|ScriptedTests|failed at' "$DATA/logs/error.log" 2>/dev/null | tail -10
