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
        if os.environ.get('EDL_DRY'): return f'{A}/missing/{sub}.png'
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

# ------------------------------------------------------------------ Mixkit pools (licensed + downloaded, ranked by pools.py)
POOLF = f'{S}/build/pools.json'
POOLS = json.load(open(POOLF)) if os.path.exists(POOLF) else {}
FALLBACK = ('street', 'cooking', 'cityg', 'crowd', 'eating')
_UC = {}

def P(*cats):
    order = [(r, c) for r in (0, 1) for c in cats] + [(0, c) for c in FALLBACK] + \
            [(r, c) for r in (2, 3) for c in cats] + [(r, c) for r in (1, 2, 3) for c in FALLBACK]
    for rnd, cat in order:
        for v in POOLS.get(cat, []):
            if _UC.get(v, 0) == rnd:
                _UC[v] = rnd + 1
                return v, rnd
    return '4779', 0

MOVES = ['in', 'l', 'in', 'r', 'u', 'in', 'out']
EXT = {'court': ('news', 'police'), 'police': ('court', 'news'), 'frying': ('oil', 'cooking'), 'hospital': ('doctor', 'sick'),
       'doctor': ('hospital', 'sick', 'lab'), 'news': ('cityg', 'crowd'), 'ambulance': ('hospital', 'cityg'),
       'korea': ('fish', 'cityg'), 'india': ('street', 'spice'), 'elderly': ('crowd', 'cityg'), 'dumpling': ('cooking', 'eating'),
       'thai': ('fishing', 'cityg'), 'village': ('thai', 'fishing'), 'market': ('street', 'eating')}
def V(t, *cats, **k):
    cats = list(cats)
    for c in list(cats):
        for e in EXT.get(c, ()):
            if e not in cats: cats.append(e)
    v, rnd = P(*cats)
    dur = float(POOLS.get('_dur', {}).get(v, 10) or 10)
    seg = max(0.0, dur - 4.2)
    if 'ss' not in k:
        k['ss'] = round([min(1.0, seg), 0.55 * seg, 0.85 * seg, 0.3 * seg][rnd], 2)
    k.setdefault('mv', MOVES[len(SH) % len(MOVES)])
    return vid(t, v, **k)

def CUTP(name): return f'{A}/cut/cut_{name}.png'

def HAS(sub):
    try: F(sub); return '/missing/' not in F(sub)
    except KeyError: return False

def FA(*subs):
    """first asset that exists (fallbacks for images Commons would not serve)"""
    for sub in subs:
        if HAS(sub): return F(sub)
    return F(subs[-1])

# map views (tight regional zooms only)
SIN = (73.5, 81.6, 7.8, 16.2)
MUM = (71.6, 75.4, 17.7, 20.4)
GUJ = (71.6, 76.6, 20.2, 24.5)
NEP = (83.3, 87.5, 26.4, 28.9)
DEL = (75.6, 78.8, 27.6, 29.6)
HYD = (76.4, 81.6, 15.6, 19.8)
CHE = (106.0, 123.0, 26.0, 38.0)
JIN = (112.0, 124.0, 32.5, 39.5)
WUX = (116.5, 123.0, 29.5, 35.2)
CH14 = (104.0, 124.0, 26.0, 42.0)
KGJ = (125.0, 129.6, 33.8, 37.6)
INC = (125.6, 128.2, 36.4, 37.65)
FLA = (-89.0, -78.5, 24.0, 31.5)
ENG = (-6.5, 2.2, 49.8, 55.9)
PERU = (-83.0, -67.0, -19.0, 0.5)
PIU = (-82.0, -76.0, -8.5, -3.0)
LATAM = (-118.0, -34.0, -35.0, 33.0)
ISANV = (98.0, 106.5, 12.8, 19.2)
ISAN = ['Amnat Charoen', 'Bueng Kan', 'Buri Ram', 'Chaiyaphum', 'Kalasin', 'Khon Kaen', 'Loei', 'Maha Sarakham', 'Mukdahan',
        'Nakhon Phanom', 'Nakhon Ratchasima', 'Nong Bua Lam Phu', 'Nong Khai', 'Roi Et', 'Sakon Nakhon', 'Si Sa Ket', 'Surin',
        'Ubon Ratchathani', 'Udon Thani', 'Yasothon']
LATAM_HL = ['MEX', 'GTM', 'BLZ', 'SLV', 'HND', 'NIC', 'CRI', 'PAN', 'COL', 'VEN', 'GUY', 'SUR', 'ECU', 'PER', 'BRA', 'BOL', 'CHL', 'ARG', 'PRY']

def M(t, view, **k):
    k.setdefault('src', 'c50')
    k.setdefault('hl', [])
    return mp(t, kind=view, **k)

EMPH_WORDS = '''deadly dangerous killed died dead death deaths cancer banned ban arrested police sewer sewers gutter bacteria shigella
salmonella sick hospital hospitalized vomiting diarrhea fever mayonnaise raw toxin aflatoxin liver poison prison life sentenced
nitrogen smoke frozen freeze skin stomach warning fda asthma injuries cholera typhoid jaundice dirty water unsafe dyes dye
rhodamine pink industrial fake fox mink rat zombie seized smuggled octopus choked choke throat murder insurance acquittal
overturned evidence mochi sticky elastic plug saliva swallow momo windpipe slippery epidemic ceviche dehydration laryngitis
ice chlorinated fluke parasite worms bile inflammation parents cook fry subscribe chew oil'''.split()

