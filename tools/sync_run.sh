#!/bin/sh
# Kopiert die Test-Skripte (tools/run/*.txt) in den CK3-Ordner run/ (Konsole: run <datei>). Issue 033.
# Überschreibt gleichnamige Dateien; löscht nichts.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
DEST="$HERE/../../../run"
mkdir -p "$DEST"
cp "$HERE"/run/*.txt "$DEST"/
echo "$(ls "$HERE"/run/*.txt | wc -l) Skripte nach $DEST kopiert"
