#!/usr/bin/env python3
"""Look up CK3 script names in the script_docs logs of this skill.

  python3 lookup.py <name> [<name> ...]     exact entry from every log that has it
  python3 lookup.py --search <regex>       names that match, with their kind (effect, trigger, ...)
  python3 lookup.py --scope <scope> --kind effect|trigger [--search <regex>]
                                           names that support this scope (for example character)

Kinds: effect, trigger, target (event target / scope link), modifier, on_action, scope_type, custom_loc,
data_type. A modifier tag with $X$ (for example $MEN_AT_ARMS_TYPE$_damage_add) matches any key in its place.
"""
import os, re, sys

REF = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'references')

def blocks(fn, sep):
    p = os.path.join(REF, fn)
    if not os.path.exists(p):
        return []
    return [b.strip('\n') for b in re.split(sep, open(p, encoding='utf-8', errors='ignore').read()) if b.strip()]

def load():
    entries = []  # (kind, name, text)
    for kind, fn in (('effect', 'effects.log'), ('trigger', 'triggers.log'), ('target', 'event_targets.log')):
        for b in blocks(fn, r'\n-{10,}\n'):
            m = re.match(r'([A-Za-z_][A-Za-z0-9_:]*) - ', b)
            if m:
                entries.append((kind, m.group(1), b))
    for b in blocks('on_actions.log', r'\n-{10,}\n'):
        m = re.match(r'([A-Za-z_][A-Za-z0-9_]*):\n', b)
        if m:
            entries.append(('on_action', m.group(1), b))
    for b in blocks('modifiers.log', r'\n\s*\n'):
        m = re.match(r'Tag: (\S+)', b)
        if m:
            entries.append(('modifier', m.group(1), b))
    for b in blocks('event_scopes.log', r'\n\s*\n'):
        m = re.match(r'([a-z_]+):\n', b)
        if m:
            entries.append(('scope_type', m.group(1), b))
    for b in blocks('custom_localization.log', r'\n-{10,}\n'):
        m = re.match(r'([A-Za-z_][A-Za-z0-9_]*):\n', b)
        if m:
            entries.append(('custom_loc', m.group(1), b))
    for fn in sorted(os.listdir(os.path.join(REF, 'data_types'))) if os.path.isdir(os.path.join(REF, 'data_types')) else []:
        for b in blocks(os.path.join('data_types', fn), r'\n-{10,}\n'):
            name = b.split('\n', 1)[0].strip()
            if name:
                entries.append(('data_type', name, b))
    return entries

def match(entry_name, kind, q):
    if entry_name == q:
        return True
    if kind == 'modifier' and '$' in entry_name:
        rx = '^' + re.sub(r'\\\$[A-Z_]+\\\$', '[a-z0-9_]+', re.escape(entry_name)) + '$'
        return re.match(rx, q) is not None
    if kind == 'data_type':
        base = re.sub(r'\(.*', '', entry_name).strip()
        return base == q or base.split('.')[-1] == q.split('.')[-1] and ('.' not in q or base == q)
    return False

def main(argv):
    if not argv or argv[0] in ('-h', '--help'):
        print(__doc__); return
    E = load()
    if argv[0] == '--scope':
        scope = argv[1]; kind = argv[argv.index('--kind') + 1] if '--kind' in argv else None
        rx = re.compile(argv[argv.index('--search') + 1]) if '--search' in argv else None
        for k, n, t in E:
            if kind and k != kind: continue
            m = re.search(r'Supported Scopes: (.*)', t)
            if m and scope in [s.strip() for s in m.group(1).split(',')] and (not rx or rx.search(n)):
                print(f'{k}\t{n}')
        return
    if argv[0] == '--search':
        rx = re.compile(argv[1])
        for k, n, _ in E:
            if rx.search(n):
                print(f'{k}\t{n}')
        return
    for q in argv:
        hits = [(k, n, t) for k, n, t in E if match(n, k, q)]
        if not hits:
            print(f'## {q}: NOT FOUND in the logs (check the spelling; it may be a scripted effect/trigger/value or an object key defined in game files)\n')
        for k, n, t in hits:
            print(f'## {q} [{k}]\n{t}\n')

if __name__ == '__main__':
    main(sys.argv[1:])
