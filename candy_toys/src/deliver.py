"""write captions_en.srt, CREDITS.md, README.md for the candy-toys video into OUT"""
import json, os, sys, re
S = os.environ['VIDEO_WORK']
OUT = sys.argv[1]
sys.path.insert(0, f'{S}/tools/vr')
import timing as T
import edl

L = json.load(open(f'{S}/build/lines.json'))

# ------------------------------------------------------------------ SRT
def ts(x):
    ms = int(round(x * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'

cues = []
for i, l in enumerate(L):
    st = T.line_start(i)
    ws = l['words']
    cur = []
    for wd in ws:
        cur.append(wd)
        txt = ' '.join(x[2] for x in cur)
        end_sent = re.search(r'[.?!,]$', wd[2]) and len(cur) >= 3
        if len(txt) >= 38 or end_sent:
            cues.append((st + cur[0][0], st + cur[-1][1], txt)); cur = []
    if cur:
        txt = ' '.join(x[2] for x in cur)
        if cues and len(cur) <= 2 and len(cues[-1][2]) + len(txt) < 48 and abs(cues[-1][1] - (st + cur[0][0])) < 0.6:
            a, b, t0 = cues.pop(); cues.append((a, st + cur[-1][1], t0 + ' ' + txt))
        else:
            cues.append((st + cur[0][0], st + cur[-1][1], txt))
with open(f'{OUT}/captions_en.srt', 'w') as f:
    for k, (a, b, t) in enumerate(cues, 1):
        b = max(b, a + 0.6)
        if k < len(cues): b = min(b, cues[k][0] - 0.01)
        f.write(f'{k}\n{ts(a)} --> {ts(b)}\n{t}\n\n')

# ------------------------------------------------------------------ credits
shots = edl.build()
imgs, clips, pres = set(), set(), set()
def add_img(p):
    if p and isinstance(p, str) and '/assets/' in p: imgs.add(p)
for s in shots:
    add_img(s.get('img')); add_img(s.get('sil'))
    for it in s.get('items', []) if isinstance(s.get('items'), list) else []:
        if isinstance(it, dict): add_img(it.get('img'))
    bg = s.get('bg')
    if isinstance(bg, tuple): add_img(bg[1])
    for pr in s.get('prods') or []: add_img(pr[0])
    if s['type'] in ('vid',) and s['clip'].isdigit(): clips.add(int(s['clip']))
    if s['type'] in ('vcard', 'vid') and '/pre/' in s['clip']: pres.add(os.path.basename(s['clip'])[:-4])

ov = json.load(open(f'{S}/assets/ov/index.json'))
rows = {}
for p in sorted(imgs):
    b = os.path.basename(p).rsplit('.', 1)[0]
    d = os.path.basename(os.path.dirname(p))
    key = edl.CUT_SRC[b] if d == 'cut' else b
    v = ov[key]
    rows[key] = v
lic_name = {'by': 'CC BY', 'by-sa': 'CC BY-SA', 'cc0': 'CC0', 'pdm': 'Public Domain Mark'}
src_name = {'flickr': 'Flickr', 'wikimedia': 'Wikimedia Commons'}
mk_meta = {l.split(' ', 2)[0]: l.split(' ', 2)[2].strip() for l in open(f'{S}/free_list.txt') if l.strip()}
pre_t = {'EatforHe1954': '"Eat for Health" (1954)', 'PartyMag1938': '"Party Magic" (Beich screen ad, ca. 1938)'}

ITEMS = [(5, '#1 Kinder Surprise'), (30, '#2 Candy Cigarettes'), (47, '#3 Pop Rocks'), (67, '#4 Nestlé Magic'),
         (84, '#5 Garbage Pail Kids'), (102, '#6 Mini Fruit Jelly Cups'), (120, '#7 Toxic Waste'), (139, '#8 Bubble Yum'),
         (157, '#9 Haribo Sugar-Free Gummy Bears'), (174, '#10 Candy-Looking E-Liquids'), (189, '#11 Copycat Cannabis Edibles'),
         (206, '#12 The Candy Man')]
TR = [('Volatile Reaction', 'cold open'), ('I Can Feel it Coming', '#1'), ('Hard Boiled', '#2'), ('Envision', '#3'), ('Half Mystery', '#4'),
      ('Twisting', '#5'), ('River of Io', '#6'), ('Crypto', '#7'), ('Morgana Rides', '#8'), ('Rising Tide', '#9'), ('Stay the Course', '#10'),
      ('Lightless Dawn', '#11'), ('Darkest Child', '#12 + outro')]

with open(f'{OUT}/CREDITS.md', 'w') as f:
    f.write('# The Most Controversial Candy Toys Ever Sold — Credits & Licenses\n\n')
    f.write('Every image, clip and track in the video is public domain, CC0, Creative Commons (with attribution below),\n'
            'or used under the Mixkit Free License. On-screen credits appear in the lower-right corner of each shot that uses\n'
            'third-party material. Product names and logos visible in photos belong to their owners and are shown for\n'
            'commentary and identification only.\n\n')
    f.write('## Music\nAll music by **Kevin MacLeod (incompetech.com)**, licensed under Creative Commons: By Attribution 4.0 —\n'
            'https://creativecommons.org/licenses/by/4.0/\n\n')
    for n, w in TR: f.write(f'- "{n}" — {w}\n')
    f.write('\n## Photos — Creative Commons / public domain (via Openverse)\n')
    f.write('| File | Title | Author | License | Source |\n|---|---|---|---|---|\n')
    for k, v in sorted(rows.items()):
        lic = lic_name.get(v['license'], v['license']) + (f" {v['license_version']}" if v['license'] in ('by', 'by-sa') else '')
        title = (v.get('title') or '').replace('|', '/')[:70]
        f.write(f"| {k} | {title} | {v.get('creator') or '—'} | {lic} | {v.get('landing')} |\n")
    f.write('\nCutouts (background removed) were made from: ' + ', '.join(f'{c} ← {s}' for c, s in edl.CUT_SRC.items()) + '.\n')
    f.write('\n## Archive footage — public domain\n')
    for p in sorted(pres): f.write(f'- Prelinger Archives (archive.org), {pre_t.get(p, p)} — https://archive.org/details/{p}\n')
    f.write('\n## Maps\n- Natural Earth (public domain) — https://www.naturalearthdata.com/\n')
    f.write('\n## Stock video — Mixkit Free License\nEach clip below was checked on its Mixkit page and carries the **Free License**\n'
            '(https://mixkit.co/license/#videoFree).\n\n')
    for c in sorted(clips): f.write(f'- {c} — {mk_meta.get(str(c), "")} — https://mixkit.co/free-stock-video/x-{c}/\n')
    f.write('\n## Voice\nNarration generated with Kokoro TTS (Apache 2.0), voices am_michael + am_fenrir.\n')
    f.write('\n## Main sources for the script\n'
            '- U.S. Customs and Border Protection statements on Kinder Surprise seizures (2011) and fines; news coverage of the 2012 Blaine, WA stop\n'
            '- Ferrero / news coverage of the 2022 Arlon (Belgium) salmonella outbreak; WHO / ECDC outbreak reports\n'
            '- Klein et al., candy cigarettes and smoking studies; North Dakota ban 1953–1967\n'
            '- General Foods 1979 letters about the Pop Rocks rumor (contemporary news coverage)\n'
            '- CPSC review of Nestlé Magic (1997)\n'
            '- Original Appalachian Artworks v. Topps (Garbage Pail Kids settlement)\n'
            '- FDA import alert on konjac jelly candies (2001); Australian ban on mini jelly cups with konjac\n'
            '- California Department of Public Health warning on Toxic Waste Nuclear Sludge bars (January 2011); FDA lead guidance for candy (2006)\n'
            '- Orange County Register investigation into lead in Mexican candy (2004)\n'
            '- Life Savers 1977 newspaper ads on the Bubble Yum rumor\n'
            '- FDA/FTC warning letters on kid-appealing e-liquids (May 2018); Pediatrics (2018) on e-cigarette exposures\n'
            '- Tweet et al., "Pediatric Edible Cannabis Exposures and Acute Toxicity: 2017–2021", Pediatrics (2023)\n'
            '- O\'Bryan v. State (Texas Court of Criminal Appeals); news archives on the 1974 Deer Park case\n')

# ------------------------------------------------------------------ README
def mmss(x): x = int(x); return f'{x // 60}:{x % 60:02d}'
dur = T.TOTAL
with open(f'{OUT}/README.md', 'w') as f:
    f.write('# The Most Controversial Candy Toys Ever Sold\n\n')
    f.write(f'Finished YouTube video: {int(dur // 60)} min {int(dur % 60)} s, 1920×1080, 30 fps, stereo AAC, normalized to −14 LUFS.\n\n')
    f.write('| File | What it is |\n|---|---|\n')
    f.write('| `The_Most_Controversial_Candy_Toys_Ever_Sold.mp4` | The final video. This copy is compressed so it stays under GitHub\'s 100 MB file limit. |\n')
    f.write('| `captions_en.srt` | English subtitles you can upload to YouTube. |\n| `script.txt` | The full narration script. |\n')
    f.write('| `CREDITS.md` | Every source and license. Paste the music credit and the CC BY / CC BY-SA photo credits into the YouTube description. |\n')
    f.write('| `src/` | The production code: shot list (`edl.py`), scenes, cartoons, renderer, audio mix. |\n\n')
    f.write('## Chapters (for the YouTube description)\n```\n0:00 Intro\n')
    for i, n in ITEMS: f.write(f'{mmss(T.line_start(i) - 0.1)} {n}\n')
    f.write(f'{mmss(T.line_start(227))} Outro\n```\n\n')
    f.write('## Music credit (required)\nMusic by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0\n'
            'http://creativecommons.org/licenses/by/4.0/\n')
print('cues', len(cues), 'imgs', len(rows), 'clips', len(clips), 'pre', pres)
