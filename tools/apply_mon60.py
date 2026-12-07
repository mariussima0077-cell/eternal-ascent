#!/usr/bin/env python3
"""Pune în ENEMY (index.html) foile „60 fps” din art/mon60.json (tools/smooth60_mon.py): sheet, grid, anim.
Schimbă și lista EA_ASSETS + foile ținute dinainte (goblin / orc) spre *_s.webp."""
import json, re
M = json.load(open('art/mon60.json')); p = 'index.html'; s = open(p).read()
a = s.index('const ENEMY={')
def match(s, i):   # i = poziția lui '{'
    d = 0
    for j in range(i, len(s)):
        if s[j] == '{': d += 1
        elif s[j] == '}':
            d -= 1
            if not d: return j
for t, m in M.items():
    k = s.index(f'\n  {t}:{{sheet:"assets/mon_', a)
    e = match(s, s.index('{', k)); body = s[k:e]
    body = re.sub(r'sheet:"assets/mon_[a-z0-9]+(_s)?\.webp"', f'sheet:"{m["sheet"]}"', body, 1)
    gi = body.index('grid:{'); ge = match(body, gi + 5); body = body[:gi] + 'grid:' + json.dumps(m['grid'], separators=(',', ':')) + body[ge + 1:]
    ai = body.index('anim:{'); ae = match(body, ai + 5); body = body[:ai] + 'anim:' + json.dumps(m['anim'], separators=(',', ':')) + body[ae + 1:]
    s = s[:k] + body + s[e:]
    old = m['sheet'].replace('_s.webp', '.webp')
    s = s.replace(f'"{old}"', f'"{m["sheet"]}"').replace(f"'{old}'", f"'{m['sheet']}'")
open(p, 'w').write(s); print('ok', len(M))
