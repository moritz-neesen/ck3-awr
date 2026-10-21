#!/usr/bin/env python3
"""Alle Wege führen nach Rom – Abgleich der Lokalisierung (Deutsch/Englisch).

Prüft:
  - jede Loc-Datei gibt es in beiden Sprachen
  - jeder Key gibt es in beiden Sprachen
  - Werte, die in beiden Sprachen gleich sind (vermutlich nicht übersetzt)
  - typische englische Wörter in deutschen Texten und umgekehrt
Aufruf im Mod-Ordner: python3 tools/check_loc.py
Gleiche Werte sind bei Eigennamen, Latein und reinen Script-Ausdrücken in Ordnung.
"""
import glob, os, re

KEY = re.compile(r'^\s+([A-Za-z0-9_.\-]+):\d*\s*"(.*)"\s*$')
STRIP = re.compile(r"\[[^\]]*\]|\$[^$]*\$|#[A-Za-z]+|@[a-z_]+!")
EN_WORDS = re.compile(r"\b(the|and|of|you|your|with|chapter|points?|story|goal|days|years|months)\b", re.I)
DE_WORDS = re.compile(r"\b(und|der|die|das|ist|nicht|Kapitel|Geschichte|ein|eine|mit|für|Jahre)\b")

def load(path):
    d = {}
    for line in open(path, encoding="utf-8-sig"):
        m = KEY.match(line)
        if m:
            d[m.group(1)] = m.group(2)
    return d

def main():
    base = os.path.join(os.path.dirname(__file__), "..", "localization")
    for pe in sorted(glob.glob(os.path.join(base, "english", "*.yml"))):
        pg = pe.replace(os.sep + "english" + os.sep, os.sep + "german" + os.sep).replace("_l_english", "_l_german")
        name = os.path.basename(pe)
        if not os.path.exists(pg):
            print("FEHLT DE-Datei:", pg); continue
        e, g = load(pe), load(pg)
        for k in sorted(set(e) - set(g)): print("nur EN:", name, k)
        for k in sorted(set(g) - set(e)): print("nur DE:", name, k)
        for k in sorted(set(e) & set(g)):
            if e[k] == g[k]:
                print("gleich:", name, k, "|", g[k][:80])
            if EN_WORDS.search(STRIP.sub("", g[k])):
                print("EN-Wort in DE:", name, k, "|", g[k][:80])
            if DE_WORDS.search(STRIP.sub("", e[k])):
                print("DE-Wort in EN:", name, k, "|", e[k][:80])
    for pg in glob.glob(os.path.join(base, "german", "*.yml")):
        if not os.path.exists(pg.replace(os.sep + "german" + os.sep, os.sep + "english" + os.sep).replace("_l_german", "_l_english")):
            print("FEHLT EN-Datei:", pg)

if __name__ == "__main__":
    main()
