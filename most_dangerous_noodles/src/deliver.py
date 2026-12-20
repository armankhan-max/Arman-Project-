"""write captions_en.srt, CREDITS.md, README.md, script.txt, src/ into the delivery folder"""
import json, os, re, sys, shutil, collections
S = os.environ['VIDEO_WORK']
sys.path.insert(0, f'{S}/tools/vr')
import timing as T
import edl

OUT = sys.argv[1]
VIDNAME = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
L = json.load(open(f'{S}/build/lines.json'))

def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}'

# ---------------- captions: chunks of <=7 words / <=42 chars, break at punctuation
cues = []
for i, ln in enumerate(L):
    t0 = T.line_start(i)
    ws = ln['words']
    cur = []
    for k, (a, b, wd) in enumerate(ws):
        cur.append((a, b, wd))
        txt = ' '.join(x[2] for x in cur)
        end_punct = wd.endswith((',', '.', '?', '!', ';', ':'))
        nxt_len = len(txt) + 1 + (len(ws[k + 1][2]) if k + 1 < len(ws) else 0)
        rest = ' '.join(x[2] for x in ws[k + 1:])
        if k < len(ws) - 1 and len(rest) <= 12 and len(txt) + 1 + len(rest) <= 52:
            continue
        if k == len(ws) - 1 or (end_punct and len(cur) >= 3) or nxt_len > 42:
            cues.append([t0 + cur[0][0], t0 + cur[-1][1], txt])
            cur = []
for a, b in zip(cues, cues[1:]):
    a[1] = min(max(a[1] + 0.25, a[1]), b[0] - 0.01)
with open(f'{OUT}/captions_en.srt', 'w') as f:
    for n, (a, b, txt) in enumerate(cues, 1):
        f.write(f'{n}\n{ts(a)} --> {ts(b)}\n{txt}\n\n')

# ---------------- script
with open(f'{OUT}/script.txt', 'w') as f:
    sec = None
    for ln in L:
        if ln['sec'] != sec:
            sec = ln['sec']; f.write(f'\n## {sec}\n')
        f.write(ln['text'] + '\n')

# ---------------- credits
shots = edl.build()
mk_meta = json.load(open(f'{S}/assets/mk/meta.json'))
dl = json.load(open(f'{S}/assets/commons/dl.json'))
by_file = {v['file']: (k, v) for k, v in dl.items()}
used_mk, used_img = set(), set()
def scan(o):
    if isinstance(o, dict):
        for v in o.values(): scan(v)
    elif isinstance(o, (list, tuple)):
        for v in o: scan(v)
    elif isinstance(o, (str, int)) and str(o) in mk_meta:
        used_mk.add(str(o))
    if isinstance(o, str):
        if '/assets/commons/' in o or '/assets/cut/' in o: used_img.add(o)
for s in shots:
    if s['type'] == 'vid': used_mk.add(str(s['clip']))
    for k, v in s.items():
        if k == 'clips':
            for c in v: used_mk.add(str(c if not isinstance(c, (list, tuple, dict)) else (c[0] if not isinstance(c, dict) else c['clip'])))
    scan(s)
for s in shots:
    for k in ('bg_clip', 'clip2'):
        if s.get(k): used_mk.add(str(s[k]))
commons_used = {}
for p in used_img:
    b = os.path.basename(p)
    if '/assets/cut/' in p:
        src = os.path.join(S, 'assets/cut', b.rsplit('.', 1)[0] + '.src')
        if not os.path.exists(src): continue
        b = open(src).read().strip()
    if b in by_file:
        title, v = by_file[b]
        commons_used[title] = v

ccby = collections.OrderedDict(); pd = []
for title, v in sorted(commons_used.items()):
    art = edl._clean_artist(v.get('artist') or '') or 'Unknown author'
    h = len(art) // 2
    if len(art) % 2 == 0 and art[:h] == art[h:]: art = art[:h]
    lic = v.get('license', '')
    page = 'https://commons.wikimedia.org/wiki/' + title.replace(' ', '_')
    if lic.lower() in ('public domain', 'cc0', 'pd', 'no restrictions'):
        pd.append((title, art, lic, page))
    else:
        ccby[title] = (art, lic, page)

music = [(n, edl_name) for n, edl_name in []]
import importlib.util
spec = importlib.util.spec_from_file_location('mix', f'{S}/tools/mix.py')
src_mix = open(f'{S}/tools/mix.py').read()
tracks = re.findall(r"\((?:None|\d+),\s*'([^']+)'\)", src_mix)