# ================================================================== THE CUT LIST
def plan():
    SH.clear(); _UC.clear(); MK_USED.clear()
    # ------------------------------------------------------------ COLD OPEN
    V(0.0, 'street', 'grill', grade='warm', mv='in')
    cut(w(0, 'killed'), 'cut_shawarma', h=620, label='KILLED A TEENAGER', label_at=0.15, label_xy=(W / 2, 140), cap=True)
    cut(ls(1), 'cut_oil', h=660, label='FROM THE SEWERS', label_at='sewers', label_xy=(W / 2, 140), cap=True)
    cut(ls(2), 'cut_koipla', h=560, stamp='CANCER', stamp_at='cancer', stamp_xy=(W / 2 + 330, H / 2 - 60), stamp_size=130, cap=True)
    sh(ls(3), 'thumb', line="don't eat this.", prods=[(CUTP('shawarma'), 430, 720, 400, 0.0), (CUTP('oil'), W / 2, 690, 540, 0.25), (CUTP('koipla'), 1480, 745, 360, 0.5)],
       tags=[('deadly?', 170, 330, -8), ('banned', 150, 560, 6), ('toxic?', 190, 800, -10), ('fake?', 1760, 430, 9), ('raw', 1740, 720, -6)])
    sh(T.TITLE_START - 0.05, 'title', rows=('THE MOST', 'DANGEROUS', 'STREET FOODS', 'EVER SOLD'), tags=TAGS)

    # ------------------------------------------------------------ #1 SHAWARMA
    V(ls(4), 'street', 'grill')
    V(w(4, 'probably'), 'eating')
    item(ls(5), 1, 'CHICKEN', 'SHAWARMA', 'INDIA · 2022')
    photo(w(6, 'spinning'), 'Thiruvananthapuram_21_37_03', bg='blur', label='A SPINNING SPIT', label_at=0.2)
    photo(w(6, 'shaved'), 'DFC_0012', bg='pixel', note='shaved off\nin thin slices', note_at='thin', note_xy=(W * 0.77, H * 0.22, -7))
    photo(w(6, 'rolled'), 'Chicken_Shawarma_Roll', bg='blur', label='GARLIC SAUCE + MAYO', label_at='garlic', rot=-1.5)
    photo(ls(7), 'Shawarma_Kebab_stand_in_central_Aleppo', bg='blur', top='FROM THE MIDDLE EAST', top_at='middle', rot=1.2)
    V(w(7, 'today'), 'street', 'india', label='ALMOST EVERY BUSY STREET', label_at='busy')
    V(ls(8), 'grill', label='CHEAP. FAST.', label_at='fast')
    V(w(8, 'smells'), 'frying', 'grill')
    big(ls(9), [('APRIL 29', YEL, 200, 'april'), ('2022', WHITE, 150, '2022')], bg='dark')
    V(w(9, 'group'), 'crowd', 'school', label='A GROUP OF STUDENTS', label_at='students')
    M(w(9, 'small'), SIN, states=['Kerala'], hl_at='kerala', pins=[(75.17, 12.22, 'CHERUVATHUR', 'cheruvathur')], title='KASARAGOD, KERALA')
    photo(w(9, 'kasaragod'), 'Kasaragod_town_view', bg='blur', label='KASARAGOD DISTRICT', label_at=0.1)
    cut(ls(10), 'cut_shawarma', h=600, label='THEY ORDERED SHAWARMA', label_at='shawarma', label_xy=(W / 2, 140))
    V(ls(11), 'sick', label='WITHIN HOURS', label_at='hours')
    big(w(11, 'fever'), [('FEVER', WHITE, 150, 'fever'), ('VOMITING', WHITE, 150, 'vomiting'), ('DIARRHEA', RED, 170, 'diarrhea')], bg='maroon')
    V(ls(12), 'hospital', label='MAY 1, 2022', label_at='may')
    big(w(12, 'devananda'), [('DEVANANDA, 16', WHITE, 130, 'devananda'), ('DIED', RED, 260, 'died')], bg='dark')
    stat(ls(13), [('~50', 'OTHERS\nTREATED', YEL, 'fifty')], size=240, xshift=120)
    V(ls(14), 'lab', label='THE AUTOPSY', label_at='autopsy')
    photo(w(14, 'shigella'), 'Shigella_flexneri_Gram_Stain', bg='pixel', label='SHIGELLA', label_at=0.15)
    V(w(14, 'spread'), 'germs', label='HEART + BRAIN', label_at='heart')
    V(ls(15), 'lab', label='SAMPLES FROM THE STALL', label_at='samples')
    photo(w(15, 'salmonella'), 'SalmonellaNIAID', bg='pixel', label='SALMONELLA TOO', label_at=0.15)
    case(ls(16), title='THE STALL', fields=[('FOOD SAFETY LICENSE', 'NONE', 'license')], stamp='NO LICENSE', stamp_at='license+0.3', img=F('Charcoal_Shawarma'), credit=CR(F('Charcoal_Shawarma')))
    V(ls(17), 'police', stamp='SEALED', stamp_at='sealed', stamp_size=110)
    V(w(17, 'arrested'), 'police', label='ARRESTED', label_at='arrested')
    big(ls(18), [('SO HOW DOES A', WHITE, 100), ('SHAWARMA', YEL, 210, 'shawarma'), ('BECOME DEADLY?', RED, 150, 'deadly')], bg='dark')
    toon(ls(19), 'spit', mode='spin', heat_at='outside')
    toon(ls(20), 'spit', mode='spin', cut_at='inside')
    V(w(20, 'chicken'), 'chicken', label='SITS OUT FOR HOURS', label_at='hours')
    toon(w(20, 'bacteria'), 'spit', mode='germs', g_at=0.2)
    V(ls(21), 'egg', label='MAYONNAISE', label_at='mayonnaise')
    toon(w(21, 'raw'), 'spit', mode='mayo', egg_at='raw', sun_at='heat')
    M(ls(22), SIN, states=['Kerala'], hl_at='kerala', title='KERALA · JANUARY 2023')
    V(w(22, 'mayonnaise'), 'egg', stamp='BANNED', stamp_at='raw', stamp_size=130, label='RAW-EGG MAYONNAISE', label_at=0.1)
    V(ls(23), 'street', grade='red')
    big(ls(24), [('MAY 2024', YEL, 200, 'may'), ('MUMBAI', WHITE, 170, 'mumbai')], bg='navy')
    case(w(24, 'named'), title='MUMBAI · MAY 2024', fields=[('NAME', 'PRATHAMESH BHOKSE', 'prathamesh'), ('AGE', '19', 0.1), ('ATE', 'SHAWARMA', 'shawarma')])
    M(w(24, 'roadside'), MUM, states=['Maharashtra'], pins=[(72.94, 19.01, 'TROMBAY', 'trombay')], title='A ROADSIDE STALL')
    big(ls(25), [('A FEW DAYS LATER', WHITE, 100), ('DEAD.', RED, 260, 'dead')], bg='dark')
    V(ls(26), 'police', label='TWO VENDORS ARRESTED', label_at='two')
    cut(ls(27), 'cut_shawarma', h=600, note='at least it\nlooks like food', note_at='looks', note_xy=(W * 0.76, H * 0.22, -7))
    teaser(ls(28), sil=CUTP('oil'))

    # ------------------------------------------------------------ #2 GUTTER OIL
    item(ls(29), 2, "CHINA'S", 'GUTTER OIL', '2010s')
    V(ls(31), 'frying', label='RESTAURANT FRYERS', label_at='restaurant')
    V(w(31, 'kitchen'), 'drain', label='KITCHEN DRAINS', label_at='drains')
    V(w(31, 'sewer'), 'drain', label='SEWER GUTTERS', label_at='gutters', grade='desat')
    photo(w(31, 'collected'), 'Food_waste_for_sewage_oil', bg='pixel', label='COLLECTED BY THE BUCKET', label_at='bucket')
    toon(ls(32), 'gutter', steps=[('SEWERS + DRAINS', 0.0), ('FILTERED', 'filtered'), ('BOILED', 'boiled'), ('REFINED', 'refined'), ('"FRESH" OIL', 'until')])
    photo(w(32, 'smelled'), 'Sewage_oil_processing_in_China', bg='blur', label='SEWAGE OIL PROCESSING · CHINA', label_at=0.1)
    V(ls(33), 'frying', 'cooking', label='SOLD BACK', label_at='sold')
    V(w(33, 'street'), 'street', 'frying', label='TO STREET FOOD STALLS', label_at='stalls')
    cut(ls(34), 'cut_oil', h=640, stamp='CHEAP', stamp_at='fraction', stamp_xy=(W / 2 + 330, H / 2 - 60), stamp_size=130)
    M(ls(35), CHE, states=['Hubei'], hl_at='wuhan', pins=[(114.3, 30.6, 'WUHAN', 'wuhan')], title='2010 · WUHAN')
    case(w(35, 'university'), title='THE ESTIMATE', fields=[('WHERE', 'WUHAN POLYTECHNIC UNIV.', 0.1), ('WHO', 'PROF. HE DONGPING', 'dongping')])
    V(w(35, 'made'), 'news', label='A SHOCKING ESTIMATE', label_at='shocking')
    big(ls(36), [('UP TO', WHITE, 100), ('1 IN 10', RED, 280, 'one'), ('MEALS', WHITE, 150, 'meals')], bg='maroon')
    V(w(36, 'cooked'), 'frying', 'china', label='RECYCLED WASTE OIL', label_at='recycled')
    big(ls(37), [('THAT NUMBER?', WHITE, 130, 'number'), ('QUESTIONED.', YEL, 170, 'questioned')], bg='dark')
    V(w(37, 'but'), 'frying', label='BUT THE PROBLEM WAS REAL', label_at='real')
    V(ls(38), 'oil', 'frying', label='AFLATOXIN', label_at='aflatoxin')
    photo(w(38, 'toxin'), 'Aspergillus_flavus_01', bg='pixel', label='A TOXIN FROM MOLD', label_at='mold')
    big(w(38, 'one'), [('ONE OF THE MOST POWERFUL', WHITE, 80), ('LIVER', RED, 230, 'liver'), ('CARCINOGENS KNOWN', WHITE, 110, 'carcinogens')], bg='maroon')
    V(ls(39), 'eating', label='NOT RIGHT AWAY', label_at='right')
    V(w(39, 'danger'), 'china', 'street', label='YEARS OF EATING IT', label_at='years')
    cut(ls(40), 'cut_oil', h=640, note='looks totally\nnormal', note_at='normal', note_xy=(W * 0.76, H * 0.24, -7))
    V(w(40, 'customers'), 'eating', 'street', label='NO WAY OF KNOWING', label_at='knowing')
    V(ls(41), 'police', label='SEPTEMBER 2011', label_at='september')
    V(w(41, 'nationwide'), 'police', stamp='NATIONWIDE BUST', stamp_at='bust', stamp_size=100)
    stat(ls(42), [('32', 'PEOPLE\nARRESTED', RED, 'thirty')], size=280, xshift=120)
    stat(w(42, 'more'), [('100+ TONS', 'GUTTER OIL\nSEIZED', YEL, 'hundred')], size=190, xshift=60)
    M(w(42, 'network'), CH14, hl=['CHN'], hl_at='fourteen', title='ACROSS 14 PROVINCES')
    V(ls(43), 'frying', grade='red')
    M(ls(44), JIN, states=['Shandong'], hl_at='jinan', pins=[(117.0, 36.65, 'JINAN', 'jinan')], title='JANUARY 2014 · JINAN')
    V(w(44, 'sentenced'), 'court', label='SENTENCED', label_at='sentenced')
    case(w(44, 'death'), title='ZHU CHUANFENG', fields=[('SENTENCE', 'DEATH', 0.1), ('WITH', '2-YEAR REPRIEVE', 'reprieve')], stamp='DEATH SENTENCE', stamp_at='reprieve+0.4', stamp_size=90)
    V(w(44, 'running'), 'frying', label='A GUTTER OIL OPERATION', label_at='gutter')
    big(ls(45), [('HIS TWO BROTHERS', WHITE, 100), ('LIFE', RED, 260, 'life'), ('IN PRISON', WHITE, 130, 'prison')], bg='dark')
    V(ls(46), 'court', 'police', label='THE MESSAGE WAS CLEAR', label_at='clear')
    V(w(46, 'china'), 'china', label='COULD COST YOUR LIFE', label_at='cost')
    V(ls(47), 'frying', label='AT LEAST IT STAYS IN THE PAN', label_at='pan')
    teaser(ls(48), sil=CUTP('dragon'))

    # ------------------------------------------------------------ #3 DRAGON'S BREATH
    item(ls(49), 3, "DRAGON'S", 'BREATH', '2010s')
    photo(w(50, 'cereal'), 'Dragon_Breath_in_Making', bg='blur', label='DIPPED IN LIQUID NITROGEN', label_at='nitrogen')
    photo(w(50, 'served'), 'c_Dragon_Breath_jpg', bg='pixel', label='SERVED IN A CUP', label_at='cup', rot=1.5)
    toon(ls(51), 'ln2', mode='cup', kid_at='breathe', label='"DRAGON\'S BREATH"', label_at='breathe')
    V(w(51, 'smoke'), 'smoke', label='LIKE A DRAGON', label_at='dragon')
    V(ls(52), 'kids', label='KIDS LOVED IT', label_at='kids')
    V(w(52, 'malls'), 'fair', label='MALLS · FAIRS · MARKETS', label_at='fairs')
    photo(ls(53), 'Liquid_nitrogen_out_of_tank', bg='blur', label='LIQUID NITROGEN', label_at=0.2)
    toon(w(53, 'minus'), 'ln2', mode='cold')
    V(ls(54), 'frozen', label='FREEZES SKIN ALMOST INSTANTLY', label_at='freeze')
    V(ls(55), 'smoke', label='IT TURNS INTO GAS', label_at='gas')
    toon(w(55, 'expands'), 'ln2', mode='expand', e_at='seven')
    photo(ls(56), 'Dragon_Breath_in_Making', bg='pixel', zoomto=(0.5, 0.6, 1.6, 0.2), label='LIQUID LEFT IN THE CUP?', label_at='cup')
    toon(w(56, 'stomach', off=-0.45), 'ln2', mode='stomach', b_at='nowhere')
    M(ls(57), FLA, states=['Florida'], hl_at='florida', title='2017 · FLORIDA')
    V(w(57, 'hospitalized'), 'hospital', label='14-YEAR-OLD HOSPITALIZED', label_at='hospitalized')
    V(ls(58), 'news', label='AUGUST 2018', label_at='august')
    head(w(58, 'fda'), 'U.S. FOOD AND DRUG ADMINISTRATION', 'AUGUST 30, 2018', 'FDA advises consumers to avoid eating, drinking, or handling products prepared by adding liquid nitrogen at point of sale, immediately before consumption',
         size=44, head_color='#1F3A6B', stamp='WARNING', stamp_at='warning', credit='Source: U.S. FDA')
    lst(w(58, 'do'), title='THE FDA SAID', items=[('DO NOT EAT', 'eat'), ('DO NOT DRINK', 'drink'), ('DO NOT EVEN HANDLE', 'handle')])
    V(w(58, 'nitrogen'), 'smoke', label='ADDED RIGHT BEFORE SERVING', label_at='added')
    V(ls(59), 'smoke', 'frozen', label='THESE SNACKS COULD CAUSE...', label_at='snacks')
    big(w(59, 'severe'), [('SEVERE,', WHITE, 130, 'severe'), ('LIFE-THREATENING', RED, 170, 'life'), ('INJURIES', WHITE, 140, 'injuries')], bg='maroon')
    V(w(59, 'skin'), 'doctor', 'hospital', label='SKIN + INTERNAL ORGANS', label_at='internal')
    V(ls(60), 'choke', 'sick', label='ASTHMA', label_at='asthma')
    V(ls(61), 'kids', 'candy', label='FROZEN TREATS', label_at='frozen')
    V(w(61, 'liquid'), 'smoke', label='FINE IF IT FULLY EVAPORATES', label_at='evaporates')
    big(w(61, 'problem'), [('THE PROBLEM:', WHITE, 110), ("WHEN IT DOESN'T.", RED, 160, 'doesnt')], bg='dark')
    V(ls(62), 'news', label='APRIL 2024', label_at='april')
    M(w(62, 'davangere'), SIN, states=['Karnataka'], hl_at='karnataka', pins=[(75.92, 14.46, 'DAVANGERE', 'davangere')], title='KARNATAKA, INDIA')
    V(ls(63), 'sick', 'kids', grade='desat', label='SCREAMING IN PAIN', label_at='screaming')
    photo(w(63, 'smoke'), 'c_Dragon_Breath_jpg', bg='blur', label='A "SMOKE BISCUIT"', label_at='biscuit', rot=-1.4)
    big(ls(64), [('HE SURVIVED.', YEL, 200, 'survived')], bg='dark')
    M(ls(65), SIN, states=['Tamil Nadu'], hl_at='tamil', title='WITHIN DAYS · TAMIL NADU')
    cut(w(65, 'liquid'), 'cut_dragon', h=640, stamp='BANNED', stamp_at=0.3, stamp_xy=(W / 2 + 320, H / 2 - 60), stamp_size=130)
    V(w(65, 'and'), 'candy', 'kids', label='AND OTHER READY-TO-EAT FOOD', label_at='ready')
    V(ls(66), 'news', label='YEARS EARLIER', label_at='years')
    M(ls(67), ENG, hl=['GBR'], hl_at='england', title='2012 · ENGLAND')
    case(w(67, 'eighteen'), title='ENGLAND · 2012', fields=[('AGE', '18', 0.1), ('NAME', 'GABY SCANLON', 'gaby')])
    photo(w(67, 'drank'), 'Evaporation_of_liquid_nitrogen', bg='blur', label='A LIQUID NITROGEN COCKTAIL', label_at='cocktail')
    toon(ls(68), 'ln2', mode='stomach', b_at='damaged')
    big(w(68, 'surgeons'), [('SURGEONS HAD TO', WHITE, 110), ('REMOVE IT', RED, 220, 'remove')], bg='maroon')
    V(ls(69), 'smoke', label='ONLY A FEW SECONDS', label_at='seconds')
    teaser(ls(70), sil=CUTP('pani'))

    # ------------------------------------------------------------ #4 PANI PURI
    item(ls(71), 4, 'PANI', 'PURI', 'SOUTH ASIA')
    photo(w(72, 'golgappa'), 'Golgappa_Indian_street_food', bg='blur', label='GOLGAPPA · PUCHKA', label_at='puchka')
    photo(ls(73), 'Crispy_Pani_Puri', bg='blur', label='CRISPY + HOLLOW', label_at='crispy')
    photo(w(73, 'filled'), 'Puri_For_Pani_Puri', bg='pixel', label='POTATO + CHICKPEAS', label_at='potato', rot=1.4)
    photo(w(73, 'dunked'), 'Refreshing_golgappa', bg='blur', label='SPICY, TANGY WATER', label_at='spicy')
    photo(ls(74), 'Fuchka_or_Panipuri_in_Kolkata', bg='blur', label="SOUTH ASIA'S FAVORITE?", label_at='loved', rot=-1.2)
    V(ls(75), 'water', stamp='THE PROBLEM', stamp_at='problem', stamp_size=110)
    photo(ls(76), 'Panipuri_vendor_in_Bangalore', bg='blur', label='AN OPEN POT, ALL DAY', label_at='open')
    toon(w(76, 'dip'), 'pani', hand_at=0.2, g_at='straight')
    V(ls(77), 'drain', 'water', label='DIRTY WATER?', label_at='dirty')
    big(w(77, 'every'), [('EVERY SINGLE PURI', WHITE, 110, 'every'), ('GETS A DOSE', RED, 180, 'dose')], bg='dark')
    M(ls(78), GUJ, states=['Gujarat'], hl_at='gujarat', pins=[(73.18, 22.31, 'VADODARA', 'vadodara')], title='JULY 2018 · GUJARAT')
    photo(w(78, 'banned'), 'Pani_Puri_Vendor_Salt_Lake', bg='pixel', stamp='BANNED', stamp_at=0.2, stamp_size=130, label='DURING THE MONSOON', label_at='monsoon')
    V(ls(79), 'police', 'lab', label='RAIDS', label_at='raided')
    stat(w(79, 'shut'), [('~50', 'UNITS\nSHUT DOWN', YEL, 'fifty')], size=240, xshift=120)
    stat(w(79, 'destroyed'), [('4,000 KG', 'OF PURIS\nDESTROYED', RED, 'four')], size=190, xshift=60)
    V(ls(80), 'sick', label='TYPHOID + JAUNDICE', label_at='typhoid')
    photo(ls(81), 'c_Vibrio_cholerae_jpg', bg='pixel', top='JUNE 2022', top_at='june', label='CHOLERA', label_at='cholera')
    M(w(81, 'kathmandu'), NEP, hl=['NPL'], hl_at='nepal', pins=[(85.32, 27.70, 'KATHMANDU VALLEY', 'kathmandu')], title='NEPAL · 2022')
    V(ls(82), 'lab', label='HEALTH OFFICIALS', label_at='health')
    photo(w(82, 'cholera'), 'Vibrio_cholerae_01', bg='pixel', label='CHOLERA IN THE PANI PURI WATER', label_at='water')
    photo(ls(83), 'Lalitpur_Durbar', bg='blur', top='LALITPUR, NEPAL', top_at='lalitpur', rot=1.2)
    cut(w(83, 'banned'), 'cut_pani', h=560, stamp='BANNED', stamp_at=0.2, stamp_xy=(W / 2 + 320, H / 2 - 60), stamp_size=130)
    photo(ls(84), 'A_vendor_selling_paani', bg='blur', label='VENDORS WERE FURIOUS', label_at='furious')
    big(w(84, 'blanket'), [('A BLANKET BAN?', WHITE, 140, 'blanket'), ('NO SENSE.', YEL, 190, 'sense')], bg='navy')
    V(w(84, 'water'), 'water', label='REGULATE THE WATER', label_at='regulated')
    M(ls(85), SIN, states=['Karnataka'], hl_at=0.2, title='2024 · KARNATAKA')
    V(w(85, 'food'), 'lab', label='FOOD SAFETY OFFICIALS', label_at='safety')
    stat(w(85, 'two'), [('260', 'PANI PURI\nSAMPLES TESTED', YEL, 'two')], size=260, xshift=120)
    stat(ls(86), [('41', 'UNSAFE', RED, 'forty')], size=300, xshift=140)
    V(w(86, 'artificial'), 'dye', label='CANCER-CAUSING AGENTS', label_at='cancer')
    lst(ls(87), title='ARTIFICIAL DYES', items=[('SUNSET YELLOW', 'sunset'), ('TARTRAZINE', 'tartrazine'), ('BRILLIANT BLUE', 'brilliant')])
    photo(ls(88), 'Golgappa_for_pani_puri', bg='blur', note='not colorful\nenough?', note_at='colorful', note_xy=(W * 0.77, H * 0.22, -7))
    V(ls(89), 'dye', 'candy')
    teaser(w(89, 'dye'), sil=CUTP('candy'))

    # ------------------------------------------------------------ #5 COTTON CANDY
    item(ls(90), 5, 'PINK', 'COTTON CANDY', '2024')
    V(w(91, 'whipped'), 'candy', 'fair', label='SPUN SUGAR', label_at=0.1)
    photo(w(91, 'sold'), 'Cotton_Candy_Seller_01', bg='blur', label='BEACHES · FAIRS · SCHOOL GATES', label_at='beaches')
    cut(ls(92), 'cut_candy', h=640, note='what could\ngo wrong?', note_at='wrong', note_xy=(W * 0.77, H * 0.22, -7))
    photo(ls(93), 'Pondicherry_Puducherry_India', bg='blur', top='FEBRUARY 2024', top_at='february', label='PUDUCHERRY', label_at=0.6)
    V(w(93, 'officers'), 'lab', label='FOOD SAFETY TESTS', label_at='tested')
    photo(w(93, 'pink'), 'Bombay_Mitayi_01', bg='pixel', label='BRIGHT PINK', label_at='pink', rot=-1.4)
    big(ls(94), [('THEY FOUND', WHITE, 110), ('RHODAMINE B', RED, 210, 'rhodamine')], bg='dark')
    photo(ls(95), 'Rhodamine_B_powder', bg='pixel', label='AN INDUSTRIAL DYE', label_at='industrial')
    toon(w(95, 'used'), 'dye', mode='uses', items=[('TEXTILES', 'textiles'), ('PAPER', 'paper'), ('LEATHER', 'leather')])
    cut(ls(96), 'cut_candy', h=640, stamp='NOT ALLOWED IN FOOD', stamp_at='allowed', stamp_size=84, stamp_xy=(W / 2, H / 2 + 260))
    big(w(96, 'eating'), [('EATING IT OVER TIME', WHITE, 100, 'eating'), ('COULD CAUSE', WHITE, 100, 'could'), ('CANCER', RED, 250, 'cancer')], bg='maroon')
    cut(ls(97), 'cut_candy', h=600, label='PUDUCHERRY', label_at=0.1, label_xy=(W / 2, 140), stamp='BANNED', stamp_at='banned', stamp_xy=(W / 2 + 320, H / 2 - 60), stamp_size=130)
    M(w(97, 'february'), SIN, states=['Tamil Nadu', 'Puducherry'], hl_at='tamil', title='FEB 17 · TAMIL NADU BANS IT TOO')
    V(ls(98), 'lab', label='KARNATAKA TESTS', label_at='karnataka')
    stat(ls(99), [('25', 'COTTON CANDY\nSAMPLES', WHITE, 'twenty'), ('15', 'UNSAFE', RED, 'fifteen')], size=220, xshift=0)
    V(w(99, 'unsafe'), 'dye', label='UNSAFE ARTIFICIAL COLORS', label_at='artificial')
    V(ls(100), 'candy', label='NOT JUST CANDY', label_at='candy')
    photo(w(100, 'gobi'), 'Street_food_Gobi_Manchurian', bg='blur', label='GOBI MANCHURIAN', label_at=0.15)
    photo(w(100, 'bright'), 'c_Dry_Gobi_Manchurians', bg='pixel', note='bright red', note_at='red', note_xy=(W * 0.77, H * 0.22, -7))
    stat(ls(101), [('100+', 'SAMPLES\nFAILED', RED, 'hundred')], size=280, xshift=120)
    big(ls(102), [('MARCH 11, 2024', YEL, 170, 'march'), ('KARNATAKA', WHITE, 150, 'karnataka')], bg='navy')
    cut(w(102, 'banned'), 'cut_candy', h=600, label='RHODAMINE B', label_at='rhodamine', label_xy=(W / 2, 140), stamp='BANNED', stamp_at='rhodamine+0.3', stamp_xy=(W / 2 + 320, H / 2 - 60), stamp_size=130)
    photo(w(102, 'and'), 'Delicious_Gobi_Manchurian', bg='blur', stamp='NO ARTIFICIAL COLORS', stamp_at='artificial', stamp_size=90)
    big(ls(103), [('OFFENDERS COULD FACE', WHITE, 90), ('7 YEARS', RED, 260, 'seven'), ('IN PRISON', WHITE, 130, 'prison')], bg='dark')
    toon(ls(104), 'dye', mode='compare', pink_at='way')
    cut(ls(105), 'cut_candy', h=640, note='glowing pink?\nwalk away.', note_at='walk', note_xy=(W * 0.76, H * 0.24, -7))
    V(ls(106), 'dye')
    teaser(ls(107), sil=CUTP('skewer'))

    # ------------------------------------------------------------ #6 FAKE LAMB
    item(ls(108), 6, 'FAKE', 'LAMB SKEWERS', 'CHINA · 2013')
    V(w(109, 'coals'), 'grill', label='GRILLED OVER COALS', label_at='coals')
    photo(w(109, 'sold'), 'Jumbo_kebab_at_Xinjiang', bg='blur', label='SOLD ALL OVER CHINA', label_at='china')
    V(ls(110), 'police', label='MAY 2013', label_at='may')
    big(w(110, 'ministry'), [("CHINA'S MINISTRY OF", WHITE, 90), ('PUBLIC SECURITY', YEL, 150, 'public')], bg='navy')
    V(w(110, 'revealed'), 'grill', 'meat', label='WHAT WAS IT REALLY?', label_at='really')
    M(ls(111), WUX, states=['Jiangsu'], hl_at='wuxi', pins=[(120.30, 31.57, 'WUXI', 'wuxi')], title='WUXI, JIANGSU')
    toon(w(111, 'buying'), 'meat', animals=[('FOX', 'fox'), ('MINK', 'mink'), ('RAT', 'rat')], add_at=99, roll_at=99)
    toon(w(112, 'gelatin'), 'meat', animals=[('FOX', 0.0), ('MINK', 0.0), ('RAT', 0.0)], add_at=0.15, roll_at='until')
    V(w(112, 'rolled'), 'meat', label='"ROLLED MUTTON"', label_at='mutton')
    V(ls(113), 'market', 'china', 'street', label='SHANGHAI + JIANGSU', label_at='shanghai')
    stat(ls(114), [('10 MILLION+', 'YUAN', YEL, 'ten')], size=200, xshift=60)
    V(ls(115), 'police', stamp='63 ARRESTED', stamp_at='arrested', stamp_size=110)
    V(ls(116), 'police', label='A MASSIVE CRACKDOWN', label_at='massive')
    stat(ls(117), [('904', 'PEOPLE\nARRESTED', RED, 'nine')], size=280, xshift=120)
    stat(w(117, 'more'), [('20,000+', 'TONS OF FAKE OR\nSUBSTANDARD MEAT', YEL, 'twenty')], size=200, xshift=60)
    V(w(117, 'substandard'), 'meat', 'frozen', label='SEIZED', label_at='seized')
    big(ls(118), [('2015', YEL, 230, '2015'), ('EVEN WORSE', RED, 160, 'worse')], bg='dark')
    V(ls(119), 'warehouse', label='CHINESE CUSTOMS', label_at='customs')
    stat(w(119, 'one'), [('100,000+', 'TONS OF SMUGGLED\nFROZEN MEAT', RED, 'one')], size=200, xshift=40)
    V(ls(120), 'meat', 'frozen', label='CHICKEN WINGS · BEEF · PORK', label_at='chicken')
    toon(ls(121), 'freezer', y_at='dated')
    V(ls(122), 'eating', label='OLDER THAN THE PEOPLE EATING IT', label_at='older')
    big(ls(123), [('THE PRESS CALLED IT', WHITE, 100), ('"ZOMBIE MEAT"', RED, 210, 'zombie')], bg='dark')
    V(ls(124), 'market', 'china', label='AFTER THE SCANDALS', label_at='scandals')
    cut(w(124, 'stopped'), 'cut_skewer', h=600, stamp='NO MORE MUTTON', stamp_at='mutton', stamp_size=100, stamp_xy=(W / 2, H / 2 + 240))
    V(ls(125), 'frozen', 'meat')
    teaser(ls(126), sil=CUTP('sannakji'))

    # ------------------------------------------------------------ #7 SANNAKJI
    item(ls(127), 7, 'SANNAKJI', 'LIVE OCTOPUS', 'SOUTH KOREA')
    photo(w(128, 'chopped'), 'San_nakji_32013691345', bg='blur', label='CHOPPED SECONDS BEFORE SERVING', label_at='seconds')
    photo(w(128, 'tentacles'), 'Korean_cuisine_Sannakji', bg='pixel', note='still\nwriggling', note_at='wriggling', note_xy=(W * 0.77, H * 0.22, -7))
    V(ls(129), 'fish', label='SEAFOOD MARKETS', label_at='seafood')
    V(w(129, 'across'), 'korea', label='ACROSS SOUTH KOREA', label_at='korea')
    photo(ls(130), 'San_nakji_31896887571', bg='blur', label='ALREADY DEAD', label_at='dead', rot=1.3)
    photo(w(130, 'nerves'), 'Sliced_Raw_Octopus', bg='pixel', note='just the\nnerves', note_at='nerves', note_xy=(W * 0.77, H * 0.22, -7))
    big(ls(131), [("HERE'S THE", WHITE, 110), ('PROBLEM', RED, 230, 'problem')], bg='dark')
    photo(ls(132), 'c_Sannakji_jpg', bg='pixel', label='WORKING SUCTION CUPS', label_at='suction')
    toon(ls(133), 'throat', food='octopus', stuck_at='stick', stuck_label='STUCK IN THE THROAT')
    V(ls(134), 'ambulance', 'korea', label='SEOUL FIRE DATA', label_at='seoul')
    stat(w(134, 'three'), [('3+', 'DEATHS\n2007–2012', RED, 'three')], size=300, xshift=140)
    V(w(134, 'between'), 'korea', 'cityg')
    M(ls(135), KGJ, states=['Gwangju'], hl_at='gwangju', pins=[(126.85, 35.16, 'GWANGJU', 'gwangju')], title='OCTOBER 2023')
    toon(w(135, 'man'), 'throat', food='octopus', stuck_at='choked', label='82 YEARS OLD', label_at=0.1)
    V(w(135, 'cardiac'), 'hospital', 'doctor', label='CARDIAC ARREST', label_at='cardiac')
    V(ls(136), 'news', label='EVEN STRANGER', label_at='stranger')
    V(ls(137), 'cityg', 'korea', grade='cold', label='APRIL 2010', label_at='april')
    M(w(137, 'died'), INC, states=['Incheon'], hl_at='incheon', pins=[(126.70, 37.46, 'INCHEON', 'incheon')], title='A MOTEL ROOM · INCHEON')
    big(ls(138), [('HER BOYFRIEND SAID:', WHITE, 100), ('SHE CHOKED', YEL, 170, 'choked'), ('ON LIVE OCTOPUS', WHITE, 120, 'octopus')], bg='dark')
    V(ls(139), 'police', label='AT FIRST.', label_at='first')
    V(ls(140), 'police', 'news', label='HER FAMILY FOUND OUT', label_at='family')
    V(w(140, 'collected'), 'money', label='LIFE INSURANCE', label_at='insurance')
    stat(w(140, 'around'), [('~$180,000', 'INSURANCE\nPAYOUT', YEL, 'one')], size=170, xshift=40)
    V(ls(141), 'court', 'police', stamp='CHARGED: MURDER', stamp_at='murder', stamp_size=100)
    case(w(141, '2012'), title='2012 VERDICT', fields=[('CHARGE', 'MURDER', 0.1), ('SENTENCE', 'LIFE IN PRISON', 'life')], stamp='GUILTY', stamp_at='prison+0.3')
    V(ls(142), 'court', stamp='OVERTURNED', stamp_at='overturned', stamp_size=120)
    if HAS('Supreme_Court_of_Korea_2020'):
        photo(ls(143), 'Supreme_Court_of_Korea_2020', bg='blur', top='2013', top_at='2013', label="SOUTH KOREA'S SUPREME COURT", label_at='supreme')
    else:
        V(ls(143), 'court', top='2013', top_at='2013', label="SOUTH KOREA'S SUPREME COURT", label_at='supreme')
    big(w(143, 'upheld'), [('ACQUITTAL', YEL, 210, 'acquittal'), ('UPHELD.', WHITE, 160, 0.1)], bg='navy')
    V(ls(144), 'police', label='NOT ENOUGH EVIDENCE', label_at='evidence')
    big(ls(145), [('WAS IT THE OCTOPUS?', WHITE, 120, 'octopus'), ('NOBODY KNOWS.', RED, 180, 'nobody')], bg='dark')
    photo(ls(146), 'San_nakji_32013691345', bg='pixel', zoomto=(0.5, 0.5, 1.7, 0.1), note='it fights back', note_at='fights', note_xy=(W * 0.76, H * 0.22, -7))
    V(ls(147), 'rice', 'japan', label='SOFT. SWEET.', label_at='sweet')
    teaser(w(147, 'kills'), sil=CUTP('mochi'))

    # ------------------------------------------------------------ #8 MOCHI
    item(ls(148), 8, 'MOCHI', 'RICE CAKES', 'JAPAN')
    photo(w(149, 'pounded'), 'Mochi_pounding_ceremony', bg='blur', label='POUNDED STICKY RICE', label_at='pounded')
    V(ls(150), 'japan', label='STREET STALLS + FESTIVALS', label_at='stalls')
    photo(w(150, 'grilled'), 'Daifuku_001', bg='blur', label='STUFFED WITH SWEET BEAN PASTE', label_at='stuffed', rot=-1.2)
    photo(ls(151), FA('Kagami_mochi_Japanese_New_Year', 'Mochi_pounding_at'), bg='blur', label='A NEW YEAR TRADITION', label_at='new')
    V(ls(152), 'rice', label='INCREDIBLY STICKY', label_at='sticky')
    photo(w(152, 'and'), 'Hand_pounded_Mochi', bg='pixel', label='INCREDIBLY ELASTIC', label_at='elastic')
    toon(ls(153), 'throat', food='mochi', stuck_at='lodge', stuck_label='LIKE A PLUG')
    V(ls(154), 'elderly', label='OLDER PEOPLE', label_at='older')
    lst(w(154, 'who'), title='WHY OLDER PEOPLE?', items=[('LESS SALIVA', 'saliva'), ('A WEAKER SWALLOW', 'weaker')])
    V(ls(155), 'news', label='EVERY JANUARY', label_at='january')
    V(w(155, 'news'), 'japan', label='THE SAME STORY', label_at='same')
    big(ls(156), [('2015', YEL, 220, '2015'), ('FIRST DAYS OF THE YEAR', WHITE, 90, 'first')], bg='navy')
    stat(w(156, 'nine'), [('9', 'DEATHS\nACROSS JAPAN', RED, 'nine')], size=320, xshift=140)
    photo(w(156, 'choking'), 'Mochi_002', bg='pixel', label='CHOKING ON MOCHI', label_at=0.1)
    big(ls(157), [('2001', YEL, 190, '2001'), ('6 ELDERLY PEOPLE', RED, 170, 'six')], bg='dark')
    V(w(157, 'tokyo'), 'japan', label='TOKYO ALONE', label_at='tokyo')
    photo(ls(158), 'Tokyo_Fire_Department_Building', bg='blur', label='TOKYO FIRE DEPARTMENT', label_at='tokyo')
    big(w(158, 'between'), [('2020 – 2024', YEL, 200, '2020')], bg='navy')
    stat(w(158, 'three'), [('338', 'PEOPLE IN TOKYO', RED, 'three')], size=300, xshift=140)
    photo(w(158, 'rushed'), 'SUPER_AMBULANCE_Rear', bg='blur', label='RUSHED TO HOSPITAL', label_at='hospital')
    toon(w(158, 'choking'), 'throat', food='mochi', label='MOCHI + SIMILAR FOODS', label_at='similar', stuck_at=0.6)
    stat(ls(159), [('90%+', 'AGED 65\nOR OLDER', YEL, 'ninety')], size=270, xshift=120)
    big(ls(160), [('AT LEAST', WHITE, 90), ('33', RED, 300, 'thirty'), ('DEATHS', WHITE, 140, 'deaths')], bg='maroon')
    V(ls(161), 'japan', 'news', label='THE SAME ADVICE', label_at='advice')
    lst(w(161, 'cut'), title='EVERY YEAR', items=[('CUT IT INTO SMALL PIECES', 'cut'), ('NEVER EAT IT ALONE', 'never')])
    V(ls(162), 'news', label='JANUARY 2026', label_at='january')
    big(ls(163), [('FIRST 3 DAYS', YEL, 180, 'three'), ('OF 2026', WHITE, 130, 'year')], bg='navy')
    stat(w(163, 'seven'), [('7', 'ELDERLY PEOPLE\nHOSPITALIZED', RED, 'seven')], size=320, xshift=140)
    V(w(163, 'after'), 'elderly', 'hospital')
    V(ls(164), 'elderly', grade='bw', label='A WOMAN IN HER 80s', label_at='eighties')
    teaser(ls(165), sil=CUTP('momo'))

    # ------------------------------------------------------------ #9 MOMOS
    item(ls(166), 9, 'STREET', 'MOMOS', 'INDIA')
    photo(w(167, 'dumplings'), 'Steamed_Momos_KOLKATA', bg='blur', label='STEAMED DUMPLINGS', label_at=0.1)
    photo(w(167, 'tibet'), 'Nepali_Veg_Momo', bg='pixel', label='FROM TIBET + NEPAL', label_at='tibet', rot=1.3)
    photo(w(167, 'now'), 'Kabiraji_momo_Jeet_momo_stall', bg='blur', label='EVERY STREET CORNER', label_at='street')
    photo(ls(168), 'Chicken_Momo_with_Sauce', bg='pixel', note='fiery red\nchutney', note_at='chutney', note_xy=(W * 0.77, H * 0.22, -7))
    photo(ls(169), 'All_India_Institute_of_Medical_Science_New_Delhi', bg='blur', top='2022', top_at='2022', label='AIIMS · NEW DELHI', label_at='aiims')
    case(w(169, 'published'), title='CASE REPORT · 2022', fields=[('FROM', 'AIIMS, NEW DELHI', 0.1), ('JOURNAL', 'FORENSIC IMAGING', 'forensic')])
    V(ls(170), 'eating', label='A MAN IN HIS 50s', label_at='fifties')
    M(w(170, 'eating'), DEL, states=['Delhi'], hl_at='delhi', pins=[(77.2, 28.53, 'SOUTH DELHI', 'south')], title='NEW DELHI')
    big(ls(171), [('BROUGHT TO AIIMS', WHITE, 110), ('DEAD.', RED, 260, 'dead')], bg='dark')
    V(ls(172), 'doctor', label='CT SCAN', label_at='ct')
    toon(w(172, 'single'), 'throat', food='momo', stuck_at='long', stuck_label='STUCK', label='~5 CM LONG', label_at='five')
    V(w(172, 'entrance'), 'doctor', label='AT THE ENTRANCE TO HIS WINDPIPE', label_at='entrance')
    V(ls(173), 'doctor', 'hospital', label='DOCTORS WARNED', label_at='warned')
    lst(w(173, 'smooth'), title='MOMOS ARE...', items=[('SMOOTH', 'smooth'), ('SLIPPERY', 'slippery'), ('SOFT', 'soft')])
    photo(w(173, 'perfect'), 'Vegetable_Momos_Yak_Yeti', bg='blur', note='slides down\nbefore you chew', note_at='slide', note_xy=(W * 0.76, H * 0.22, -7))
    big(ls(174), [('THEIR ADVICE:', WHITE, 110), ('SWALLOW WITH CARE', YEL, 140, 'swallow')], bg='navy')
    V(ls(175), 'street', 'dumpling')
    V(ls(176), 'cityg', 'india', label='OCTOBER 2024', label_at='october')
    M(w(176, 'banjara'), HYD, states=['Telangana'], hl_at='hyderabad', pins=[(78.44, 17.42, 'BANJARA HILLS', 'banjara')], title='OCTOBER 2024 · HYDERABAD')
    V(w(176, 'dozens'), 'sick', label='DOZENS FELL SICK', label_at='sick')
    photo(w(176, 'momos'), 'Crispy_street_style_fried', bg='blur', label='FROM ROADSIDE STALLS', label_at='roadside')
    big(ls(177), [('RESHMA BEGUM, 31', WHITE, 120, 'reshma'), ('DIED', RED, 260, 'died')], bg='dark')
    stat(ls(178), [('20+', 'IN HOSPITAL', YEL, 'twenty')], size=300, xshift=140)
    V(ls(179), 'police', stamp='SEALED', stamp_at='sealed', stamp_size=120)
    V(w(179, 'police'), 'police', label='6 ARRESTED', label_at='six')
    V(ls(180), 'street', 'dumpling', label='RAIDS ACROSS THE CITY', label_at='raided')
    V(ls(181), 'sick')
    big(ls(182), [('1991', YEL, 220, '1991'), ('AN EPIDEMIC', RED, 170, 'epidemic')], bg='dark')
    teaser(w(182, 'across'), sil=CUTP('ceviche'))

    # ------------------------------------------------------------ #10 CEVICHE
    item(ls(183), 10, 'STREET', 'CEVICHE', 'PERU · 1991')
    V(w(184, 'cured'), 'lime', 'fish', label='CURED IN LIME JUICE', label_at='lime')
    photo(w(184, 'peru'), 'Ceviche_del_Per', bg='blur', label="PERU'S NATIONAL DISH", label_at='national')
    photo(ls(185), 'Ceviche_de_pescado_La_Punta', bg='pixel', top='1991', top_at='1991', rot=1.3)
    V(w(185, 'from'), 'street', label='RESTAURANTS → STREET CARTS', label_at='street')
    M(ls(186), PERU, hl=['PER'], hl_at='peru', pins=[(-77.03, -12.05, 'THE COAST', 'coast')], title='JANUARY 1991 · PERU')
    big(ls(187), [('FIRST TIME', YEL, 180, 'first'), ('THIS CENTURY', WHITE, 130, 'century')], bg='dark')
    photo(w(187, 'epidemic'), 'Vibrio_cholerae_01', bg='pixel', label='EPIDEMIC CHOLERA', label_at='cholera')
    M(ls(188), PERU, hl=['PER'], hl_at=0.1, title='IT SPREAD FAST', pins=[(-80.63, -5.19, 'PIURA', 0.2), (-79.03, -8.11, 'TRUJILLO', 0.6), (-77.03, -12.05, 'LIMA', 1.0)])
    V(ls(189), 'sick', label='SEVERE DIARRHEA', label_at='diarrhea')
    toon(w(189, 'person'), 'dehyd', hours=12, d_at='dehydration')
    V(ls(190), 'news', label='HEALTH WARNING', label_at='warned')
    photo(w(190, 'stop'), 'Ceviche_Mixto', bg='blur', stamp='STOP EATING RAW FISH', stamp_at='raw', stamp_size=84)
    V(ls(191), 'fishing', label="PERU'S FISHING INDUSTRY", label_at='fishing')
    photo(ls(192), 'Alberto_Fujimori_en_1991', bg='blur', label='PRESIDENT ALBERTO FUJIMORI', label_at='alberto')
    toon(w(192, 'eating'), 'tvdish', safe_at='safe')
    V(ls(193), 'lime', 'fish', label='ACCORDING TO SOME REPORTS', label_at='reports')
    toon(w(193, 'minister'), 'tvdish', label='FISHERIES MINISTER', label_at=0.1, safe_at='same')
    V(w(193, 'ended'), 'hospital', label='IN HOSPITAL', label_at='hospital')
    big(ls(194), [('OFFICIALLY?', WHITE, 130), ('LARYNGITIS.', YEL, 200, 'laryngitis')], bg='dark')
    V(ls(195), 'lab', label='CDC INVESTIGATORS', label_at='cdc')
    M(w(195, 'outbreak'), PIU, states=['Piura'], hl_at='piura', pins=[(-80.63, -5.19, 'PIURA', 'piura')], title='PIURA, PERU')
    head(w(195, 'they'), 'THE JOURNAL OF INFECTIOUS DISEASES', '1992', 'Cholera in Piura, Peru: A Modern Urban Epidemic',
         size=60, head_color='#1F3A6B', credit='Source: Ries et al., J Infect Dis 1992')
    V(ls(196), 'street', 'water', label='STRONGLY LINKED', label_at='strongly')
    lst(w(196, 'drinks'), title='LINKED TO', items=[('STREET-VENDOR DRINKS', 'drinks'), ('STREET-VENDOR FOOD', 'food')])
    V(ls(197), 'frozen', 'water', label='EVEN THE ICE', label_at='ice')
    V(w(197, 'city'), 'water', label='NOT PROPERLY CHLORINATED', label_at='chlorinated')
    big(ls(198), [('1991 ALONE', YEL, 190, '1991')], bg='navy')
    stat(w(198, 'more'), [('300,000+', 'SUSPECTED\nCHOLERA CASES', RED, 'three')], size=200, xshift=40)
    stat(ls(199), [('~3,000', 'DEATHS', RED, 'three')], size=260, xshift=100)
    big(ls(200), [('DEATH RATE', WHITE, 120, 'death'), ('UNDER 1%', YEL, 230, 'under')], bg='navy')
    V(w(200, 'because'), 'doctor', 'hospital', label='A SIMPLE WEAPON', label_at='simple')
    lst(w(200, 'clean'), title='REHYDRATION', items=[('CLEAN WATER', 'clean'), ('SALT', 'salt'), ('SUGAR', 'sugar')])
    V(w(200, 'rehydrate'), 'hospital', 'doctor', label='REHYDRATE PATIENTS FAST', label_at='rehydrate')
    V(ls(201), 'crowd', 'cityg', label='OVER THE NEXT FEW YEARS', label_at='years')
    M(w(201, 'epidemic'), LATAM, src='c110', hl=LATAM_HL, hl_at='spread', title='ACROSS LATIN AMERICA')
    stat(w(201, 'sickened'), [('~1,000,000', 'PEOPLE\nSICKENED', RED, 'million')], size=180, xshift=40)
    V(ls(202), 'sick')
    teaser(ls(203), sil=CUTP('koipla'), kicker='LAST ONE')

    # ------------------------------------------------------------ #11 KOI PLA
    item(ls(204), 11, 'KOI PLA', 'RAW FISH', 'THAILAND')
    photo(w(205, 'freshwater'), 'c_Koi_pla_jpg', bg='blur', label='RAW FRESHWATER FISH', label_at=0.1)
    V(w(205, 'mixed'), 'lime', 'spice', label='LIME · CHILI · HERBS', label_at='lime')
    M(ls(206), ISANV, states=ISAN, hl_at='isan', title='ISAN · NORTHEAST THAILAND')
    photo(w(206, 'sold'), 'A_traditional_family_breakfast_in_the_Isan', bg='blur', label='MARKETS + VILLAGE FEASTS', label_at='village')
    V(ls(207), 'fish', grade='red', label='IT CAN HIDE A PARASITE', label_at='parasite')
    photo(ls(208), 'Opisthorchis_viverrini_2', bg='pixel', label='THE LIVER FLUKE', label_at='liver')
    V(ls(209), 'fish', label='INFECTED RAW FISH', label_at='infected')
    toon(w(209, 'worms'), 'fluke', mode='cycle', w_at=0.1)
    photo(w(209, 'and'), 'Opisthorchis_viverrini_3', bg='pixel', label='IT CAN LIVE THERE FOR YEARS', label_at='years')
    toon(ls(210), 'fluke', mode='duct', y_at=0.1, i_at='inflammation', c_at='cancer')
    big(ls(211), [('BILE DUCT', WHITE, 150), ('CANCER', RED, 250, 'cancer')], bg='maroon')
    stat(ls(212), [('~6 MILLION', 'INFECTED IN\nTHAILAND', YEL, 'six')], size=200, xshift=40)
    V(w(212, 'infected'), 'thai', 'village')
    M(ls(213), ISANV, states=ISAN, hl_at='northeast', title='NORTHEAST THAILAND')
    big(w(213, 'highest'), [('HIGHEST RATE', RED, 170, 'highest'), ('IN THE WORLD', WHITE, 140, 'world')], bg='dark')
    big(ls(214), [('UP TO', WHITE, 100), ('20,000', RED, 250, 'twenty'), ('DEATHS', WHITE, 120, 'thais')], bg='maroon')
    V(w(214, 'every'), 'thai', label='EVERY YEAR', label_at='every')
    V(ls(215), 'thai', label='SOME VILLAGES', label_at='villages')
    stat(w(215, 'up'), [('80%', 'INFECTED', RED, 'eighty')], size=320, xshift=140)
    V(ls(216), 'doctor', label='ONE OF THE DOCTORS', label_at='doctors')
    case(w(216, 'narong'), title='THE DOCTOR', fields=[('NAME', 'DR. NARONG KHUNTIKEO', 0.1), ('JOB', 'LIVER SURGEON', 'liver'), ('CITY', 'KHON KAEN', 'khon')])
    big(ls(217), [('IT KILLED', WHITE, 120), ('BOTH OF HIS PARENTS', RED, 150, 'both')], bg='dark')
    V(ls(218), 'school', 'lab', label='MEDICAL SCHOOL', label_at='medical')
    photo(w(218, 'food'), 'Lap_mu_isan', bg='blur', label='THE FOOD THEY ATE FOR LUNCH', label_at='lunch')
    V(ls(219), 'doctor', 'hospital', label='A HUGE SCREENING PROGRAM', label_at='screening')
    V(w(219, 'find'), 'doctor', label='FIND IT EARLY', label_at='early')
    V(w(219, 'convince'), 'thai', 'eating', label='CHANGE WHAT THEY EAT', label_at='change')
    big(ls(220), [('THE SOLUTION:', WHITE, 110), ('COOK THE FISH.', YEL, 180, 'cook')], bg='navy')
    V(ls(221), 'school', 'kids', label='SCHOOLS TEACH KIDS', label_at='schools')
    toon(w(221, 'cartoons'), 'fluke', mode='cycle', w_at=0.3)
    V(w(221, 'fry'), 'frying', 'fish', label='FRY THE FISH INSTEAD', label_at='fry')
    photo(ls(222), 'Thai_fisherman', bg='blur', label='GENERATIONS OLD', label_at='generations', note='people\nlove it', note_at='love', note_xy=(W * 0.77, H * 0.22, -7))
    V(ls(223), 'thai', 'village', label='ONE VILLAGER TOLD REPORTERS', label_at='villager')
    big(w(223, 'they'), [('WILL THEY QUIT IT?', WHITE, 120, 'quit'), ('NOT EASILY.', YEL, 210, 'easily')], bg='dark')

    # ------------------------------------------------------------ OUTRO
    big(ls(224), [('STOP EATING', WHITE, 130), ('STREET FOOD?', YEL, 170, 'street'), ('NO.', RED, 230, 'no')], bg='dark')
    V(ls(225), 'street', label='BILLIONS EVERY DAY', label_at='billions')
    V(w(225, 'most'), 'eating', 'street', label='COMPLETELY FINE', label_at='fine')
    V(ls(226), 'street', 'grill')
    V(ls(227), 'drain', 'water', label='DIRTY WATER', label_at='dirty')
    lst(w(227, 'spoiled'), title='THE REAL PROBLEM', items=[('SPOILED MEAT', 'spoiled'), ('FAKE INGREDIENTS', 'fake'), ('CUTTING CORNERS', 'cutting')], size=70)
    V(w(227, 'cutting'), 'money', label='TO SAVE A LITTLE MONEY', label_at='save')
    V(ls(228), 'street', label='ALMOST EVERY RULE', label_at='rule')
    sh(w(228, 'from'), 'photos', items=[dict(img=CUTP('shawarma'), label='RAW-EGG BANS', label_at='raw', at=0.1), dict(img=CUTP('candy'), label='DYE BANS', label_at='dye', at='dye-0.4')],
       bg='gridglow', maxh=520, title='TODAY')
    big(w(228, 'written'), [('WRITTEN AFTER', WHITE, 140, 'written'), ('SOMEONE GOT HURT.', RED, 160, 'hurt')], bg='dark')
    V(ls(229), 'street', label='NEXT TIME YOU\'RE AT A STALL', label_at='stall')
    lst(w(229, 'look'), title='NEXT TIME', items=[('LOOK AT THE WATER', 'water'), ('LOOK AT THE OIL', 'oil'), ('LOOK AT THE COLOR', 'color')])
    cut(ls(230), 'cut_mochi', h=560, note='and chew!', note_at='chew', note_xy=(W * 0.76, H * 0.24, -7))
    V(ls(231), 'street', 'grill')
    sh(w(231, 'make'), 'outro', sub_at='subscribe', tags=TAGS, credit='Music: Kevin MacLeod (incompetech.com), CC BY 4.0')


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
        lim = 4.6 if s['type'] in ('title', 'thumb', 'outro') else 3.6
        if d > lim: flag = '  <<< LONG'
        if d < 0.9: flag = '  <<< SHORT'
        if flag: bad += 1
        lab = s.get('clip') or os.path.basename(str(s.get('img', ''))) or s.get('l2', '') or s.get('title', '') or str(s.get('rows', ''))[:30]
        print(f"{s['start']:7.2f} {d:5.2f} {s['type']:14s} {str(lab)[:44]}{flag}")
    print(len(shots), 'shots; avg', round(T.TOTAL / len(shots), 2), 'flagged', bad)
