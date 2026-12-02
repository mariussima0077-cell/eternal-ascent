# Construiește versiunea nouă: pune updater-ul + versiunea în index.html și scrie version.json
# (hash pentru index.html și pentru fiecare poză din assets/ – jucătorii descarcă doar ce s-a schimbat).
# Folosire: python3 tools/build.py 0.62.0
import sys, os, re, json, hashlib
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ver = sys.argv[1]
idx = os.path.join(ROOT, 'index.html')
html = open(idx, encoding='utf-8').read()
upd = open(os.path.join(ROOT, 'src', 'updater.html'), encoding='utf-8').read().replace('__EA_VER__', ver)
html = re.sub(r'<!-- EA-UPDATER.*?<!-- /EA-UPDATER -->\n?', '', html, flags=re.S)
i = html.index('<body>') + len('<body>')
html = html[:i] + '\n' + upd + html[i:]
open(idx, 'w', encoding='utf-8').write(html)
h = lambda p: hashlib.sha256(open(os.path.join(ROOT, p), 'rb').read()).hexdigest()[:12]
files = {'index.html': h('index.html'), 'frame.html': h('frame.html')}
for d, _, fs in os.walk(os.path.join(ROOT, 'assets')):
    for f in sorted(fs):
        p = os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, '/')
        files[p] = h(p)
json.dump({'v': ver, 'files': files}, open(os.path.join(ROOT, 'version.json'), 'w'), separators=(',', ':'))
print(ver, len(files), 'files')
