"""shot list for 'The Most Dangerous Toys Ever Sold'"""
import json, os, re
import timing as T
import scenes
from core import S, W, H, RED, YEL, WHITE, INK, GREEN, CREAM

A = f'{S}/assets'

# ------------------------------------------------------------------ asset helpers + credits
_CIDX = json.load(open(f'{A}/commons/index.json')) if os.path.exists(f'{A}/commons/index.json') else {}
_CCR = {}
for _t, _v in _CIDX.items():
    _CCR['c_' + re.sub(r'[^A-Za-z0-9]+', '_', _t[5:].rsplit('.', 1)[0])[:60]] = (_v.get('artist') or '', _v.get('license') or '')

_SEARCH = ['cut', 'commons', 'cpsc', 'img']
PREL = f'{A}/prel'
MISSING = []

def F(sub):
    """find unique asset by substring"""
    for d in _SEARCH:
        if not os.path.isdir(f'{A}/{d}'): continue
        for f in sorted(os.listdir(f'{A}/{d}')):
            if sub in f and f.lower().endswith(('.jpg', '.jpeg', '.png')):
                return f'{A}/{d}/{f}'
    MISSING.append(sub)
    return f'{A}/cpsc/cpsc_aqua_08074_0.jpg'

def CR(path):
    b = os.path.basename(path)
    d = os.path.basename(os.path.dirname(path))
    if d == 'commons':
        art, lic = _CCR.get(b.rsplit('.', 1)[0], ('', ''))
        art = re.sub(r'<[^>]+>', '', art).strip()
        art = re.sub(r'\s*\(talk\)|\s*from .*$', '', art).strip()
        if len(art) > 34: art = art[:34].rsplit(' ', 1)[0]
        if lic.lower() in ('public domain', 'no restrictions', 'pd') or lic.lower().startswith('public domain'):
            return f'Image: {art + " / " if art else ""}Wikimedia Commons (public domain)'
        if lic == 'CC0':
            return f'Image: {art + " / " if art else ""}Wikimedia Commons (CC0)'
        return f'Photo: {art} / Wikimedia Commons, {lic}'
    if d == 'cpsc': return 'Image: U.S. Consumer Product Safety Commission'
    if d == 'cut':
        src = CUT_SRC.get(b)
        if src: return CR(F(src)) if not src.startswith('cpsc') else 'Image: U.S. Consumer Product Safety Commission'
        return 'Image: U.S. Consumer Product Safety Commission'
    return None

# where each cut-out came from (for credits)
CUT_SRC = {
    'lawndart.png': 'c_Lawndarts.', 'gilbert.png': 'c_Atomic_Energy_Laboratory', 'clacker.png': 'c_Kliklak_01',
}

# ------------------------------------------------------------------ Mixkit clips (license-verified videoFree only, see assets/mk/meta.json)
_MK = json.load(open(f'{A}/mk/meta.json')) if os.path.exists(f'{A}/mk/meta.json') else {}
USE = {}
NOCLIP = []

def M(*cands):
    """pick the least-used downloaded clip among candidates (keeps footage varied)"""
    have = [c for c in cands if str(c) in _MK and os.path.exists(f'{A}/mk/{c}.mp4')]
    if not have:
        NOCLIP.append(cands)
        return cands[0]
    best = min(have, key=lambda c: (USE.get(c, 0), have.index(c)))
    USE[best] = USE.get(best, 0) + 1
    return best

# semantic pools (every id below is license-checked videoFree)
POOLS_FILE = f'{A}/mixkit/pools_toys.json'
_P = json.load(open(POOLS_FILE)) if os.path.exists(POOLS_FILE) else {}
def PL(name, *fallback): return tuple(_P.get(name, [])) + tuple(fallback)
HANDS = (4915, 1711, 4801, 1805, 41165, 4837, 4891, 247, 1815, 41167, 144, 43270, 39774, 41174)
SPARK = (684, 3463, 683, 4426)
FIRE = (52312, 3767, 52304, 3454, 684)
SMOKE = (1968, 1960, 1964, 50951, 1965, 1967, 50956)
TAKEOFF = (4065, 3361, 4003, 3298, 4083, 4389, 2626)
AIRPORT = (4008, 4642, 4083, 4389, 4065, 4003, 4007)
LAPTOP = (41183, 1781, 25575, 1728, 1808, 41287, 100321, 4907, 42630)
ONLINE = (42121, 42133, 42123, 42136)
PARCEL = (42130, 42137, 31297, 42164, 31155, 31346, 31998)
WAREHOUSE = (4705, 31346, 31998)
FACTORY = (1673, 4750, 1675, 1947)
FIREFIGHT = (5280, 5296, 5276)
NEWS = (41192, 41188, 41201, 41190, 41210)
POLICE = (4290, 32790, 4736)
CHINA = (42111, 2019, 40654, 42342)
STORE = (992, 42136, 42133, 42123)
LAB = (4719, 4733, 4767, 4786, 4707, 4765)
MALL = (992, 4390, 41160)
CITYNIGHT = (49878, 41161, 40654, 42342, 42343, 41375, 40746, 40747, 41160)
PHONE = (4915, 1711, 39782, 4801, 101248, 1805, 51391, 144)
HOSP = PL('HOSP', 4779, 4766)
KIDS = PL('KIDS', 4569, 10471)
TODDLER = PL('TODDLER', 4569)
BABY = PL('BABY', 4569)
TOYS = PL('TOYS', 4569, 10471)
BACKYARD = PL('BACKYARD', 4569)
XMAS = PL('XMAS', 39751)
PARENTS = PL('PARENTS', 39751)
DOCTOR = PL('DOCTOR', 4779)
XRAY = PL('XRAY', 4779)
HOUSEFIRE = PL('HOUSEFIRE', *FIRE)
BAKING = PL('BAKING', 4569)
OVENV = PL('OVEN', 4569)
RADIATION = PL('RADIATION', *LAB)
VINTAGE = PL('VINTAGE', *SMOKE)
DOLL = PL('DOLL', 10471)
SAD = PL('SAD', 4569)

# ------------------------------------------------------------------ anchors
CUT = -0.10  # cut a hair before the word lands

def ls(i, off=CUT): return T.line_start(i) + off
def w(i, key, occ=0, off=CUT): return T.word_time(i, key, occ) + off

SH = []
def sh(t, typ, **p):
    p['start'] = t; p['type'] = typ
    SH.append(p)
    return p

def vid(t, clip, ss=0.0, mv='in', **k): return sh(t, 'vid', clip=str(clip), ss=ss, mv=mv, **k)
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
    if 'img' in k and not k['img'].startswith('/'): k['img'] = F(k['img'])
    return sh(t, 'headline', src=src, date=date, text=txt, **k)
def doc(t, key, **k):
    path = F(key); k.setdefault('credit', CR(path))
    return sh(t, 'doc', img=path, **k)
def mp(t, **k): return sh(t, 'map', **k)
def toon(t, name, **k): return sh(t, 'toon_' + name, **k)
def case(t, title, fields, **k): return sh(t, 'case', title=title, fields=fields, **k)
def lst(t, title, items, **k): return sh(t, 'list', title=title, items=items, **k)

CPSC = 'Source: U.S. Consumer Product Safety Commission'

EMPH_WORDS = '''death died dead deadly dangerous danger skull uranium radioactive radiation explode shatter shattered glass fire fires burn burns burned
burning flames smoking coma comas unconscious recall recalled recalls banned ban lead poison poisoning toxic drug ghb magnets magnet swallowed swallow
intestines holes surgery amputated blindness concussion million millions thousands percent dollars tragedy hair finger fingers trapped stuck
destroy injuries injured children kids toddler baby subscribe like never everything hungry candy invisible block blocked growing cheaper fake'''.split()

# ================================================================== THE CUT LIST
PCR = 'Film: Prelinger Archives (public domain)'
def pv(t, name, ss, **k):
    k.setdefault('credit', PCR); k.setdefault('cap', True); k.setdefault('grade', 'vintage')
    return sh(t, 'vcard', clip=f'{PREL}/{name}.mp4', ss=ss, **k)
NEWSREEL = [176.4, 200.1, 215.1, 245.9, 302.4, 320.6, 329.8, 342.6, 380.2, 12.5, 71.9]
_NR = [0]
def nr(t, **k):
    ss = NEWSREEL[_NR[0] % len(NEWSREEL)]; _NR[0] += 1
    return pv(t, 'NewsMaga1950_2', ss + 0.4, **k)
ILL = ' (illustrative)'