title = 'The Most Dangerous Noodles Ever Sold'
with open(f'{OUT}/CREDITS.md', 'w') as f:
    f.write(f'# {title} — Credits & Licenses\n\n')
    f.write('Every image, clip and track in the video is public domain, CC0, Creative Commons\n'
            '(with attribution below), or used under the Mixkit Free License. On-screen credits\n'
            'appear in the lower-right corner of each shot that uses third-party material.\n\n')
    f.write('## Music\nAll music by **Kevin MacLeod (incompetech.com)**, licensed under\n'
            'Creative Commons: By Attribution 4.0 — https://creativecommons.org/licenses/by/4.0/\n\n')
    for t in tracks: f.write(f'- "{t}"\n')
    f.write('\n## Photos — Creative Commons (attribution required)\n')
    for t, (art, lic, page) in ccby.items():
        f.write(f'- {art} / Wikimedia Commons — {lic} — [{t[5:]}]({page})\n')
    f.write('\n## Photos — public domain / CC0\n')
    for t, art, lic, page in pd:
        f.write(f'- {art} / Wikimedia Commons — {lic} — [{t[5:]}]({page})\n')
    f.write('\nSome photos appear as background-removed cutouts (modified from the originals above).\n')
    f.write('\n## Stock video — Mixkit Free License (https://mixkit.co/license/#videoFree)\n')
    f.write('Each clip below was checked to be under the Mixkit Stock Video Free License.\n\n')
    for c in sorted(used_mk, key=lambda x: int(x) if x.isdigit() else 0):
        m = mk_meta.get(c)
        if m: f.write(f'- Mixkit clip {c} — {m["page"]}\n')
    f.write('\n## Maps\nMade with Natural Earth (public domain) — https://www.naturalearthdata.com/\n')
    f.write('\n## Voice, animation and graphics\nNarration generated with the open Kokoro TTS model (Apache 2.0). '
            'All animations, cartoons and graphics were made for this video.\n')
    f.write('\n## YouTube description credit block (paste this)\n```\n'
            'Music by Kevin MacLeod (incompetech.com)\nLicensed under Creative Commons: By Attribution 4.0\n'
            'http://creativecommons.org/licenses/by/4.0/\n\nPhotos via Wikimedia Commons:\n')
    seen = set()
    for t, (art, lic, page) in ccby.items():
        key = (art, lic)
        if key in seen: continue
        seen.add(key); f.write(f'{art} ({lic})\n')
    f.write('Stock footage: Mixkit\nMaps: Natural Earth\n```\n')

# ---------------- README with chapters
CHAP = ['Samyang Buldak "Fire Noodles"', 'The Instant Noodle Cup', 'Instant Ramen', 'MSG',
        'Nestlé Maggi Noodles', 'Samyang & the Tallow Scandal', 'Nongshim Neoguri', 'Ethylene Oxide in Noodles',
        'Formalin Noodles', 'Suantangzi Sour Noodles', 'Char Kway Teow in Taipei']
def mmss(t): t = int(t); return f'{t // 60}:{t % 60:02d}'
items = [s for s in shots if s['type'] == 'item']
dur = T.TOTAL
with open(f'{OUT}/README.md', 'w') as f:
    f.write(f'# {title}\n\nFinished YouTube video: {int(dur // 60)} min {int(dur % 60)} s, 1920×1080, 30 fps, '
            'stereo AAC, normalized to −14 LUFS.\n\n')
    f.write('| File | What it is |\n|---|---|\n')
    f.write(f'| `{VIDNAME}` | The final video. This copy is compressed so it stays under GitHub\'s 100 MB file limit. |\n')
    f.write('| `captions_en.srt` | English subtitles you can upload to YouTube. |\n')
    f.write('| `script.txt` | The full narration script. |\n')
    f.write('| `CREDITS.md` | Every source and license. Paste the music credit and the CC BY / CC BY-SA photo credits into the YouTube description. |\n')
    f.write('| `src/` | The production code: shot list (`edl.py`), scenes, cartoons, renderer, audio mix. |\n\n')
    f.write('## Chapters (for the YouTube description)\n```\n0:00 Intro\n')
    for s in items:
        name = CHAP[s['n'] - 1]
        f.write(f"{mmss(s['start'])} #{s['n']} {name}\n")
    outro = [s for s in shots if s['type'] == 'outro'][0]
    oi = [i for i, ln in enumerate(L) if ln['sec'] == 'outro'][0]
    f.write(f"{mmss(T.line_start(oi))} Outro\n```\n\n")
    f.write('## Music credit (required)\nMusic by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0\n'
            'http://creativecommons.org/licenses/by/4.0/\n')

# ---------------- src
os.makedirs(f'{OUT}/src', exist_ok=True)
for fn in ['vr/core.py', 'vr/edl.py', 'vr/scenes.py', 'vr/toons.py', 'vr/toons_noodles.py', 'vr/timing.py', 'vr/render.py', 'vr/video.py',
           'mix.py', 'tts_all.py', 'mkcut.py', 'deliver.py']:
    shutil.copy(f'{S}/tools/{fn}', f'{OUT}/src/{os.path.basename(fn)}')
print('cues', len(cues), 'commons', len(commons_used), 'mixkit', len(used_mk), 'tracks', tracks)
