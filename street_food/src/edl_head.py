"""shared helpers for the shot list of 'The Most Dangerous Street Foods Ever Sold'"""
import json, os, re, glob
import timing as T
import scenes
from core import S, W, H, RED, YEL, WHITE, INK, GREEN, CREAM

A = f'{S}/assets'

# ------------------------------------------------------------------ asset helpers + credits
_CIDX = json.load(open(f'{A}/commons/index.json'))
_CCR = {}
for _t, _v in _CIDX.items():
    _CCR['c_' + re.sub(r'[^A-Za-z0-9]+', '_', _t[5:])[:60]] = (_v.get('artist') or '', _v.get('license') or '', _t)
_CUTCR = json.load(open(f'{A}/cut/credits.json')) if os.path.exists(f'{A}/cut/credits.json') else {}

_SEARCH = ['commons', 'img', 'cut']

def F(sub):
    """find unique asset by substring"""
    hits = []
    for d in _SEARCH:
        if not os.path.isdir(f'{A}/{d}'): continue
        for f in sorted(os.listdir(f'{A}/{d}')):
            if sub in f and f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')):
                hits.append(f'{A}/{d}/{f}')
    if not hits:
        raise KeyError(f'asset not found: {sub}')
    return hits[0]

USED = {}

def _clean_artist(art):
    art = re.sub(r'<[^>]+>', '', art or '').strip()
    art = re.sub(r'\s+', ' ', art)
    if len(art) > 34: art = art[:34].rsplit(' ', 1)[0]
    return art

def CR(path):
    b = os.path.basename(path)
    d = os.path.basename(os.path.dirname(path))
    if d == 'commons':
        art, lic, title = _CCR.get(b.rsplit('.', 1)[0], ('', '', ''))
        USED[title or b] = (art, lic)
        art = _clean_artist(art)
        l = lic.lower()
        if l in ('public domain', 'no restrictions', 'pd') or l.startswith('pd') or 'public domain' in l:
            return f'Image: {art + " / " if art else ""}Wikimedia Commons (public domain)'
        if lic == 'CC0':
            return f'Image: {art + " / " if art else ""}Wikimedia Commons (CC0)'
        return f'Photo: {art} / Wikimedia Commons, {lic}'
    if d == 'cut':
        src = _CUTCR.get(b)
        if src: return CR(src)
    return None

# ------------------------------------------------------------------ anchors
CUT = -0.10  # cut a hair before the word lands

def ls(i, off=CUT): return T.line_start(i) + off
def w(i, key, occ=0, off=CUT): return T.word_time(i, key, occ) + off

SH = []
def sh(t, typ, **p):
    p['start'] = t; p['type'] = typ
    SH.append(p)
    return p

MK_USED = set()
def vid(t, clip, ss=0.0, mv='in', **k):
    MK_USED.add(str(clip))
    return sh(t, 'vid', clip=str(clip), ss=ss, mv=mv, **k)
def photo(t, key, **k):
    path = F(key) if not key.startswith('/') else key
    k.setdefault('credit', CR(path))
    return sh(t, 'photo', img=path, **k)
def cut(t, key, **k):
    path = F(key)
    k.setdefault('credit', CR(path))
    return sh(t, 'cut', img=path, **k)
def big(t, rows, **k): return sh(t, 'big', rows=rows, **k)
def stat(t, items, **k): return sh(t, 'stat', items=items, **k)
def item(t, n, l1, l2, year=None): return sh(t, 'item', n=n, l1=l1, l2=l2, year=year)
def teaser(t, **k): return sh(t, 'teaser', **k)
def head(t, src, date, txt, **k):
    if 'img' in k and not k['img'].startswith('/'):
        k['img'] = F(k['img']); k.setdefault('credit', CR(k['img']))
    return sh(t, 'headline', src=src, date=date, text=txt, **k)
def vcard(t, clip, ss, **k):
    MK_USED.add(str(clip))
    return sh(t, 'vcard', clip=str(clip), ss=ss, **k)
def doc(t, key, **k):
    path = F(key); k.setdefault('credit', CR(path))
    return sh(t, 'doc', img=path, **k)
def mp(t, **k): return sh(t, 'map', **k)
def toon(t, name, **k): return sh(t, 'toon_' + name, **k)
def case(t, **k): return sh(t, 'case', **k)
def quote(t, **k): return sh(t, 'quote', **k)
def tl(t, **k): return sh(t, 'timeline', **k)
def lst(t, **k): return sh(t, 'list', **k)
def photos(t, items, **k):
    for it in items:
        if not it['img'].startswith('/'): it['img'] = F(it['img'])
    k.setdefault('credit', ' · '.join(dict.fromkeys(filter(None, [CR(it['img']) for it in items])))[:110] or None)
    return sh(t, 'photos', items=items, **k)

TAGS = [('banned?', 300, 250, -8), ('deadly', 210, 560, 6), ('toxic?', 330, 820, -10), ('fake?', 1640, 330, 9), ('raw?', 1600, 760, -6), ('unsafe', 1700, 560, 4)]