def plan():
    SH.clear(); USE.clear(); NOCLIP.clear(); MISSING.clear(); _NR[0] = 0
    # ------------------------------------------------------------ COLD OPEN
    vid(0.0, M(*BACKYARD), ss=1.0, mv='in', grade='warm')
    cut(w(0, 'could'), 'lawndart.png', h=640, rot=-8, label='COULD PIERCE A SKULL', label_at='pierce', label_xy=(W / 2, 140), cap=True)
    cut(ls(1), 'gilbert.png', h=600, label='CAME WITH REAL URANIUM', label_at='uranium', label_xy=(W / 2, 140), cap=True)
    cut(ls(2), 'aquadots.png', h=520, label='COLORFUL BEADS...', label_at='colorful', label_xy=(W / 2, 140), cap=True)
    big(w(2, 'date'), [('A', WHITE, 110), ('DATE-RAPE DRUG', RED, 190, 'date'), ('INSIDE CHILDREN', WHITE, 120, 'inside')], bg='dark')
    sh(ls(3), 'thumb', prods=[(F('lawndart.png'), 400, 650, 380, 0.0), (F('gilbert.png'), 960, 660, 400, 0.12), (F('aquadots.png'), 1510, 640, 330, 0.24)], arrow=(700, 360, 880, 480),
       hook='not a toy.', credit='Images: Wikimedia Commons (see credits) / U.S. CPSC')
    toon(ls(4), 'subcta', like_at='like', sub_at='subscribe', title='BEFORE WE OPEN THE TOY BOX...')
    vid(w(4, 'one'), M(*TOYS), ss=3.0, mv='r', label='STILL IN YOUR ATTIC?', label_at='attic')
    sh(T.TITLE_START - 0.05, 'title', red='DANGEROUS', subj='TOYS')

    # ------------------------------------------------------------ #1 LAWN DARTS
    item(ls(5), 1, 'LAWN', 'DARTS', '1988')
    vid(w(5, 'looked'), M(*BACKYARD), ss=2.0, mv='in', grade='warm', label='PURE SUMMER FUN', label_at='summer')
    photo(ls(6), 'c_Lawndarts.', bg='blur', label='LAWN DARTS', label_at='lawn')
    photo(w(6, 'might'), 'c_Jarts_Canada', bg='blur', note='"Jarts"', note_at='jarts', rot=1.4)
    cut(ls(7), 'lawndart.png', h=700, rot=-30, label='ABOUT A FOOT LONG', label_at='foot', label_xy=(W / 2, 140))
    photo(w(7, 'weighted'), 'c_Lawndart.', bg='pixel', zoomto=(0.5, 0.5, 1.6, 0.0), top='A WEIGHTED METAL SPIKE', top_at='weighted')
    photo(ls(8), 'c_Lawndartsthrow', bg='blur', label='THROWN UNDERHAND', label_at='underhand')
    toon(w(8, 'high'), 'dart', throw_at=0.0, fly=1.6, l1='HIGH INTO THE AIR', l1_at='high', l2='LAND IT IN THE RING', l2_at='ring')
    photo(w(8, 'plastic'), 'c_2025_08_05_Lawn_Darts_1_', bg='blur', label='A PLASTIC RING ON THE GRASS', label_at='ring')
    toon(ls(9), 'dart', throw_at=-0.6, fly=1.4, l1='WHAT GOES UP...', l1_at='what', l2='COMES DOWN. POINT FIRST.', l2_at='point')
    photo(ls(10), 'c_Lawn_darts_1810112331', bg='blur', top='AS EARLY AS 1970', top_at='1970')
    big(w(10, 'the'), [('THE GOVERNMENT', WHITE, 120), ('MOVED TO', WHITE, 100), ('BAN THEM', RED, 230, 'ban')], bg='navy')
    big(ls(11), [('A', WHITE, 110), ('COMPROMISE', YEL, 220, 'compromise')], bg='navy')
    big(ls(12), [('STILL', WHITE, 150), ('SOLD', YEL, 280, 'sold')], bg='dark')
    lst(w(12, 'only'), 'THE COMPROMISE', [('ADULTS ONLY', 'adults'), ('WARNING LABELS', 'warning')], size=110)
    vid(w(12, 'not'), M(*STORE), ss=5.0, mv='in', label='NOT IN TOY STORES', label_at='toy')
    big(ls(13), [("IT DIDN'T", WHITE, 150), ('WORK.', RED, 300, 'work')], bg='dark')
    big(ls(14), [('APRIL 5TH', WHITE, 150), ('1987', YEL, 280, '1987')], bg='navy')
    case(w(14, 'seven'), 'APRIL 5, 1987', [('NAME', 'MICHELE SNOW', 'michele'), ('AGE', '7', 'seven'), ('PLACE', 'HER BACKYARD', 0.3)])
    vid(w(14, 'playing'), M(*BACKYARD), ss=8.0, mv='in', grade='desat', label='PLAYING IN HER BACKYARD', label_at='backyard')
    mp(w(14, 'riverside'), kind='us', states=['California'], hl_at='riverside', title='RIVERSIDE, CALIFORNIA', pins=[(-117.4, 33.95, 'RIVERSIDE', 'riverside')])
    vid(ls(15), M(*BACKYARD), ss=4.0, mv='in', grade='desat', label='A DART THROWN BY ANOTHER CHILD', label_at='thrown')
    toon(w(15, 'came'), 'dart', throw_at=-1.2, fly=1.4, l1='', l2='IT STRUCK HER HEAD', l2_at='struck')
    big(ls(16), [('SHE', WHITE, 130), ('DIED.', RED, 300, 'died')], bg='dark')
    vid(ls(17), M(*SAD), ss=1.0, mv='in', grade='desat', label='HER FATHER, DAVID SNOW', label_at='father')
    case(w(17, 'aerospace'), 'DAVID SNOW', [('JOB', 'AEROSPACE ENGINEER', 'aerospace'), ('MISSION', 'INVESTIGATE', 'investigating')])
    vid(ls(18), M(*STORE), ss=2.0, mv='in', label='STILL EASY TO BUY', label_at='easy')
    big(w(18, 'despite'), [('DESPITE', WHITE, 130), ('ALL THE RULES', YEL, 190, 'rules')], bg='dark')
    vid(ls(19), M(*NEWS), ss=2.0, mv='in', label="THE GOVERNMENT'S INJURY COUNT", label_at='injury')
    big(w(19, 'far'), [('FAR TOO', WHITE, 140), ('LOW', RED, 300, 'low')], bg='maroon')
    vid(ls(20), M(*NEWS), ss=6.0, mv='in', label='THE CPSC ESTIMATED...', label_at='estimated')
    sh(w(20, 'between'), 'timeline', title='LAWN DART INJURIES', events=[('1978', 'COUNT STARTS', '1978'), ('1986', 'COUNT ENDS', '1986')])
    stat(w(20, '6100'), [('6,100', 'TREATED IN\nEMERGENCY ROOMS', RED, '6100')], size=230, xshift=120, credit=CPSC)
    vid(w(20, 'lawn'), M(*HOSP), ss=1.0, mv='in', grade='cold', label='LAWN DART INJURIES', label_at='injuries')
    stat(ls(21), [('81%', 'WERE UNDER\n15 YEARS OLD', YEL, '81')], size=300, xshift=60, credit=CPSC)
    vid(ls(22), M(*LAPTOP), ss=3.0, mv='in', label='LETTERS. EVIDENCE.', label_at='letters')
    big(w(22, 'pushed'), [('A FULL', WHITE, 140), ('BAN', RED, 320, 'ban')], bg='navy')
    big(ls(23), [('DECEMBER 1988', YEL, 150, 'december'), ('HE GOT IT.', WHITE, 170, 'got')], bg='navy')
    photo(w(23, 'lawn'), 'c_Lawndarts.', bg='pixel', stamp='BANNED', stamp_at='banned', stamp_xy=(W * 0.5, H * 0.55), stamp_size=170, credit=CR(F('c_Lawndarts.')))
    mp(ls(24), kind='canada', hl=['CAN'], hl_at='canada', title='CANADA FOLLOWED · 1989')
    vid(ls(25), M(*BACKYARD), ss=6.0, mv='in', label='EVEN TODAY', label_at='today')
    big(w(25, 'if'), [('FIND OLD LAWN DARTS?', WHITE, 110, 'find'), ('DESTROY THEM', RED, 200, 'destroy')], bg='dark', credit=CPSC)
    cut(ls(26), 'lawndart.png', h=620, rot=-20, label='SOLD TO ADULTS', label_at='adults', label_xy=(W / 2, 140))
    teaser(ls(27), sil=F('gilbert.png'))

    # ------------------------------------------------------------ #2 GILBERT U-238 ATOMIC ENERGY LAB
    item(ls(28), 2, 'U-238 ATOMIC', 'ENERGY LAB', '1950')
    pv(w(28, 'the'), 'penneys_toys', 9.4, label='VINTAGE TOY COMMERCIAL', label_at=0.2)
    photo(w(28, 'one'), 'c_Erector_Set_Ad_1922', bg='blur', label='A.C. GILBERT COMPANY', label_at='biggest')
    photo(ls(29), 'c_Early_Erector_set', bg='blur', label='FAMOUS FOR THE ERECTOR SET', label_at='erector')
    nr(w(29, 'launched'), label='THE ATOMIC AGE · 1950s NEWSREEL', label_at=0.2)
    photo(ls(30), 'c_Atomic_Energy_Laboratory', bg='blur', label='GILBERT U-238 ATOMIC ENERGY LAB', label_at='gilbert')
    toon(ls(31), 'atom', geiger_at='geiger', cloud_at=99, spin_at=99, ore_at=99, title='INSIDE THE BOX')
    photo(w(31, 'geiger'), 'c_Geiger_counter_in_use', bg='blur', label='A WORKING GEIGER COUNTER', label_at='working', credit=CR(F('c_Geiger_counter_in_use')) + ILL)
    photo(ls(32), 'c_Gilbert_cloud_chamber', bg='blur', label="GILBERT'S CLOUD CHAMBER", label_at='cloud')
    photo(w(32, 'particles'), 'c_Uranium_glaze_in_a_cloud_chamber', bg='pixel', label='PARTICLES STREAKING THROUGH THE AIR', label_at='streak', credit=CR(F('c_Uranium_glaze_in_a_cloud_chamber')) + ILL)
    photo(ls(33), 'c_Spinthariscope.', bg='blur', label='A SPINTHARISCOPE', label_at='spinthariscope')
    photo(w(33, 'a', 1), 'c_Spinthariscope_cutway', bg='pixel', note='tiny flashes\nof radiation', note_at='flashes')
    toon(ls(34), 'atom', geiger_at=-2, cloud_at=-2, spin_at=-2, ore_at='four', title='INSIDE THE BOX')
    photo(w(34, 'real'), 'c_GILBERT_nuclear', bg='blur', label='REAL URANIUM ORE', label_at='uranium')
    big(ls(35), [("THAT'S RIGHT.", WHITE, 110), ('URANIUM.', YEL, 250, 'uranium'), ("IN A CHILDREN'S TOY", RED, 120, 'children')], bg='dark')
    photo(ls(36), "c_Gilbert_s_Atomic_Energy_Lab", bg='blur', label='RADIOACTIVE SOURCES', label_at='radioactive')
    big(w(36, 'comic'), [('A COMIC BOOK:', WHITE, 100, 'comic'), ('"LEARN HOW DAGWOOD', YEL, 120, 'learn'), ('SPLITS THE ATOM"', YEL, 130, 'splits')], bg='navy')
    photo(ls(37), 'c_World_War_II_Museum', bg='blur', label='A GOVERNMENT MANUAL', label_at='government')
    photo(w(37, 'prospecting'), 'c_Pitchblende_Shinarump', bg='blur', label='PROSPECTING FOR URANIUM', label_at='prospecting', credit=CR(F('c_Pitchblende_Shinarump')) + ILL)
    nr(ls(38), label='BACK THEN...', label_at='back')
    stat(w(38, '10000'), [('$10,000', 'GOVERNMENT\nBONUS', GREEN, '10000')], size=210, xshift=120)
    photo(w(38, 'discoveries'), 'c_Hot_uraninite', bg='pixel', label='FOR HIGH-GRADE URANIUM ORE', label_at='high', credit=CR(F('c_Hot_uraninite')) + ILL)
    big(ls(39), [('THE DREAM', WHITE, 130), ('WAS REAL', YEL, 200, 'real')], bg='navy')
    toon(w(39, 'a', 1), 'atom', geiger_at=0.0, cloud_at=99, spin_at=99, ore_at=0.3, title='A KID COULD GET RICH')
    stat(ls(40), [('$49.50', 'THE PRICE\nIN 1950', YEL, '49')], size=230, xshift=100)
    big(w(40, 'hundreds'), [('HUNDREDS', YEL, 220, 'hundreds'), ("OF DOLLARS IN TODAY'S MONEY", WHITE, 80, 'today')], bg='dark')
    big(ls(41), [('THE PRICE', WHITE, 140), ('KILLED IT', RED, 260, 'killed')], bg='maroon')
    stat(ls(42), [('< 5,000', 'KITS\nSOLD', YEL, '5000')], size=230, xshift=100, countup=False)
    photo(w(42, 'within'), 'c_Atomic_Energy_Laboratory', bg='pixel', zoomto=(0.5, 0.5, 1.5, 0.0), top='GONE WITHIN ABOUT TWO YEARS', top_at='within')
    big(ls(43), [("NOW HERE'S", WHITE, 140), ('THE TWIST', YEL, 240, 'twist')], bg='dark')
    nr(ls(44), label='EXPERTS SAY...', label_at='experts')
    big(w(44, 'fairly'), [('RADIATION:', WHITE, 120), ('FAIRLY LOW', GREEN, 220, 'fairly'), ('IF USED AS DIRECTED', WHITE, 90, 'directed')], bg='navy')
    toon(ls(45), 'atom', geiger_at=-2, cloud_at=99, spin_at=99, ore_at=-2, title='THE REAL DANGER')
    big(w(45, 'handling'), [('HANDLING THE ORE', WHITE, 110, 'handling'), ('THEN EATING', YEL, 150, 'eating'), ('A SANDWICH', RED, 170, 'sandwich')], bg='dark')
    photo(ls(46), 'c_GILBERT_nuclear', bg='pixel', zoomto=(0.5, 0.45, 1.4, 0.0), top='TODAY: A COLLECTOR ITEM', top_at='today')
    stat(w(46, 'thousands'), [('$1000s', 'FOR A\nCOMPLETE SET', YEL, 'thousands')], size=230, xshift=100, countup=False)
    cut(ls(47), 'gilbert.png', h=560, label='URANIUM IN A TOY BOX', label_at='uranium', label_xy=(W / 2, 140))
    big(ls(48), [('NO RADIATION', WHITE, 120, 'radiation'), ('NEEDED', YEL, 200, 'need')], bg='dark')
    teaser(w(48, 'it'), sil=F('clacker.png'), kicker='NEXT UP')

    # ------------------------------------------------------------ #3 CLACKERS
    item(ls(49), 3, 'CLICK-CLACK', 'CLACKERS', '1971')
    pv(w(49, 'craze'), 'loop_a_lot', 22.6, label='A NEW CRAZE', label_at='craze')
    photo(ls(50), 'c_Kinderen_met_klik_klak', bg='blur', label='CLACKERS', label_at='clackers', credit=CR(F('c_Kinderen_met_klik_klak')) + ' · 1971')
    cut(ls(51), 'clacker.png', h=620, label='TWO HARD BALLS ON A STRING', label_at='two', label_xy=(W / 2, 140))
    toon(w(51, 'ring'), 'clack', crack_at=99, l0='A RING IN THE MIDDLE')
    toon(ls(52), 'clack', crack_at=99, l0='UP AND DOWN')
    photo(w(52, 'faster'), 'c_Mensen_met_een_klik_klak_Amsterdam_Bestanddeelnr_924_8383', bg='blur', label='FASTER AND FASTER', label_at='faster')
    toon(ls(53), 'clack', crack_at=99, l0='CLACK! CLACK! CLACK!')
    photo(ls(54), 'c_Mensen_met_een_klik_klak_Amsterdam_Bestanddeelnr_924_8385', bg='blur', label='KIDS LOVED THEM', label_at='loved')
    photo(w(54, 'had'), 'c_1971_07_Gardameer', bg='blur', label='EVERYWHERE', label_at='everywhere')
    big(ls(55), [('EARLY CLACKERS:', WHITE, 110), ('GLASS', RED, 260, 'glass')], bg='dark')
    photo(w(55, 'others'), 'c_Kliklak_02', bg='blur', label='OTHERS: HARD PLASTIC', label_at='hard', credit=CR(F('c_Kliklak_02')) + ILL)
    toon(ls(56), 'clack', crack_at=99, l0='THOUSANDS OF HITS')
    big(w(56, 'they'), [("THEY DON'T", WHITE, 130), ('ALWAYS SURVIVE', RED, 180, 'survive')], bg='dark')
    toon(ls(57), 'clack', crack_at='shatter', l1='SHATTERED', l2='SHARP FRAGMENTS')
    big(ls(58), [("RIGHT AT A CHILD'S", WHITE, 110), ('FACE', YEL, 220, 'face'), ('AND EYES', RED, 220, 'eyes')], bg='dark')
    vid(ls(59), M(*KIDS), ss=2.0, mv='in', grade='desat', label='HIT BY THE BALLS THEMSELVES', label_at='hit')
    photo(w(59, 'swinging'), 'c_Mensen_met_een_klik_klak_Amsterdam_Bestanddeelnr_924_8387', bg='pixel', note='out of\ncontrol', note_at='control')
    big(ls(60), [('SCHOOLS', WHITE, 140), ('BANNED THEM', RED, 200, 'banning')], bg='maroon')
    sh(w(60, 'and'), 'timeline', title='CLACKERS', events=[('1971', 'NEW SAFETY RULES', '1971')])
    doc(w(60, 'requirements'), 'c_Kliklak_01', top='NEW SAFETY REQUIREMENTS', top_at='requirements') if False else big(w(60, 'requirements'), [('NEW SAFETY', WHITE, 130), ('REQUIREMENTS', YEL, 190, 'requirements')], bg='navy')
    vid(ls(61), M(*NEWS), ss=4.0, mv='in', label='TODAY, U.S. LAW...', label_at='law')
    big(w(61, 'banned'), [('A BANNED', WHITE, 120, 'banned'), ('HAZARDOUS PRODUCT', RED, 150, 'hazardous'), ('UNLESS THEY PASS TESTS', WHITE, 80, 'unless')], bg='dark')
    sh(ls(62), 'timeline', title='AS LATE AS', events=[('1985', 'U.S. MARSHALS SEIZE CLACKERS', '1985')])
    mp(w(62, 'seized'), kind='us', states=['Arizona'], hl_at='phoenix', title='PHOENIX, ARIZONA', pins=[(-112.07, 33.45, 'PHOENIX', 'phoenix')])
    cut(ls(63), 'clacker.png', h=560, rot=8, label='TWO BALLS AND A STRING', label_at='two', label_xy=(W / 2, 140))
    vid(ls(64), M(*DOLL), ss=1.0, mv='in', label='EVEN MORE INNOCENT', label_at='innocent')
    big(w(64, 'it'), [('A BABY DOLL', WHITE, 160, 'baby')], bg='dark')
    teaser(ls(65), sil=None, kicker='AND IT WAS HUNGRY')

    # ------------------------------------------------------------ #4 CABBAGE PATCH SNACKTIME KIDS
    item(ls(66), 4, 'CABBAGE PATCH', 'SNACKTIME KIDS', '1996')
    vid(w(66, 'cabbage'), M(*DOLL), ss=3.0, mv='in', label='A NEW CABBAGE PATCH DOLL', label_at='cabbage')
    vid(w(66, 'just'), M(*XMAS), ss=2.0, mv='in', grade='warm', label='JUST IN TIME FOR CHRISTMAS', label_at='christmas')
    big(ls(67), [('THE', WHITE, 110), ('SNACKTIME KIDS', YEL, 200, 'snacktime')], bg='navy')
    big(ls(68), [('SHE COULD', WHITE, 140), ('EAT', RED, 320, 'eat')], bg='dark')
    toon(ls(69), 'doll', mode='snack', at='snacks', l1='HER PLASTIC SNACKS')
    lst(w(69, 'carrot'), 'HER SNACKS', [('A CARROT', 'carrot'), ('A COOKIE', 'cookie'), ('A FRENCH FRY', 'french')], size=110)
    toon(ls(70), 'doll', mode='snack', at=-0.8, l1='MOTORIZED ROLLERS')
    big(ls(71), [('JUST ONE', WHITE, 140), ('PROBLEM', RED, 250, 'problem')], bg='dark')
    big(ls(72), [("IT COULDN'T TELL", WHITE, 130), ('THE DIFFERENCE', YEL, 200, 'difference')], bg='dark')
    toon(w(72, 'little'), 'doll', mode='hair', at='girl', l1='A PLASTIC CARROT... OR HAIR')
    big(ls(73), [('OR HER', WHITE, 140), ('FINGER', RED, 300, 'finger')], bg='dark')
    vid(ls(74), M(*PARENTS), ss=2.0, mv='in', grade='desat', label='REPORTS STARTED COMING IN', label_at='reports')
    toon(w(74, 'kids'), 'doll', mode='hair', at=-0.5, l1='HAIR PULLED IN', l2='ALL THE WAY TO THE SCALP', l2_at='scalp')
    big(ls(75), [('FINGERS', YEL, 200, 'fingers'), ('TRAPPED', RED, 240, 'trapped')], bg='dark')
    big(ls(76), [('NO', RED, 260, 'no'), ('OFF SWITCH', WHITE, 170, 'off')], bg='dark')
    toon(w(76, 'to'), 'doll', mode='hair', at=-1.0, l1='TO STOP IT...', l2='REMOVE HER BACKPACK', l2_at='backpack')
    vid(ls(77), M(*NEWS), ss=6.0, mv='in', label='END OF 1996', label_at='end')
    big(w(77, 'warning'), [('WARNING', YEL, 230, 'warning'), ('LABELS', WHITE, 170, 'labels')], bg='navy', credit=CPSC)
    vid(ls(78), M(*NEWS), ss=3.0, mv='in', label='THE CPSC SAID...', label_at='cpsc')
    stat(w(78, 'around'), [('700,000', 'MADE', YEL, '700000')], size=240, xshift=100, credit=CPSC)
    stat(w(78, 'about'), [('500,000', 'SOLD', RED, '500000')], size=240, xshift=100, credit=CPSC)
    big(ls(79), [('LABELS', WHITE, 140), ("WEREN'T ENOUGH", RED, 190, 'enough')], bg='dark')
    sh(w(79, 'january'), 'timeline', title='DAYS LATER', events=[('DEC 31, 1996', 'WARNING LABELS', 0.0), ('JAN 1997', 'PULLED FROM STORES', 'january')])
    vid(w(79, 'pulled'), M(*STORE), ss=3.0, mv='in', label='PULLED FROM EVERY STORE IN AMERICA', label_at='every')
    stat(ls(80), [('$40', 'FULL CASH\nREFUND', GREEN, '40')], size=300, xshift=60)
    big(ls(81), [('A DOLL THAT', WHITE, 120), ('EATS HAIR', RED, 230, 'eats')], bg='dark')
    teaser(ls(82), sil=F('skydancer.png'))

    # ------------------------------------------------------------ #5 SKY DANCERS
    item(ls(83), 5, 'SKY', 'DANCERS', '2000')
    vid(w(83, 'launched'), M(*TOYS), ss=4.0, mv='in', label='IT LOOKED MAGICAL', label_at='magical')
    cut(ls(84), 'skydancer.png', h=760, label='SKY DANCERS', label_at=0.05, label_xy=(W / 2, 120))
    cut(ls(85), 'skydancer.png', h=820, rot=6, label='BIG FOAM WINGS', label_at='foam', label_xy=(W / 2, 120))
    toon(w(85, 'standing'), 'fly', launch_at=99, l1='ON A LAUNCHER')
    toon(ls(86), 'fly', launch_at='fly', fly=2.0, l1='PULL THE STRING', l2='LIKE A HELICOPTER')
    cut(w(86, 'twirling'), 'skydancer.png', h=800, rot=-6, label='TWIRLING LIKE A HELICOPTER', label_at='twirling', label_xy=(W / 2, 120))
    big(ls(87), [('AT LEAST, THAT', WHITE, 110), ('WAS THE IDEA', YEL, 190, 'idea')], bg='dark')
    toon(ls(88), 'fly', launch_at=-0.6, fly=2.6, l1='NOBODY COULD CONTROL IT', l2='HARD PLASTIC WINGS')
    big(ls(89), [('THEY FLEW', WHITE, 140), ('SIDEWAYS', YEL, 230, 'sideways')], bg='dark')
    lst(w(89, 'into'), 'SKY DANCERS FLEW...', [('INTO WALLS', 'walls'), ('INTO FURNITURE', 'furniture'), ('INTO FACES', 'faces')], size=100)
    cut(ls(90), 'skydancer.png', h=720, rot=-8, stamp='HARD PLASTIC', stamp_at='hard', stamp_xy=(W / 2 + 300, H / 2 + 160), stamp_size=100)
    stat(ls(91), [('170', 'REPORTS OF DOLLS\nHITTING PEOPLE', YEL, '170')], size=300, xshift=60, credit=CPSC)
    vid(w(91, 'reports'), M(*KIDS), ss=4.0, mv='in', grade='desat', label='HITTING PEOPLE', label_at='hitting')
    stat(ls(92), [('150', 'INJURIES', RED, '150')], size=320, xshift=40, credit=CPSC)
    lst(ls(93), 'THE INJURIES', [('SCRATCHED CORNEAS', 'scratched'), ('TEMPORARY BLINDNESS', 'temporary'), ('BROKEN TEETH', 'broken')], size=92)
    lst(ls(94), 'THE INJURIES', [('A MILD CONCUSSION', 'mild'), ('A BROKEN RIB', 'broken'), ('FACIAL CUTS · STITCHES', 'cuts')], size=92)
    vid(w(94, 'cuts'), M(*HOSP), ss=8.0, mv='in', grade='cold', label='CUTS THAT NEEDED STITCHES', label_at='stitches')
    big(ls(95), [("HERE'S THE", WHITE, 120), ('FRUSTRATING PART', YEL, 180, 'frustrating')], bg='dark')
    big(w(95, 'other'), [('OTHER FLYING DOLLS', WHITE, 110, 'other'), ('ALREADY RECALLED', RED, 170, 'recalled')], bg='dark')
    sh(ls(96), 'timeline', title='OTHER FLYING DOLLS RECALLED', events=[('1997', 'RECALL', '1997'), ('1998', 'RECALL', '1998')], credit=CPSC)
    vid(w(96, 'similar'), M(*STORE), ss=8.0, mv='in', label='SIMILAR TOYS, OTHER COMPANIES', label_at='similar')
    big(w(96, 'same'), [('THE EXACT', WHITE, 130), ('SAME PROBLEM', YEL, 200, 'same')], bg='navy')
    vid(ls(97), M(*STORE), ss=6.0, mv='in', label='STAYED ON SHELVES FOR YEARS', label_at='shelves')
    head(ls(98), 'U.S. CPSC · RECALL', 'JUNE 2000', 'CPSC, Galoob Toys Inc. announce recall of Sky Dancers flying dolls', img='cpsc_sky_00134_0', stamp='RECALLED', stamp_at='recall', size=58)
    cut(w(98, 'finally'), 'skydancer.png', h=760, rot=5, stamp='RECALLED', stamp_at='recall', stamp_xy=(W / 2 + 260, H / 2 + 160), stamp_size=120)
    stat(ls(99), [('8.9 MILLION', 'DOLLS\nRECALLED', RED, '8.9')], size=190, xshift=140, credit=CPSC)
    big(ls(100), [('GALOOB PAID', WHITE, 120), ('$400,000', YEL, 230, '400000'), ('PENALTY', WHITE, 130, 'penalty')], bg='navy')
    vid(w(100, 'because'), M(*NEWS), ss=12.0, mv='in', label='THE CPSC SAID...', label_at='cpsc')
    big(w(100, 'waited'), [('WAITED TOO LONG', RED, 160, 'waited'), ('TO REPORT INJURIES', WHITE, 110, 'report')], bg='dark', credit=CPSC)
    cut(ls(101), 'skydancer.png', h=700, rot=4, label='HURT THE OUTSIDE OF YOUR BODY', label_at='outside', label_xy=(W / 2, 120))
    teaser(ls(102), sil=F('magnetix.png'))

    # ------------------------------------------------------------ #6 MAGNETIX
    item(ls(103), 6, 'MAGNETIX', 'BUILDING SETS', '2006')
    photo(ls(104), 'c_Magnetix_Translucents_180pc', bg='blur', label='PLASTIC RODS AND SHAPES', label_at='plastic')
    photo(w(104, 'magnets'), 'c_Magnetix_Translucent_Curves', bg='pixel', note='small, powerful\nmagnets inside', note_at='magnets')
    photo(ls(105), 'c_Magnetix_Ball_Tower', bg='blur', label='TOWERS. BRIDGES.', label_at='towers')
    vid(w(105, 'anything'), M(*TOYS), ss=6.0, mv='in', label='ANYTHING THEY COULD IMAGINE', label_at='imagine')
    big(ls(106), [('A HIDDEN', WHITE, 140), ('FLAW', RED, 280, 'flaw')], bg='dark')
    photo(w(106, 'over'), 'c_Cpscmagnetixtoyrecall', bg='pixel', label='MAGNETS COULD FALL OUT', label_at='fall')
    vid(ls(107), M(*TODDLER), ss=2.0, mv='in', label='TO A TODDLER...', label_at='toddler')
    big(w(107, 'looks'), [('LOOKS LIKE', WHITE, 140), ('CANDY', YEL, 300, 'candy')], bg='dark')
    case(ls(108), 'NOVEMBER 2005', [('NAME', 'KENNY SWEET', 'kenny'), ('STATE', 'WASHINGTON', 'washington'), ('CONDITION', 'VERY SICK', 'sick')])
    mp(w(108, 'washington'), kind='us', states=['Washington'], hl_at='washington', title='WASHINGTON STATE')
    big(ls(109), [('NOT EVEN', WHITE, 140), ('2 YEARS OLD', YEL, 220, 'two')], bg='dark')
    cut(ls(110), 'magnetix.png', h=520, label='MAGNETS FROM A MAGNETIX SET', label_at='magnets', label_xy=(W / 2, 120), stamp='SWALLOWED', stamp_at='swallowed', stamp_xy=(W / 2 + 300, H / 2 + 170), stamp_size=100)
    big(ls(111), [("HERE'S WHY", WHITE, 140), ("IT'S SO DANGEROUS", RED, 180, 'dangerous')], bg='dark')
    toon(w(111, 'if'), 'magnets', mode='one', l1='ONE MAGNET: OFTEN PASSES')
    big(ls(112), [('BUT TWO', WHITE, 150), ('OR MORE?', RED, 230, 'more')], bg='dark')
    toon(w(112, 'magnets'), 'magnets', mode='two', attract_at='find', hole_at=99, l1='2+ MAGNETS FIND EACH OTHER')
    toon(ls(113), 'magnets', mode='two', attract_at=-1.0, hole_at='tear', l1='THEY CLAMP TOGETHER', l3='HOLES IN THE GUT')
    big(ls(114), [('KENNY', WHITE, 160), ('DIED.', RED, 300, 'died')], bg='dark')
    vid(ls(115), M(*NEWS), ss=14.0, mv='in', label='MARCH 2006', label_at='march')
    head(w(115, 'replacement'), 'U.S. CPSC', 'MARCH 2006', "Child's death prompts replacement program of magnetic building sets", img='cpsc_magx_07164_0', size=58)
    stat(w(115, '3.8'), [('3.8 MILLION', 'MAGNETIX SETS', YEL, '3.8')], size=190, xshift=140, credit=CPSC)
    stat(ls(116), [('4 MILLION+', 'SETS BY 2007', RED, '4')], size=210, xshift=120, countup=False, credit=CPSC)
    cut(w(116, 'more'), 'magnetix.png', h=480, label='MORE THAN 4 MILLION SETS', label_at='4', label_xy=(W / 2, 120))
    stat(ls(117), [('1', 'DEATH', RED, 'one')], size=300, xshift=60, credit=CPSC)
    stat(w(117, 'regulators'), [('27', 'SERIOUS INTESTINAL\nINJURIES', YEL, '27')], size=260, xshift=80, credit=CPSC)
    vid(w(117, 'serious'), M(*HOSP), ss=3.0, mv='in', grade='cold', label='27 CHILDREN', label_at='27')
    big(ls(118), [("IT WASN'T JUST", WHITE, 120), ('MAGNETIX', YEL, 230, 'magnetix')], bg='dark')
    cut(ls(119), 'polly.png', h=560, label='POLLY POCKET PLAY SETS', label_at='polly', label_xy=(W / 2, 120))
    stat(w(119, '2.4'), [('2.4 MILLION', 'PLAY SETS\nRECALLED', YEL, '2.4')], size=190, xshift=140, credit=CPSC)
    photo(w(119, 'because'), 'cpsc_polly_07039_3', bg='pixel', label='TINY MAGNETS INSIDE', label_at='magnets')
    big(ls(120), [('3 CHILDREN', YEL, 200, 'three'), ('NEEDED SURGERY', RED, 170, 'surgery')], bg='dark', credit=CPSC)
    vid(w(120, 'to'), M(*HOSP), ss=6.0, mv='in', grade='cold', label='TO REPAIR THEIR INTESTINES', label_at='repair')
    vid(ls(121), M(*TOYS), ss=2.0, mv='in', label='QUICK FAVOR', label_at='quick')
    big(w(121, 'you', 1), [("YOU'RE NOT", WHITE, 150), ('ALONE', YEL, 260, 'alone')], bg='dark')
    vid(w(121, 'and'), M(*KIDS), ss=6.0, mv='in', label='LEARNING SOMETHING TODAY?', label_at='learning')
    toon(w(121, 'hit'), 'subcta', like_at='like', sub_at='subscribe', title='QUICK FAVOR', sub='IT REALLY HELPS THE CHANNEL', sub_at2='really')
    vid(ls(122), M(*BAKING), ss=2.0, mv='in', grade='warm', label='IN AMERICAN HOMES SINCE 1963', label_at='1963')
    photo(w(122, 'american'), 'c_1970_s_easy_bake', bg='blur', label='SINCE 1963', label_at='1963')
    teaser(w(122, 'and'), sil=F('easybake.png'))

    # ------------------------------------------------------------ #7 EASY-BAKE OVEN
    item(ls(123), 7, 'EASY-BAKE', 'OVEN', '2007')
    photo(ls(124), 'c_Premier_model_Easy_Bake_oven', bg='blur', label='A REAL WORKING TOY OVEN', label_at='working')
    vid(w(124, 'bake'), M(*BAKING), ss=4.0, mv='in', grade='warm', label='TINY CAKES', label_at='cakes')
    photo(ls(125), 'c_The_first_three_versions', bg='blur', label='ONE OF THE MOST FAMOUS TOYS EVER', label_at='famous')
    photo(w(125, 'sold'), 'c_Father_and_daughter_w_Easy', bg='blur', label='SOLD FOR DECADES', label_at='decades', anim='slideR')
    cut(ls(126), 'easybake.png', h=640, label='2006: A NEW VERSION', label_at='new', label_xy=(W / 2, 120))
    big(ls(127), [('A DANGEROUS', WHITE, 130), ('DESIGN FLAW', RED, 220, 'design')], bg='dark')
    toon(w(127, 'small'), 'oven', heat_at=99, finger_at=99, title='A SMALL OPENING AT THE FRONT')
    toon(ls(128), 'oven', heat_at=99, finger_at='push', l1='AND GET STUCK')
    toon(ls(129), 'oven', heat_at=0.0, finger_at=-1.0, stuck=True, l0='HEATING ELEMENT', l1='FINGERS GET STUCK')
    head(ls(130), 'U.S. CPSC · RECALL', 'FEBRUARY 2007', 'Easy-Bake ovens recalled for repair due to entrapment and burn hazards', img='cpsc_ebake_07096_0', size=56)
    vid(w(130, 'hasbro'), M(*OVENV), ss=1.0, mv='in', label='HASBRO AND THE CPSC', label_at='hasbro')
    cut(w(130, 'repair'), 'easybake.png', h=600, label='A REPAIR PROGRAM', label_at='repair', label_xy=(W / 2, 120))
    stat(w(130, '985000'), [('985,000', 'OVENS', YEL, '985000')], size=230, xshift=100, credit=CPSC)
    vid(ls(131), M(*PARCEL), ss=2.0, mv='in', label='A RETROFIT KIT', label_at='retrofit')
    big(w(131, 'but'), [('THE REPORTS', WHITE, 130), ('KEPT COMING', RED, 200, 'kept')], bg='dark')
    big(ls(132), [('BY', WHITE, 120), ('JULY 2007', YEL, 220, 'july')], bg='navy')
    stat(w(132, '249'), [('249', 'CHILDREN\nCAUGHT', YEL, '249')], size=300, xshift=60, credit=CPSC)
    toon(w(132, 'hands'), 'oven', heat_at=0.0, finger_at=0.3, stuck=True, l0='HEATING ELEMENT', l1='HANDS OR FINGERS CAUGHT')
    stat(ls(133), [('77', 'BURNED', RED, '77')], size=320, xshift=40, credit=CPSC)
    vid(ls(134), M(*HOSP), ss=10.0, mv='in', grade='cold', label='A 5-YEAR-OLD GIRL', label_at='five')
    big(w(134, 'she'), [('A 5-YEAR-OLD GIRL', WHITE, 110, 0.0), ('PART OF HER FINGER', YEL, 150, 'part'), ('AMPUTATED', RED, 200, 'amputated')], bg='dark', credit=CPSC)
    big(ls(135), [('THE REPAIR', WHITE, 130), ('WAS NOT ENOUGH', RED, 180, 'enough')], bg='maroon')
    head(ls(136), 'U.S. CPSC · RECALL', 'JULY 2007', 'New Easy-Bake oven recall following partial finger amputation; consumers urged to return toy ovens', img='cpsc_ebake_07245_0', stamp='RECALLED', stamp_at='recalled', size=50)
    stat(w(136, 'told'), [('~1 MILLION', 'OVENS\nSENT BACK', RED, 'one')], size=200, xshift=130, countup=False, credit=CPSC)
    cut(ls(137), 'easybake.png', h=620, rot=-5, label='DESIGNED FOR CHILDREN', label_at='designed', label_xy=(W / 2, 120), stamp='BURNED CHILDREN', stamp_at='burned', stamp_xy=(W / 2 + 280, H / 2 + 170), stamp_size=90)
    big(ls(138), [('2007 WAS JUST', WHITE, 120), ('GETTING STARTED', YEL, 190, 'getting')], bg='dark')
    teaser(w(138, 'next'), sil=F('oscar.png'))

    # ------------------------------------------------------------ #8 MATTEL / FISHER-PRICE LEAD PAINT
    item(ls(139), 8, "MATTEL'S", 'LEAD PAINT TOYS', '2007')
    vid(w(139, 'millions'), M(*PARENTS), ss=3.0, mv='in', label='SUMMER 2007', label_at='summer')
    vid(w(139, 'what'), M(*TOYS), ss=10.0, mv='in', label="WHAT WAS REALLY ON THEIR KIDS' TOYS", label_at='really')
    head(ls(140), 'U.S. CPSC · RECALL', 'AUGUST 1, 2007', 'Fisher-Price recalls licensed character toys due to lead poisoning hazard', img='cpsc_fp_07257_1', stamp='RECALLED', stamp_at='recall', size=56)
    stat(ls(141), [('967,000', 'TOYS', YEL, '967000')], size=230, xshift=100, credit=CPSC)
    cut(w(141, 'including'), 'oscar.png', h=560, label='SESAME STREET TOYS', label_at='elmo', label_xy=(W / 2, 120))
    sh(w(141, 'big'), 'photos', items=[dict(img=F('cpsc_fp_07257_1'), label='SESAME STREET', label_at=0.0, at=0.0),
                                            dict(img=F('cpsc_fp_07257_0'), label='NICKELODEON', label_at='dora', at='big'),
                                            dict(img=F('cpsc_fp_07257_2'), label='RECALLED', label_at='dora', at='dora')],
       bg='dark', maxh=460, title='BELOVED CHARACTERS', credit='Images: U.S. CPSC')
    big(ls(142), [('THE PAINT', WHITE, 140), ('CONTAINED LEAD', RED, 200, 'lead')], bg='dark')
    photo(ls(143), 'c_Lead_Paint_cracking', bg='blur', label='BANNED FROM TOYS SINCE 1978', label_at='1978', credit=CR(F('c_Lead_Paint_cracking')) + ILL)
    big(w(143, 'banned'), [('BANNED FROM TOYS', WHITE, 120, 'banned'), ('SINCE 1978', YEL, 220, '1978')], bg='navy')
    toon(ls(144), 'lead', mouth_at='young', brain_at='brain', l2='BRAIN DAMAGE')
    vid(w(144, 'everything'), M(*TODDLER), ss=4.0, mv='in', label='EVERYTHING GOES IN THEIR MOUTHS', label_at='mouths')
    vid(ls(145), M(*FACTORY), ss=2.0, mv='in', label='MADE IN CHINA', label_at='china')
    big(w(145, 'lee'), [('LEE DER', YEL, 230, 'lee'), ('INDUSTRIAL', WHITE, 140, 'industrial')], bg='navy')
    vid(ls(146), M(*CHINA), ss=2.0, mv='in', label='A PAINT SUPPLIER', label_at='supplier')
    big(w(146, 'close'), [("THE CO-OWNER'S", WHITE, 110, 'co'), ('CLOSE FRIEND', YEL, 170, 'close'), ('"FAKE PAINT"', RED, 200, 'fake')], bg='dark')
    big(ls(147), [('A DARK', WHITE, 150), ('TURN', RED, 260, 'turn')], bg='dark')
    vid(ls(148), M(*CITYNIGHT), ss=4.0, mv='in', grade='desat', label='DAYS AFTER THE RECALL', label_at='days')
    vid(w(148, 'chinese'), M(*CHINA), ss=4.0, mv='in', grade='desat', label='CHINESE REPORTS', label_at='chinese')
    big(w(148, 'zhang'), [("LEE DER'S CO-OWNER", WHITE, 100, 'lee'), ('ZHANG SHUHONG', YEL, 170, 'zhang'), ('TOOK HIS OWN LIFE', RED, 130, 'own')], bg='dark')
    vid(ls(149), M(*NEWS), ss=5.0, mv='in', label='AUGUST 14, 2007', label_at='august')
    stat(ls(150), [('~9 MILLION', 'MORE TOYS\n(U.S.)', RED, 'nine')], size=210, xshift=120, countup=False, credit=CPSC)
    cut(w(150, 'polly'), 'polly.png', h=520, label='LOOSE MAGNETS', label_at='magnets', label_xy=(W / 2, 120))
    cut(ls(151), 'sarge.png', h=600, label='"SARGE" DIE-CAST CARS', label_at='sarge', label_xy=(W / 2, 120), stamp='LEAD PAINT', stamp_at='lead', stamp_xy=(W / 2 + 300, H / 2 + 160), stamp_size=100)
    big(ls(152), [('2007:', WHITE, 140), ('THE YEAR OF', WHITE, 120, 'year'), ('THE TOY RECALL', RED, 190, 'toy')], bg='maroon')
    vid(ls(153), M(*NEWS), ss=8.0, mv='in', label='2008: CONGRESS ACTS', label_at='congress')
    big(w(153, 'stricter'), [('MUCH STRICTER', YEL, 170, 'stricter'), ('LEAD LIMITS', WHITE, 160, 'lead')], bg='navy')
    vid(ls(154), M(*NEWS), ss=16.0, mv='in', label='2009', label_at='2009')
    stat(w(154, '2.3'), [('$2.3 MILLION', 'CIVIL\nPENALTY', YEL, '2.3')], size=180, xshift=150, credit=CPSC)
    photo(ls(155), 'c_Peinture_plomb', bg='blur', label='A HIDDEN POISON', label_at='hidden', credit=CR(F('c_Peinture_plomb')) + ILL)
    big(ls(156), [('THE POISON WAS', WHITE, 120), ('INSIDE THE TOY', RED, 190, 'inside')], bg='dark')
    teaser(w(156, 'because'), sil=F('aquadots.png'))

    # ------------------------------------------------------------ #9 AQUA DOTS / BINDEEZ
    item(ls(157), 9, 'AQUA DOTS', '(BINDEEZ)', '2007')
    vid(w(157, 'craft'), M(*TOYS), ss=8.0, mv='in', label='FLYING OFF THE SHELVES', label_at='flying')
    cut(ls(158), 'aquadots.png', h=520, label='AQUA DOTS', label_at='aqua', label_xy=(W / 2, 120))
    photo(w(158, 'in', 1), 'c_BindeezInTray', bg='blur', label='BINDEEZ · AUSTRALIA', label_at='bindeez')
    photo(ls(159), 'c_BindeezDesign.', bg='blur', label='ARRANGE THE BEADS', label_at='arrange')
    photo(w(159, 'spray'), 'c_BindeezDesignStudio', bg='pixel', note='spray with water\n= they stick', note_at='spray')
    big(ls(160), [('AUSTRALIA:', WHITE, 120), ('TOY OF THE YEAR', YEL, 190, 'toy')], bg='navy')
    vid(ls(161), M(*HOSP), ss=2.0, mv='in', grade='cold', label='NOVEMBER 2007', label_at='november')
    vid(w(161, 'children'), M(*DOCTOR), ss=1.0, mv='in', grade='cold', label='CHILDREN IN HOSPITALS', label_at='hospitals')
    vid(ls(162), M(*TODDLER), ss=10.0, mv='in', grade='desat', label='THEY HAD SWALLOWED BEADS', label_at='swallowed')
    lst(w(162, 'they'), 'AFTER SWALLOWING BEADS', [('DIZZY', 'dizzy'), ('UNCONSCIOUS', 'unconscious'), ('COMAS', 'comas')], size=110)
    big(ls(163), [('THE ANSWER WAS', WHITE, 120), ('INSIDE THE BEADS', YEL, 180, 'inside')], bg='dark')
    toon(ls(164), 'ghb', mode='swap', a_at='chemical', b_at=99)
    big(ls(165), [('SWAPPED SOMEWHERE IN', WHITE, 100, 'swapped'), ('THE SUPPLY CHAIN', YEL, 170, 'supply')], bg='dark')
    toon(w(165, 'cheaper'), 'ghb', mode='swap', a_at=-1, b_at=0.4)
    big(ls(166), [('THE HUMAN BODY', WHITE, 130, 'human'), ('BREAKS IT DOWN', YEL, 180, 'breaks')], bg='navy')
    toon(w(166, '14'), 'ghb', mode='body', a_at=0.0, b_at='ghb')
    big(ls(167), [('THE', WHITE, 110), ('DATE-RAPE', RED, 250, 'date'), ('DRUG', WHITE, 200, 'drug')], bg='dark')
    vid(ls(168), M(*TODDLER), ss=6.0, mv='in', grade='desat', label='LIKE SWALLOWING A SEDATIVE', label_at='sedative')
    vid(ls(169), M(*NEWS), ss=18.0, mv='in', label='NOVEMBER 7, 2007', label_at='november')
    head(w(169, 'spin'), 'U.S. CPSC · RECALL', 'NOVEMBER 7, 2007', 'Spin Master recalls Aqua Dots — children became unconscious after swallowing beads', img='cpsc_aqua_08074_0', stamp='RECALLED', stamp_at='recalled', size=54)
    stat(w(169, '4.2'), [('4.2 MILLION', 'KITS IN THE U.S.', RED, '4.2')], size=190, xshift=140, credit=CPSC)
    stat(ls(170), [('$17-$30', 'PER KIT', YEL, '17')], size=230, xshift=100, countup=False, credit=CPSC)
    big(ls(171), [('THE CHILDREN', WHITE, 130), ('RECOVERED', GREEN, 240, 'recovered')], bg='navy')
    vid(ls(172), M(*NEWS), ss=20.0, mv='in', label='2012', label_at='2012')
    big(w(172, '1.3'), [('SPIN MASTER PAID', WHITE, 110), ('$1.3 MILLION', YEL, 200, '1.3')], bg='navy', credit=CPSC)
    big(w(172, 'failing'), [('FOR FAILING TO REPORT', WHITE, 110, 'failing'), ('FAST ENOUGH', RED, 200, 'fast')], bg='dark', credit=CPSC)
    cut(ls(173), 'aquadots.png', h=480, rot=-5, stamp='DRUGS CHILDREN', stamp_at='drugs', stamp_xy=(W / 2 + 260, H / 2 + 150), stamp_size=100)
    big(ls(174), [('NOT SOLD', WHITE, 140), ('TO CHILDREN', YEL, 200, 'children')], bg='dark')
    teaser(w(174, 'and'), sil=F('bucky.png'))

    # ------------------------------------------------------------ #10 BUCKYBALLS
    item(ls(175), 10, 'BUCKYBALLS', 'MAGNET SETS', '2012')
    cut(w(175, 'viral'), 'bucky.png', h=560, label='BUCKYBALLS', label_at='buckyballs', label_xy=(W / 2, 120))
    toon(ls(177), 'bucky', mode='cube', l1_at='216')
    photo(ls(178), 'c_Magnetkugel_objekte', bg='blur', label='CUBES. CHAINS. SHAPES.', label_at='cubes', credit=CR(F('c_Magnetkugel_objekte')) + ' (similar magnet set)')
    photo(ls(179), 'cpsc_bucky_13168_0', bg='blur', note='"not for\nchildren"', note_at='not')
    big(w(179, 'printed'), [('WARNINGS ON', WHITE, 130), ('THE PACKAGING', YEL, 190, 'packaging')], bg='dark')
    vid(ls(180), M(*KIDS), ss=3.0, mv='in', label='CHILDREN FOUND THEM ANYWAY', label_at='found')
    vid(ls(181), M(*TODDLER), ss=1.0, mv='in', label='SWALLOWED LIKE CANDY', label_at='candy')
    vid(ls(182), M(*KIDS), ss=8.0, mv='in', label='TEENAGERS', label_at='teenagers')
    toon(w(182, 'fake'), 'bucky', mode='tongue', l1='FAKE TONGUE & LIP PIERCINGS', l1_at=0.0)
    big(w(182, 'until'), [('ONE SLIPPED DOWN', WHITE, 130, 'slipped'), ('THEIR THROAT', RED, 220, 'throat')], bg='dark')
    big(ls(183), [('JUST LIKE', WHITE, 140), ('MAGNETIX', YEL, 250, 'magnetix')], bg='dark')
    toon(w(183, 'two'), 'magnets', mode='two', attract_at='find', hole_at=99, l1='2+ SWALLOWED MAGNETS')
    big(w(183, 'tear'), [('TEARING THROUGH', WHITE, 120), ('THE INTESTINES', RED, 190, 'intestines')], bg='dark')
    vid(ls(184), M(*NEWS), ss=22.0, mv='in', label='THE CPSC ESTIMATED...', label_at='estimated')
    stat(w(184, '2900'), [('2,900', 'ER VISITS\n2009-2013', RED, '2900')], size=260, xshift=80, credit=CPSC)
    vid(w(184, 'high'), M(*XRAY), ss=1.0, mv='in', grade='cold', label='HIGH-POWERED MAGNETS', label_at='high')
    head(ls(185), 'U.S. CPSC', 'JULY 2012', 'CPSC sues Maxfield and Oberton over hazardous Buckyballs and Buckycube desk toys', img='cpsc_bucky_13168_0', size=54)
    photo(w(185, 'sued'), 'cpsc_bucky_13168_1', bg='blur', label='THE COMPANY BEHIND BUCKYBALLS', label_at='company')
    big(w(185, 'to'), [('TO FORCE', WHITE, 140), ('A RECALL', RED, 230, 'recall')], bg='dark')
    big(ls(186), [('THE COMPANY', WHITE, 130), ('SHUT DOWN', RED, 220, 'shut')], bg='dark')
    vid(w(186, 'so'), M(*NEWS), ss=9.0, mv='in', label='SO THE CPSC WENT AFTER...', label_at='went')
    case(w(186, 'after'), 'CPSC v. ZUCKER', [('TARGET', 'CRAIG ZUCKER', 'craig'), ('ROLE', 'CO-FOUNDER', 'co'), ('HOW', 'PERSONALLY', 'personally')])
    big(ls(187), [('EXTREMELY', WHITE, 130), ('CONTROVERSIAL', YEL, 200, 'controversial')], bg='navy')
    photo(w(187, 'and'), 'cpsc_bucky2_13168_2' if os.path.exists(f'{A}/cpsc/cpsc_bucky2_13168_2.jpg') else 'cpsc_bucky_13168_2', bg='blur', top='2014: SETTLEMENT + RECALL', top_at='2014', stamp='RECALLED', stamp_at='recall', stamp_xy=(W * 0.5, H * 0.55))
    big(ls(188), [('A RULE TO', WHITE, 120), ('BAN THESE', RED, 220, 'ban')], bg='dark')
    cut(w(188, 'magnet'), 'bucky.png', h=480, stamp='BANNED?', stamp_at=0.2, stamp_xy=(W / 2 + 250, H / 2 + 150), stamp_size=110)
    big(ls(189), [('2016:', YEL, 150, '2016'), ('RULE STRUCK DOWN', WHITE, 150, 'struck')], bg='navy')
    cut(ls(190), 'bucky.png', h=520, rot=5, label='MAGNET SETS CAME BACK', label_at='back', label_xy=(W / 2, 120))
    big(ls(191), [("IT WASN'T UNTIL", WHITE, 120), ('2022', YEL, 260, '2022')], bg='navy')
    sh(w(191, 'new'), 'timeline', title='MAGNET SETS', events=[('2014', 'RULE', 0.0), ('2016', 'STRUCK DOWN', 0.2), ('2022', 'NEW SAFETY STANDARD', 'safety')])
    vid(ls(192), M(*XRAY), ss=4.0, mv='in', grade='cold', label='DAMAGE INSIDE THE BODY', label_at='inside')
    big(ls(193), [('BURN DOWN', RED, 230, 'burn'), ('THE WHOLE HOUSE', WHITE, 150, 'whole')], bg='dark')

    # ------------------------------------------------------------ #11 HOVERBOARDS
    item(ls(194), 11, 'SELF-BALANCING', 'HOVERBOARDS', '2016')
    vid(w(194, 'gift'), M(*XMAS), ss=4.0, mv='in', grade='warm', label='CHRISTMAS 2015', label_at='christmas')
    photo(ls(195), 'c_Hoverboarder_on_Calliope', bg='blur', label='THE HOVERBOARD', label_at='hoverboard')
    photo(w(196, 'ride'), 'c_Hoverboard_1', bg='blur', label='RIDE IT JUST BY LEANING', label_at='leaning')
    vid(ls(197), M(*PHONE), ss=2.0, mv='in', label='ALL OVER SOCIAL MEDIA', label_at='social')
    vid(w(197, 'cheap'), M(*ONLINE), ss=2.0, mv='in', label='CHEAP VERSIONS FLOODED ONLINE STORES', label_at='flooded')
    toon(ls(198), 'hover', open_at='inside', heat_at=99, fire_at=99)
    toon(ls(199), 'hover', open_at=-1, heat_at='low', fire_at=99)
    vid(ls(200), M(*PHONE), ss=2.0, mv='in', label='VIDEOS STARTED APPEARING ONLINE', label_at='videos')
    vid(w(200, 'hoverboards'), M(*SMOKE), ss=1.0, mv='in', grade='red', label='SMOKING. SPARKING.', label_at='smoking')
    toon(w(200, 'bursting'), 'hover', open_at=-1, heat_at=-1, fire_at='flames')
    photo(ls(201), 'c_Toy_self_balancing', bg='blur', label='WHILE CHARGING. WHILE RIDING.', label_at='charging', credit=CR(F('c_Toy_self_balancing')) + ILL)
    vid(ls(202), M(*AIRPORT), ss=2.0, mv='in', label='AIRLINES BANNED THEM', label_at='airlines')
    vid(w(202, 'big'), M(*ONLINE), ss=6.0, mv='in', label='RETAILERS PULLED THEM', label_at='pulled')
    photo(ls(203), 'c_Norfolk_Va_CBP', bg='blur', top='U.S. CUSTOMS SEIZED COUNTERFEIT HOVERBOARDS', top_at=0.1)
    head(w(203, 'cpsc'), 'U.S. CPSC · RECALL', 'JULY 6, 2016', 'Self-balancing scooters/hoverboards recalled by 10 firms due to fire hazard', img='cpsc_hov16_16218_0', stamp='RECALLED', stamp_at='recall', size=56)
    stat(w(203, '500000'), [('~500,000', 'HOVERBOARDS', RED, '500000')], size=220, xshift=110, credit=CPSC)
    stat(w(203, '10'), [('10', 'COMPANIES', YEL, '10')], size=320, xshift=40, credit=CPSC)
    vid(ls(204), M(*FIREFIGHT), ss=3.0, mv='in', label='THE CPSC INVESTIGATED...', label_at='investigated')
    stat(w(204, 'investigated'), [('60+', 'HOVERBOARD\nFIRES', RED, '60')], size=300, xshift=60, countup=False, credit=CPSC)
    mp(w(204, 'in', 1), kind='us', states=['California', 'Texas', 'Florida', 'New York', 'Pennsylvania', 'Ohio', 'Georgia', 'Illinois', 'Michigan', 'Louisiana', 'Washington', 'Arizona', 'Tennessee', 'Virginia', 'Alabama', 'New Jersey', 'Indiana', 'Missouri', 'South Carolina', 'Oregon'], hl_at=0.2, title='MORE THAN 20 STATES')
    stat(ls(205), [('$2 MILLION+', 'PROPERTY\nDAMAGE', RED, '2')], size=200, xshift=130, countup=False, credit=CPSC)
    big(ls(206), [('THEN CAME', WHITE, 140), ('THE TRAGEDY', RED, 220, 'tragedy')], bg='dark')
    vid(ls(207), M(*HOUSEFIRE), ss=2.0, mv='in', grade='red', label='MARCH 10, 2017', label_at='march')
    mp(w(207, 'harrisburg'), kind='us', states=['Pennsylvania'], hl_at='harrisburg', title='HARRISBURG, PENNSYLVANIA', pins=[(-76.88, 40.27, 'HARRISBURG', 'harrisburg')])
    toon(ls(208), 'hover', open_at=0.0, heat_at=0.0, fire_at='charging', l0='CHARGING', l1='INVESTIGATORS: THE HOVERBOARD')
    big(ls(209), [('ASHANTI HUGHES', YEL, 170, 'ashanti'), ('AGE 3', WHITE, 160, 'three'), ('DIED', RED, 220, 'died')], bg='dark')
    vid(ls(210), M(*FIRE), ss=2.0, mv='in', grade='desat', label='A 10-YEAR-OLD GIRL', label_at='ten')
    big(w(210, 'trying'), [('SHE TRIED TO HELP', WHITE, 120, 'trying'), ('THE YOUNGER CHILDREN', YEL, 130, 'younger')], bg='dark')
    vid(ls(211), M(*FIREFIGHT), ss=3.0, mv='in', label='LT. DENNIS DEVOE', label_at='lieutenant')
    big(w(211, 'killed'), [('KILLED', RED, 230, 'killed'), ('ON HIS WAY TO RESPOND', WHITE, 110, 'way')], bg='dark')
    photo(ls(212), 'cpsc_swag_16211_0', bg='blur', top='TODAY', top_at=0.1)
    big(w(212, 'safety'), [('SAFETY STANDARD', WHITE, 140, 'safety'), ('UL 2272', YEL, 260, 'ul')], bg='navy')
    vid(ls(213), M(*ONLINE), ss=8.0, mv='in', label='STILL SOLD ONLINE TODAY', label_at='still')
    teaser(ls(214), sil=F('wbkit.png'), kicker='THE LAST ONE')

    # ------------------------------------------------------------ #12 WATER BEADS
    item(ls(215), 12, 'WATER', 'BEADS', '2023')
    photo(w(216, 'colorful'), 'c_Gel_Water_Beads', bg='blur', label='SUPER-ABSORBENT POLYMER', label_at='super')
    toon(w(217, 'water'), 'beads', mode='grow', grow_at='swell', l1='MANY TIMES ITS SIZE')
    photo(ls(218), 'c_Water_Beads_2', bg='blur', label='SENSORY PLAY. CRAFTS. DECOR.', label_at='sensory')
    photo(w(218, 'to'), 'c_Water_Beads_3_', bg='pixel', note='looks exactly\nlike candy', note_at='candy')
    vid(ls(219), M(*TODDLER), ss=8.0, mv='in', label='WHEN A CHILD SWALLOWS ONE', label_at='swallows')
    toon(ls(220), 'beads', mode='block', at='growing', l0='IT KEEPS GROWING INSIDE')
    toon(ls(221), 'beads', mode='block', at=-1.8, l0='IT KEEPS GROWING INSIDE', l1='BLOCKED')
    big(ls(222), [("HERE'S THE", WHITE, 130), ('SCARY PART', RED, 230, 'scary')], bg='dark')
    toon(w(222, 'water'), 'beads', mode='xray', at='x', l1='OFTEN INVISIBLE ON X-RAY')
    vid(ls(223), M(*DOCTOR), ss=2.0, mv='in', grade='cold', label="DOCTORS MIGHT NOT KNOW", label_at='doctors')
    vid(ls(224), M(*NEWS), ss=24.0, mv='in', label='THE CPSC ESTIMATED...', label_at='estimated')
    stat(w(224, '7800'), [('7,800', 'ER VISITS\n2016-2022', RED, '7800')], size=260, xshift=80, credit=CPSC)
    vid(w(224, 'involving'), M(*HOSP), ss=4.0, mv='in', grade='cold', label='INVOLVING WATER BEADS', label_at='water')
    mp(ls(225), kind='us', states=['Wisconsin'], hl_at='wisconsin', title='WISCONSIN · 2023')
    big(w(225, 'died'), [('A 10-MONTH-OLD', WHITE, 130, 'ten'), ('DIED', RED, 280, 'died')], bg='dark')
    head(ls(226), 'U.S. CPSC · RECALL', 'SEPTEMBER 2023', 'Buffalo Games recalls Chuckle & Roar Ultimate Water Beads Activity Kits due to serious ingestion hazard', img='cpsc_wb_23286_0', stamp='RECALLED', stamp_at='recalled', size=50)
    cut(w(226, 'which'), 'wbkit.png', h=520, stamp='RECALLED', stamp_at='recalled', stamp_xy=(W / 2 + 280, H / 2 + 150), stamp_size=120)
    vid(ls(227), M(*NEWS), ss=10.0, mv='in', label='BILLS TO BAN WATER BEAD TOYS', label_at='bills')
    big(w(227, 'including'), [('NAMED AFTER HER:', WHITE, 110, 'named'), ("ESTHER'S LAW", YEL, 220, 'esther')], bg='navy')
    big(ls(228), [('THOSE BILLS', WHITE, 130), ('STALLED', RED, 250, 'stalled')], bg='dark')
    vid(ls(229), M(*NEWS), ss=26.0, mv='in', label='2026', label_at='2026')
    big(w(229, 'federal'), [('A FEDERAL', WHITE, 130, 'federal'), ('SAFETY STANDARD', YEL, 180, 'safety')], bg='navy', credit=CPSC)
    toon(w(229, 'limiting'), 'beads', mode='grow', grow_at=0.0, l1='LIMITS ON HOW BIG THEY GROW')
    photo(ls(230), 'c_Water_beads_3750175631', bg='blur', label='DECORATION · PLANTS', label_at='decoration', stamp='STILL ON SALE', stamp_at='still', stamp_xy=(W * 0.5, H * 0.56), stamp_size=110)
    vid(ls(231), M(*TOYS), ss=3.0, mv='in', grade='desat', label='IN THE HANDS OF CHILDREN', label_at='hands')

    # ------------------------------------------------------------ OUTRO
    vid(ls(232), M(*TOYS), ss=1.0, mv='in', label='TODAY', label_at='today')
    sh(w(232, 'has'), 'photos', items=[dict(img=F('lawndart.png'), label='BANNED', label_at='banned', at=0.0),
                                  dict(img=F('easybake.png'), label='RECALLED', label_at='recalled', at=0.0),
                                  dict(img=F('aquadots.png'), label='PULLED', label_at='pulled', at=0.0)],
       bg='gridglow', maxh=440, credit='Images: Wikimedia Commons / U.S. CPSC')
    big(ls(233), [("TOYS DON'T JUST", WHITE, 120), ('DISAPPEAR', RED, 240, 'disappear')], bg='dark')
    vid(ls(234), M(*PARENTS), ss=4.0, mv='in', label='PASSED DOWN', label_at='passed')
    vid(w(234, 'sold'), M(*BACKYARD), ss=8.0, mv='in', label='SOLD AT YARD SALES', label_at='yard')
    vid(w(234, 'and'), M(*TOYS), ss=6.0, mv='in', grade='desat', label='STORED IN ATTICS FOR DECADES', label_at='attics')
    vid(ls(235), M(*KIDS), ss=5.0, mv='in', label='BEFORE YOU HAND OVER AN OLD TOY', label_at='old')
    lst(w(235, 'take'), 'TAKE 10 SECONDS', [('CHECK IF IT HAS', 'check'), ('BEEN RECALLED', 'recalled')], size=96)
    vid(ls(236), M(*XMAS), ss=6.0, mv='in')
    sh(w(236, 'make'), 'outro', sub_at='subscribe', credit='Music: Kevin MacLeod (incompetech.com), CC BY 4.0')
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
        if d > 4.0 and s['type'] not in ('title',): flag = '  <<< LONG'
        if d < 0.9: flag = '  <<< SHORT'
        if flag: bad += 1
        print(f"{s['start']:7.2f} {d:5.2f} {s['type']:14s} {str(s.get('clip') or os.path.basename(str(s.get('img', ''))) or s.get('l2', '') or s.get('title', ''))[:40]}{flag}")
    print(len(shots), 'shots; avg', T.TOTAL / len(shots), 'flagged', bad)
    print('MISSING assets:', sorted(set(MISSING)))
    print('NO CLIP for pools:', len(NOCLIP))
    print('clip use:', sorted(USE.items(), key=lambda x: -x[1])[:15])
