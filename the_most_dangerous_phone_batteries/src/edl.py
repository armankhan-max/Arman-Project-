"""shot list for 'The Most Dangerous Phone Batteries Ever Made'"""
import json, os, re, glob
import timing as T
import scenes
from core import S, W, H, RED, YEL, WHITE, INK, GREEN, CREAM

A = f'{S}/assets'
NASA = f'{A}/nasa/battlab.mp4'
NASA_CR = 'Footage: NASA Johnson Space Center (public domain)'

# ------------------------------------------------------------------ asset helpers + credits
_CIDX = json.load(open(f'{A}/commons/html_index.json')) if os.path.exists(f'{A}/commons/html_index.json') else {}
_CCR = {}
for _t, _v in _CIDX.items():
    if _t.startswith('_') or not isinstance(_v, dict) or not _v.get('url'): continue
    _v['file'] = 'c_' + re.sub(r'[^A-Za-z0-9]+', '_', _t)[:60] + '.' + _v['url'].rsplit('/', 1)[1].rsplit('.', 1)[1].lower()
    lics = [l for l in _v.get('all', []) if l] or [_v.get('license', '')]
    pref = next((l for l in lics if l.startswith('CC') or 'ublic' in l), lics[0])
    _CCR[_v['file']] = (_v.get('artist') or '', pref)

_SEARCH = ['commons', 'cpsc', 'cut', 'img']

def F(sub):
    hits = []
    for d in _SEARCH:
        if not os.path.isdir(f'{A}/{d}'): continue
        for f in sorted(os.listdir(f'{A}/{d}')):
            if sub in f and f.lower().endswith(('.jpg', '.jpeg', '.png')) and os.path.getsize(f'{A}/{d}/{f}') > 10000:
                hits.append(f'{A}/{d}/{f}')
    if not hits:
        if os.environ.get('EDL_LENIENT'): return f'{A}/commons/MISSING_{sub}.jpg'
        raise KeyError(f'asset not found: {sub}')
    return hits[0]

CUT_CR = {
    'note7': 'Image: U.S. Consumer Product Safety Commission',
    'anker': 'Image: U.S. Consumer Product Safety Commission',
    'kyocera': 'Image: U.S. Consumer Product Safety Commission',
}

def CR(path):
    b = os.path.basename(path)
    d = os.path.basename(os.path.dirname(path))
    if d == 'commons':
        art, lic = _CCR.get(b, ('', ''))
        art = re.sub(r'\s+', ' ', art).strip()
        art = re.sub(r' from .*$', '', art)
        if len(art) > 34: art = art[:34].rsplit(' ', 1)[0]
        if lic.lower() in ('public domain', 'pd') or 'ublic domain' in lic:
            return f'Image: {art + " / " if art else ""}Wikimedia Commons (public domain)'
        if lic == 'CC0':
            return f'Image: {art + " / " if art else ""}Wikimedia Commons (CC0)'
        return f'Photo: {art} / Wikimedia Commons, {lic}'
    if d == 'cpsc': return 'Image: U.S. Consumer Product Safety Commission'
    if d == 'cut':
        for k, v in CUT_CR.items():
            if b.startswith(k): return v
        src = CUT_SRC.get(b.rsplit('.', 1)[0])
        if src:
            try: return CR(F(src))
            except KeyError: return None
    return None

CUT_SRC = {'bl5c': 'Nokia_BL_5C_battery', 'pbank': 'Portable_power_bank', 'pixel6a': 'Pixel_6a_back', 'plane747': 'N583UP', 'a321': 'B_LPM', 'iphone6s': 'IPhone_6s_REAR', 'charger': 'Apple_5W'}

def mmss(s):
    m, x = s.split(':'); return int(m) * 60 + float(x)

# ------------------------------------------------------------------ anchors
CUT = -0.10

def ls(i, off=CUT): return T.line_start(i) + off
def w(i, key, occ=0, off=CUT): return T.word_time(i, key, occ) + off
def mid(i, frac=0.5): return T.line_start(i) + T.L[i]['dur'] * frac

SH = []
def sh(t, typ, **p):
    p['start'] = t; p['type'] = typ
    SH.append(p)
    return p

def vid(t, clip, ss=0.0, mv='in', **k):
    if str(clip) == NASA: k.setdefault('credit', NASA_CR)
    return sh(t, 'vid', clip=str(clip), ss=ss, mv=mv, **k)
def nasa(t, ss, mv='in', **k): return vid(t, NASA, ss, mv, **k)
def photo(t, key, **k):
    path = F(key) if not key.startswith('/') else key
    k.setdefault('credit', CR(path))
    return sh(t, 'photo', img=path, **k)
def have(key):
    try:
        F(key) if not key.startswith('cut:') else CUTP(key[4:])
        return not os.environ.get('EDL_NOFALLBACK_TEST')
    except KeyError:
        return False
def SIL(key):
    return CUTP(key) if os.path.exists(f'{A}/cut/{key}.png') else None

def CUTP(key):
    p = f'{A}/cut/{key}.png'
    if not os.path.exists(p):
        raise KeyError(p)
    return p
def cut(t, key, **k):
    path = CUTP(key)
    k.setdefault('credit', CR(path))
    return sh(t, 'cut', img=path, **k)
def big(t, rows, **k): return sh(t, 'big', rows=rows, **k)
def stat(t, items, **k): return sh(t, 'stat', items=items, **k)
def item(t, n, l1, l2, year=None): return sh(t, 'item', n=n, l1=l1, l2=l2, year=year)
def teaser(t, **k): return sh(t, 'teaser', **k)
def head(t, src, date, txt, **k):
    if 'img' in k and not k['img'].startswith('/'): k['img'] = F(k['img'])
    return sh(t, 'headline', src=src, date=date, text=txt, **k)
def doc(t, key, **k):
    path = F(key); k.setdefault('credit', CR(path))
    return sh(t, 'doc', img=path, **k)
def mp(t, **k): return sh(t, 'map', **k)
def toon(t, name, **k): return sh(t, 'toon_' + name, **k)

EMPH_WORDS = '''banned fire fires flight flights batteries battery lithium dangerous recalled recall burns burned billion million dollars
smoke smoking evacuated replacement replacements killed crashed killed blind oxygen cockpit separator short-circuits heat
counterfeit fake fbi electrocuted died voltage takeback slowed slower shutdowns apologized lawsuits mandatory overheating
explosions china banned confiscated certification destroyed overhead bin insulation twice furious subscribe pinched burrs
punchline indestructible matsushita panasonic advisory nokia samsung apple google anker romoss kyocera iphone'''.split()

TAGS = [('recalled', 300, 250, -8), ('banned', 210, 560, 6), ('on fire', 330, 820, -10), ('fake?', 1640, 330, 9), ('exploded', 1600, 760, -6), ('deadly?', 1700, 560, 4)]

# ================================================================== THE CUT LIST

