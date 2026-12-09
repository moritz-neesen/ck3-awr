#!/usr/bin/env bash
# Fast test loop: CK3 stays open (debug mode, a game loaded); this helper types "scripted_tests awr" into the
# console whenever tests/.run changes (Claude writes that file). Results: logs/ and *_testoutput.xml.
# Usage:
#   tools/awr_test_watch.sh          watch tests/.run (stop with Ctrl+C)
#   tools/awr_test_watch.sh --now    send the command once after 5 s (switch to CK3 in that time)
# Needs: ydotool with a running ydotoold (systemctl --user start ydotool, or: sudo ydotoold &).
# CK3 must be the focused window: the keys go to the window in front.
# Keys are sent as key codes (layout-independent). Console: Shift+Alt+C (42+56+46) on this laptop;
# set CONSOLE="41" for the key left of "1". 42 = Shift, 28 = Enter,
# 53 + Shift = "_" on a German layout (US: 12 + Shift). Set UNDERSCORE="12" for a US layout.
set -u
HERE="$(cd "$(dirname "$0")/.." && pwd)"
TRIGGER="$HERE/tests/.run"
DONE="$HERE/tests/.done"
UNDERSCORE=${UNDERSCORE:-53}
PATTERN=${PATTERN:-awr}
CONSOLE=${CONSOLE:-42+56+46}   # key codes pressed together, joined with +

key() { ydotool key "$1:1" "$1:0" >/dev/null; }
console() { # press all keys of $CONSOLE, then release them in reverse order
	local down=() up=() k; IFS=+ read -ra ks <<< "$CONSOLE"
	for k in "${ks[@]}"; do down+=("$k:1"); up=("$k:0" "${up[@]}"); done
	ydotool key "${down[@]}" "${up[@]}" >/dev/null
}
underscore() { ydotool key 42:1 "$UNDERSCORE:1" "$UNDERSCORE:0" 42:0 >/dev/null; }

send() {
	pgrep -f 'ck3.exe' >/dev/null || { echo "CK3 is not running."; return 1; }
	console; sleep 0.5                      # open console
	ydotool type --key-delay 20 "scripted" >/dev/null
	underscore
	ydotool type --key-delay 20 "tests $PATTERN" >/dev/null
	key 28; sleep 0.5                       # Enter
	console                                 # close console
	date -Iseconds > "$DONE"
	echo "$(date +%T) sent: scripted_tests $PATTERN"
}

ydotool key 0:0 >/dev/null 2>&1 || { echo "ydotool cannot send keys. Start the daemon: systemctl --user start ydotool (or: sudo ydotoold &)"; exit 2; }

if [ "${1:-}" = "--now" ]; then
	echo "Switch to CK3 now (5 s) ..."; sleep 5; send; exit
fi
touch "$TRIGGER"; LAST=$(stat -c %Y "$TRIGGER")
echo "Watching $TRIGGER. Keep CK3 in front. Ctrl+C to stop."
while sleep 1; do
	NOW=$(stat -c %Y "$TRIGGER" 2>/dev/null || echo "$LAST")
	if [ "$NOW" != "$LAST" ]; then LAST=$NOW; send; fi
done
