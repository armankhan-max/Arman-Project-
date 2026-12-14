"""Download Commons files straight from the URLs already stored in index.json (no API call needed),
at a standard thumbnail size, serially, honouring Retry-After.  usage: commons_dl_idx.py <patterns.txt>"""
import json, sys, time, subprocess, os, re
S = os.path.join(os.environ['VIDEO_WORK'], 'assets/commons')
UA = "StreetFoodDocumentary/1.0 (one-off low-volume research; generic client)"
idx = json.load(open(f'{S}/index.json'))
meta = json.load(open(f'{S}/dl.json')) if os.path.exists(f'{S}/dl.json') else {}
pats = [l.strip() for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
for p in pats:
    m = [t for t in idx if p.lower() in t.lower()]
    if not m: print('NOMATCH', p, flush=True); continue
    t = m[0]
    if t in meta: print('have', meta[t]['file'], flush=True); continue
    v = idx[t]
    orig = v['url'].split('?')[0]
    base = orig.split('/')[-1]
    std = [x for x in (330, 500, 960, 1280) if x < (v.get('w') or 0)]
    if std:
        u = orig.replace('/wikipedia/commons/', '/wikipedia/commons/thumb/') + f'/{std[-1]}px-' + base
        if base.lower().endswith(('.tif', '.tiff')): u += '.jpg'
    else:
        u = orig
    ext = u.split('.')[-1].lower()
    if ext in ('tif', 'tiff'): ext = 'jpg'
    fn = 'c_' + re.sub(r'[^A-Za-z0-9]+', '_', t[5:])[:60] + '.' + ext
    for att in range(6):
        time.sleep(8)
        hd = subprocess.run(['curl', '-s', '-A', UA, '-D', '-', '-o', f'{S}/{fn}', u], capture_output=True, text=True).stdout
        mt = subprocess.run(['file', '-b', '--mime-type', f'{S}/{fn}'], capture_output=True, text=True).stdout.strip()
        if mt.startswith('image/'): break
        os.remove(f'{S}/{fn}')
        ra = re.search(r'(?im)^retry-after:\s*(\d+)', hd)
        wait = max(int(ra.group(1)) if ra else 60, 30) * (att + 1)
        print('retry in', wait, flush=True); time.sleep(wait)
    else:
        print('DLFAIL', fn, flush=True); continue
    meta[t] = {'file': fn, 'license': v['license'], 'artist': v['artist'], 'url': orig}
    json.dump(meta, open(f'{S}/dl.json', 'w'), indent=1)
    print(fn, v['license'], flush=True)
print('IDXDONE', flush=True)
