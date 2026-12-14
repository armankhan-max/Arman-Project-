"""Openverse search/download. search: ov.py search 'q1' 'q2' ... ; thumbs: ov.py thumbs <tag>; dl: ov.py dl <id>=<name> ..."""
import json, sys, time, subprocess, urllib.parse, os, re
S = os.path.join(os.environ.get('VIDEO_WORK'), 'assets/ov')
UA = "BicycleDocumentary/1.0 (one-off low-volume research; generic client)"
IDX = f'{S}/index.json'
idx = json.load(open(IDX)) if os.path.exists(IDX) else {}
def wait_for(r, att):
    m = re.search(r'available in (\d+) seconds', r)
    w = int(m.group(1)) + 3 if m else (300 if '1015' in r else 30 * (att + 1))
    print('WAIT', w, r[:120].replace('\n', ' '), flush=True); time.sleep(w)
def get(url):
    for att in range(8):
        r = subprocess.run(['curl', '-s', '-A', UA, '--max-time', '40', url], capture_output=True, text=True).stdout
        try:
            d = json.loads(r)
            if 'results' in d or 'id' in d: return d
        except Exception:
            pass
        wait_for(r, att)
    return {}
def fetch_img(oid, fn, full=True):
    url = f'https://api.openverse.org/v1/images/{oid}/thumb/' + ('?full_size=true&compressed=false' if full else '')
    for att in range(8):
        subprocess.run(['curl', '-s', '-L', '-A', UA, '--max-time', '90', '-o', fn, url])
        t = subprocess.run(['file', '-b', '--mime-type', fn], capture_output=True, text=True).stdout.strip()
        if t.startswith('image/'): return True
        r = open(fn, errors='ignore').read(400) if os.path.exists(fn) else ''
        if os.path.exists(fn): os.remove(fn)
        if 'throttled' not in r and '1015' not in r: return False
        wait_for(r, att)
    return False
mode = sys.argv[1]
if mode == 'search':
    for q in sys.argv[2:]:
        tag = re.sub(r'[^a-z0-9]+', '_', q.lower())
        d = get('https://api.openverse.org/v1/images/?' + urllib.parse.urlencode({'q': q, 'license': 'by,by-sa,cc0,pdm', 'page_size': 20}))
        n = 0
        for r in d.get('results', []):
            if (r.get('width') or 0) < 700: continue
            idx[r['id']] = {'q': tag, 'src': r['source'], 'lic': r['license'], 'ver': r.get('license_version'), 'title': r['title'], 'creator': r.get('creator'),
                            'url': r['url'], 'land': r.get('foreign_landing_url'), 'w': r.get('width'), 'h': r.get('height'), 'thumb': r.get('thumbnail')}
            n += 1
        print(q, n, flush=True)
        json.dump(idx, open(IDX, 'w'), indent=0)
        time.sleep(8)
elif mode == 'thumbs':
    tag = sys.argv[2]
    os.makedirs(f'{S}/th/{tag}', exist_ok=True)
    for k, v in idx.items():
        if v['q'] != tag: continue
        fn = f'{S}/th/{tag}/{k[:8]}.jpg'
        if os.path.exists(fn): continue
        u = v['url']
        if 'staticflickr' in u:
            u2 = re.sub(r'(_[a-z])?\.jpg$', '_n.jpg', u) if re.search(r'_\w+\.jpg$', u) else u
            subprocess.run(['curl', '-s', '-L', '-A', UA, '--max-time', '30', '-o', fn, u2])
            ok = subprocess.run(['file', '-b', '--mime-type', fn], capture_output=True, text=True).stdout.startswith('image/')
            if not ok and os.path.exists(fn): os.remove(fn)
            print(tag, k[:8], 'flickr', ok, flush=True); time.sleep(0.5); continue
        print(tag, k[:8], fetch_img(k, fn, full=False), flush=True)
        time.sleep(1)
elif mode == 'dl':
    meta = json.load(open(f'{S}/dl.json')) if os.path.exists(f'{S}/dl.json') else {}
    for arg in sys.argv[2:]:
        pid, name = arg.split('=')
        k = next(k for k in idx if k.startswith(pid))
        v = idx[k]
        u = v['url']
        if 'staticflickr' in u and re.search(r'_b\.jpg$', u): pass
        fn = f'{S}/{name}.jpg'
        if os.path.exists(fn) and name in meta: print('have', name); continue
        if 'staticflickr' in u:
            subprocess.run(['curl', '-s', '-L', '-A', UA, '--max-time', '60', '-o', fn, u])
        else:
            fetch_img(k, fn, full=True)
        t = subprocess.run(['file', '-b', '--mime-type', fn], capture_output=True, text=True).stdout.strip() if os.path.exists(fn) else 'missing'
        print(name, t, v['lic'], v['creator'], flush=True)
        if t.startswith('image/'):
            meta[name] = {'id': k, 'title': v['title'], 'creator': v['creator'], 'lic': v['lic'], 'ver': v['ver'], 'src': v['src'], 'land': v['land'], 'url': u}
            json.dump(meta, open(f'{S}/dl.json', 'w'), indent=1)
        time.sleep(1)
