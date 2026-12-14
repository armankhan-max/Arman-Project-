"""Write captions_en.srt, CREDITS.md and README.md for the finished video.
usage: deliver.py <out_dir> <video_filename> <duration_seconds>"""
import sys, os, json, re
S = os.environ['VIDEO_WORK']
sys.path.insert(0, f'{S}/tools/vr')
import timing as T
import edl

out, vname, dur = sys.argv[1], sys.argv[2], float(sys.argv[3])
TITLE = 'The Most Dangerous Street Foods Ever Sold'
os.makedirs(out, exist_ok=True)

# ------------------------------------------------------------------ captions: whole words from the script, <=42 chars, break at line ends
def ts(x):
    ms = int(round(x * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'

cues = []
for i, l in enumerate(T.L):
    toks = l['text'].split()
    ws = l['words']
    if len(toks) != len(ws):   # fall back to aligned tokens if the counts ever differ
        toks = [w[2] for w in ws]
    items = [(tok, T.line_start(i) + a, T.line_start(i) + b) for tok, (a, b, _) in zip(toks, ws)]
    full = len(' '.join(toks))
    n = max(1, -(-full // 42))          # number of cues for this line
    target = full / n
    cur = []
    for it in items:
        ln = len(' '.join(x[0] for x in cur + [it]))
        if cur and len(cues) < 10**9 and (ln > 42 or (ln > target * 1.08 and len(' '.join(x[0] for x in cur)) >= target * 0.7)):
            cues.append(cur); cur = []
        cur.append(it)
    if cur: cues.append(cur)
    # no orphan word at the end of a sentence: merge it back (or pull a word over)
    k0 = len(cues) - 1
    tl = lambda c: len(' '.join(x[0] for x in c))
    if k0 >= 1 and cues[k0][0] in items and cues[k0 - 1][0] in items and tl(cues[k0]) < 14:
        if tl(cues[k0 - 1]) + 1 + tl(cues[k0]) <= 52:
            cues[k0 - 1] = cues[k0 - 1] + cues.pop()
        elif len(cues[k0 - 1]) > 2:
            cues[k0] = [cues[k0 - 1].pop()] + cues[k0]
with open(f'{out}/captions_en.srt', 'w') as f:
    prev_end = 0
    for n, c in enumerate(cues, 1):
        a = max(c[0][1], prev_end + 0.01); b = max(c[-1][2] + 0.12, a + 0.5)
        if n < len(cues): b = min(b, cues[n][0][1] - 0.01)
        prev_end = b
        f.write(f"{n}\n{ts(a)} --> {ts(b)}\n{' '.join(x[0] for x in c)}\n\n")

# ------------------------------------------------------------------ shots -> what was used
shots = edl.build()
items = [s for s in shots if s['type'] == 'item']
def mmss(x): return f'{int(x // 60)}:{int(x % 60):02d}'
chap = ['0:00 Intro'] + [f"{mmss(s['start'])} #{s['n']} {s['l1'].title() if s['l1'].isupper() else s['l1']} {s['l2'].title()}" for s in items]
chap = [c.replace("China'S", "China's").replace("Dragon'S", "Dragon's").replace('Koi Pla', 'Koi Pla') for c in chap]

lic = json.load(open(f'{S}/assets/mixkit/lic.json'))
idx = json.load(open(f'{S}/assets/mixkit/index.json'))
mk = sorted(edl.MK_USED, key=int)
bad = [v for v in mk if lic.get(v, ['?'])[0] != 'videoFree']
assert not bad, f'non-free Mixkit clips in use: {bad}'

cc, pd = {}, set()
for title, (art, l) in edl.USED.items():
    art = re.sub(r'<[^>]+>', '', art or '').strip()
    art = re.sub(r'\s+', ' ', art) or 'unknown author'
    ll = l.lower()
    if ll == 'cc0' or 'public domain' in ll or ll.startswith('pd') or ll in ('no restrictions',):
        pd.add((art, title)); continue
    assert re.match(r'^cc[ -]by', ll), f'unexpected license {l} for {title}'
    cc.setdefault((art, l), []).append(title)

music = [('I Can Feel it Coming', 'cold open + #1 chicken shawarma'), ('Hard Boiled', "#2 China's gutter oil"),
         ('Half Mystery', "#3 dragon's breath + #10 street ceviche"), ('Envision', '#4 pani puri'),
         ('Twisting', '#5 pink cotton candy'), ('River of Io', '#6 fake lamb skewers'), ('Morgana Rides', '#7 sannakji'),
         ('Rising Tide', '#8 mochi'), ('Crypto', '#9 street momos'), ('Stay the Course', '#11 koi pla + outro')]

with open(f'{out}/CREDITS.md', 'w') as f:
    f.write(f'# {TITLE} — Credits & Licenses\n\n')
    f.write('Every image, clip and track in the video is public domain, CC0, Creative Commons\n'
            '(with attribution below), or used under the Mixkit Free License. On-screen credits\n'
            'appear in the lower-right corner of each shot that uses third-party material.\n'
            'Cartoons, maps, charts, headline cards and text graphics were made for this video.\n\n')
    f.write('## Music\nAll music by **Kevin MacLeod (incompetech.com)**, licensed under\n'
            'Creative Commons: By Attribution 4.0 — https://creativecommons.org/licenses/by/4.0/\n\n')
    for m, w in music: f.write(f'- "{m}" — {w}\n')
    f.write('\n## Photos — Creative Commons (attribution required)\n')
    f.write('Cut-out product images were made by removing the background from the photos listed here\n'
            '(an adaptation; the same license applies).\n\n')
    for (art, l), titles in sorted(cc.items(), key=lambda x: x[0][0].lower()):
        files = ', '.join(f'[{t[5:]}](https://commons.wikimedia.org/wiki/{t.replace(" ", "_")})' for t in sorted(titles))
        f.write(f'- {art} / Wikimedia Commons — {l} — {files}\n')
    f.write('\n## Public domain / CC0\n')
    for art, t in sorted(pd):
        f.write(f'- {art} / Wikimedia Commons — [{t[5:]}](https://commons.wikimedia.org/wiki/{t.replace(" ", "_")})\n')
    f.write('- Map data: Natural Earth (public domain) — https://www.naturalearthdata.com/\n')
    f.write('\n## Stock video — Mixkit Free License\nEach clip below was checked on its Mixkit page and carries the **Free License**\n'
            '(https://mixkit.co/license/#videoFree).\n\n| ID | Clip | Page |\n|---|---|---|\n')
    for v in mk:
        d = idx.get(v, {})
        name = (d.get('title') or d.get('desc') or '').strip().rstrip('.')
        href = d.get('href') or f'/free-stock-video/x-{v}/'
        f.write(f'| {v} | {name} | https://mixkit.co{href} |\n')
    f.write('\n## Voice\nNarration generated with Kokoro TTS (Apache 2.0 model weights).\n')
    f.write('\n## Sources for the facts\nSee the comments in `src/edl.py` and the script; every case is drawn from\n'
            'news reports, health-agency notices and published medical case reports.\n')

m, s = divmod(int(round(dur)), 60)
with open(f'{out}/README.md', 'w') as f:
    f.write(f'# {TITLE}\n\nFinished YouTube video: {m} min {s} s, 1920×1080, 30 fps, stereo AAC, normalized to −14 LUFS.\n\n')
    f.write('| File | What it is |\n|---|---|\n')
    f.write(f'| `{vname}` | The final video. This copy is compressed so it stays under GitHub\'s 100 MB file limit. |\n')
    f.write('| `captions_en.srt` | English subtitles you can upload to YouTube. |\n| `script.txt` | The full narration script. |\n')
    f.write('| `CREDITS.md` | Every source and license. Paste the music credit and the CC BY / CC BY-SA photo credits into the YouTube description. |\n')
    f.write('| `src/` | The production code: shot list (`edl.py`), scenes, cartoons, renderer, audio mix. |\n\n')
    f.write('## Chapters (for the YouTube description)\n```\n' + '\n'.join(chap) + '\n```\n\n')
    f.write('## Music credit (required)\nMusic by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0\n'
            'http://creativecommons.org/licenses/by/4.0/\n')
print('cues', len(cues), 'mixkit', len(mk), 'cc', sum(len(v) for v in cc.values()), 'pd', len(pd))
print('\n'.join(chap))
