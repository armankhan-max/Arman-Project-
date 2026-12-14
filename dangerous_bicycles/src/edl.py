"""shot list for 'The Most Dangerous Bicycles Ever Sold'"""
import json, os, re, glob
import timing as T
import scenes
from core import S, W, H, RED, YEL, WHITE, INK, GREEN, CREAM

A = f'{S}/assets'
PRE = f'{A}/pre'

# ------------------------------------------------------------------ asset helpers + credits
_OV = json.load(open(f'{A}/ov/dl.json')) if os.path.exists(f'{A}/ov/dl.json') else {}
_LOC = json.load(open(f'{A}/loc/meta.json')) if os.path.exists(f'{A}/loc/meta.json') else {}
_SEARCH = ['ov', 'loc', 'cut', 'sil', 'commons']
_CM = json.load(open(f'{A}/commons/dl.json')) if os.path.exists(f'{A}/commons/dl.json') else {}
ALIAS = {'surron1': 'surron2', 'zx1': 'zx_ov',
         'drais_portrait': 'c_KarlDrais', 'drais_arrival': 'c_Ankunft', 'drais_paper': 'c_Drais_Badwochenblatt', 'chinatown1': 'c_Chinatown_East',
         'oldst1': 'oldst_ov', 'citi_e1': 'c_Electric_Citi_Bike', 'citi_e2': 'c_Electric_wheel', 'sinclair1': 'sinclair_ov'}

FALLBACK = {'sinclair1': 'c5_1', 'zx1': 'c5_2', 'surron1': 'eb_motor', 'rad1': 'eb_red', 'rad2': 'eb_white', 'oldst1': 'fix2'}

def F(sub):
    """find unique asset by substring (exact stem match wins)"""
    orig = sub
    sub = ALIAS.get(sub, sub)
    hits = []
    for d in _SEARCH:
        p = f'{A}/{d}'
        if not os.path.isdir(p): continue
        for f in sorted(os.listdir(p)):
            if f.lower().endswith(('.jpg', '.jpeg', '.png')):
                stem = f.rsplit('.', 1)[0]
                if stem == sub and os.path.getsize(f'{p}/{f}') > 10000: return f'{p}/{f}'
                if sub in f and os.path.getsize(f'{p}/{f}') > 10000: hits.append(f'{p}/{f}')
    if not hits:
        if orig in FALLBACK:
            print('FALLBACK', orig, '->', FALLBACK[orig]); return F(FALLBACK[orig])
        raise KeyError(f'asset not found: {sub}')
    return hits[0]

LIC = {'by': 'CC BY', 'by-sa': 'CC BY-SA', 'cc0': 'CC0', 'pdm': 'public domain', 'by-nd': 'CC BY-ND'}
SRC = {'flickr': 'Flickr', 'wikimedia': 'Wikimedia Commons'}

def ov_credit(name):
    m = _OV.get(name)
    if not m: return None
    who = (m.get('creator') or '').strip()
    if len(who) > 34: who = who[:34].rsplit(' ', 1)[0]
    src = SRC.get(m.get('src'), m.get('src', ''))
    lic = m.get('lic')
    if lic in ('cc0', 'pdm'):
        return f'Image: {who + " / " if who else ""}{src} ({LIC[lic]})'
    ver = m.get('ver') or ''
    return f'Photo: {who} / {src}, {LIC.get(lic, lic)} {ver}'.strip()

def CR(path):
    b = os.path.basename(path).rsplit('.', 1)[0]
    d = os.path.basename(os.path.dirname(path))
    if d == 'ov': return ov_credit(b)
    if d == 'loc': return 'Image: Library of Congress (no known restrictions)'
    if d == 'cut':
        src = CUT_CR.get(b)
        return CR(F(src)) if src else None
    if d == 'commons':
        for k, m in _CM.items():
            if m['file'].rsplit('.', 1)[0] == b:
                who = re.sub(r'\s+', ' ', m.get('artist') or '').replace('Unknown authorUnknown author', '').strip()[:34]
                lic = m['license']
                if 'ublic domain' in lic or lic in ('CC0', 'No restrictions'):
                    return f'Image: Wikimedia Commons ({"public domain" if lic != "CC0" else "CC0"})'
                return f'Photo: {who} / Wikimedia Commons, {lic}'
    return None

CUT_CR = {'penny_man': 'pf_tall', 'crank': 'sh_crankset', 'ebike': 'eb_red', 'chopper_cut': 'chop1', 'c5_cut': 'c5_1'}

def pre(name):
    hits = glob.glob(f'{PRE}/{name}.*')
    hits = [h for h in hits if not h.endswith('.done')]
    return hits[0]

def pre_credit(clip):
    b = os.path.basename(str(clip))
    if b.startswith('bikesafe'): return 'Footage: NHTSA "Bike Safe. Bike Smart." (U.S. gov, public domain)'
    if b.startswith('LeoII'): return 'Footage: 1909 newsreel / Internet Archive (public domain)'
    if b.startswith('YouandYo'): return 'Footage: "You and Your Bicycle" (1948) / Prelinger Archives (public domain)'
    if b.startswith('bicycle_safety'): return 'Footage: "Bicycle Safety" (1950) / Internet Archive (public domain)'
    return 'Footage: Sid Davis Productions (1960s) / Internet Archive (public domain)'

def sil(name): return f'{A}/sil/{name}.png'

# ------------------------------------------------------------------ anchors
CUT = -0.10  # cut a hair before the word lands

def ls(i, off=CUT): return T.line_start(i) + off
def w(i, key, occ=0, off=CUT): return T.word_time(i, key, occ) + off

SH = []
def sh(t, typ, **p):
    p['start'] = t; p['type'] = typ
    SH.append(p)
    return p

# shortcuts -------------------------------------------------------------
def vid(t, clip, ss=0.0, mv='in', **k):
    if '/pre/' in str(clip): k.setdefault('credit', pre_credit(clip))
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
def vcard(t, clip, ss, **k):
    k.setdefault('credit', pre_credit(clip))
    return sh(t, 'vcard', clip=str(clip), ss=ss, **k)
def mp(t, **k): return sh(t, 'map', **k)
def toon(t, name, **k): return sh(t, 'toon_' + name, **k)
def case(t, **k):
    if 'img' in k and not k['img'].startswith('/'):
        k.setdefault('credit', CR(F(k['img']))); k['img'] = F(k['img'])
    return sh(t, 'case', **k)
def lst(t, title, items, **k): return sh(t, 'list', title=title, items=items, **k)
def tl(t, title, events): return sh(t, 'timeline', title=title, events=events)

EMPH_WORDS = '''dead died death deaths killed banned ban bans recalled recall recalls fire fires flames burn burned header head-first
million billion thousand dollars penalty bankruptcy quadriplegic groin spike snap snapped snaps crack break broke broken fractured
dangerous deadliest hazardous immediately certified uncertified thermal runaway engulfed toxic brakes brake strong stronger twice
again manslaughter convicted sentenced months furious wanton flops brutal receivership forward e-moto e-motos faster chase illegal
crotch buster hospital injuries injured kids children subscribe 1817 1818 1819 1861 1869 1870s 1885 1972 1973 1975 1985
2015 2016 2019 2020 2021 2022 2023 2024 2025 2026'''.split()

# chopper label layout (text, x, y, at, ax, ay)
CHOP_LABS = [['HIGH-RISE HANDLEBARS', 1500, 150, 'high-rise', 1240, 200], ['LONG PADDED SEAT', 430, 300, 'long', 780, 420],
             ['BIG BACK WHEEL', 330, 560, 'big', 560, 650], ['SMALL FRONT WHEEL', 1650, 520, 'small', 1440, 680],
             ['GEAR LEVER', 1150, 1000, 'gear', 1085, 470]]

TITLE_TAGS = [('recalled', 300, 250, -8), ('banned', 210, 560, 6), ('on fire', 330, 820, -10), ('snapped', 1640, 330, 9),
              ('header!', 1600, 760, -6), ('deadly?', 1700, 560, 4)]

