"""Low-volume Commons helper that reads the normal wiki pages (the API is rate-limited from this network).
usage:
  commons_html.py cat "Category:Foo" ...        -> lists File: titles into assets/commons/cats.json
  commons_html.py info "File:Foo.jpg" ...       -> license/author into assets/commons/index.json
  commons_html.py dl "File:Foo.jpg" ...         -> downloads (<=1600px) into assets/commons/, records dl.json
"""
import json, sys, time, subprocess, urllib.parse, os, re, html
S = os.path.join(os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work')), 'assets/commons')
os.makedirs(S, exist_ok=True)
UA = "DocumentaryResearch/1.0 (one-off low-volume research; generic client)"
IDX = f'{S}/index.json'; CATS = f'{S}/cats.json'; DL = f'{S}/dl.json'
idx = json.load(open(IDX)) if os.path.exists(IDX) else {}
cats = json.load(open(CATS)) if os.path.exists(CATS) else {}
dl = json.load(open(DL)) if os.path.exists(DL) else {}


def get(url, binary_to=None):
    """polite fetch: honours Retry-After on 429/503 (shared egress IP gets throttled often)"""
    hdr = binary_to + '.hdr' if binary_to else f'{S}/.last.hdr'
    for att in range(30):
        cmd = ['curl', '-s', '-L', '-A', UA, '--max-time', '60', '-D', hdr, '-w', '\n%{http_code}']
        if binary_to: cmd = ['curl', '-s', '-L', '-A', UA, '--max-time', '120', '-D', hdr, '-o', binary_to, '-w', '%{http_code}']
        r = subprocess.run(cmd + [url], capture_output=True, text=True).stdout
        code = r.rsplit('\n', 1)[-1] if not binary_to else r.strip()
        if code == '200':
            time.sleep(2.0)
            try: os.remove(hdr)
            except OSError: pass
            return r.rsplit('\n', 1)[0] if not binary_to else True
        if code in ('404', '400', '403'):
            print('  http', code, flush=True)
            time.sleep(2.0); return None
        ra = 10
        try:
            m = re.findall(r'(?im)^retry-after:\s*(\d+)', open(hdr, errors='ignore').read())
            if m: ra = int(m[-1])
        except OSError: pass
        wait = min(300, max(ra, 10) * (1 + att // 6))
        if att % 5 == 0: print('  http', code, 'retry in', wait, flush=True)
        time.sleep(wait)
    return None


def strip(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', html.unescape(s or ''))).strip()


def page_url(title): return 'https://commons.wikimedia.org/wiki/' + urllib.parse.quote(title.replace(' ', '_'), safe=':/()')


mode = sys.argv[1]
if mode == 'cat':
    for cat in sys.argv[2:]:
        h = get(page_url(cat))
        if not h: print('FAIL', cat); continue
        files = sorted(set(html.unescape(urllib.parse.unquote(m)).replace('_', ' ') for m in re.findall(r'href="/wiki/(File:[^"#?]+)"', h)))
        subs = sorted(set(html.unescape(urllib.parse.unquote(m)).replace('_', ' ') for m in re.findall(r'href="/wiki/(Category:[^"#?]+)"', h)))
        cats[cat] = {'files': files, 'subcats': subs}
        print(cat, len(files), 'files;', 'subcats:', ', '.join(s[9:] for s in subs[:30]), flush=True)
        json.dump(cats, open(CATS, 'w'), indent=0)
elif mode in ('info', 'dl'):
    for title in sys.argv[2:]:
        if not title.startswith('File:'): title = 'File:' + title
        if title not in idx:
            h = get(page_url(title))
            if not h: print('FAIL', title); continue
            h = h.replace('&#95;', '_')
            lic = [strip(x) for x in re.findall(r'<span class="licensetpl_short"[^>]*>(.*?)</span>', h, re.S)]
            aut = re.search(r'id="fileinfotpl_aut"[^>]*>.*?</td>\s*<td[^>]*>(.*?)</td>', h, re.S)
            desc = re.search(r'class="description[^"]*"[^>]*>(.*?)</div>', h, re.S)
            orig = re.search(r'href="(https://upload\.wikimedia\.org/wikipedia/commons/[0-9a-f]/[0-9a-f]{2}/[^"]+)"[^>]*>\s*Original file', h)
            if not orig:
                orig = re.search(r'class="fullMedia"[^>]*>.*?href="(https://upload\.wikimedia\.org/wikipedia/commons/[^"]+)"', h, re.S)
            dims = re.search(r'Original file</a>(?:</bdi>)?\s*<span class="fileInfo">\((?:SVG file, nominally )?([\d,]+) × ([\d,]+)', h)
            idx[title] = {'license': ' / '.join(dict.fromkeys(lic)) if lic else '?', 'artist': strip(aut.group(1))[:120] if aut else '',
                          'desc': strip(desc.group(1))[:200] if desc else '', 'url': html.unescape(orig.group(1)).split('?')[0] if orig else '',
                          'w': int(dims.group(1).replace(',', '')) if dims else 0, 'h': int(dims.group(2).replace(',', '')) if dims else 0}
            json.dump(idx, open(IDX, 'w'), indent=0)
        v = idx[title]
        print(title, '|', v['license'], '|', v['artist'][:50], '|', v['w'], 'x', v['h'], '|', v['desc'][:80], flush=True)
        L = v['license'].upper()
        okl = any(k in L for k in ('PUBLIC DOMAIN', 'CC0', 'CC BY', 'CC-BY', 'PD')) and '-NC' not in L and '-ND' not in L
        if mode == 'dl' and not okl:
            print('  SKIP license', v['license']); continue
        if mode == 'dl' and title not in dl:
            u = v['url']
            if not u: print('  no url'); continue
            ext = u.rsplit('.', 1)[-1].lower()
            name = urllib.parse.unquote(u.rsplit('/', 1)[1])
            if ext in ('jpg', 'jpeg', 'png', 'tif', 'tiff', 'webp'):
                # MediaWiki thumb.php (standard width), fetched slowly and sequentially
                wd = 1280 if v['w'] > 1280 else (960 if v['w'] > 960 else (500 if v['w'] > 500 else 0))
                if wd:
                    u = 'https://commons.wikimedia.org/w/thumb.php?' + urllib.parse.urlencode({'f': name, 'w': wd})
                    if ext in ('tif', 'tiff'): ext = 'jpg'
            fn = 'c_' + re.sub(r'[^A-Za-z0-9]+', '_', title[5:].rsplit('.', 1)[0])[:60] + '.' + ext
            ok = get(u, f'{S}/{fn}')
            t = subprocess.run(['file', '-b', '--mime-type', f'{S}/{fn}'], capture_output=True, text=True).stdout.strip()
            if not ok or not t.startswith('image/'):
                print('  DLFAIL', fn, t)
                try: os.remove(f'{S}/{fn}')
                except OSError: pass
                continue
            dl[title] = {'file': fn, 'license': v['license'], 'artist': v['artist'], 'url': page_url(title)}
            json.dump(dl, open(DL, 'w'), indent=1)
            print('  ->', fn, flush=True)
            time.sleep(15)
