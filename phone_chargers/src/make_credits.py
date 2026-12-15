"""CREDITS.md from what the shot list actually uses"""
import os, json, re, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import edl
from core import S
A = f'{S}/assets'
shots = edl.build()
dl = json.load(open(f'{A}/commons/dl.json'))
byfile = {v['file']: (t, v) for t, v in dl.items()}
meta = json.load(open(f'{A}/mk/meta.json'))

clips, imgs = set(), set()
def addimg(p):
    if isinstance(p, str) and p.startswith('/'): imgs.add(p)
for s in shots:
    if s['type'] == 'vid': clips.add(str(s['clip']))
    for k in ('img', 'sil'): addimg(s.get(k))
    for it in s.get('items', []) if isinstance(s.get('items'), list) else []:
        if isinstance(it, dict): addimg(it.get('img'))
    for pr in s.get('prods', []) or []: addimg(pr[0])
cut_src = set()
for p in list(imgs):
    if '/cut/' in p:
        src = edl.CUT_SRC.get(os.path.basename(p))
        if src: cut_src.add(edl.F(src))
imgs |= cut_src

commons, cpsc = [], set()
for p in sorted(imgs):
    b = os.path.basename(p); d = os.path.basename(os.path.dirname(p))
    if d == 'commons' and b in byfile: commons.append(byfile[b])
    elif d == 'cpsc': cpsc.add(b)
    elif d == 'cut' and os.path.basename(p) not in edl.CUT_SRC: cpsc.add('cut:' + b)

CPSC_PAGES = [
    ('Samsung Galaxy Note7 recall photos (2016)', 'https://www.cpsc.gov/Recalls/2016/Samsung-Recalls-Galaxy-Note7-Smartphones'),
    ('Apple travel adapter kit / wall plug recall photos (2016)', 'https://www.cpsc.gov/Recalls/2016/apple-recalls-travel-adapter-kits-and-plugs'),
    ('AmazonBasics portable power bank recall photos (2018)', 'https://www.cpsc.gov/recalls/2018/amazon-recalls-portable-power-banks-due-to-fire-and-chemical-burn-hazards-recall-alert'),
    ('IKEA ÅSKSTORM USB charger recall photos (2024)', 'https://www.cpsc.gov/Recalls/2024/IKEA-Recalls-USB-Chargers-Due-to-Burn-and-Electric-Shock-Hazards'),
    ('Anker PowerCore 10000 recall photo (June 2025)', 'https://www.cpsc.gov/Recalls/2025/More-than-One-Million-Anker-Power-Banks-Recalled-Due-to-Fire-and-Burn-Hazards-Manufactured-by-Anker-Innovations'),
    ('Anker power bank recall photo (September 2025)', 'https://www.cpsc.gov/Recalls/2025/Anker-Power-Banks-Recalled-Due-to-Fire-and-Burn-Hazards-Manufactured-by-Anker-Innovations-1'),
]
SECTIONS = [('I Can Feel it Coming', 'cold open + title'), ('Hard Boiled', '#1 knock-off iPhone chargers, #11 Anker'),
            ('Envision', '#2 Nokia chargers'), ('Half Mystery', '#3 Apple wall plug, #10 IKEA'), ('Twisting', '#4 USB-C cables'),
            ('River of Io', '#5 AmazonBasics power bank'), ('Morgana Rides', '#6 counterfeit Apple chargers'),
            ('Rising Tide', '#7 Galaxy Note 7'), ('Crypto', '#8 O.MG cable + #9 public charging stations'),
            ('Stay the Course', '#12 power banks on planes + outro')]
RESEARCH = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'research_sources.md')).read()

o = []
o.append('# The Most Dangerous Phone Chargers Ever Sold — Credits & Licenses\n')
o.append('Every image, clip and track in the video is public domain, CC0, Creative Commons\n(with attribution below), U.S. government work, or used under the Mixkit Free License.\nOn-screen credits appear in the lower-right corner of each shot that uses third-party material.\n')
o.append('## Music\nAll music by **Kevin MacLeod (incompetech.com)**, licensed under\nCreative Commons: By Attribution 4.0 — https://creativecommons.org/licenses/by/4.0/\n')
for n, w in SECTIONS: o.append(f'- "{n}" — {w}')
o.append('')
o.append('## Voice\nNarration generated with Kokoro TTS (Apache-2.0 model weights).\n')
cc = [x for x in commons if not re.search(r'public domain|cc0|^pd', x[1]['license'], re.I)]
pd = [x for x in commons if x not in cc]
o.append('## Photos — Wikimedia Commons, Creative Commons (attribution required)\n')
o.append('| File | Author | License |\n|---|---|---|')
for t, v in sorted(cc):
    art = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', v['artist'])).strip() or 'see file page'
    o.append(f"| [{t[5:]}]({v['url']}) | {art} | {v['license']} |")
o.append('')
o.append('## Public domain / CC0\n')
for t, v in sorted(pd):
    art = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', v['artist'])).strip()
    o.append(f"- [{t[5:]}]({v['url']}) — {art + ', ' if art else ''}{v['license']}")
o.append('- U.S. Consumer Product Safety Commission (CPSC) recall photos — U.S. government work:')
for n, u in CPSC_PAGES: o.append(f'  - {n}: {u}')
o.append('- Map data: Natural Earth (public domain) — https://www.naturalearthdata.com/')
o.append('- Cartoons, charts, cards and all other graphics were drawn for this video.\n')
o.append('## Stock video — Mixkit Free License\nEach clip below was checked on its Mixkit page and carries the **Free License**\n(https://mixkit.co/license/#videoFree).\n')
o.append('| ID | Clip | Page |\n|---|---|---|')
for c in sorted(clips, key=int):
    m = meta.get(c, {})
    o.append(f"| {c} | {m.get('title', '')} | https://mixkit.co/free-stock-video/x-{c}/ |")
o.append('')
o.append(RESEARCH)
out = sys.argv[1] if len(sys.argv) > 1 else f'{S}/build/CREDITS.md'
open(out, 'w').write('\n'.join(o) + '\n')
print('credits:', len(clips), 'clips,', len(cc), 'CC photos,', len(pd), 'PD/CC0 photos ->', out)