# ================================================================== THE CUT LIST
def plan():
    SH.clear()
    # ------------------------------------------------------------ COLD OPEN
    cut(0.0, 'penny_man', h=720, label='UP TO 5 FEET TALL', label_at='tall', label_xy=(W / 2, 140), cap=True)
    toon(w(0, 'pebble'), 'header', kind='penny', hit_at='head', hat='bowler', label='HEADER!', label_at='into')
    cut(ls(1), 'crank', h=560, stamp='SNAPPED', stamp_at='snap', stamp_xy=(W / 2 + 330, H / 2 - 120), stamp_size=130, cap=True)
    vid(w(1, 'while'), 1638, ss=2.0, mv='in')
    cut(ls(2), 'ebike', h=600, label='GOVERNMENT WARNING', label_at='government', label_xy=(W / 2, 140),
        stamp='THROW IT AWAY', stamp_at='throw', stamp_xy=(W / 2 + 330, H / 2 + 120), stamp_size=110, cap=True)
    sh(ls(3), 'thumb', line="don't ride these.", prods=[(F('penny_man'), 430, 700, 470, 0.0), (F('ebike'), W / 2, 700, 430, 0.25), (F('crank'), 1490, 720, 330, 0.5)],
       tags=[('recalled', 170, 330, -8), ('banned', 150, 560, 6), ('on fire', 190, 800, -10), ('snapped', 1760, 430, 9), ('header!', 1740, 720, -6)],
       arrow=(1210, 340, 1080, 520))
    sh(T.TITLE_START - 0.05, 'title', rows=['THE MOST', 'DANGEROUS', 'BICYCLES', 'EVER SOLD'], tags=TITLE_TAGS)

    # ------------------------------------------------------------ #1 PENNY-FARTHING
    photo(ls(4), 'bicycling1887', bg='blur', note="cycling's first\nbig fear", note_at='fear', rot=1.5)
    item(ls(5), 1, 'THE', 'PENNY-FARTHING', '1870s')
    photo(ls(6), 'pf_vint3', bg='blur', top='THE 1870s', top_at='1870s', label='THE PENNY-FARTHING', label_at=0.3)
    photo(w(6, 'fastest'), 'crocker1888', bg='pixel', label='THE FASTEST THING MOST PEOPLE COULD RIDE', label_at='fastest', rot=2)
    photo(ls(7), 'velo1869a', bg='blur', top='BEFORE IT', top_at=0.1, label='IRON TIRES', label_at='iron')
    vid(w(7, 'rattled'), 40887, ss=2.0, mv='in', grade='bw', label='ON COBBLESTONES', label_at='cobblestones')
    big(w(7, 'people'), [('PEOPLE CALLED THEM', WHITE, 90), ('"BONESHAKERS"', YEL, 200, 'boneshakers')], bg=('blur', F('velo1869a')))
    photo(ls(8), 'pf_vint2', bg='blur', note='one wild idea', note_at='wild')
    toon(w(8, 'make'), 'penny', mode='size', dim_at='enormous', dim='UP TO ~5 FT')
    toon(ls(9), 'penny', mode='size', pedal_at='bolted', dim_at=99)
    toon(w(9, 'one', 0), 'penny', mode='turn', go_at='turn')
    photo(ls(10), 'pf_tall', bg='blur', label='BIGGER WHEEL = MORE SPEED', label_at='faster')
    big(ls(11), [('ALMOST', WHITE, 90), ('5 FEET', YEL, 260, 'five'), ('TALL', WHITE, 130, 'tall')], bg=('blur', F('pf_wall')))
    photo(ls(12), 'pf_rider', bg='blur', label='THE RIDER SAT UP TOP', label_at='top')
    toon(w(12, 'almost'), 'penny', mode='size', seat_at='above', dim_at=99)
    big(ls(13), [('WHICH CREATED', WHITE, 110), ('A PROBLEM.', RED, 230, 'problem')], bg='dark')
    vcard(ls(14), pre('YouandYo1948'), 150.0, grade='bw', label='A ROCK. A RUT. A PEBBLE.', label_at='rock')
    toon(w(14, 'or'), 'header', kind='penny', hit_at='stops', hat='bowler', label="BUT YOU DON'T", label_at='don')
    toon(ls(15), 'header', kind='penny', hit_at=0.35, hat='bowler', x=640, label='OVER THE BARS', label_at='handlebars')
    photo(w(15, 'land'), 'whathappened1897', bg='blur', label='HEAD-FIRST', label_at='head')
    big(ls(16), [('THEY CALLED IT', WHITE, 100), ('"TAKING A HEADER"', RED, 170, 'header')], bg='maroon')
    photo(ls(17), 'closequarters1884', bg='blur', top='STEEP HILLS', top_at='steep')
    toon(w(17, 'hooked'), 'penny', mode='legs', l_at='legs', f_at=99)
    photo(w(17, 'at', 0), 'pf_mount2', bg='blur', note='land on\nyour feet?', note_at='feet')
    vid(ls(18), 4779, ss=1.0, mv='in', grade='bw', label='HEAD + NECK INJURIES', label_at='head')
    photo(w(18, 'some'), 'brokenwheel1897', bg='blur', note='some never\ngot up', note_at='never')
    big(ls(19), [('THE FIX:', WHITE, 100), ('1885', YEL, 260, '1885')], bg='navy')
    photo(w(19, 'john'), 'rover1', bg='blur', label='JOHN KEMP STARLEY · 1885', label_at='starley', note='an early\nsafety bicycle', note_at='rover')
    toon(w(19, 'two'), 'penny', mode='rover', b_at=0.05, x_at=99, m_at=99)
    vid(w(19, 'chain'), 40875, ss=1.0, mv='in', label='A CHAIN TO THE BACK WHEEL', label_at='chain')
    toon(w(19, 'and'), 'penny', mode='rover', b_at=0.0, x_at=0.6, m_at='low')
    big(ls(20), [('THE', WHITE, 100), ('"SAFETY"', GREEN, 260, 'safety'), ('BICYCLE', WHITE, 140, 'bicycle')], bg='dark')
    photo(w(20, 'which'), 'pf_group', bg='pixel', stamp='UNSAFE', stamp_at='before', rot=1.6)
    photo(ls(21), 'pf_wall', bg='blur', stamp='FINISHED', stamp_at='finished')
    teaser(ls(22), sil=sil('safety'))
    big(w(22, 'on'), [('NEARLY', WHITE, 90), ('1,000,000', RED, 240, 'million'), ('BIKES', WHITE, 130, 'bikes')], bg='maroon')

    # ------------------------------------------------------------ #2 TREK QUICK RELEASE
    item(ls(23), 2, 'TREK', 'QUICK RELEASE BIKES', '2015')
    photo(ls(24), 'qr_disc', bg='blur', label='QUICK RELEASE LEVER', label_at=0.2, circle=(W / 2 + 40, H / 2 - 10, 200, 160), circle_at=0.6)
    photo(w(24, 'and'), 'qr_skewer1', bg='blur', label='WHEEL OFF IN SECONDS', label_at='seconds', note='no tools', note_at='tools')
    photo(ls(25), 'trek_bike1', bg='blur', top='2015', top_at='2015', label='TREK', label_at='trek')
    photo(w(25, 'front'), 'qr_disc', bg='pixel', zoomto=(0.5, 0.5, 1.6, 'disc'), anim='none', label='FRONT DISC BRAKE', label_at='disc')
    toon(ls(26), 'qr', swing_at='swing', lock_at=99, rotor_at='rotor', title='LEFT OPEN?')
    toon(ls(27), 'qr', swing_at=0.0, lock_at='caught', rotor_at=99, title='THE QUICK RELEASE')
    toon(w(27, 'front'), 'header', kind='safety', cause='qr', hit_at='stop', helmet=True)
    toon(ls(28), 'header', kind='penny', hit_at=0.3, hat='bowler', label='AGAIN?', label_at='again')
    big(ls(29), [('TREK KNEW OF', WHITE, 110), ('3 CRASHES', RED, 240, 'three')], bg='dark')
    lst(w(29, 'one'), 'KNOWN CRASHES', [('BROKEN WRIST', 'broke'), ('FACIAL INJURIES', 'facial')])
    big(ls(30), [('ONE RIDER LEFT', WHITE, 110), ('QUADRIPLEGIC', RED, 210, 'quadriplegic')], bg='maroon')
    vid(ls(31), 1590, ss=3.0, mv='in', label='APRIL 2015 · RECALL', label_at='april')
    stat(w(31, '900'), [('900,000', 'BIKES RECALLED\nIN THE U.S.', YEL, '900')], size=210, xshift=160, title='TREK RECALL')
    mp(w(31, 'plus'), kind=(-140, -50, 24, 72), hl=['CAN'], hl_at='98', title='+98,000 IN CANADA')
    photo(ls(32), 'trek_bike2', bg='blur', label='FRONT DISC BRAKE + THIS LEVER', label_at='disc')
    big(w(32, 'from'), [('MODEL YEARS', WHITE, 110), ('2000 – 2015', YEL, 220, '2000')], bg='navy')
    big(ls(33), [('ONE OF THE', WHITE, 90), ('BIGGEST', RED, 240, 'biggest'), ('BIKE RECALLS EVER', WHITE, 110, 'recalls')], bg='dark')
    case(ls(34), title='THE FIX', fields=[('REPLACEMENT', 'FREE NEW LEVER', 'free'), ('PLUS', '$20 COUPON', 'twenty')], img='qr_skewer1')
    stat(ls(35), [('13', 'OTHER BIKE\nCOMPANIES', YEL, 'thirteen')], size=300, xshift=120, title='LATER IN 2015')
    vid(w(35, 'recalled'), 41878, ss=1.0, mv='in', label='SAME PROBLEM', label_at='same')
    vid(ls(36), 40875, ss=4.0, mv='in', grade='cold')
    teaser(ls(37), sil=sil('battery'))

    # ------------------------------------------------------------ #3 E-BIKE BATTERIES (NYC)
    item(ls(38), 3, 'CHEAP E-BIKE', 'BATTERIES', 'NYC')
    vid(ls(39), 4342, ss=1.0, mv='in', label='NEW YORK CITY', label_at='new')
    photo(w(39, 'batteries'), 'batt1', bg='blur', label='LITHIUM-ION BATTERY', label_at='batteries')
    vid(w(39, 'deadliest'), 5280, ss=4.0, mv='in', label='DEADLIEST FIRE HAZARD', label_at='deadliest')
    vid(ls(40), 5296, ss=1.0, mv='in', label='FIRE DEPARTMENT COUNT', label_at='department')
    toon(w(40, '44'), 'firebars', data=[('2020', 44, 0.1), ('2021', 104, 99), ('2022', 220, 99), ('2023', 268, 99)], title='NYC LITHIUM-ION BATTERY FIRES')
    toon(ls(41), 'firebars', data=[('2020', 44, 0.0), ('2021', 104, '104'), ('2022', 220, 99), ('2023', 268, 99)], title='NYC LITHIUM-ION BATTERY FIRES')
    vid(ls(42), 52312, ss=2.0, mv='in', label='2022: 220 FIRES', label_at='220')
    toon(ls(43), 'firebars', data=[('2020', 44, 0.0), ('2021', 104, 0.0), ('2022', 220, 0.1), ('2023', 268, '268')], title='NYC LITHIUM-ION BATTERY FIRES')
    big(w(43, 'and', 1), [('18', RED, 330, '18'), ('PEOPLE DEAD', WHITE, 140, 'dead')], bg='maroon')
    photo(ls(44), 'eb_woman', bg='blur', label='E-BIKES + SCOOTERS', label_at='e-bikes')
    lst(w(44, 'many'), 'MANY WERE', [('CHEAP', 'cheap'), ('UNCERTIFIED', 'uncertified'), ('REBUILT', 'rebuilt')])
    photo(w(44, 'from'), 'batt2', bg='pixel', note='mismatched\ncells', note_at='mismatched')
    photo(ls(45), 'deliv_snow', bg='blur', label='DELIVERY WORKERS', label_at='delivery')
    photo(w(45, 'charged'), 'eb_cheap', bg='blur', label='CHARGED INDOORS, OVERNIGHT', label_at='indoors')
    big(ls(46), [("HERE'S WHY THAT'S", WHITE, 110), ('TERRIFYING', RED, 220, 'terrifying')], bg='dark')
    vid(ls(47), 684, ss=1.0, mv='in', label='A DAMAGED CELL OVERHEATS', label_at='overheats')
    toon(w(47, 'it', 0), 'battery', mode='runaway', hot_at=0.1, run_at=99)
    big(w(47, 'a', 1), [('A CHAIN REACTION', WHITE, 110), ('THERMAL RUNAWAY', RED, 190, 'thermal')], bg=('vid', 3759, 2))
    vid(ls(48), 52304, ss=3.0, mv='in', label='JETS OF FLAME + TOXIC GAS', label_at='jets')
    vid(w(48, 'and', 1), 5280, ss=10.0, mv='in', label='ENGULFED IN SECONDS', label_at='engulfed')
    toon(ls(49), 'battery', mode='room', fire_at=99, ch_at='charge')
    toon(w(49, 'the', 1), 'battery', mode='room', fire_at=0.0, ch_at=0.0)
    photo(ls(50), 'chinatown1', bg='blur', top='APRIL 2023', top_at='april', label='CHINATOWN, NEW YORK', label_at='chinatown')
    vid(w(50, 'shop'), 5296, ss=6.0, mv='in', label='E-BIKE SHOP FIRE', label_at='shop')
    big(w(50, 'killed'), [('2 PEOPLE KILLED', RED, 190, 'two'), ('LIVING UPSTAIRS', WHITE, 120, 'upstairs')], bg=('vid', 5280, 20))
    vid(ls(51), 4330, ss=3.0, mv='r', label='A NEW LAW', label_at='law')
    big(w(51, 'from'), [('FROM', WHITE, 100), ('SEPTEMBER 2023', YEL, 200, 'september')], bg='navy')
    case(w(51, 'every'), title='NEW YORK CITY LAW', fields=[('EVERY E-BIKE + BATTERY SOLD', 'MUST BE SAFETY CERTIFIED', 'safety')],
         stamp='CERTIFIED ONLY', stamp_at='certified', stamp_color=GREEN)
    sh(ls(52), 'bars', title='NYC BATTERY FIRE DEATHS', vmax=20, unit='', x0=520,
       bars=[('2023', 18, RED, 0.1), ('2024', 6, GREEN, 'six')])
    photo(ls(53), 'batt2', bg='blur', label="THEY DIDN'T DISAPPEAR", label_at='disappear')
    big(w(53, 'and'), [('2026', YEL, 250, '2026'), ('CLIMBING AGAIN', RED, 170, 'climbing')], bg='maroon')
    photo(ls(54), 'eb_cheap', bg='pixel', note='cheap,\nnameless brands', note_at='nameless', rot=1.8)
    teaser(ls(55), sil=sil('chopper'))

    # ------------------------------------------------------------ #4 RALEIGH CHOPPER
    item(ls(56), 4, 'RALEIGH', 'CHOPPER', '1969')
    photo(ls(57), 'chop1', bg='blur', top='1969', top_at='1969', label='RALEIGH CHOPPER', label_at=0.3)
    vid(w(57, 'inspired'), 39917, ss=2.0, mv='in', label='INSPIRED BY CHOPPER MOTORCYCLES', label_at='chopper')
    vcard(w(57, 'and'), pre('BTAT'), 333.0, label='EVERY KID WANTED ONE', label_at='kid')
    toon(ls(58), 'chopper', mode='parts', labs=CHOP_LABS[:4], gear_at=99)
    toon(w(58, 'and'), 'chopper', mode='parts', labs=[CHOP_LABS[4]], gear_at='gear')
    photo(w(58, 'like'), 'chop2', bg='blur', note="like a car's\ngear stick", note_at='car')
    stat(ls(59), [('1.5 MILLION+', 'CHOPPERS\nMADE', YEL, 'million')], size=190, xshift=200, title='RALEIGH')
    photo(w(59, 'and', 1), 'chop3', bg='blur', note='helped rescue\nthe company', note_at='rescue')
    big(ls(60), [('THAT GEAR STICK', WHITE, 120), ('HAD A PROBLEM', RED, 180, 'problem')], bg='dark')
    toon(ls(61), 'chopper', mode='lever', stop_at='brake')
    vcard(ls(62), pre('YouandYo1948'), 299.0, grade='bw', label='IN AN ACCIDENT', label_at='accident')
    big(w(62, 'straight'), [('STRAIGHT INTO', WHITE, 110), ("THE RIDER'S GROIN", RED, 170, 'groin')], bg='maroon')
    photo(w(62, 'and'), 'chop2', bg='pixel', zoomto=(0.5, 0.45, 1.6, 0.0), anim='none', note='knob off =\nmetal spike', note_at='spike')
    photo(ls(63), 'chop1', bg='blur', label='THE LONG SEAT', label_at='seat')
    toon(w(63, 'perfect'), 'chopper', mode='twoup', p_at='friend', w_at=99)
    vcard(w(63, 'which'), pre('YouandYo1948'), 402.5, grade='bw', label='HARDER TO CONTROL', label_at='harder')
    big(ls(64), [('1972', YEL, 250, '1972'), ('SHORTER SEAT', WHITE, 160, 'shorter')], bg='navy')
    vid(ls(65), 4779, ss=3.0, mv='in', grade='desat', label='1973 STUDY', label_at='1973')
    case(w(65, 'british'), title='THE STUDY · 1973', fields=[('PUBLISHED IN', 'BRITISH MEDICAL JOURNAL', 'british'), ('CHILDREN STUDIED', '405', '405')])
    vcard(w(65, 'treated'), pre('BicycleToday'), 531.0, label='TREATED AFTER BIKE ACCIDENTS', label_at='after')
    photo(ls(66), 'stingray1', bg='blur', label='NEW HIGH-RISE BIKES', label_at='high-rise')
    lst(w(66, 'suffer'), 'MORE LIKELY TO...', [('SUFFER HEAD INJURIES', 'head'), ('BREAK BONES', 'break')])
    vid(w(66, 'admitted'), 4766, ss=1.0, mv='in', grade='desat', label='ADMITTED TO HOSPITAL', label_at='hospital')
    photo(ls(67), 'krate1', bg='blur', top='AMERICA', top_at='america', label='SCHWINN STING-RAY KRATE', label_at='sting-ray')
    photo(w(67, 'had'), 'krate1', bg='pixel', zoomto=(0.5, 0.45, 1.7, 0.0), anim='none', note='same stick\nshift', note_at='stick')
    big(w(67, 'kids'), [('KIDS CALLED IT', WHITE, 100), ('"THE CROTCH BUSTER"', RED, 170, 'crotch')], bg='maroon')
    vcard(ls(68), pre('BTAT'), 380.0, label='1975 · U.S. REGULATORS', label_at='regulators')
    big(w(68, 'ranked'), [('BICYCLES:', WHITE, 110, 'bicycles'), ('#1', RED, 300, 'number'), ('MOST HAZARDOUS PRODUCT FOR CHILDREN', YEL, 70, 'hazardous')], bg='dark')
    vcard(ls(69), pre('BicycleToday'), 590.0)
    teaser(ls(70), sil=sil('spin'))

    # ------------------------------------------------------------ #5 PELOTON
    item(ls(71), 5, 'PELOTON', 'BIKE', '2023')
    vid(ls(72), 52086, ss=2.0, mv='in', label='NO REAL WHEELS', label_at='wheels')
    vid(w(72, 'it', 2), 50985, ss=1.0, mv='in', label='IN YOUR LIVING ROOM', label_at='living')
    big(ls(73), [('SO HOW DANGEROUS', WHITE, 120, 'dangerous'), ('COULD IT BE?', YEL, 190, 'be')], bg='dark')
    photo(ls(74), 'pel1', bg='blur', top='2018 – 2023', top_at='2018', label='PELOTON BIKE', label_at='peloton')
    big(w(74, 'this'), [('SOLD TO', WHITE, 110), ('MILLIONS', YEL, 250, 'millions')], bg='navy')
    vid(w(74, 'for'), 18262, ss=2.0, mv='in', label='$1,000+ EACH', label_at='thousand')
    vid(ls(75), 50972, ss=2.0, mv='in', label='RIDERS REPORT...', label_at='reporting')
    toon(w(75, 'seat'), 'seatpost', snap_at='breaking')
    toon(ls(76), 'seatpost', snap_at='snap')
    vid(w(76, 'or'), 50969, ss=3.0, mv='in', grade='desat', label='ONTO THE FLOOR', label_at='floor')
    stat(ls(77), [('35', 'REPORTS OF\nBROKEN SEAT POSTS', YEL, '35')], size=280, xshift=150)
    stat(w(77, 'and'), [('13', 'PEOPLE\nHURT', RED, '13')], size=300, xshift=120)
    big(w(77, 'including'), [('INCLUDING A', WHITE, 100), ('FRACTURED WRIST', RED, 190, 'fractured')], bg='maroon')
    case(ls(78), title='RECALL · MAY 2023', fields=[('PRODUCT', 'PELOTON BIKE', 0.3)],
         stamp='RECALLED', stamp_at='recalled', img='pel1')
    stat(w(78, 'about'), [('~2.2 MILLION', 'BIKES\nRECALLED', YEL, 'million')], size=200, xshift=200)
    photo(ls(79), 'pel1', bg='pixel', zoomto=(0.3, 0.45, 1.5, 0.0), anim='none', label='THE FIX: A NEW SEAT POST', label_at='seat', note='install it\nyourself', note_at='install')
    big(ls(80), [("NOT PELOTON'S", WHITE, 120), ('FIRST PROBLEM', RED, 180, 'first')], bg='dark')
    vid(w(80, 'just'), 50985, ss=6.0, mv='in', label='MONTHS EARLIER', label_at='months')
    big(w(80, '19'), [('$19 MILLION', RED, 230, '19'), ('PENALTY', WHITE, 150, 'penalty')], bg=('vid', 18262, 6))
    vid(w(80, 'failing'), 52085, ss=1.0, mv='in', label='TREADMILL DANGERS · NOT REPORTED QUICKLY', label_at='report')
    big(ls(81), [('NOVEMBER 2025', YEL, 210, 'november')], bg='dark')
    stat(w(81, 'recalled'), [('833,000', 'MORE BIKES\nRECALLED', YEL, '833')], size=220, xshift=180, title='PELOTON')
    photo(w(81, 'plus', off=-0.6), 'pel_rider', bg='blur', label='THE BIKE+', label_at='plus', stamp='SAME PART', stamp_at='same')
    vid(ls(82), 50969, ss=8.0, mv='in')
    teaser(ls(83), sil=sil('draisine'))
    big(w(83, 'more'), [('MORE THAN', WHITE, 90), ('200 YEARS', YEL, 240, 'two'), ('AGO', WHITE, 130, 'ago')], bg=('blur', F('hobbyhorse1819')))

    # ------------------------------------------------------------ #6 DRAISINE / DANDY HORSE
    item(ls(84), 6, "KARL DRAIS'S", 'RUNNING MACHINE', '1817')
    mp(ls(85), kind='europe', hl=['DEU'], hl_at='german', title='1817 · GERMANY', pins=[(8.47, 49.49, 'MANNHEIM', 'german')])
    photo(w(85, 'named', off=-0.2), 'drais_portrait', bg='blur', label='KARL DRAIS', label_at='drais')
    photo(w(85, 'his'), 'dr_museum', bg='blur', label='THE "RUNNING MACHINE"', label_at='running')
    photo(ls(86), 'drais2', bg='blur', top='MADE OF WOOD', top_at='wood', stamp='NO PEDALS', stamp_at='pedals')
    toon(ls(87), 'drais', mode='ride', np_at=99, f_at='pushed')
    big(w(87, 'like'), [('A GIANT', WHITE, 110), ('BALANCE BIKE', YEL, 210, 'balance')], bg=('blur', F('dr_museum')))
    vcard(ls(88), pre('BicycleToday'), 61.0, grade='bw', label='HIS FIRST RIDES', label_at='first')
    stat(w(88, 'drais'), [('13 KM', 'IN UNDER\nAN HOUR', YEL, '13')], size=260, xshift=150, title='KARL DRAIS · 1817')
    photo(ls(89), 'hobbyhorse1819', bg='blur', label='"THE DANDY HORSE"', label_at='dandy')
    mp(w(89, 'craze'), kind=(-105, 30, 18, 66), hl=[], title='A CRAZE',
       pins=[(10.4, 51.1, 'GERMANY', 'germany'), (-1.5, 52.6, 'BRITAIN', 'britain'), (2.4, 46.6, 'FRANCE', 'france'), (-98, 39.5, 'AMERICA', 'america')])
    vcard(ls(90), pre('BicycleToday'), 63.0, grade='bw', label='YOUNG RICH MEN', label_at='rich')
    photo(w(90, 'and'), 'drais_arrival', bg='blur', note='the problem', note_at='problem')
    photo(ls(91), 'hobbyhorse1819', bg='pixel', zoomto=(0.5, 0.75, 1.6, 0.0), anim='none', label='MUDDY, RUTTED ROADS', label_at='muddy')
    toon(w(91, 'so'), 'drais', mode='sidewalk', sw_at='sidewalk', hit_at=99)
    toon(ls(92), 'drais', mode='sidewalk', sw_at=0.0, hit_at=99)
    toon(ls(93), 'drais', mode='sidewalk', sw_at=0.0, hit_at='stop')
    big(ls(94), [('SO CITIES', WHITE, 130), ('BANNED THEM', RED, 220, 'ban')], bg='maroon')
    mp(ls(95), kind='europe', hl=[], title='THE BANS BEGIN', pins=[(8.47, 49.49, 'MANNHEIM · 1817', 'mannheim')])
    mp(ls(96), kind='europe', hl=[], title='BANNED', pins=[(8.47, 49.49, 'MANNHEIM', 0.0), (9.19, 45.46, 'MILAN · 1818', 'milan'), (-0.13, 51.5, 'LONDON · 1819', 'london')])
    mp(w(96, 'new'), kind=(-90, 100, 5, 62), hl=[], title='BANNED',
       pins=[(-0.13, 51.5, 'LONDON', 0.0), (-74.0, 40.7, 'NEW YORK · 1819', 'new'), (88.36, 22.57, 'CALCUTTA', 'calcutta')])
    vcard(ls(97), pre('BicycleToday'), 62.0, grade='bw', label='MOCKED AS "DANDIES"', label_at='dandies')
    photo(w(97, 'and'), 'hobbyhorse1819', bg='blur', stamp='CRAZE OVER', stamp_at='over')
    photo(ls(98), 'velo1869a', bg='blur', top='DECADES LATER', top_at='decades', label='PEDALS ARRIVE', label_at='pedals')
    photo(ls(99), 'dr_museum', bg='pixel', label='THE FIRST BICYCLE', label_at='first', stamp='BANNED', stamp_at='banned')
    big(ls(100), [('DANGEROUS BECAUSE IT WAS', WHITE, 90), ('TOO SIMPLE', YEL, 230, 'simple')], bg=('blur', F('dr_museum')))
    teaser(ls(101), sil=sil('crank'))

    # ------------------------------------------------------------ #7 SHIMANO HOLLOWTECH
    item(ls(102), 7, 'SHIMANO', 'HOLLOWTECH CRANKS', '2023')
    vid(ls(103), 1635, ss=2.0, mv='in', label="WORLD'S BIGGEST BIKE COMPONENT MAKER", label_at='biggest')
    photo(w(103, 'and'), 'sh_crank_bike', bg='blur', label='ON EXPENSIVE ROAD BIKES', label_at='expensive')
    photo(w(103, 'ultegra'), 'sh_crankset', bg='blur', label='ULTEGRA + DURA-ACE', label_at='ultegra')
    toon(ls(104), 'crank', bond_at='bonded', hollow_at='hollow', sep_at=99, snap_at=99, title='HOLLOWTECH CRANK ARM')
    photo(ls(105), 'sh_crank_close', bg='blur', note='the bond can\ncome apart', note_at='apart')
    toon(ls(106), 'crank', bond_at=0.0, hollow_at=0.0, sep_at=0.0, snap_at='break', title='HOLLOWTECH CRANK ARM')
    vid(w(106, 'while'), 40891, ss=1.0, mv='in', label='MID PEDAL STROKE', label_at='pushing')
    vid(ls(107), 1638, ss=6.0, mv='in', stamp='SNAP!', stamp_at='snaps', stamp_size=150)
    big(ls(108), [('SEPTEMBER 2023', YEL, 210, 'september')], bg='dark')
    stat(w(108, 'recalled'), [('760,000', 'CRANKSETS\nRECALLED', YEL, '760')], size=220, xshift=180, title='SHIMANO RECALL')
    mp(w(108, 'in', 1), kind=(-140, -50, 22, 72), hl=['USA', 'CAN'], hl_at='us', title='U.S. + CANADA')
    mp(w(108, 'about', 1), kind='us', hl=['USA'], hl_at=0.2, title='~680,000 IN THE U.S. ALONE')
    stat(ls(109), [('4,519', 'REPORTS OF CRANKS\nSEPARATING', YEL, '4')], size=220, xshift=180, title='BY THEN')
    stat(w(109, 'and'), [('6', 'INJURIES', RED, 'six')], size=320, xshift=100)
    big(w(109, 'including'), [('INCLUDING', WHITE, 100), ('BROKEN BONES', RED, 210, 'broken')], bg='maroon')
    vcard(ls(110), pre('bikesafe'), 291.0, label='DEALER INSPECTION', label_at='inspection')
    photo(w(110, 'if'), 'sh_crank_close', bg='pixel', zoomto=(0.5, 0.5, 1.5, 0.0), anim='none', label='SIGNS OF SEPARATING?', label_at='signs',
          stamp='FREE REPLACEMENT', stamp_at='free', stamp_color=GREEN, stamp_size=90)
    big(ls(111), [('2026', YEL, 230, '2026'), ('U.S. REGULATORS SAID:', WHITE, 100, 'regulators')], bg='navy')
    big(w(111, 'shimano'), [('SHIMANO KNEW', RED, 200, 'known'), ('FOR YEARS', WHITE, 150, 'years')], bg='dark')
    tl(ls(112), 'WHAT REGULATORS SAID', [('2013', 'WARRANTY\nCLAIMS', 0.2), ('2023', 'RECALL', 0.8), ('2026', 'PENALTY', 1.4)])
    big(w(112, 'and'), [("DIDN'T REPORT IT", RED, 190, 'report'), ('IMMEDIATELY', WHITE, 140, 'immediately')], bg='maroon')
    big(ls(113), [('$11.5 MILLION', RED, 230, '11.5'), ('PENALTY', WHITE, 150, 'penalty')], bg=('vid', 18305, 2))
    vid(w(113, 'it'), 241, ss=2.0, mv='in', label='NO ADMISSION OF BREAKING THE LAW', label_at='admit')
    vid(ls(114), 40874, ss=1.0, mv='in', grade='cold')
    teaser(ls(115), sil=sil('track'))

    # ------------------------------------------------------------ #8 BRAKELESS TRACK BIKE
    item(ls(116), 8, 'BRAKELESS', 'TRACK BIKE', '2016')
    vcard(ls(117), pre('LeoII'), 37.0, grade='bw', label='BUILT FOR VELODROMES', label_at='velodromes')
    toon(w(117, 'one'), 'fixed', mode='nobrake', fixed_at='fixed', x_at='brakes')
    vid(ls(118), 40868, ss=2.0, mv='in', label='ON A TRACK: NORMAL', label_at='normal')
    vid(w(118, 'everyone'), 40857, ss=1.0, mv='in', label='SAME DIRECTION · NO PEDESTRIANS', label_at='same')
    photo(ls(119), 'fix1', bg='blur', top='2000s', top_at='2000s', label='FIXED-GEAR FASHION', label_at='fashion')
    photo(w(119, 'and'), 'fix2', bg='blur', label='ON CITY STREETS', label_at='city')
    photo(w(119, 'still'), 'fix3', bg='pixel', stamp='NO BRAKES', stamp_at='brakes')
    toon(ls(120), 'fixed', mode='stop', go_at=0.2)
    photo(w(120, 'or'), 'fix4', bg='blur', label='LOCK THE BACK WHEEL + SKID', label_at='skid')
    mp(ls(121), kind='uk', hl=['GBR'], hl_at='britain', title='BRITAIN')
    big(w(121, 'must'), [('THE LAW:', WHITE, 100), ('FRONT BRAKE', YEL, 230, 'front'), ('REQUIRED ON THE ROAD', WHITE, 100, 'brake')], bg='navy')
    vid(ls(122), 4263, ss=2.0, mv='in', label='FEBRUARY 2016', label_at='february')
    photo(w(122, 'old'), 'oldst1', bg='blur', label='OLD STREET, LONDON', label_at='old')
    case(w(122, 'an'), title='THE RIDER', fields=[('AGE', '18', '18-year-old'), ('NAME', 'CHARLIE ALLISTON', 'charlie'), ('BIKE', 'TRACK BIKE · NO FRONT BRAKE', 'track')])
    stat(w(122, 'at'), [('~18 MPH', 'SPEED', YEL, '18#1')], size=260, xshift=120)
    big(ls(123), [('KIM BRIGGS', WHITE, 200, 'kim'), ('44 · MOTHER OF TWO', YEL, 110, 'mother')], bg='dark')
    vid(w(123, 'stepped'), 98, ss=1.0, mv='in', grade='desat')
    vid(ls(124), 4265, ss=3.0, mv='in', grade='desat', stamp='COLLISION', stamp_at='collided', stamp_size=130)
    big(ls(125), [('SHE DIED', RED, 230, 'died'), ('A WEEK LATER', WHITE, 140, 'week')], bg='dark')
    vid(ls(126), 4495, ss=6.0, mv='in', grade='desat', label='IN COURT', label_at='court')
    vcard(w(126, 'with'), pre('YouandYo1948'), 171.0, grade='bw', label='COULD HAVE STOPPED IN TIME', label_at='stopped')
    case(ls(127), title='THE VERDICT · 2017', fields=[('MANSLAUGHTER', 'CLEARED', 'cleared')])
    big(w(127, 'but'), [('CONVICTED UNDER', WHITE, 110, 'convicted'), ('AN 1861 LAW', YEL, 230, '1861')], bg='dark')
    vcard(w(127, 'written'), pre('LeoII'), 5.0, grade='bw', label='THE AGE OF HORSE-DRAWN CARRIAGES', label_at='horse-drawn')
    sh(w(127, 'wanton'), 'quote', text='Wanton and furious driving', who='OFFENCES AGAINST THE PERSON ACT, 1861', size=80)
    big(ls(128), [('SENTENCED:', WHITE, 110), ('18 MONTHS', RED, 240, '18')], bg=('vid', 4265, 8))
    vid(ls(129), 4459, ss=1.0, mv='in', grade='desat', label='HER HUSBAND CAMPAIGNED', label_at='campaigned')
    photo(w(129, 'brakeless'), 'fix3', bg='pixel', stamp='OFF THE ROAD', stamp_at='off')
    vid(ls(130), 40864, ss=1.0, mv='in')
    teaser(ls(131), sil=sil('c5'))
    big(w(131, 'one'), [('ONE OF THE', WHITE, 90), ('BIGGEST FLOPS', RED, 210, 'flops'), ('IN BRITISH HISTORY', WHITE, 100, 'british')], bg='navy')

    # ------------------------------------------------------------ #9 SINCLAIR C5
    item(ls(132), 9, 'SINCLAIR', 'C5', '1985')
    photo(ls(133), 'sinclair1', bg='blur', label='SIR CLIVE SINCLAIR', label_at='clive')
    photo(w(133, 'the'), 'zx1', bg='blur', label='HOME COMPUTER PIONEER', label_at='computers')
    photo(ls(134), 'c5_1', bg='blur', top='JANUARY 1985', top_at='january', label='SINCLAIR C5', label_at=0.4)
    stat(w(134, 'for'), [('£399', 'LAUNCH\nPRICE', YEL, '399')], size=280, xshift=120)
    big(ls(135), [('LEGALLY, IT WAS', WHITE, 110, 'legally'), ('A BICYCLE', YEL, 240, 'bicycle')], bg='dark')
    photo(ls(136), 'c5_2', bg='blur', label='PEDALS + A SMALL MOTOR', label_at='motor')
    case(w(136, 'so'), title='UK LAW', fields=[('CLASSIFIED AS', 'ELECTRICALLY ASSISTED PEDAL CYCLE', 'electrically')], img='c5_1')
    lst(ls(137), 'TO RIDE A C5 YOU NEEDED...', [('NO DRIVING LICENCE', 'licence'), ('NO INSURANCE', 'insurance'), ('NO HELMET', 'helmet')])
    big(w(137, 'anyone'), [('ANYONE', WHITE, 110), ('OVER 14', YEL, 250, '14'), ('ON THE ROAD', WHITE, 120, 'road')], bg='navy')
    vid(ls(138), 4263, ss=9.0, mv='in', label='NEXT TO BUSES + TRUCKS', label_at='buses')
    photo(ls(139), 'c5_3', bg='blur', label='INCHES OFF THE GROUND', label_at='inches')
    toon(w(139, 'around'), 'c5', mast_at=99, see_at=99, bump_at='bumper')
    toon(ls(140), 'c5', mast_at=99, see_at='see', bump_at=0.0)
    toon(ls(141), 'c5', mast_at='mast', see_at=0.0, bump_at=99)
    photo(w(141, 'just'), 'c5_2', bg='pixel', note='so people\ncould see you', note_at='spot')
    photo(ls(142), 'c5_1', bg='pixel', note='no roof', note_at='roof', note_xy=(W * 0.78, H * 0.24, -8))
    toon(w(142, 'and'), 'speedo', vmax=40, legal_at=99, seq=[(15, '15')], title='C5 TOP SPEED (MPH)')
    vid(ls(143), 41192, ss=1.0, mv='in', grade='warm', label='SAFETY CONCERNS', label_at='safety')
    big(w(143, 'and', 1), [('THE REVIEWS:', WHITE, 110), ('BRUTAL', RED, 270, 'brutal')], bg='dark')
    stat(ls(144), [('100,000', 'HOPED\nTO SELL', YEL, 'hundred')], size=230, xshift=150)
    tl(w(144, 'production'), 'SINCLAIR C5 · 1985', [('JAN', 'LAUNCH', 0.0), ('AUG', 'PRODUCTION\nSTOPS', 'august'), ('OCT', 'RECEIVERSHIP', 'october')])
    photo(ls(145), 'c5_3', bg='pixel', note='almost nobody\nbought one', note_at='nobody')
    teaser(ls(146), sil=sil('ebike'))
    big(w(146, 'and'), [('KEPT THROWING RIDERS', WHITE, 100), ('FORWARD', RED, 250, 'forward')], bg='dark')

    # ------------------------------------------------------------ #10 LYFT BIKE SHARE E-BIKES
    item(ls(147), 10, 'LYFT', 'BIKE SHARE E-BIKES', '2019')
    photo(ls(148), 'citi2', bg='blur', top='2019', top_at='2019', label='LYFT BIKE SHARE', label_at='lyft')
    mp(w(148, 'in', 1), kind='us', hl=[], title='LYFT BIKE SHARE',
       pins=[(-74.0, 40.71, 'NEW YORK', 'new'), (-122.42, 37.77, 'SAN FRANCISCO', 'san'), (-77.04, 38.9, 'WASHINGTON DC', 'washington')])
    photo(w(148, 'and', 1), 'citi1', bg='blur', label='PEDAL-ASSIST E-BIKES', label_at='pedal-assist')
    photo(w(148, 'were'), 'citi_e1', bg='blur', note='a huge hit', note_at='hit')
    toon(ls(149), 'speedo', vmax=40, legal_at=99, seq=[(18, '18')], title='TOP SPEED (MPH)')
    vid(w(149, 'and'), 4915, ss=1.0, mv='in', label='ANYONE WITH AN APP', label_at='app')
    vid(ls(150), 41884, ss=1.0, mv='in', label='APRIL 2019', label_at='april')
    photo(w(150, 'complaining'), 'citi_e2', bg='blur', label='COMPLAINTS: THE BRAKES', label_at='brakes')
    big(ls(151), [('NOT TOO WEAK.', WHITE, 140, 'weak'), ('TOO STRONG.', RED, 230, 'strong')], bg='dark')
    photo(ls(152), 'citi1', bg='pixel', zoomto=(0.75, 0.6, 1.5, 0.0), anim='none', label='FRONT WHEEL BRAKING', label_at='front', note='stronger than\nexpected', note_at='stronger')
    toon(w(152, 'squeeze'), 'header', kind='ebike', cause='brake', hit_at='grab', helmet=True, hat='cap')
    photo(ls(153), 'pf_vint1', bg='pixel', stamp='AGAIN', stamp_at='again')
    vid(ls(154), 4180, ss=1.0, mv='in', label='NEW YORK: DOZENS INJURED', label_at='dozens')
    stat(ls(155), [('~3,000', 'E-BIKES\nPULLED', YEL, '3')], size=250, xshift=150, title='LYFT')
    mp(w(155, 'off'), kind='us', hl=[], title='ALL THREE CITIES',
       pins=[(-74.0, 40.71, 'NEW YORK', 0.0), (-122.42, 37.77, 'SAN FRANCISCO', 0.15), (-77.04, 38.9, 'WASHINGTON DC', 0.3)])
    photo(ls(156), 'citi2', bg='blur', label='BACK ON THE STREETS', label_at='back')
    photo(ls(157), 'gobike1', bg='blur', top='JULY 2019', top_at='july', label='SAN FRANCISCO', label_at='san')
    vid(w(157, 'caught'), 52312, ss=6.0, mv='in', label='FIRE AT A DOCK', label_at='dock')
    big(w(157, 'days'), [('DAYS LATER:', WHITE, 110), ('A SECOND FIRE', RED, 200, 'second')], bg=('vid', 3759, 6))
    vid(ls(158), 5296, ss=9.0, mv='in', label='"A BATTERY PACK ISSUE"', label_at='battery')
    photo(ls(159), 'citi1', bg='blur', stamp='PULLED AGAIN', stamp_at='again')
    big(ls(160), [('TWICE', RED, 290, 'twice'), ('IN ONE YEAR', WHITE, 140, 'year')], bg='maroon')
    vid(ls(161), 41884, ss=5.0, mv='in', label='TOPPED OUT AT ~18 MPH', label_at='18')
    teaser(ls(162), sil=sil('emoto'))

    # ------------------------------------------------------------ #11 SUR-RON / E-MOTOS
    item(ls(163), 11, 'THE "E-BIKE"', "THAT ISN'T ONE", '2020s')
    vcard(ls(164), pre('bikesafe'), 300.0, label='SAME STORES', label_at='stores')
    vid(w(164, 'on'), 42136, ss=1.0, mv='in', label='SAME WEBSITES', label_at='websites')
    vid(w(164, 'and'), 144, ss=2.0, mv='in', label='SAME KIDS', label_at='kids')
    photo(ls(165), 'surron1', bg='pixel', stamp='NOT AN E-BIKE', stamp_at='isn')
    photo(ls(166), 'surron1', bg='blur', label='SUR-RON LIGHT BEE', label_at=0.3)
    vid(w(166, 'and'), 43116, ss=2.0, mv='in', label='A LIGHT ELECTRIC MOTORCYCLE', label_at='electric')
    stat(ls(167), [('100+ LB', 'WEIGHT', YEL, '100')], size=280, xshift=100)
    vid(w(167, 'and'), 43090, ss=0.5, mv='in', label='SPEED LIMITER REMOVED', label_at='limiter')
    toon(w(167, 'it', 1), 'speedo', vmax=100, legal_at=0.1, seq=[(45, '45')], title='TOP SPEED (MPH)')
    vid(ls(168), 43119, ss=1.0, mv='in', label='EVEN FASTER', label_at='faster')
    mp(w(168, 'in'), kind=(-125, -112, 31, 43), hl=[], states=['California'], hl_at='california', title='2026 · IRVINE, CALIFORNIA',
       pins=[(-117.82, 33.68, 'IRVINE', 'irvine')])
    vid(w(168, 'stopped'), 4290, ss=1.0, mv='in', label='HIGH-SPEED CHASE', label_at='chase')
    toon(w(168, 'his'), 'speedo', vmax=100, legal_at=0.0, seq=[(98, '98')], title="THE TEEN'S E-MOTO (MPH)")
    vid(ls(169), 41878, ss=5.0, mv='in', label='A LEGAL E-BIKE', label_at='legal')
    sh(w(169, 'stop'), 'bars', title='CALIFORNIA: MOTOR MUST STOP HELPING AT', vmax=100, unit='MPH', x0=620,
       bars=[('THROTTLE', 20, GREEN, '20'), ('PEDAL ASSIST', 28, GREEN, '28'), ('UNLOCKED E-MOTO', 45, RED, 'assist'), ('IRVINE E-MOTO', 98, RED, 'assist+0.3')])
    big(ls(170), [('E-BIKES PARKED AT', WHITE, 100), ('CALIFORNIA SCHOOLS', YEL, 170, 'schools')], bg='navy')
    stat(w(170, 'they'), [('~88%', "WEREN'T LEGAL\nE-BIKES", RED, 'nine')], size=280, xshift=150, title='CALIFORNIA SCHOOLS')
    vid(w(170, 'didn'), 43096, ss=6.0, mv='in', label="NOT LEGAL E-BIKES", label_at='legal')
    vid(ls(171), 43096, ss=1.0, mv='in', label='E-MOTOS', label_at='e-motos')
    lst(w(171, 'ridden'), 'RIDDEN BY KIDS', [('NO LICENSE', 'license'), ('ON ROADS', 'roads'), ('BIKE PATHS', 'paths'), ('SIDEWALKS', 'sidewalks')], size=64)
    vid(ls(172), 4779, ss=5.0, mv='in', label="CHILDREN'S HOSPITALS", label_at='children')
    big(w(172, 'wave', off=-0.35), [('A WAVE OF', WHITE, 110), ('HIGH-SPEED CRASHES', RED, 170, 'high-speed')], bg='maroon')
    mp(ls(173), kind=(-125, -112, 31, 43), hl=[], states=['California'], hl_at=0.2, title='CALIFORNIA · NEW RULES')
    case(w(173, 'banning'), title='NEW RULES', fields=[("STORES CAN'T", 'SELL OR ADVERTISE THEM AS E-BIKES', 'selling')], stamp='BANNED', stamp_at='e-bikes')
    photo(ls(174), 'batt1', bg='pixel', note='cheap brands', note_at='cheap')
    vid(w(174, 'or'), 41892, ss=2.0, mv='in', label='BREAKING THE RULES', label_at='breaking')
    teaser(ls(175), sil=sil('battery'))

    # ------------------------------------------------------------ #12 RAD POWER BIKES
    item(ls(176), 12, 'RAD POWER', 'BIKES', '2025')
    mp(ls(177), kind='us', hl=[], title='RAD POWER BIKES', pins=[(-122.33, 47.61, 'SEATTLE', 'seattle')])
    photo(w(177, 'and'), 'rad_store', bg='blur', label="ONE OF AMERICA'S MOST POPULAR E-BIKES", label_at='popular')
    vid(ls(178), 18249, ss=1.0, mv='in', label='PANDEMIC BOOM', label_at='pandemic')
    stat(w(178, 'investors'), [('$1.65B', 'VALUATION\nIN 2021', GREEN, '1.65')], size=250, xshift=150, title='RAD POWER BIKES')
    big(ls(179), [('NOVEMBER 2025', YEL, 210, 'november')], bg='dark')
    big(w(179, 'the'), [('U.S. CONSUMER PRODUCT', WHITE, 90), ('SAFETY COMMISSION', WHITE, 90, 'safety'), ('WARNING', RED, 240, 'warning')], bg='navy')
    photo(ls(180), 'rad_store', bg='pixel', zoomto=(0.45, 0.55, 1.5, 0.2), anim='none', label='CERTAIN RAD BATTERIES', label_at='rad')
    big(w(180, 'stop'), [('STOP USING THEM.', RED, 190, 'stop'), ('IMMEDIATELY.', WHITE, 160, 'immediately')], bg='maroon')
    stat(ls(181), [('31', 'REPORTED\nBATTERY FIRES', RED, '31')], size=300, xshift=120, title='THE AGENCY')
    vid(w(181, 'catching'), 5276, ss=2.0, mv='in', label='BATTERY FIRES', label_at='fire')
    vid(w(181, '12'), 5280, ss=14.0, mv='in', label='12 DAMAGED PROPERTY', label_at='property')
    vid(ls(182), 684, ss=4.0, mv='in', label='NOT EVEN CHARGING', label_at='charging')
    toon(w(182, 'or'), 'battery', mode='room', fire_at='storage', ch_at=99)
    vid(ls(183), 41190, ss=1.0, mv='in', label='NORMALLY: A RECALL', label_at='recall')
    big(ls(184), [("RAD DIDN'T.", RED, 260, 'didn')], bg='dark')
    vid(ls(185), 18299, ss=2.0, mv='in', label="COULDN'T AFFORD IT", label_at='afford')
    case(w(185, 'replace'), title="RAD'S RESPONSE", fields=[("COULDN'T AFFORD TO", 'REPLACE THE BATTERIES', 'replace'), ('OR', 'REFUND EVERY CUSTOMER', 'refund')], img='rad1')
    big(ls(186), [('RAD:', WHITE, 110), ('STRONGLY DISAGREED', YEL, 170, 'strongly'), ('THAT THEY WERE UNSAFE', WHITE, 90, 'unsafe')], bg='navy')
    photo(w(186, 'and'), 'rad1', bg='pixel', label='RAD: "MET THE HIGHEST INDUSTRY STANDARDS"', label_at='highest')
    big(ls(187), [("THE GOVERNMENT'S ADVICE:", WHITE, 100, 'government'), ('BLUNT', RED, 260, 'blunt')], bg='dark')
    photo(w(187, 'take'), 'rad_store', bg='blur', label='REMOVE THE BATTERY', label_at='take', stamp='HAZARDOUS WASTE', stamp_at='hazardous', stamp_size=100)
    case(ls(188), title='RAD POWER BIKES', fields=[('THREE WEEKS LATER', 'FILED FOR BANKRUPTCY', 'filed')], stamp='BANKRUPT', stamp_at='bankruptcy')
    big(ls(189), [('JANUARY 2026', YEL, 210, 'january')], bg='dark')
    toon(w(189, 'the'), 'value', sold_at=99)
    toon(w(189, 'sold'), 'value', sold_at=0.1, pre=True)
    photo(ls(190), 'rad3', bg='blur', label='UNDER A NEW OWNER', label_at='new')
    photo(ls(191), 'rad4', bg='pixel', note='left holding\nthe batteries', note_at='holding')
    vid(w(191, 'never'), 52312, ss=9.0, mv='in', label='NEVER USE THEM AGAIN', label_at='never')

    # ------------------------------------------------------------ OUTRO
    sh(ls(192), 'photos', items=[dict(img=F('pf_vint1'), label='MUSEUM PIECE', label_at='museum', at=0.1),
                                 dict(img=F('dr_museum'), label="KIDS' BALANCE BIKE", label_at='balance', at='dandy')],
       bg='gridglow', maxh=560, title='TODAY', credit='Images: see credits')
    sh(w(192, 'and'), 'photos', items=[dict(img=F('chop1'), label="COLLECTOR'S ITEM", label_at='collector', at=0.0)], bg='gridglow', maxh=600, title='TODAY',
       credit=CR(F('chop1')))
    vid(ls(193), 40901, ss=1.0, mv='in')
    big(w(193, 'they'), [('THEY JUST', WHITE, 120), ('CHANGED SHAPE', YEL, 210, 'changed')], bg='dark')
    toon(ls(194), 'header', kind='safety', cause='qr', hit_at='stop', helmet=True)
    toon(w(194, 'parts'), 'crank', bond_at=0.0, hollow_at=0.0, sep_at=0.0, snap_at='snap', title='PARTS THAT SNAP')
    vid(w(194, 'and'), 5280, ss=24.0, mv='in', label='BATTERIES THAT BURN', label_at='burn')
    vid(ls(195), 41875, ss=1.0, mv='in')
    lst(w(195, 'from'), 'SAFETY RULES', [('FRONT BRAKES', 'brakes'), ('BATTERY CERTIFICATION', 'certification')])
    big(w(195, 'was'), [('WRITTEN AFTER', WHITE, 130, 'written'), ('SOMEONE GOT HURT', RED, 190, 'hurt')], bg='dark')
    cut(ls(196), 'ebike', h=600, label='BARGAIN E-BIKE?', label_at='bargain', label_xy=(W / 2, 140),
        stamp='CERTIFIED?', stamp_at='certified', stamp_xy=(W / 2 + 330, H / 2 + 120), stamp_size=110, cap=True)
    vid(w(196, 'and'), 42123, ss=1.0, mv='in', label='CHECK FOR RECALLS', label_at='recalled')
    big(ls(197), [('IT TAKES', WHITE, 120), ('2 MINUTES', YEL, 250, 'two')], bg='navy')
    vid(ls(198), 41888, ss=1.0, mv='in')
    sh(w(198, 'make'), 'outro', sub_at='subscribe', credit='Music: Kevin MacLeod (incompetech.com), CC BY 4.0')


def build():
    plan()
    scenes.EMPH.clear(); scenes.EMPH.update(EMPH_WORDS)
    shots = sorted(SH, key=lambda s: s['start'])
    shots[0]['start'] = 0.0
    for a, b in zip(shots, shots[1:]):
        a['end'] = b['start']
    shots[-1]['end'] = T.TOTAL
    return shots

if __name__ == '__main__':
    shots = build()
    bad = 0
    for s in shots:
        d = s['end'] - s['start']
        flag = ''
        if d > 3.6 and s['type'] not in ('title', 'outro', 'thumb'): flag = '  <<< LONG'
        if d < 0.9: flag = '  <<< SHORT'
        if flag: bad += 1
        print(f"{s['start']:7.2f} {d:5.2f} {s['type']:14s} {str(s.get('clip') or os.path.basename(str(s.get('img', ''))) or s.get('l2', '') or s.get('title', ''))[:40]}{flag}")
    print(len(shots), 'shots; avg', T.TOTAL / len(shots), 'flagged', bad)