# ================================================================== THE CUT LIST
def plan():
    SH.clear()
    # ------------------------------------------------------------ COLD OPEN
    vid(0.0, 3758, ss=2.0, mv='in', grade='warm')
    cut(w(0, 'airlines', off=-0.3), 'note7_front', h=660, label='BANNED FROM EVERY FLIGHT', label_at='banned', label_xy=(W / 2, 140), cap=True)
    photo(ls(1), 'N583UP', bg='blur', label='80,000+ BATTERIES ON BOARD', label_at='batteries', rot=-1.2)
    toon(w(1, 'batteries'), 'plane', mode='cargo', bat_at=0.1, fire_at=0.6)
    cut(ls(2), 'anker', h=520, label='A TINY POWER BANK', label_at='tiny', label_xy=(W / 2, 140), cap=True)
    vid(w(2, 'passenger'), 52304, ss=1.0, mv='in', label='PASSENGER JET ON FIRE', label_at='fire')
    sh(ls(3), 'thumb', line='they caught fire.', prods=[(CUTP('bl5c'), 430, 720, 360, 0.0), (CUTP('note7_front'), W / 2, 690, 560, 0.25), (CUTP('anker'), 1480, 735, 340, 0.5)],
       tags=[('recalled', 170, 330, -8), ('banned', 150, 560, 6), ('on fire', 190, 800, -10), ('fake?', 1760, 430, 9), ('exploded', 1740, 720, -6)])
    sh(T.TITLE_START - 0.05, 'title', rows=[('THE MOST', WHITE, 0.15, 290), ('DANGEROUS', RED, 0.45, 500), ('PHONE BATTERIES', WHITE, 0.95, 650), ('EVER MADE', YEL, 1.35, 785)], tags=TAGS)

    # ------------------------------------------------------------ #1 GALAXY NOTE 7
    vid(ls(4), 4915, ss=1.0, mv='in')
    big(w(4, 'whole'), [('A WHOLE COMPANY', WHITE, 110, 'whole'), ('INTO A PUNCHLINE', RED, 170, 'punchline')], bg='dark')
    item(ls(5), 1, 'SAMSUNG', 'GALAXY NOTE 7', '2016')
    photo(ls(6), 'Galaxy_Note_7_png', bg='blur', top='AUGUST 2016', top_at='august', label='SAMSUNG GALAXY NOTE 7', label_at=0.3)
    big(w(6, 'reviewers'), [('REVIEWERS:', WHITE, 90), ('"THE BEST', YEL, 170, 'best'), ('SAMSUNG EVER BUILT"', WHITE, 110, 'built')], bg='navy')
    photo(ls(7), 'Samsung_Galaxy_Note7_jpg', bg='pixel', note='giant curved\nscreen', note_at='curved', rot=1.6)
    cut(w(7, 'stylus'), 'note7_blue', h=700, note='stylus', note_at='stylus', note_xy=(W * 0.72, H * 0.3, -8), label='IRIS SCANNER', label_at='iris', label_xy=(W / 2, 140))
    stat(w(7, 'big'), [('3,500 mAh', 'BATTERY', YEL, '3,500'), ('< 8 mm', 'THICK', WHITE, 'millimeters')], size=150, xshift=120)
    nasa(w(7, 'squeezed'), 64.0, mv='r', label='SQUEEZED IN', label_at='squeezed')
    vid(ls(8), 4801, ss=2.0, mv='in', label='RECORD PREORDERS', label_at='preorders')
    photo(ls(9), 'Note_7_rear', bg='blur', rot=-1.5)
    vid(w(9, 'phone'), 144, ss=2.0, mv='in', label='THE IPHONE KILLER?', label_at='iphone')
    vid(ls(10), 1793, ss=1.0, mv='in', label='WITHIN DAYS', label_at='within')
    vid(w(10, 'photos'), 43385, ss=1.0, mv='in', grade='cold')
    vid(w(10, 'melted'), 3463, ss=2.0, mv='in', label='MELTED PHONES', label_at='melted')
    vid(w(10, 'burned'), 39786, ss=1.0, mv='in', grade='red', label='BURNED BEDSHEETS', label_at='burned')
    vid(w(10, 'jeep'), 52312, ss=2.0, mv='in', label='A JEEP IN FLORIDA', label_at='jeep')
    vid(w(10, 'gutted'), 5280, ss=6.0, mv='in')
    big(ls(11), [('SEPTEMBER 2', YEL, 170, 'september'), ('2 WEEKS AFTER LAUNCH', WHITE, 100, 'two')], bg='maroon')
    cut(w(11, 'samsung'), 'note7_back', h=680, stamp='RECALLED', stamp_at='recalled', stamp_xy=(W / 2 + 300, H / 2 - 40), stamp_size=130)
    stat(w(11, 'about'), [('2,500,000', 'PHONES\nRECALLED', RED, '2.5')], size=210, xshift=170)
    big(ls(12), [('IN THE U.S.', WHITE, 150), ('ALONE', YEL, 200, 'alone')], bg='navy')
    stat(w(12, '92', off=-0.3), [('92', 'REPORTS OF\nOVERHEATING', YEL, '92')], size=260, xshift=60, title='IN THE U.S. ALONE', credit='Source: U.S. CPSC')
    vid(w(12, 'including'), 3463, ss=6.0, mv='in', label='26 BURNS', label_at='26')
    sh(w(12, 'and'), 'case', title='U.S. CPSC', fields=[('OVERHEATING REPORTS', '92'), ('BURNS', '26'), ('PROPERTY DAMAGE', '55', '55')],
       img=F('16266aSP'), stamp='RECALLED', stamp_at='damage', stamp_size=90, credit='Source: U.S. Consumer Product Safety Commission')
    vid(ls(13), 31406, ss=1.0, mv='in', grade='cold')
    vid(w(13, 'nightstand', off=-0.3), 1793, ss=5.0, mv='in', label='ON THE NIGHTSTAND', label_at='nightstand')
    vid(w(13, 'hissing'), 1960, ss=1.0, mv='in', label='HISSING', label_at='hissing')
    vid(w(13, 'burst'), 52303, ss=4.0, mv='in')
    vid(ls(14), 1947, ss=2.0, mv='in', label='BLAMED ONE SUPPLIER', label_at='blamed')
    sh(w(14, 'swapped'), 'list', title="SAMSUNG'S FIX", items=[('SWAP THE BATTERIES', 0.1), ('SHIP NEW PHONES', 'shipped')], size=80)
    big(ls(15), [('PROBLEM', WHITE, 150, 'problem'), ('SOLVED?', GREEN, 230, 'solved')], bg='navy')
    vid(ls(16), 4915, ss=8.0, mv='in', label='THE NEW PHONES', label_at='new')
    photo(w(16, 'green', off=-0.6), 'note7_rep1', bg='blur', label='NEW: GREEN BATTERY ICON', label_at='green', credit='Image: U.S. Consumer Product Safety Commission')
    cut(w(16, 'everyone'), 'note7_blue', h=680, stamp='"SAFE"', stamp_at='safe', stamp_color=GREEN, stamp_xy=(W / 2 + 300, H / 2 - 40), stamp_size=120)
    big(ls(17), [('OCTOBER 5', YEL, 190, 'october')], bg='dark')
    if have('N947WN'): photo(w(17, 'southwest'), 'N947WN', bg='blur', label='SOUTHWEST AIRLINES', label_at='southwest')
    else: vid(w(17, 'southwest'), 4065, ss=2.0, mv='in', label='BOARDING IN LOUISVILLE', label_at='boarding')
    mp(w(17, 'louisville'), kind=(-100, -70, 30, 46), pins=[(-85.74, 38.17, 'LOUISVILLE, KY', 'louisville')], title='LOUISVILLE, KENTUCKY', hl=[], states=['Kentucky'], hl_at='kentucky')
    vid(w(17, 'phone'), 1968, ss=1.0, mv='in', label='SMOKING IN HIS POCKET', label_at='smoking')
    vid(ls(18), 3766, ss=2.0, mv='in', label='BURNED THROUGH THE CARPET', label_at='burned')
    vid(w(18, 'whole'), 4003, ss=3.0, mv='l', stamp='EVACUATED', stamp_at='evacuated', stamp_size=120, stamp_xy=(W / 2, H / 2 - 60))
    vid(ls(19), 4065, ss=4.0, mv='in', label='STILL AT THE GATE', label_at='gate')
    vid(w(19, 'everyone'), 4008, ss=1.0, mv='in', label='EVERYONE GOT OFF SAFELY', label_at='safely')
    cut(ls(20), 'note7_front', h=660, stamp='REPLACEMENT', stamp_at='replacement', stamp_xy=(W / 2 + 300, H / 2 - 60), stamp_size=110)
    big(w(20, 'one'), [('ONE OF THE', WHITE, 120, 'one'), ('"SAFE" ONES', GREEN, 210, 'safe')], bg='dark')
    vid(ls(21), 52284, ss=2.0, mv='in', label='MORE FIRES', label_at='more')
    vid(w(21, 'homes'), 31413, ss=2.0, mv='in', grade='red', label='HOMES. CARS. BEDROOMS.', label_at='homes')
    big(ls(22), [('6 DAYS LATER', YEL, 190, 'six')], bg='navy')
    cut(w(22, 'samsung'), 'note7_back', h=680, stamp='KILLED', stamp_at='killed', stamp_xy=(W / 2 + 300, H / 2 - 40), stamp_size=150)
    big(ls(23), [('U.S. GOVERNMENT', WHITE, 110), ('BANNED', RED, 230, 'banned'), ('ON EVERY FLIGHT', WHITE, 110, 'every')], bg='maroon')
    photo(w(23, 'single'), 'Eastmain', bg='blur', top='OCTOBER 2016', top_at=0.2, label='BANNED ON BOARD', label_at='flight')
    photo(w(23, 'airlines'), 'Air_New_Zealand', bg='pixel', note='announced\nat the gate', note_at='announcing', rot=1.4)
    vid(ls(24), 18303, ss=2.0, mv='in', label='THE WHOLE DISASTER', label_at='disaster')
    stat(w(24, 'cost'), [('$5.3 BILLION', 'AT LEAST', RED, '5.3')], size=200, xshift=150, title='THE COST TO SAMSUNG')
    big(ls(25), [('SO WHAT', WHITE, 150, 'what'), ('WENT WRONG?', RED, 200, 'wrong')], bg='dark')
    if have('Samsung_Electronics_Suwon'): photo(ls(26), 'Samsung_Electronics_Suwon', bg='blur', top='JANUARY 2017', top_at='january')
    else: big(ls(26), [('JANUARY 2017', YEL, 190, 'january')], bg='navy')
    vid(w(26, 'finally'), 41210, ss=2.0, mv='in', label='SAMSUNG EXPLAINS', label_at='explained')
    nasa(ls(27), 62.0, mv='in', label='INSIDE A LITHIUM-ION BATTERY', label_at='lithium')
    toon(w(27, 'positive', off=-0.5), 'cell', mode='layers', title='INSIDE A LITHIUM-ION BATTERY', pos_at='positive', neg_at='negative', sep_at=99, hair_at=99)
    toon(w(27, 'separated'), 'cell', mode='layers', pos_at=0.0, neg_at=0.0, sep_at='separated', hair_at='hair')
    toon(ls(28), 'cell', mode='short', short_at='touch', heat_at=99)
    vid(w(28, 'energy'), 3758, ss=2.0, mv='in', label='ALL OF ITS ENERGY → HEAT', label_at='heat')
    big(ls(29), [('BATTERY #1', WHITE, 110), ('CASING TOO TIGHT', RED, 160, 'tight')], bg='dark')
    toon(w(29, 'layers'), 'cell', mode='pinch', tight_at=0.0, corner_at='pinched', tag='FIRST BATTERIES · CASING TOO TIGHT')
    big(ls(30), [('BATTERY #2', WHITE, 110), ('WELDING BURRS', RED, 170, 'welding')], bg='dark')
    toon(w(30, 'could'), 'cell', mode='burr', burr_at=0.3, tag='REPLACEMENTS · WELDING BURRS')
    big(ls(31), [('2 SUPPLIERS', WHITE, 130, 'two'), ('2 DEFECTS', YEL, 130, 'defects'), ('SAME RESULT', RED, 190, 'same')], bg=('vid', 52304, 3.0))
    vid(ls(32), 4733, ss=2.0, mv='in')
    big(w(32, 'eight'), [('8-POINT', YEL, 220, 'eight'), ('BATTERY SAFETY CHECK', WHITE, 110, 'safety')], bg='navy')
    sh(w(32, 'including'), 'list', title='NEW SAFETY CHECKS', items=[('X-RAY SCANS', 'scans'), ('STRESS TESTS', 'stress')], size=84)
    nasa(w(32, 'every'), 92.0, mv='in', label='FOR EVERY PHONE', label_at='every')
    vid(ls(33), 4837, ss=2.0, mv='in', label='MILLIONS STILL REMEMBER', label_at='remember')
    photo(w(33, 'phone'), 'Bulletin', bg='blur', note='not allowed\non a plane', note_at='plane', rot=1.5)
    cut(ls(34), 'note7_front', h=600, note='not even\nthe biggest', note_at='even', note_xy=(W * 0.76, H * 0.28, -8))
    big(w(34, 'biggest'), [('THE BIGGEST', RED, 190, 'biggest'), ('BATTERY RECALL?', WHITE, 130, 'recall')], bg='maroon')
    teaser(ls(35), sil=CUTP('bl5c'))

    # ------------------------------------------------------------ #2 NOKIA BL-5C
    item(ls(36), 2, 'NOKIA', 'BL-5C BATTERY', '2007')
    if have('Nokia_1110_JPG'): photo(ls(37), 'Nokia_1110_JPG', bg='blur', top='THE 2000s', top_at='2000s', rot=-1.6)
    else: cut(ls(37), 'bl5c', h=520, label='THE 2000s', label_at='2000s', label_xy=(W / 2, 140), rot=-4)
    if have('Nokia_2610'): photo(w(37, 'good'), 'Nokia_2610', bg='pixel', rot=1.5, label='THIS EXACT BATTERY', label_at='exact')
    else: big(w(37, 'good'), [('THIS EXACT', WHITE, 120, 'exact'), ('BATTERY', YEL, 220, 'battery'), ('WAS INSIDE IT', WHITE, 100, 'inside')], bg='navy')
    stat(ls(38), [('DOZENS', 'OF PHONE\nMODELS', WHITE, 'dozens')], countup=False, size=200, xshift=160)
    vid(w(38, 'suppliers'), 1947, ss=8.0, mv='in', label='HUNDREDS OF MILLIONS MADE', label_at='hundreds')
    if have('Nokia_1110_DG'): photo(ls(39), 'Nokia_1110_DG', bg='blur', note='practically\nindestructible', note_at='throw', rot=-1.2)
    else: big(ls(39), [('THROW IT AT A WALL', WHITE, 120, 'throw'), ('STILL WORKS', GREEN, 200, 'still')], bg='dark')
    big(ls(40), [('AUGUST 2007', YEL, 190, 'august')], bg='navy')
    vid(w(40, 'nokia'), 41210, ss=10.0, mv='in', label='AN ANNOUNCEMENT NOBODY EXPECTED', label_at='announcement')
    toon(ls(41), 'swell', label='OVERHEATING WHILE CHARGING', label_at='overheat', swell_at='overheat', note='some BL-5C batteries', note_at='some')
    big(ls(42), [('NOT ALL', WHITE, 200, 'not'), ('OF THEM', WHITE, 120, 'them')], bg='dark')
    sh(w(42, 'just'), 'case', title='THE FAULTY BATCH', fields=[('ONE', 'FACTORY', 'factory'), ('ONE', 'YEAR', 'year')], img=CUTP('bl5c'), stamp='ONLY THESE', stamp_at='year+0.3', stamp_size=90, credit=CR(CUTP('bl5c')))
    vid(ls(43), 1673, ss=6.0, mv='in', label='THE FAULTY ONES', label_at='faulty')
    sh(w(43, 'matsushita', off=-0.5), 'case', title='MADE BY', fields=[('COMPANY', 'MATSUSHITA', 'matsushita'), ('BETTER KNOWN AS', 'PANASONIC', 'panasonic')], img=CUTP('bl5c'), stamp='DEFECTIVE', stamp_at='panasonic+0.4', stamp_size=100)
    big(w(43, 'between'), [('DEC 2005', YEL, 160, 'december'), ('→ NOV 2006', YEL, 160, 'november')], bg='dark')
    stat(ls(44, off=-0.2), [('46,000,000', 'BATTERIES', RED, '46')], size=220, xshift=150)
    stat(ls(45), [('~100', 'OVERHEATING\nINCIDENTS', YEL, '100')], size=250, xshift=80)
    mp(w(45, 'around'), kind='world', hl=['*'], hl_at=0.1, title='AROUND THE WORLD', pins=[(25, 60, '', 0.2), (-100, 40, '', 0.4), (78, 22, '', 0.6), (138, 36, '', 0.8), (-47, -15, '', 1.0), (10, 50, '', 1.2)])
    toon(ls(46), 'swell', mode='pop', label='SHORT-CIRCUIT → SWELL', label_at='short', swell_at='swell', pop_at='pop', note='pops out of the phone', note_at='pop')
    if have('Vypoukl'): photo(w(46, 'pop'), 'Vypoukl', bg='pixel', label='A SWOLLEN BL-5C', label_at=0.4, rot=-1.5)
    vid(ls(47), 41201, ss=2.0, mv='in', label='NO SERIOUS INJURIES', label_at='injuries')
    big(w(47, 'nokia'), [('"PRODUCT ADVISORY"', YEL, 160, 'product'), ('NOT A RECALL', WHITE, 120, 'recall')], bg='dark')
    photo(ls(48), 'Nokia_BL_5C_battery', bg='blur', label='FREE REPLACEMENTS', label_at='free', rot=1.2)
    if have('X2_02'): photo(w(48, 'every'), 'X2_02', bg='pixel', note='every single\none of them', note_at='single', rot=-1.3)
    else: cut(w(48, 'every'), 'bl5c', h=520, rot=5, note='every single\none of them', note_at='single', note_xy=(W * 0.78, H * 0.25, -8))
    stat(ls(49), [('46 MILLION', 'ONE OF THE LARGEST\nREPLACEMENTS EVER', YEL, 'largest')], countup=False, size=160, xshift=60)
    vid(w(49, 'battery'), 2381, ss=2.0, mv='in', label='THE WORLD HAD EVER SEEN', label_at='world')
    vid(ls(50), 31413, ss=6.0, mv='in', label='QUIETLY OVERHEATING', label_at='quietly')
    vid(w(50, 'someone'), 4837, ss=6.0, mv='in', label="IN SOMEONE'S POCKET", label_at='pocket')
    nasa(ls(51), 66.0, mv='l', label='A SURPRISING AMOUNT OF ENERGY', label_at='surprising')
    toon(w(51, 'all'), 'energy', short_at='short')
    nasa(ls(52), 82.0, mv='in', label='WHEN LITHIUM BATTERIES FAIL', label_at='fail')
    vid(w(52, 'huge'), 40102, ss=4.0, mv='in', label='HUGE NUMBERS. ONE PLACE.', label_at='huge')
    teaser(w(52, 'forty'), sil=CUTP('plane747'), kicker='NEXT UP')

    # ------------------------------------------------------------ #3 UPS FLIGHT 6
    item(ls(53), 3, 'UPS AIRLINES', 'FLIGHT 6', '2010')
    big(ls(54), [('SEPTEMBER 3, 2010', YEL, 150, 'september')], bg='navy')
    if have('N574UP'): photo(w(54, 'boeing'), 'N574UP', bg='blur', label='BOEING 747 CARGO PLANE', label_at='cargo', rot=-1.2)
    else: photo(w(54, 'boeing'), 'N583UP', bg='pixel', label='BOEING 747 CARGO PLANE', label_at='cargo', rot=1.2)
    mp(w(54, 'heading'), kind=(-15, 75, 10, 60), pins=[(55.36, 25.25, 'DUBAI', 0.0), (7.14, 50.87, 'GERMANY', 'germany')], title='DUBAI → GERMANY', hl=['ARE'], hl_at=0.0)
    vid(ls(55), 31346, ss=2.0, mv='in', label='THOUSANDS OF PACKAGES', label_at='thousands')
    toon(w(55, 'among'), 'plane', mode='cargo', bat_at='pallet', fire_at=99)
    stat(w(55, 'more'), [('81,000+', 'LITHIUM BATTERIES\nON ONE PALLET', YEL, '81,000')], size=210, xshift=150)
    toon(ls(56), 'plane', mode='cargo', bat_at=0.0, fire_at='fire', title='MAIN CARGO DECK: FIRE WARNING')
    vid(w(56, 'warning'), 684, ss=3.0, mv='in', grade='red', label='FIRE WARNING', label_at='warning')
    mp(ls(57), kind=(30, 70, 10, 40), pins=[(55.36, 25.25, 'BACK TO DUBAI', 'dubai')], title='TURNING BACK', hl=['ARE'], hl_at='dubai')
    vid(ls(58), 40102, ss=12.0, mv='r', grade='cold')
    toon(ls(59), 'plane', mode='cargo', bat_at=0.0, fire_at=0.0, smoke_at='cockpit')
    vid(w(59, 'cockpit'), 1968, ss=4.0, mv='in', grade='desat', label='SMOKE IN THE COCKPIT', label_at='cockpit')
    big(w(59, 'pilots'), [("COULDN'T SEE", WHITE, 140, 'see'), ('THEIR INSTRUMENTS', RED, 150, 'instruments')], bg=('vid', 50951, 2.0))
    big(ls(60), [("THE CAPTAIN'S", WHITE, 110), ('OXYGEN MASK', WHITE, 140, 'oxygen'), ('FAILED', RED, 240, 'stopped')], bg=('vid', 1968, 6.0))
    big(ls(61), [('FIRST OFFICER', WHITE, 120, 'first'), ('ALONE', RED, 220, 'left')], bg='dark')
    vid(w(61, 'almost'), 50951, ss=8.0, mv='in', label='ALMOST COMPLETELY BLIND', label_at='blind')
    vid(w(61, 'guided'), 3361, ss=2.0, mv='in', grade='cold', label='GUIDED BY RADIO', label_at='radio')
    stat(ls(62), [('28 MIN', 'FROM FIRST WARNING\nTO CRASH', RED, '28')], size=220, xshift=170)
    vid(w(62, 'crashed'), 1960, ss=8.0, mv='in', grade='dark', label='CRASHED NEAR DUBAI', label_at='crashed')
    big(w(62, 'both'), [('BOTH PILOTS', WHITE, 150, 'both'), ('KILLED', RED, 240, 'killed')], bg='maroon')
    big(ls(63), [('2013', YEL, 240, '2013')], bg='navy')
    vid(w(63, 'investigators'), 41201, ss=8.0, mv='in', label='THE FINAL REPORT', label_at='final')
    big(ls(64), [('THE CAUSE?', YEL, 220, 'said')], bg='navy')
    sh(w(64, 'cargo', off=-0.6), 'case', title='GCAA FINAL REPORT', fields=[('FIRE STARTED IN', 'CARGO WITH LITHIUM BATTERIES', 'cargo')], stamp='LITHIUM', stamp_at='lithium+0.3', stamp_size=100, credit='Source: UAE GCAA final report (2013)')
    vid(w(64, 'which'), 3463, ss=8.0, mv='in', label='CAUGHT FIRE ON THEIR OWN', label_at='own')
    nasa(ls(65), 66.0, mv='r', label='THE SCARY THING', label_at='scary')
    nasa(ls(66), 72.0, mv='in', label='ONE CELL OVERHEATS', label_at='overheats')
    toon(w(66, 'heat'), 'runaway', title='ONE CELL HEATS THE NEXT', start_at=0.0, gap=0.5)
    toon(ls(67), 'runaway', name_at='thermal', start_at=0.0, gap=0.25)
    vid(w(67, 'almost'), 5296, ss=4.0, mv='in', label='HARD TO PUT OUT', label_at='impossible')
    vid(ls(68), 3758, ss=10.0, mv='in', label='IT MAKES ITS OWN HEAT', label_at='own')
    vid(w(68, 'gases'), 1960, ss=5.0, mv='in', label='FLAMMABLE GASES', label_at='gases')
    toon(w(68, 'even'), 'reflare', title='IT CAN FLARE BACK UP', out_at='out', flare_at='flare')
    vid(ls(69), 3298, ss=2.0, mv='in', label='SEVERAL OTHER CRASHES', label_at='several')
    if have('AvSax'): photo(w(69, 'rules', off=-0.4), 'AvSax', bg='blur', label='THE RULES START TO CHANGE', label_at='rules', rot=1.2)
    else: big(w(69, 'rules', off=-0.4), [('THE RULES', WHITE, 150, 'rules'), ('START TO CHANGE', YEL, 170, 'change')], bg='navy')
    big(ls(70), [('2016', YEL, 200, '2016'), ("UN AVIATION AGENCY", WHITE, 100, 'aviation')], bg='navy')
    big(w(70, 'banned'), [('LITHIUM-ION BATTERIES', WHITE, 110, 'lithium'), ('BANNED AS CARGO', RED, 170, 'cargo')], bg='maroon')
    vid(w(70, 'passenger'), 4083, ss=4.0, mv='in', label='ON PASSENGER PLANES', label_at='passenger')
    nasa(ls(71), 70.0, mv='r', label='AT LEAST THEY WERE REAL', label_at='real')
    teaser(ls(72), sil=CUTP('kyocera'))
    vid(w(72, 'millions'), 4801, ss=10.0, mv='in', label='MILLIONS HAD NO IDEA', label_at='idea')

    # ------------------------------------------------------------ #4 KYOCERA COUNTERFEIT
    item(ls(73), 4, 'THE COUNTERFEIT', 'KYOCERA BATTERY', '2004')
    cut(ls(74), 'kyocera', h=720, label='KYOCERA · 2004', label_at='2004', label_xy=(W / 2, 140))
    photo(w(74, 'one'), 'kyocera-slider.jpg', bg='blur', label='A BIG BRAND IN AMERICA', label_at='america', rot=1.2)
    vid(ls(75), 1673, ss=10.0, mv='in', label='TRUSTED SUPPLIERS', label_at='suppliers')
    big(ls(76), [('OCTOBER 2004', YEL, 200, 'october')], bg='navy')
    head(w(76, 'kyocera'), 'U.S. CONSUMER PRODUCT SAFETY COMMISSION', 'OCTOBER 28, 2004', 'CPSC, Kyocera Wireless Corp. Announce Recall of Cell Phone Batteries',
         img='kyocera-slider.jpg', stamp='RECALLED', stamp_at='recall', credit='Source: U.S. CPSC')
    cut(w(76, 'announced'), 'kyocera', h=660, stamp='RECALLED', stamp_at='recall', stamp_xy=(W / 2 + 300, H / 2 - 40), stamp_size=130)
    stat(w(76, 'about'), [('1,000,000', 'BATTERIES\nRECALLED', RED, '1')], size=210, xshift=150)
    big(ls(77), [('THE REASON?', WHITE, 120, 'reason'), ('NOT REALLY KYOCERA', RED, 160, 'kyocera')], bg='dark')
    mp(ls(78), kind='us', pins=[(-106.44, 31.76, 'EL PASO, TEXAS', 'el')], hl=[], states=['Texas'], hl_at='texas', title='THE SUPPLIER')
    photo(w(78, 'cells'), 'kyocera-codes', bg='blur', stamp='COUNTERFEIT', stamp_at='counterfeit', stamp_size=110, maxw=1300)
    toon(ls(79), 'fakebat', title='SAME LOGO. SAME LABEL. SAME SHAPE.', xray_at=99)
    photo(w(79, 'right'), 'kyocera-slider-codes', bg='pixel', maxw=1300, note='looked legit', note_at='shape', note_xy=(W * 0.5, H * 0.85, -4))
    vid(ls(80), 4908, ss=2.0, mv='in', label="STORES COULDN'T TELL", label_at='tell')
    toon(ls(81), 'fakebat', xray_at=0.2, title='BUT INSIDE...')
    vid(w(81, 'burn'), 3463, ss=4.0, mv='in', label='BURN HAZARD', label_at='burn')
    big(ls(82), [('KYOCERA', WHITE, 150, 'kyocera'), ('+ THE FBI', RED, 230, 'fbi')], bg='navy')
    vid(w(82, 'track'), 4733, ss=10.0, mv='in', label='TRACKING DOWN THE FAKERS', label_at='track')
    big(ls(83), [('FAKE BATTERIES', RED, 170, 'fake'), ('= DANGER', WHITE, 150, 'dangerous')], bg='dark')
    vid(ls(84), 29994, ss=2.0, mv='in', label='TO SAVE A FEW CENTS', label_at='cents')
    vid(w(84, 'exactly'), 101079, ss=2.0, mv='in', label="WHERE YOU CAN'T SEE", label_at='see')
    nasa(ls(85), 60.0, mv='in', label='PROTECTION CIRCUITS', label_at='protection')
    nasa(w(85, 'tested'), 96.0, mv='in', label='TESTED CELLS', label_at='tested')
    vid(w(85, 'quality'), 4719, ss=6.0, mv='in', label='QUALITY CONTROL', label_at='quality')
    toon(ls(86), 'fakebat', xray_at='safe-0.8', title='BUILT TO LOOK RIGHT')
    vid(ls(87), 4908, ss=7.0, mv='in', label='STILL EVERYWHERE TODAY', label_at='still')
    vid(w(87, 'cheap'), 41201, ss=10.0, mv='in', label='CHEAP MARKETPLACES', label_at='marketplaces')
    if have('Charging_a_smartphone'): photo(w(87, 'street'), 'Charging_a_smartphone', bg='pixel', label='STREET STALLS', label_at='street', rot=1.3)
    else: vid(w(87, 'street'), 4837, ss=8.0, mv='in', label='STREET STALLS', label_at='street')
    vid(w(87, 'sketchy'), 101085, ss=2.0, mv='in', label='SKETCHY REPAIR SHOPS', label_at='repair')
    vid(ls(88), 1140, ss=2.0, mv='in')
    teaser(w(88, 'thing'), sil=SIL('charger'))

    # ------------------------------------------------------------ #5 FAKE CHARGER
    item(ls(89), 5, 'THE FAKE', 'PHONE CHARGER', '2013')
    big(ls(90), [('JULY 2013', YEL, 170, 'july'), ('CHINA', RED, 200, 'china')], bg='dark')
    vid(w(90, 'flight'), 4008, ss=4.0, mv='in', label='23-YEAR-OLD FLIGHT ATTENDANT', label_at='flight')
    big(w(90, 'named'), [('MA AILUN', YEL, 200, 'ma')], bg='navy')
    vid(w(90, 'picked'), 1711, ss=2.0, mv='in', grade='cold', label='ANSWERING A CALL', label_at='answer')
    vid(w(90, 'while'), 1793, ss=2.0, mv='in', grade='cold', label='WHILE IT WAS CHARGING', label_at='charging')
    big(ls(91), [('ELECTROCUTED', RED, 200, 'electrocuted')], bg='maroon')
    vid(ls(92), 41210, ss=6.0, mv='in', label='CHINESE MEDIA REPORTED', label_at='chinese')
    photo(w(92, 'probably'), 'Teardown', bg='blur', label='A CHEAP, UNOFFICIAL CHARGER', label_at='cheap', rot=-1.2)
    if have('A1300'): photo(ls(93), 'A1300', bg='blur', label='INSIDE A CHARGER', label_at='inside', rot=1.3)
    else: vid(ls(93), 101079, ss=7.0, mv='in', label='INSIDE A CHARGER', label_at='inside')
    toon(w(93, 'dangerous', off=-0.3), 'charger', mode='inside', title='INSIDE A PHONE CHARGER', hv_at='dangerous', lv_at=99)
    toon(w(93, 'low', off=-0.3), 'charger', mode='inside', title='INSIDE A PHONE CHARGER', hv_at=0.0, lv_at='low')
    vid(ls(94), 2381, ss=6.0, mv='in', label='REAL: CAREFULLY SEPARATED', label_at='separated')
    toon(ls(95), 'charger', mode='compare', b_at='fake', zap_at='touch')
    toon(w(95, 'full'), 'charger', mode='zap', zap_at='full')
    if have('Apple_5W'): photo(ls(96), 'Apple_5W', bg='pixel', top='AUGUST 2013', top_at=0.2, label='APPLE TAKEBACK PROGRAM', label_at='takeback', rot=-1.4)
    else: big(ls(96), [('AUGUST 2013', YEL, 150, 'weeks'), ('APPLE TAKEBACK PROGRAM', WHITE, 100, 'takeback')], bg='navy')
    big(w(96, 'swap'), [('SWAP YOUR FAKE', WHITE, 130, 'swap'), ('FOR A REAL ONE', GREEN, 150, 'real')], bg='navy')
    big(ls(97), [('2016', YEL, 240, '2016'), ('APPLE BUYS ITS OWN CHARGERS', WHITE, 90, 'own')], bg='dark')
    vid(w(97, 'bought'), 41201, ss=4.0, mv='in', label='BOUGHT OFF AMAZON', label_at='amazon')
    stat(w(97, 'nearly'), [('~90%', 'COUNTERFEIT', RED, '90')], size=260, xshift=120, title='"GENUINE" APPLE CHARGERS & CABLES')
    vid(ls(98), 4719, ss=2.0, mv='in', stamp='FAILED', stamp_at='failed', stamp_size=130, stamp_xy=(W / 2, H / 2 - 60))
    vid(w(98, 'again'), 3766, ss=8.0, mv='in', label='AGAIN AND AGAIN', label_at='again')
    big(ls(99), [('CHEAPER THAN', WHITE, 120, 'cost'), ('A CUP OF COFFEE', YEL, 170, 'coffee')], bg='dark')
    big(ls(100), [("THAT'S THE WHOLE", WHITE, 120, 'whole'), ('PROBLEM', RED, 220, 'problem')], bg='dark')
    big(w(100, 'parts'), [('THE SAFE PARTS', WHITE, 130, 'parts'), ('COST MONEY', RED, 190, 'money')], bg=('vid', 18305, 2.0))
    vid(ls(101), 8744, ss=2.0, mv='in', label="APPLE DIDN'T WARN ANYONE", label_at='warn')
    teaser(w(101, 'about'), sil=SIL('iphone6s'))

    # ------------------------------------------------------------ #6 BATTERYGATE
    item(ls(102), 6, 'THE IPHONE', 'BATTERYGATE', '2017')
    if have('IPhone_6s_REAR'): photo(w(102, 'internet'), 'IPhone_6s_REAR', bg='blur', label='"BATTERYGATE"', label_at='batterygate', rot=1.3)
    else: vid(w(102, 'internet'), 144, ss=1.0, mv='in', label='"BATTERYGATE"', label_at='batterygate')
    nasa(ls(103), 100.0, mv='in', label='EVERY BATTERY WEARS OUT', label_at='wears')
    if have('IPhone_6s_opened'): photo(w(103, 'older'), 'IPhone_6s_opened', bg='pixel', note='older =\nweaker', note_at='harder', rot=-1.4)
    else: vid(w(103, 'older'), 2381, ss=2.0, mv='in', label='OLDER = WEAKER', label_at='harder')
    vid(ls(104), 39782, ss=2.0, mv='in', label='A BURST OF POWER', label_at='burst')
    toon(w(104, 'an', 1), 'throttle', mode='dip', old_at='old')
    vid(ls(105), 25583, ss=2.0, mv='in', label='2016', label_at='2016')
    vid(w(105, 'shutting'), 43270, ss=1.0, mv='in', grade='cold', label='RANDOM SHUTDOWNS', label_at='random')
    stat(w(105, 'even'), [('30–40%', 'BATTERY LEFT', YEL, '30')], countup=False, size=230, xshift=120, title='SHUTTING DOWN WITH...')
    vid(ls(106), 41174, ss=1.0, mv='in', label='A QUIET SOFTWARE UPDATE', label_at='quietly')
    toon(ls(107), 'throttle', mode='slow', slow_at='slowed', few_at=99, slower_at=99)
    vid(w(107, 'whenever'), 101079, ss=4.0, mv='in', label="WHEN THE BATTERY CAN'T KEEP UP", label_at='keep')
    toon(ls(108), 'throttle', mode='slow', slow_at=0.0, few_at='fewer', slower_at='slower')
    big(w(108, 'apple'), [("APPLE DIDN'T", WHITE, 130, 'apple'), ('CLEARLY EXPLAIN IT', RED, 150, 'clearly')], bg='dark')
    vid(ls(109), 8742, ss=2.0, mv='in', label='FOR A WHOLE YEAR', label_at='whole')
    vid(w(109, 'thought'), 51396, ss=2.0, mv='in', label='"MY PHONE IS JUST GETTING SLOW"', label_at='slow')
    vid(w(109, 'bought'), 18262, ss=10.0, mv='in', label='BOUGHT NEW ONES', label_at='bought')
    big(ls(110), [('DECEMBER 2017', YEL, 160, 'december')], bg='navy')
    vid(w(110, 'developer'), 41639, ss=2.0, mv='in', label='A DEVELOPER RUNS BENCHMARKS', label_at='benchmarks')
    toon(w(110, 'showed'), 'throttle', mode='slow', slow_at='battery', few_at=99, slower_at=99, title='SPEED TIED TO BATTERY')
    big(ls(111), [('APPLE', WHITE, 150), ('APOLOGIZES', YEL, 200, 'apologized')], bg='dark')
    sh(ls(112), 'quote', text='never meant to make people upgrade', who="APPLE'S EXPLANATION (PARAPHRASED)", at='never', hl=['never', 'upgrade'], size=74)
    big(w(112, 'only'), [('ONLY TO STOP', WHITE, 120, 'stop'), ('SUDDEN SHUTDOWNS', YEL, 150, 'old')], bg='navy')
    sh(ls(113), 'bars', title='BATTERY REPLACEMENT', x0=520, vmax=90, unit='DOLLARS', bars=[('BEFORE', 79, RED, '79'), ('AFTER', 29, GREEN, '29')])
    vid(ls(114), 144, ss=8.0, mv='in', label='NEW: BATTERY HEALTH SCREEN', label_at='health')
    vid(w(114, 'people'), 43385, ss=3.0, mv='in', label="SEE WHAT'S GOING ON", label_at='see')
    big(ls(115), [('THE LAWSUITS', WHITE, 130, 'lawsuits'), ('CAME ANYWAY', RED, 170, 'anyway')], bg='maroon')
    stat(ls(116), [('$500 MILLION', 'CLASS\nACTION', YEL, '500')], size=180, xshift=330, title='UP TO')
    vid(w(116, 'one'), 18262, ss=2.0, mv='in', label='CLASS ACTION SETTLEMENT', label_at='class')
    stat(ls(117), [('$113 MILLION', 'TO 33 STATES\n+ D.C.', RED, '113')], size=180, xshift=300, title='AND ANOTHER')
    mp(w(117, '33'), kind='us', hl=['USA'], hl_at=0.1, title='33 STATES + WASHINGTON, D.C.')
    big(ls(118), [('NO WRONGDOING', WHITE, 150, 'wrongdoing'), ('ADMITTED', RED, 180, 'admit')], bg='dark')
    vid(ls(119), 39790, ss=2.0, mv='in', label='MEANT TO STOP SURPRISE SHUTDOWNS', label_at='surprise')
    teaser(ls(120), sil=SIL('pixel6a'))

    # ------------------------------------------------------------ #7 PIXEL 6A
    item(ls(121), 7, 'GOOGLE', 'PIXEL 6A', '2025')
    if have('Pixel_6a_front'): photo(ls(122), 'Pixel_6a_front', bg='blur', top='2022', top_at='2022', label="GOOGLE'S CHEAP PHONE", label_at='cheap', rot=-1.3)
    else: big(ls(122), [('2022', YEL, 200, '2022'), ("GOOGLE'S CHEAP PHONE", WHITE, 110, 'cheap')], bg='navy')
    if have('Groningen'): photo(w(122, 'lot'), 'Groningen', bg='pixel', note='people loved it', note_at='loved', rot=1.2)
    else: vid(w(122, 'lot'), 41174, ss=2.0, mv='in', label='PEOPLE LOVED IT', label_at='loved')
    vid(ls(123), 100325, ss=2.0, mv='in', label='A FEW YEARS LATER', label_at='few')
    if have('Pixel_6a_back'): photo(w(123, 'pixel'), 'Pixel_6a_back', bg='blur', label='REPORTS OF OVERHEATING', label_at='overheating', rot=-1.3)
    else: vid(w(123, 'pixel'), 4915, ss=3.0, mv='in', grade='red', label='REPORTS OF OVERHEATING', label_at='overheating')
    vid(w(123, 'some'), 52304, ss=6.0, mv='in', label='SOME CAUGHT FIRE', label_at='catching')
    big(ls(124), [('JULY 2025', YEL, 180, 'july'), ('SOMETHING UNUSUAL', WHITE, 120, 'unusual')], bg='navy')
    big(ls(125, off=-0.2), [('A MANDATORY', WHITE, 120), ('UPDATE', RED, 220, 'update')], bg='dark')
    nasa(ls(126), 100.0, mv='l', label='400 CHARGE CYCLES', label_at='400')
    toon(w(126, 'update'), 'update', mode='update', cyc_at=0.0, cut_at='cut')
    vid(w(126, 'lower'), 3766, ss=4.0, mv='in', label='TO LOWER THE FIRE RISK', label_at='risk')
    big(ls(127), [('NO OPT-OUT', RED, 230, 'opt')], bg='dark')
    vid(w(127, 'they'), 31406, ss=4.0, mv='in', label='A PHONE THAT DIES SOONER', label_at='died')
    vid(ls(128), 8742, ss=10.0, mv='in', label='OWNERS WERE FURIOUS', label_at='furious')
    vid(w(128, 'because'), 100578, ss=1.0, mv='in', label='PAID FOR IT. GOT LESS.', label_at='less')
    if have('cut:pixel6a'): cut(ls(129), 'pixel6a', h=640, label="GOOGLE'S OFFER", label_at='offered', label_xy=(W / 2, 140))
    else: big(ls(129), [("GOOGLE'S", WHITE, 140), ('OFFER', YEL, 230, 0.5)], bg='navy')
    sh(w(129, 'free'), 'list', title="PICK ONE", items=[('FREE NEW BATTERY', 'free'), ('$100 CASH', '100')], size=84)
    stat(w(129, 'or'), [('$150', 'IN STORE\nCREDIT', GREEN, '150')], size=260, xshift=60)
    big(ls(130), [('NOT THE', WHITE, 120), ('FIRST TIME', RED, 200, 'first')], bg='maroon')
    big(w(130, 'earlier'), [('EARLIER IN 2025', YEL, 110, 'earlier'), ('PIXEL 4A', WHITE, 200, 'pixel'), ('SAME THING', RED, 110, 'same')], bg='navy')
    vid(ls(131), 1711, ss=5.0, mv='in', label='A SOFTWARE UPDATE', label_at='software')
    if have('cut:pixel6a'): cut(w(131, 'stop'), 'pixel6a', h=640, note='to stop its\nown battery\ncatching fire', note_at='own', note_xy=(W * 0.74, H * 0.3, -6))
    else: big(w(131, 'stop'), [('TO STOP ITS OWN BATTERY', WHITE, 100, 'stop'), ('CATCHING FIRE', RED, 190, 'catching')], bg=('vid', 52312, 3.0))
    vid(ls(132), 4204, ss=4.0, mv='in')
    teaser(w(132, 'next'), sil=CUTP('anker'))

    # ------------------------------------------------------------ #8 ANKER POWERCORE
    item(ls(133), 8, 'ANKER', 'POWERCORE 10000', '2025')
    if have('Anker_power_bank_and'): photo(ls(134), 'Anker_power_bank_and', bg='blur', label='ONE OF THE BIGGEST POWER BANK BRANDS', label_at='popular', rot=-1.2)
    else: cut(ls(134), 'anker', h=500, label='ONE OF THE BIGGEST POWER BANK BRANDS', label_at='popular', label_xy=(W / 2, 140))
    photo(w(134, 'this'), 'A1263-1', bg='blur', label='AMAZON BESTSELLER', label_at='bestseller', rot=1.3)
    stat(ls(135), [('$27', 'SMALL. CHEAP.', YEL, '27')], size=260, xshift=120)
    sh(ls(136), 'timeline', title='POWERCORE 10000 (A1263)', events=[('2016', 'ON SALE', '2016'), ('2022', 'LAST SOLD', '2022')])
    vid(w(136, 'millions'), 1793, ss=6.0, mv='in', label='IN A DRAWER, A BAG, A CAR', label_at='drawer')
    big(ls(137), [('JUNE 2025', YEL, 200, 'june')], bg='navy')
    head(w(137, 'anker'), 'U.S. CONSUMER PRODUCT SAFETY COMMISSION', 'JUNE 12, 2025', 'More than One Million Anker Power Banks Recalled Due to Fire and Burn Hazards',
         img='A1263-1', stamp='RECALLED', stamp_at='recalled', credit='Source: U.S. CPSC')
    vid(ls(138), 52312, ss=8.0, mv='in', label='OVERHEAT → FIRE', label_at='overheat')
    stat(ls(139), [('19', 'REPORTS OF FIRES\n& EXPLOSIONS', RED, '19')], size=260, xshift=60, credit='Source: U.S. CPSC')
    vid(w(139, 'two'), 3463, ss=1.0, mv='in', label='2 PEOPLE BURNED', label_at='burns')
    stat(w(139, 'more'), [('$60,700+', 'PROPERTY\nDAMAGE', YEL, '60,000')], size=200, xshift=150, credit='Source: U.S. CPSC')
    mp(ls(140), kind='china', hl=['CHN'], hl_at='china', title='ONE WEEK LATER · CHINA')
    stat(w(140, 'over'), [('710,000+', 'MORE ANKER\nPOWER BANKS', RED, '710,000')], size=200, xshift=150)
    big(w(140, 'after'), [('A CELL SUPPLIER', WHITE, 120, 'cell'), ('CHANGED MATERIALS', RED, 160, 'changed')], bg='dark')
    vid(w(140, 'without'), 101085, ss=5.0, mv='in', label='WITHOUT TELLING ANYONE', label_at='without')
    big(ls(141), [("NOT JUST ANKER", RED, 190, 'just')], bg='maroon')
    if have('Ayala'): photo(ls(142), 'Ayala', bg='blur', label='ALL KINDS OF BRANDS', label_at='brands', rot=1.4)
    else: toon(ls(142), 'banks', n=4, label='ALL KINDS OF BRANDS', label_at='brands', stamp='RECALLED', stamp_at='recalled')
    vid(w(142, 'recalled'), 3759, ss=10.0, mv='in', label='RECALLED FOR THE SAME REASON', label_at='same')
    if have('Portable_power_bank'): photo(w(142, 'batteries'), 'Portable_power_bank', bg='pixel', stamp='OVERHEAT', stamp_at='overheat', stamp_size=100, rot=-1.2)
    else: toon(w(142, 'batteries'), 'banks', n=1, hot=0, hot_at='overheat', cols=['#2C7BE5'], label='BATTERIES THAT OVERHEAT', label_at=0.2)
    vid(ls(143), 4083, ss=8.0, mv='in', label='BY 2025', label_at='2025')
    vid(w(143, 'almost'), 4008, ss=6.0, mv='in', label='ALMOST EVERY PASSENGER', label_at='every')
    teaser(w(143, 'carrying'), sil=CUTP('a321'))

    # ------------------------------------------------------------ #9 AIR BUSAN 391
    item(ls(144), 9, 'AIR BUSAN', 'FLIGHT 391', '2025')
    big(ls(145), [('JANUARY 28, 2025', YEL, 160, 'january')], bg='navy')
    photo(w(145, 'airbus'), 'HL7763_Narita', bg='blur', label='AIRBUS A321 · HL7763', label_at='airbus', rot=-1.2)
    mp(w(145, 'busan'), kind=(105, 140, 15, 42), pins=[(128.94, 35.18, 'BUSAN', 0.0), (114.17, 22.32, 'HONG KONG', 'hong')], title='BUSAN → HONG KONG', hl=['KOR'], hl_at=0.0)
    stat(ls(146), [('176', 'PEOPLE ON BOARD', YEL, '176')], size=260, xshift=150)
    toon(ls(147), 'plane', mode='bin', smoke_at='smoke', hot=1)
    toon(ls(148), 'plane', mode='bin', smoke_at=0.0, fire_at='fire', hot=1)
    vid(w(148, 'roof'), 52303, ss=10.0, mv='in', label='THROUGH THE ROOF', label_at='roof')
    vid(ls(149), 52312, ss=12.0, mv='in', label='PASSENGERS FILMED THE FLAMES', label_at='filmed')
    vid(w(149, 'crew'), 4003, ss=12.0, mv='r', grade='red', label='EVERYONE TO THE EXITS', label_at='exits')
    big(ls(150), [('EVERYONE', WHITE, 140, 'everyone'), ('ESCAPED', GREEN, 200, 'escaped')], bg='navy')
    stat(w(150, 'seven'), [('7', 'MINOR\nINJURIES', YEL, 'seven')], size=280, xshift=40)
    vid(ls(151), 40102, ss=18.0, mv='in', grade='cold', label='AN HOUR LATER, OVER THE OCEAN?', label_at='ocean')
    big(w(151, 'completely'), [('A COMPLETELY', WHITE, 120), ('DIFFERENT STORY', RED, 170, 'different')], bg='dark')
    photo(ls(152), 'HL7763_A321', bg='pixel', stamp='DESTROYED', stamp_at='destroyed', stamp_size=120, rot=1.4)
    vid(ls(153), 41210, ss=10.0, mv='in', label='MARCH 2025: INVESTIGATORS', label_at='march')
    head(w(153, 'fire'), 'KOREA ARAIB · INTERIM FINDINGS', 'MARCH 2025', 'Fire most likely started in a power bank in the overhead bin',
         size=60, head_color='#1F3A6B', credit='Source: Korea Aviation and Railway Accident Investigation Board')
    toon(ls(154), 'cell', mode='short', short_at='broken', title="THE BATTERY'S INSULATION BROKE DOWN")
    toon(ls(155), 'plane', mode='bin', smoke_at='smoke', hot=1, hidden=1, hidden_at='nobody')
    big(ls(156), [("THAT'S NOT", WHITE, 120), ('RARE', RED, 240, 'rare')], bg='dark')
    vid(w(156, 'according'), 3298, ss=6.0, mv='in', label='FAA: LITHIUM BATTERY INCIDENTS ON U.S. FLIGHTS', label_at='lithium')
    stat(w(156, 'now', off=-0.2), [('~2', 'PER\nWEEK', RED, 'twice')], countup=False, size=280, xshift=40, credit='Source: FAA')
    vid(ls(157), 4065, ss=10.0, mv='in', label='POWER BANKS IN OVERHEAD BINS', label_at='bins')
    vid(ls(158), 144, ss=4.0, mv='in', label='IN YOUR HAND: THE CREW CAN SEE IT', label_at=0.3)
    toon(w(158, 'hidden', off=-0.4), 'visible', b_at=0.4)
    vid(w(158, 'burn'), 52304, ss=8.0, mv='in', label='BURNING FOR MINUTES', label_at='minutes')
    if have('Aoki'): photo(ls(159), 'Aoki', bg='blur', label='AIR BUSAN: NO POWER BANKS IN BINS', label_at='banned', rot=-1.2)
    else: big(ls(159), [('AIR BUSAN', WHITE, 150, 'air'), ('BANS POWER BANKS', RED, 160, 'banned')], bg='navy')
    vid(w(159, 'overhead'), 4003, ss=20.0, mv='in', label='NOT IN OVERHEAD BINS', label_at='completely')
    mp(ls(160), kind=(118, 136, 30, 42), hl=['KOR'], hl_at='korea', title='KOREA: RULE FOR ALL AIRLINES')
    if have('Gimhae_International'): photo(ls(161), 'Gimhae_International', bg='blur', rot=1.2, label='PASSENGERS TOLD', label_at='told')
    else: vid(ls(161), 4008, ss=6.0, mv='in', label='PASSENGERS TOLD', label_at='told')
    sh(w(161, 'clear'), 'list', title='NEW RULES IN KOREA', items=[('CLEAR PLASTIC BAGS', 'clear'), ('OR TAPE OVER THE PORTS', 'tape')], size=80)
    if have('N947WN'): photo(ls(162), 'N947WN', bg='pixel', label='SOUTHWEST', label_at='southwest', rot=1.4)
    else: big(ls(162), [('SOUTHWEST', WHITE, 170, 'southwest'), ('KEEP IT VISIBLE', YEL, 150, 'visible')], bg='navy')
    vid(w(162, 'power'), 4837, ss=2.0, mv='in', label='KEEP IT VISIBLE', label_at='visible')
    mp(ls(163), kind='china', hl=['CHN'], hl_at=0.4, title='THE BIGGEST CRACKDOWN')
    teaser(w(163, 'because'), sil=SIL('pbank'))

    # ------------------------------------------------------------ #10 ROMOSS
    item(ls(164), 10, 'THE ROMOSS', 'POWER BANK', '2025')
    if have('Ayala'): photo(ls(165), 'Ayala', bg='pixel', label="ONE OF CHINA'S BIGGEST MAKERS", label_at='biggest', rot=-1.4)
    else: toon(ls(165), 'banks', n=4, cols=['#E5322B', '#F2B705', '#2C7BE5', '#3DBE5A'], label="ONE OF CHINA'S BIGGEST MAKERS", label_at='biggest')
    vid(w(165, 'selling'), 1673, ss=2.0, mv='in', label='MILLIONS OF UNITS A YEAR', label_at='millions')
    if have('cut:pbank'): cut(ls(166), 'pbank', h=560, label='CHEAP. COLORFUL.', label_at='cheap', label_xy=(W / 2, 140))
    else: toon(ls(166), 'banks', n=1, cols=['#E5322B'], label='CHEAP. COLORFUL.', label_at='cheap')
    if have('Itel'): photo(w(166, 'sold'), 'Itel', bg='blur', label='SOLD EVERYWHERE', label_at='everywhere', rot=1.3)
    else: vid(w(166, 'sold'), 4008, ss=1.0, mv='in', label='SOLD EVERYWHERE', label_at='everywhere')
    big(ls(167), [('MARCH 20, 2025', YEL, 160, 'march'), ('HONG KONG AIRLINES', WHITE, 110, 'hong')], bg='navy')
    if have('B_LPM'): photo(w(167, 'hong'), 'B_LPM', bg='blur', label='HONG KONG AIRLINES', label_at='hong', rot=1.2)
    toon(w(167, 'caught'), 'plane', mode='bin', smoke_at=0.0, fire_at='overhead', hot=0, label='FIRE IN THE OVERHEAD BIN')
    vid(w(167, 'emergency'), 3361, ss=6.0, mv='in', label='EMERGENCY LANDING', label_at='emergency')
    big(ls(168), [('LINKED TO', WHITE, 120, 'linked'), ('A POWER BANK', RED, 200, 'power')], bg='dark')
    stat(ls(169), [('490,000', 'ROMOSS POWER\nBANKS RECALLED', RED, '490,000')], size=210, xshift=150, title='JUNE 2025')
    vid(w(169, 'because'), 3759, ss=4.0, mv='in', label='CELLS COULD CATCH FIRE', label_at='catch')
    big(ls(170), [('JUNE 28', YEL, 190, 'june'), ('CHINA BANS', RED, 170, 'china')], bg='maroon')
    vid(w(170, 'passengers'), 42111, ss=2.0, mv='in', label='NO POWER BANKS...', label_at='power')
    vid(w(170, 'onto'), 4083, ss=12.0, mv='in', label='DOMESTIC FLIGHTS', label_at='domestic')
    if have('CCC_Symbol'): photo(w(170, 'unless'), 'CCC_Symbol', bg='blur', label='NO 3C SAFETY MARK? NOT ON THE PLANE.', label_at='certification', maxw=900)
    else: big(w(170, 'unless'), [('NO SAFETY CERTIFICATION?', WHITE, 100, 'unless'), ('NOT ON THE PLANE', RED, 170, 'certification')], bg='dark')
    vid(ls(171), 4008, ss=2.0, mv='in', label='CHINESE AIRPORTS', label_at='airports')
    if have('Portable_power_bank'): photo(w(171, 'power'), 'Portable_power_bank', bg='blur', stamp='CONFISCATED', stamp_at='confiscated', stamp_size=110, rot=1.4)
    else: toon(w(171, 'power'), 'banks', n=3, cols=['#2E3440', '#E5322B', '#F2B705'], stamp='CONFISCATED', stamp_at='confiscated', stamp_size=110)
    big(ls(172), [('ROMOSS', WHITE, 150), ('PRODUCTION HALTED', RED, 160, 'shut'), ('6+ MONTHS', YEL, 120, 'six')], bg='dark')
    big(ls(173), [('SEPTEMBER 2025', YEL, 160, 'september'), ('EVEN MORE RECALLS', WHITE, 120, 'more')], bg='navy')
    sh(w(173, 'from'), 'list', title='RECALLS ORDERED', items=[('ROMOSS', 'romoss'), ('ANKER', 'anker'), ('XIAOMI', 'xiaomi')], size=90)
    if have('Xiaomi_10000'): photo(ls(174), 'Xiaomi_10000', bg='pixel', note='one cheap\npower bank', note_at='cheap', rot=1.2, label='CHANGED THE RULES', label_at='changed')
    else: toon(ls(174), 'banks', n=1, hot=0, hot_at=0.6, cols=['#2E3440'], note='one cheap\npower bank', note_at='cheap', label='CHANGED THE RULES', label_at='changed')
    vid(w(174, 'for'), 3298, ss=9.0, mv='in', label='FOR HUNDREDS OF MILLIONS OF TRAVELERS', label_at='hundreds')

    # ------------------------------------------------------------ OUTRO
    cut(ls(175), 'note7_front', h=620, stamp='BANNED', stamp_at='banned', stamp_xy=(W / 2 + 280, H / 2 - 40), stamp_size=130)
    cut(w(175, 'nokia'), 'bl5c', h=560, label='46 MILLION REPLACED', label_at='replaced', label_xy=(W / 2, 140))
    if have('IPhone_6s_REAR'): photo(w(175, 'apple'), 'IPhone_6s_REAR', bg='blur', label='HUNDREDS OF MILLIONS PAID', label_at='paid', rot=-1.2)
    else: big(w(175, 'apple'), [('APPLE PAID', WHITE, 140, 'apple'), ('HUNDREDS OF MILLIONS', YEL, 140, 'hundreds')], bg='dark')
    vid(ls(176), 4065, ss=16.0, mv='in', label='THE SAME QUESTION AT THE GATE', label_at='question')
    nasa(ls(177), 64.0, mv='r', label='BASICALLY...', label_at='basically')
    toon(w(177, 'tiny'), 'energy', title='A TINY BOMB OF STORED ENERGY')
    big(w(177, 'safe', off=-0.3), [('SAFE...', GREEN, 170, 'safe'), ('ONLY WHEN BUILT RIGHT', WHITE, 110, 'built')], bg='dark')
    sh(ls(178), 'list', title='IF YOUR PHONE...', items=[('GETS HOT', 'hot'), ('SWELLS UP', 'swells'), ('SMELLS WEIRD', 'smells')], size=78)
    big(w(178, 'stop'), [('STOP CHARGING', RED, 170, 'stop'), ('MOVE IT AWAY FROM ANYTHING FLAMMABLE', WHITE, 70, 'somewhere')], bg='maroon')
    big(ls(179), [('NEVER BUY', WHITE, 140, 'never'), ('THE CHEAPEST BATTERY', RED, 160, 'cheapest')], bg='dark')
    vid(ls(180), 52303, ss=14.0, mv='in')
    sh(w(180, 'subscribe', off=-0.6), 'outro', sub_at='subscribe', tags=TAGS, credit='Music: Kevin MacLeod (incompetech.com), CC BY 4.0')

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
        if d > 3.5 and s["type"] not in ('title', 'outro'): flag = '  <<< LONG'
        if d < 0.9: flag = '  <<< SHORT'
        if flag: bad += 1
        print(f"{s['start']:7.2f} {d:5.2f} {s['type']:14s} {str(s.get('clip') or os.path.basename(str(s.get('img', ''))) or s.get('l2', '') or s.get('title', ''))[:40]}{flag}")
    print(len(shots), 'shots; avg', T.TOTAL / len(shots), 'flagged', bad)
