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
    ('Lawn darts ban (1988) and consumer warning (1997)', 'https://www.cpsc.gov/Newsroom/News-Releases/1997/Following-Recent-Injury-CPSC-Reissues-Warning-Lawn-Darts-Are-Banned-and-Should-Be-Destroyed'),
    ('Galoob Sky Dancers recall (2000)', 'https://www.cpsc.gov/Recalls/2000/cpsc-galoob-toys-inc-announce-recall-of-sky-dancers-flying-dolls'),
    ('Magnetix magnetic building set recall (2006, expanded 2007)', 'https://www.cpsc.gov/Recalls/2007/Magnetix-Magnetic-Building-Set-Recall-Expanded-Serious-Injuries-Continue-to-be-Reported-to-CPSC'),
    ('Mattel Polly Pocket magnetic play sets recall (2006/2007)', 'https://www.cpsc.gov/Recalls/2007/Serious-Injuries-Prompt-Recall-of-Mattels-Polly-Pocket-Magnetic-Play-Sets'),
    ('Hasbro Easy-Bake Oven recalls (2007)', 'https://www.cpsc.gov/Recalls/2007/New-Easy-Bake-Oven-Recall-Following-Partial-Finger-Amputation-Consumers-Urged-to-Return-Toy-Ovens'),
    ('Fisher-Price and Mattel lead paint recalls (2007) and 2009 civil penalty', 'https://www.cpsc.gov/content/mattel-fisher-price-to-pay-23-million-civil-penalty-for-violating-federal-lead-paint-ban'),
    ('Spin Master Aqua Dots recall (2007)', 'https://cpsc.gov/Recalls/2007/spin-master-recalls-aqua-dots-children-became-unconscious-after-swallowing-beads'),
    ('Buckyballs and Buckycubes recalls (2010, 2013/2014)', 'https://www.cpsc.gov/Newsroom/News-Releases/2014/Buckyballs-and-Buckycubes-High-Powered-Magnet-Sets-Recalled'),
    ('Self-balancing scooter / hoverboard recalls (2016 and later)', 'https://www.cpsc.gov/Recalls/2016/Self-Balancing-Scooters-Hoverboards-Recalled-by-10-Firms'),
    ('Water beads activity kit recall (2023)', 'https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Water-Beads-Information-Center'),
    ('Recall photos retrieved through the CPSC SaferProducts.gov recall API', 'https://www.saferproducts.gov/RestWebServices/Recall'),
]
SECTIONS = [('I Can Feel it Coming', 'cold open + title'), ('Hard Boiled', '#1 lawn darts, #10 Buckyballs'),
            ('Envision', '#2 Gilbert U-238 Atomic Energy Lab, #11 hoverboards'), ('Half Mystery', '#3 clackers, #9 Aqua Dots'),
            ('Twisting', '#4 Cabbage Patch Snacktime Kids'), ('River of Io', '#5 Sky Dancers'), ('Morgana Rides', '#6 Magnetix'),
            ('Rising Tide', '#7 Easy-Bake Oven'), ('Crypto', '#8 lead paint toys (2007)'),
            ('Stay the Course', '#12 water beads + outro')]
RESEARCH = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'research_sources.md')).read()

o = []
o.append('# The Most Dangerous Toys Ever Sold — Credits & Licenses\n')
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
prel = sorted({os.path.basename(str(s.get('clip'))).rsplit('.', 1)[0] for s in shots if '/prel/' in str(s.get('clip'))})
if prel:
    o.append('- Archival film — Prelinger Archives via the Internet Archive (public domain):')
    for pid in prel:
        try: ttl = json.load(open(f'{A}/prel/m_{pid}.json'))['metadata']['title']
        except Exception: ttl = pid
        o.append(f'  - "{ttl}": https://archive.org/details/{pid}')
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
