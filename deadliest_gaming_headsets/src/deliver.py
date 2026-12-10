import os, sys, json, re
VW = os.environ['VIDEO_WORK']; A = f'{VW}/assets'
sys.path.insert(0, f'{VW}/tools/vr')
import edl, timing as T
from scenes import chunks
OUT = sys.argv[1]
shots = edl.build()

# ---------- used assets
paths = set()
def walk(v):
    if isinstance(v, str):
        if '/assets/' in v: paths.add(v)
    elif isinstance(v, (list, tuple)):
        for x in v: walk(x)
    elif isinstance(v, dict):
        for x in v.values(): walk(x)
for s in shots: walk(s)
clips = sorted({s['clip'] for s in shots if s['type'] == 'vid'}, key=int)
ovf = set(); cpsc = set()
for p in paths:
    b = os.path.basename(p)
    if '/ov/' in p: ovf.add(b)
    elif '/cut/' in p:
        k = b[:-4]
        if k in edl.CUTSRC: ovf.add(edl.CUTSRC[k])
        else: cpsc.add(k)
    elif '/cpsc/' in p: cpsc.add(b)
dl = json.load(open(f'{A}/ov/dl.json'))
byfile = {v['file']: v for v in dl.values()}
lic = json.load(open(f'{A}/mixkit/lic.json')); idx = json.load(open(f'{A}/mixkit/index.json'))
bad = [c for c in clips if lic.get(c, [''])[0] != 'videoFree']
assert not bad, bad
LN = {'by': 'CC BY', 'by-sa': 'CC BY-SA', 'cc0': 'CC0', 'pdm': 'Public Domain Mark'}

# ---------- captions srt
def ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'
L = json.load(open(f'{VW}/build/lines.json'))
cues = []
for i, ln in enumerate(L):
    st = T.starts[i]; ws = ln['words']
    for ch in chunks(ws, maxw=7, maxc=42):
        a = st + ch[0][0]; b = st + ch[-1][1]
        cues.append([a, b, ' '.join(x[2] for x in ch)])
for j in range(len(cues) - 1):
    cues[j][1] = min(cues[j][1], cues[j + 1][0] - 0.01)
with open(f'{OUT}/captions_en.srt', 'w') as f:
    for n, (a, b, t) in enumerate(cues, 1): f.write(f'{n}\n{ts(a)} --> {ts(b)}\n{t}\n\n')
print('cues', len(cues))

# ---------- credits
o = ['# The Deadliest Gaming Headsets Ever Sold — Credits & Licenses', '',
     'Every image, clip and track in the video is public domain, a U.S. government work, Creative Commons',
     '(with attribution below), or used under the Mixkit Free License. On-screen credits appear in the',
     'lower-right corner of each shot that uses third-party material.', '',
     '## Music', 'All music by **Kevin MacLeod (incompetech.com)**, licensed under',
     'Creative Commons: By Attribution 4.0 — https://creativecommons.org/licenses/by/4.0/', '']
for tr in ['I Can Feel it Coming', 'Hard Boiled', 'Envision', 'Half Mystery', 'Twisting', 'River of Io', 'Morgana Rides', 'Rising Tide', 'Crypto', 'Stay the Course']:
    o.append(f'- "{tr}"')
o += ['', '## Photos — Creative Commons / public domain (via Openverse / Flickr)', '',
      '| Creator | Title | License | Source |', '|---|---|---|---|']
rows = []
for b in sorted(ovf):
    m = byfile.get(b)
    if not m: print('NO META', b); continue
    l = LN.get(m['license'], m['license'].upper()); v = m.get('ver') or ''
    lt = f'{l} {v}'.strip() if m['license'] not in ('cc0', 'pdm') else l
    rows.append((m['creator'] or 'Unknown', (m['title'] or '').replace('|', '/')[:70], lt, m['landing']))
for r in sorted(set(rows)): o.append('| %s | %s | %s | %s |' % r)
o += ['', '## U.S. government works (public domain)',
      '- U.S. Consumer Product Safety Commission — recall notices and product photos:',
      '  Turtle Beach Ear Force XO FOUR Stealth (Oct 20 2015), Samsung Galaxy Note7 (Sep 15 2016, Oct 13 2016),',
      '  Oculus Quest 2 foam facial interface (Jul 27 2021). https://www.cpsc.gov/Recalls',
      '- Map data: Natural Earth (public domain) — https://www.naturalearthdata.com/', '',
      '## Stock video — Mixkit Free License',
      'Each clip below was checked on its Mixkit page and carries the **Free License**',
      '(https://mixkit.co/license/#videoFree).', '', '| ID | Clip | Page |', '|---|---|---|']
for c in clips:
    t = idx.get(c, {}).get('title', '') or 'Mixkit clip'
    o.append(f'| {c} | {t} | https://mixkit.co/free-stock-video/x-{c}/ |')
o += ['', '## Narration', 'Script written for this video; voice generated with Kokoro TTS (Apache 2.0).', '',
      '## Research sources',
      '- Nintendo Virtual Boy launch, sales and health warnings (1995): Nintendo; contemporary press.',
      '- CPSC recall notices listed above.',
      '- WHO / ITU "Safe listening devices and systems" standard (2019) and WHO hearing reports.',
      '- Aviation incident reports on headphones/earbuds catching fire in flight (2017, 2020).',
      '- Press coverage of exploding / overheating earbuds and headsets, rail-track headphone fatalities,',
      '  and chemical testing of headphones (Toxfree / ToxFree Arena studies).', '']
open(f'{OUT}/CREDITS.md', 'w').write('\n'.join(o))
print('ov', len(ovf), 'cpsc', sorted(cpsc), 'clips', len(clips))

# ---------- chapters
def mm(t): t = max(0, int(t)); return f'{t // 60}:{t % 60:02}'
items = [x for x in shots if x['type'] == 'item']
ch = ['0:00 Intro'] + [f"{mm(x['start'] - 1.0)} #{x['n']} {x['l1'].title()} {x['l2'].title()}" for x in items]
ch.append(f"{mm(T.line_start(245) - 0.3)} Outro")
json.dump(ch, open(f'{OUT}/.chapters.json', 'w'))
print('\n'.join(ch))
