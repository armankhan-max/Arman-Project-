"""shot list for 'The Most Dangerous Phone Chargers Ever Sold'"""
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
MISSING = []

def F(sub):
    """find unique asset by substring"""
    for d in _SEARCH:
        if not os.path.isdir(f'{A}/{d}'): continue
        for f in sorted(os.listdir(f'{A}/{d}')):
            if sub in f and f.lower().endswith(('.jpg', '.jpeg', '.png')):
                return f'{A}/{d}/{f}'
    MISSING.append(sub)
    return f'{A}/cpsc/cpsc_A1263-1.jpg'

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
    'cube.png': 'c_Common_External_Power_Supply',
    'lcable.png': 'c_Lightning_to_USB_Cable',
    'nokiach.png': 'c_Nokia_ACP_7X_UK_charger_for_3310_phone_top',
    'euplug.png': 'cpsc_ContinentalEurope',
    'usbc.png': 'c_USB_Type_C_plug_20170626_crop',
    'nokia3310.png': 'c_Nokia_3310_grey_front',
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
BEDPHONE = (39782, 31406, 31413, 39789, 51395, 101248, 39773, 51391, 100046, 51398)
HANDS = (4915, 1711, 4801, 1805, 41165, 4837, 4891, 247, 1815, 41167, 144, 43270, 39774, 41174)
CALL = (39790, 39803, 99896, 39776, 39791, 39808, 41336)
SPARK = (684, 3463, 683, 4426)
FIRE = (52312, 3767, 52304, 3454, 684)
SMOKE = (1968, 1960, 1964, 50951, 1965, 1967, 50956)
STORM = (4422,)
TAKEOFF = (4065, 3361, 4003, 3298, 4083, 4389, 2626)
AIRPORT = (4008, 4642, 4083, 4389, 4065, 4003, 4007)
HACKER = (31378, 50745, 50749)
LAPTOP = (41183, 1781, 25575, 1728, 1808, 41287, 100321, 4907, 42630)
CODE = (100321, 1728, 50749, 29992)
ONLINE = (42121, 42133, 42123, 42136)
PARCEL = (42130, 42137, 31297, 42164, 31155, 31346, 31998)
WAREHOUSE = (4705, 31346, 31998)
FACTORY = (1673, 4750, 1675, 1947)
FIREFIGHT = (5280, 5296, 5276)
HOSPITAL = (4779, 4766)
NEWS = (41192, 41188, 41201, 41190, 41210)
POLICE = (4290, 32790, 4736)
CHINA = (42111, 2019, 40654, 42342)
SLEEP = (31412, 51391, 39789)
CIRCUIT = (101078, 101085, 101090, 101093, 101094, 41280)
SERVER = (50749, 1728, 100321)
STORE = (992, 42136, 42133, 42123)
LUGGAGE = (4625, 4642, 4008, 3298)
LAB = (4719, 4733, 4767, 4786, 4707, 4765)
TRASH = (101118, 39846)
MALL = (992, 4390, 41160)
CITYNIGHT = (49878, 41161, 40654, 42342, 42343, 41375, 40746, 40747, 41160)
COUCH = (100050, 31413)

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

EMPH_WORDS = '''death died dead deadly dangerous danger shock electric electrocution lethal fire fires burn burns burned explode explodes
exploded explosions smoking smoke melted coma recall recalled recalls banned ban fake knock-off knockoff counterfeit failed fried miswired
million millions thousands percent dollars hack hacked hacking malware attacker implant tragedy overheat overheating ignite runaway
evacuated destroyed alive coroner warning blamed apple nokia samsung amazon ikea anker busan fbi fcc subscribe like 240 five
cheap genuine free never everything'''.split()

# ================================================================== THE CUT LIST
def plan():
    SH.clear(); USE.clear(); NOCLIP.clear(); MISSING.clear()
    # ------------------------------------------------------------ COLD OPEN
    vid(0.0, M(*BEDPHONE), ss=1.0, mv='in', grade='desat')
    cut(w(0, 'linked'), 'cube.png', h=600, label="LINKED TO A YOUNG WOMAN'S DEATH", label_at='death', label_xy=(W / 2, 140), cap=True, credit=CR(F('cube.png')) + ' (illustrative)')
    cut(ls(1), 'amzpb.png', h=560, rot=-6, label='SUSPECTED: PASSENGER JET FIRE', label_at='suspected', label_xy=(W / 2, 140), cap=True)
    cut(ls(2), 'lcable.png', h=640, stamp='HACKED?', stamp_at='hack', stamp_xy=(W / 2 + 330, H / 2 - 60), stamp_size=120, cap=True)
    sh(ls(3), 'thumb', prods=[(F('cube.png'), 400, 650, 360, 0.0), (F('anker.png'), 960, 660, 380, 0.12), (F('lcable.png'), 1510, 640, 430, 0.24)], arrow=(700, 360, 880, 480),
       hook='do not plug in.', credit='Images: Wikimedia Commons (see credits) / U.S. CPSC')
    toon(ls(4), 'subcta', like_at='like', sub_at='subscribe', title='BEFORE WE PLUG IN...')
    vid(w(4, 'some'), M(*BEDPHONE), ss=4.0, mv='r', label='STILL IN YOUR HOUSE?', label_at='house')
    sh(T.TITLE_START - 0.05, 'title', red='DANGEROUS', subj='PHONE CHARGERS')

    # ------------------------------------------------------------ #1 KNOCK-OFF IPHONE CHARGERS
    item(ls(5), 1, 'KNOCK-OFF', 'IPHONE CHARGERS', '2013')
    vid(ls(6), M(*BEDPHONE), ss=6.0, mv='in', grade='warm', label='JULY 2013', label_at='july')
    case(w(6, '23'), 'JULY 2013', [('AGE', '23', '23'), ('NAME', 'MA AILUN', 'ma'), ('HOME', 'XINJIANG, CHINA', 'home')])
    photo(w(6, 'home'), 'Urumqi_from_Hongshan', crop=(0.3, 0.0, 0.42, 1.0), top='XINJIANG, WESTERN CHINA', top_at='xinjiang', anim='slideL')
    photo(ls(7), 'China_Southern_Airlines_4812040671', bg='blur', label='CHINA SOUTHERN AIRLINES', label_at='china', top='A FORMER FLIGHT ATTENDANT', top_at='flight')
    photo(ls(8), 'Smartphone_being_charged', bg='blur', note='plugged in,\ncharging', note_at='charging', rot=-1.5)
    vid(w(8, 'it'), M(39790, 39791, 39776, 247), ss=1.0, mv='in', grade='desat', label='IT RANG', label_at='rang')
    vid(ls(9), M(*SPARK), ss=1.0, mv='in', grade='red')
    big(w(9, 'she', 1), [('SHE', WHITE, 130), ('DIED.', RED, 300, 'died')], bg='dark')
    vid(ls(10), M(*HANDS), ss=3.0, mv='in', label='THE INTERNET BLAMED THE PHONE', label_at='blamed')
    big(w(10, 'but'), [('CHINESE STATE MEDIA', WHITE, 100, 'chinese'), ('POINTED TO', WHITE, 90, 'pointed'), ('SOMETHING ELSE', YEL, 170, 'something')], bg='maroon')
    cut(ls(11), 'cube.png', h=620, label='THE CHARGER', label_at=0.1, label_xy=(W / 2, 140), stamp='KNOCK-OFF?', stamp_at='reportedly', stamp_xy=(W / 2 + 320, H / 2 + 160), stamp_size=110, credit=CR(F('cube.png')) + ' (illustrative)')
    big(w(11, 'unauthorized'), [('AN UNAUTHORIZED', WHITE, 120), ('KNOCK-OFF', RED, 250, 'knock')], bg='dark')
    vid(ls(12), M(*CHINA), ss=2.0, mv='in', label='DAYS LATER · BEIJING', label_at='beijing')
    case(w(12, '30'), 'BEIJING', [('AGE', '30', '30'), ('CITY', 'BEIJING', 'beijing'), ('CONDITION', 'COMA', 'coma')])
    vid(w(12, 'after'), M(*HOSPITAL), ss=1.0, mv='in', grade='cold', label='SHOCK FROM A CHARGING IPHONE 4', label_at='charging')
    photo(ls(13), 'Three_USB_Phone_Chargers', bg='blur', note='third-party?', note_at='third', rot=1.4)
    big(ls(14), [('WHY CAN A', WHITE, 100), ('CHEAP CHARGER', YEL, 150, 'cheap'), ('BE SO DEADLY?', RED, 170, 'deadly')], bg='dark')
    photo(ls(15), 'cover_removed', bg='blur', label='INSIDE A CHARGER', label_at='inside')
    big(w(15, 'that'), [('TWO WORLDS', WHITE, 150), ('KEPT APART', YEL, 210, 'apart')], bg='dark')
    photo(ls(16), 'Dark_scene_of_charger_in_socket', bg='blur', label='THE POWER FROM YOUR WALL', label_at='power')
    big(w(16, 'up'), [('UP TO', WHITE, 110), ('240 VOLTS', RED, 240, '240')], bg='dark')
    toon(w(16, 'on', 2), 'inside', mode='split', wall_at=0.0, v1_at=0.0, phone_at='other', v2_at='5', bar_at=99)
    toon(ls(17), 'inside', mode='split', wall_at=-1, v1_at=-1, phone_at=-1, v2_at=-1, bar_at='separated')
    toon(w(17, 'fake'), 'inside', mode='compare', b_at='fake', thin_at='cuts', x_at='corners')
    photo(ls(18), 'cover_removed', bg='pixel', zoomto=(0.5, 0.5, 1.6, 0.2), note='thinner\ninsulation', note_at='thinner', note_xy=(W * 0.76, H * 0.2, -7))
    vid(w(18, 'parts'), M(*CIRCUIT), ss=1.0, mv='in', label='MILLIMETERS APART', label_at='millimeters')
    toon(w(18, 'sometimes'), 'inside', mode='compare', b_at=0.0, thin_at=0.0, none_at='nothing', x_at=0.3)
    vid(ls(19), M(*SPARK), ss=3.0, mv='in', grade='red', label='IF IT FAILS...', label_at='fails')
    toon(w(19, 'wall'), 'inside', mode='fail', fail_at='wall', phone_at='phone', hand_at=99)
    vid(w(19, 'into', 1), M(*HANDS), ss=2.0, mv='in', grade='red', label='INTO YOUR HAND', label_at='hand')
    photo(ls(20), 'Apple_Store_in_Beijing', bg='blur', label='APPLE PROMISED TO INVESTIGATE', label_at='promised')
    vid(ls(21), M(*MALL), ss=1.0, mv='in', label='AUGUST 2013', label_at='august')
    big(w(21, 'takeback', off=-0.35), [('A', WHITE, 100), ('TAKEBACK', YEL, 240, 'takeback'), ('PROGRAM', WHITE, 150, 'program')], bg='navy')
    photo(ls(22), 'Baseus_USB_chargers', bg='blur', label='ANY THIRD-PARTY USB CHARGER', label_at='third')
    stat(w(22, 'apple'), [('$10', 'FOR A GENUINE\nAPPLE CHARGER', YEL, '10')], size=250, xshift=60, title='APPLE TAKEBACK, 2013')
    vid(ls(23), M(*ONLINE), ss=1.0, mv='in', label='THE KNOCK-OFFS NEVER WENT AWAY', label_at='never')
    photo(w(23, 'they'), 'Black_USB_Phone_Charger', bg='pixel', note='real or fake?', note_at='harder', rot=-1.5)
    big(ls(24), [('SOMETIMES IT', WHITE, 100), ("WASN'T A FAKE", YEL, 170, 'fake'), ('AT ALL', WHITE, 120, 'all')], bg='dark')
    teaser(ls(25), sil=F('nokiach.png'))

    # ------------------------------------------------------------ #2 NOKIA
    item(ls(26), 2, 'NOKIA', 'AC-3 & AC-4 CHARGERS', '2009')
    photo(ls(27), 'Nokia_3310_in_hand', bg='blur', label='IF YOU OWNED A NOKIA...', label_at='nokia')
    cut(w(27, 'probably'), 'nokiach.png', h=560, label='YOU PROBABLY HAD A NOKIA CHARGER', label_at='one', label_xy=(W / 2, 140), credit=CR(F('c_Nokia_ACP_7X_UK_charger_for_3310_phone_top')) + ' (older ACP-7X model)')
    photo(w(27, 'small'), 'Nokia_ACP_7X_UK_charger_for_3310_phone_underside', bg='blur', label='A SMALL, SIMPLE PLUG-IN CHARGER', label_at='simple', rot=1.2)
    photo(ls(28), 'Nokia_Mobile_Phones', bg='blur', top='NOVEMBER 2009', top_at='november', label='NOKIA ANNOUNCES A REPLACEMENT', label_at='announced')
    stat(w(28, 'replacing'), [('14 MILLION', 'CHARGERS\nTO REPLACE', YEL, '14')], size=190, xshift=150)
    lst(ls(29), 'THE MODELS', [('AC-3E', 'ac-3e'), ('AC-3U', 'ac-3u'), ('AC-4U', 'ac-4u')], size=110)
    vid(ls(30), M(*FACTORY), ss=2.0, mv='in', label='MADE BY A SUBCONTRACTOR', label_at='subcontractor')
    photo(w(30, 'chinese'), 'Byd_us_headquarter', bg='blur', label='A CHINESE COMPANY: BYD', label_at='byd')
    sh(w(30, 'between'), 'timeline', title='MADE IN 2009', events=[('APRIL', 'PRODUCTION STARTS', 'april'), ('OCTOBER', 'PRODUCTION ENDS', 'october')])
    toon(ls(31), 'shell', open_at=99, title='THE PLASTIC SHELL')
    toon(ls(32), 'shell', open_at='loose', title='SOME UNITS')
    toon(ls(33), 'shell', open_at=-1, l0='LIVE PARTS EXPOSED')
    photo(w(33, 'while'), 'Dark_scene_of_charger_in_socket', bg='pixel', zoomto=(0.5, 0.5, 1.4, 0.0), top='STILL PLUGGED INTO THE WALL', top_at='plugged')
    toon(ls(34), 'shell', open_at=-1, hand_at='touch')
    big(ls(35), [('NOKIA:', WHITE, 110), ('NO REPORTS', YEL, 180, 'no'), ('OF INJURIES', WHITE, 130, 'injuries')], bg='navy')
    vid(w(35, 'set'), M(*LAPTOP), ss=2.0, mv='in', label='A WEBSITE TO SWAP IT', label_at='website')
    vid(w(35, 'swap'), M(*PARCEL), ss=2.0, mv='in', label='A FREE REPLACEMENT', label_at='free')
    big(ls(36), [('14,000,000', YEL, 230, 'fourteen'), ('CHARGERS', WHITE, 130, 'chargers'), ('ONE LOOSE COVER', RED, 120, 'one')], bg='dark')
    photo(ls(37), 'Byd_us_headquarter', bg='pixel', zoomto=(0.5, 0.45, 1.4, 0.0), top='THAT SUBCONTRACTOR: BYD', top_at='byd')
    photo(w(37, 'today'), 'BYD_Tech_Tour', bg='blur', label='TODAY: A GIANT ELECTRIC CAR MAKER', label_at='electric', anim='slideR')
    big(ls(38), [("NOKIA'S CHARGERS", WHITE, 110), ('CAME APART', YEL, 220, 'apart'), ('IN YOUR HAND', WHITE, 130, 'hand')], bg='maroon')
    teaser(ls(39), sil=F('euplug.png'))

    # ------------------------------------------------------------ #3 APPLE WALL PLUG ADAPTER
    item(ls(40), 3, "APPLE'S", 'WALL PLUG ADAPTER', '2003-2015')
    cut(ls(41), 'euplug.png', h=560, label='A LITTLE DETACHABLE PLUG', label_at='detachable', label_xy=(W / 2, 140))
    photo(w(41, 'slides'), 'Locationoflettersornumbers', bg='blur', note='slides onto\nthe brick', note_at='slides', note_xy=(W * 0.78, H * 0.22, -7), credit='Image: U.S. Consumer Product Safety Commission')
    big(ls(42), [('SHIPPED', WHITE, 110), ('2003 TO 2015', YEL, 210, '2003')], bg='dark')
    vid(w(42, 'apple'), M(41183, 1781), ss=3.0, mv='in', label='WITH MACS...', label_at='macs')
    photo(w(42, 'ios'), 'c_IPhone_4_front', bg='blur', label='...AND SOME IOS DEVICES', label_at='ios')
    EU = ['FRA', 'DEU', 'ESP', 'ITA', 'NLD', 'BEL', 'AUT', 'PRT', 'POL', 'CZE', 'SWE', 'DNK', 'FIN', 'GRC']
    mp(w(42, 'continental'), kind='world', hl=EU + ['AUS', 'NZL'], hl_at=0.2,
       title='WHERE THEY WERE SOLD', pins=[(10, 49, 'CONTINENTAL EUROPE', 'continental'), (134, -25, 'AUSTRALIA', 'australia'), (172, -41, 'NEW ZEALAND', 'new')])
    mp(w(42, 'brazil'), kind='world', hl=EU + ['AUS', 'NZL', 'BRA', 'ARG', 'KOR'], hl_at=0.0,
       title='WHERE THEY WERE SOLD', pins=[(-51, -10, 'BRAZIL', 'brazil'), (-64, -34, 'ARGENTINA', 'argentina'), (127.8, 36.3, 'SOUTH KOREA', 'south')])
    head(ls(43), 'APPLE · RECALL ANNOUNCEMENT', 'JANUARY 2016', 'Apple recalls two-prong wall plug adapters over a risk of electric shock',
         img='AppleWorldTravelAdapterKit', stamp='RECALLED', stamp_at='recall', size=58)
    photo(ls(44), 'AustraliaNewZealand', bg='pixel', maxh=640, note='"very rare\ncases"', note_at='rare', note_xy=(W * 0.76, H * 0.22, -7))
    toon(w(44, 'plug'), 'plug', break_at='break', hand_at='touched')
    stat(ls(45), [('12', 'INCIDENTS\nWORLDWIDE', RED, '12')], size=280, xshift=40, title='APPLE SAID IT KNEW OF')
    photo(ls(46), 'AppleWorldTravelAdapterKit', bg='blur', maxh=760, top='IN THE U.S.', top_at=0.1)
    photo(w(46, 'world'), 'AppleWorldTravelAdapterKit', bg='pixel', maxh=760, zoomto=(0.5, 0.35, 1.5, 0.0), label="APPLE'S WORLD TRAVEL ADAPTER KIT", label_at='world')
    vid(w(46, 'cpsc'), M(*STORE), ss=1.0, mv='in', label='THE CPSC SAID...', label_at='cpsc')
    stat(w(46, '814'), [('814,000', 'SOLD IN\nTHE U.S.', YEL, '814')], size=200, xshift=150, credit=CPSC)
    big(ls(47), [("NOT APPLE'S", WHITE, 120), ('FIRST', YEL, 240, 'first'), ('CHARGER PROBLEM', WHITE, 120, 'charger')], bg='maroon')
    vid(ls(48), M(*HANDS), ss=5.0, mv='in', label='JUNE 2014', label_at='june')
    big(w(48, 'free'), [('FREE', GREEN, 220, 'free'), ('REPLACEMENT PROGRAM', WHITE, 100, 'replacement')], bg='navy')
    mp(w(48, 'european'), kind='europe', hl=EU + ['NOR', 'CHE', 'HUN', 'ROU'], hl_at=0.2, title='A EUROPEAN IPHONE CHARGER')
    big(w(48, 'model'), [('MODEL', WHITE, 130), ('A1300', YEL, 280, 'a1300')], bg='dark')
    vid(ls(49), M(*HANDS), ss=8.0, mv='r', label='IN THE BOX', label_at='box')
    photo(w(49, 'iphone'), 'c_IPhone_3GS', bg='blur', label='IPHONE 3GS', label_at='3gs')
    sh(w(49, 'iphone', 1), 'photos', items=[dict(img=F('c_IPhone_3GS'), label='3GS', label_at=0.0, at=0.0),
                                          dict(img=F('c_IPhone_4_front'), label='IPHONE 4', label_at='4', at=0.0),
                                          dict(img=F('IPhone_4S_Compared'), label='IPHONE 4S', label_at='4s', at='4s-0.4')],
       bg='dark', maxh=560, title='IT CAME WITH', credit='Photos: Wikimedia Commons (see credits)')
    vid(ls(50), M(*SMOKE), ss=1.0, mv='in', grade='red', label='COULD OVERHEAT', label_at='overheat')
    big(w(50, 'pose'), [('A SAFETY', WHITE, 140, 'safety'), ('RISK', RED, 260, 'risk')], bg='dark')
    stat(ls(51), [('37', 'COUNTRIES', YEL, '37')], size=300, xshift=60, title='THE PROGRAM COVERED')
    vid(ls(52), M(*STORE), ss=4.0, mv='in', label='EVEN THE MOST EXPENSIVE ONE', label_at='expensive')
    vid(w(52, 'store'), M(*STORE), ss=9.0, mv='r', label="WASN'T ALWAYS SAFE", label_at='safe')
    big(ls(53), [('AT LEAST THOSE WERE', WHITE, 100), ('CHARGERS', YEL, 220, 'chargers')], bg='dark')
    photo(ls(54), 'Lightning_Cables_1', bg='blur', label='THE NEXT DANGER WAS HIDING...', label_at='danger')
    teaser(w(54, 'even'), sil=F('usbc.png'), kicker='NEXT UP')

    # ------------------------------------------------------------ #4 USB-C CABLES
    item(ls(55), 4, 'CHEAP', 'USB-C CABLES', '2015')
    photo(w(55, 'started'), 'USB_Type_C_plug', bg='blur', label='USB-C', label_at='usb', note='everywhere', note_at='everywhere', note_xy=(W * 0.78, H * 0.22, -7))
    lst(ls(56), 'USB-C', [('FASTER', 'faster'), ('REVERSIBLE', 'reversible'), ('MORE POWER', 'power')], size=100)
    big(ls(57), [('CHEAP USB-C CABLES', WHITE, 130, 'cheap'), ('COULD BE RISKY', RED, 200, 'risky')], bg='dark')
    vid(ls(58), M(*CODE), ss=2.0, mv='in', label='A GOOGLE ENGINEER', label_at='google')
    case(w(58, 'benson'), 'THE TESTER', [('NAME', 'BENSON LEUNG', 'benson'), ('JOB', 'GOOGLE ENGINEER', 0.3), ('MISSION', 'TEST USB-C CABLES', 'something')])
    vid(ls(59), M(*ONLINE), ss=3.0, mv='in', label='BUYING USB-C CABLES ON AMAZON', label_at='amazon')
    vid(w(59, 'testing'), M(*CIRCUIT), ss=2.0, mv='in', label='TESTING THEM', label_at='testing')
    big(w(59, 'brutally'), [('BRUTALLY', RED, 220, 'brutally'), ('HONEST REVIEWS', WHITE, 130, 'honest')], bg='dark')
    vid(ls(60), M(*CIRCUIT), ss=2.0, mv='in', label='ONE EARLY BATCH', label_at='batch')
    stat(w(60, 'only'), [('3 OF 10', 'CABLES UP\nTO SPEC', YEL, 'three')], size=200, xshift=140, countup=False)
    toon(ls(61), 'cable', mode='pull', pull_at='pull', l3='CHARGER OVERLOADED')
    vid(w(61, 'charger'), M(*SPARK), ss=4.0, mv='in', grade='red', label='MORE THAN IT CAN SAFELY GIVE', label_at='safely')
    vid(ls(62), M(*LAPTOP), ss=4.0, mv='in', label='FEBRUARY 2016', label_at='february')
    big(w(62, 'cable'), [('A CABLE FROM', WHITE, 120), ('"SURJTECH"', YEL, 220, 'surjtech')], bg='navy')
    toon(ls(63), 'cable', mode='fry', wire_at=-1, mis_at=99, fry_at='fried')
    photo(ls(64), 'Google_Chromebook_Pixel', bg='blur', label='HIS CHROMEBOOK PIXEL', label_at='chromebook', stamp='DEAD', stamp_at='pixel+0.2', stamp_size=120)
    vid(w(64, 'plus'), M(*CIRCUIT), ss=4.0, mv='in', grade='cold', label='+ 2 USB TESTING DEVICES', label_at='two')
    vid(w(64, 'he'), M(*CIRCUIT), ss=3.0, mv='in', grade='red', label='FRIED TOO', label_at='check')
    vid(ls(65), M(*LAB), ss=6.0, mv='in', label='HE LOOKED CLOSER', label_at='looked')
    toon(w(65, 'he', 1), 'cable', mode='fry', wire_at=0.0, mis_at='miswired', fry_at=-5)
    vid(ls(66), M(*ONLINE), ss=6.0, mv='in', label='THE LISTING DISAPPEARED', label_at='disappeared')
    big(ls(67), [("BENSON'S", WHITE, 110), ('WARNING', YEL, 230, 'warning'), ('STUCK', WHITE, 140, 'stuck')], bg='navy')
    big(w(67, 'a', 1), [("A CABLE ISN'T", WHITE, 120), ('JUST A WIRE', YEL, 200, 'wire')], bg='dark')
    vid(w(67, 'get'), M(*SPARK), ss=5.0, mv='in', grade='red', label='GET IT WRONG...', label_at='wrong')
    big(ls(68), [('A BAD CABLE', WHITE, 130), ('CAN KILL', RED, 220, 'kill'), ('A LAPTOP', WHITE, 130, 'laptop')], bg='maroon')
    vid(ls(69), M(*FIRE), ss=2.0, mv='in', label='NEXT: A FIRE RISK', label_at='fire')
    teaser(w(69, 'and'), sil=F('amzpb.png'), kicker="WITH AMAZON'S NAME ON IT")

    # ------------------------------------------------------------ #5 AMAZONBASICS POWER BANK
    item(ls(70), 5, 'AMAZONBASICS', 'POWER BANK', '2014')
    photo(ls(71), 'cpsc_909_6', bg='blur', label="AMAZON'S OWN BRAND", label_at='own', note='one click\naway', note_at='click', note_xy=(W * 0.78, H * 0.22, -7))
    sh(ls(72), 'timeline', title='ON SALE', events=[('DEC 2014', 'FIRST SOLD', 'december'), ('JULY 2017', 'LAST SOLD', 'july')])
    cut(ls(73), 'amzpb2.png', h=520, label='INSIDE: A LITHIUM-ION BATTERY', label_at='lithium', label_xy=(W / 2, 140))
    photo(w(73, 'same'), '18650_and_21700', bg='blur', label='THE SAME KIND AS IN YOUR PHONE', label_at='phone')
    vid(ls(74), M(*SMOKE), ss=2.0, mv='in', grade='dark', label='A DARK SIDE', label_at='dark')
    photo(ls(75), 'Bloated_rechargeable_batteries', bg='blur', label='DAMAGED OR BADLY MADE', label_at='damaged')
    toon(w(75, 'overheat'), 'runaway', heat_at=0.0, dur=6.0, title='THERMAL RUNAWAY')
    toon(ls(76), 'runaway', heat_at=-2.4, dur=6.0, title='THERMAL RUNAWAY')
    vid(w(76, 'until'), M(*FIRE), ss=1.0, mv='in', label='VENTS. FIRE. EXPLOSION.', label_at='vents')
    head(ls(77), 'U.S. CONSUMER PRODUCT SAFETY COMMISSION', 'MARCH 2018', 'Amazon recalls AmazonBasics portable power banks over fire and burn hazards',
         img='cpsc_909_1', stamp='RECALLED', stamp_at='recalled', size=56, credit=CPSC)
    stat(w(77, '260'), [('260,000', 'POWER BANKS', YEL, '260')], size=200, xshift=150)
    photo(w(77, 'power'), 'cpsc_909_2', bg='blur', label='IN THE U.S.', label_at='u.s.', credit=CPSC)
    vid(ls(78), M(*NEWS), ss=2.0, mv='in', label='REPORTS AT THE TIME', label_at='reports')
    stat(w(78, '53'), [('53', 'COMPLAINTS OF\nOVERHEATING', RED, '53')], size=260, xshift=110)
    photo(ls(79), 'cpsc_909_4', bg='blur', label='THE CPSC WARNED', label_at='warned', credit=CPSC)
    vid(w(79, 'overheat'), M(*FIRE), ss=3.0, mv='in', label='OVERHEAT AND IGNITE', label_at='ignite')
    photo(w(79, 'posing'), 'cpsc_909_5', bg='pixel', stamp='FIRE + BURN HAZARD', stamp_at='fire', stamp_size=90, stamp_xy=(W / 2, H / 2 + 60), credit=CPSC)
    vid(ls(80), M(*WAREHOUSE), ss=2.0, mv='in', label='NOT A SKETCHY SELLER', label_at='sketchy')
    big(w(80, 'this', 1), [('THIS WAS', WHITE, 120), ('AMAZON', YEL, 260, 'amazon'), ('ITSELF', WHITE, 140, 'itself')], bg='dark')
    vid(ls(81), M(*NEWS), ss=2.0, mv='in', label='2020 · CNN INVESTIGATION', label_at='cnn')
    stat(w(81, 'around'), [('~1,500', 'REVIEWS', YEL, '1,500')], size=230, xshift=150)
    stat(w(81, 'across'), [('70+', 'AMAZONBASICS\nPRODUCTS', WHITE, '70')], size=250, xshift=150)
    lst(w(81, 'describing'), 'DESCRIBING ITEMS THAT...', [('EXPLODED', 'exploded'), ('MELTED', 'melted')], size=110)
    vid(w(81, 'caught'), M(*FIRE), ss=6.0, mv='in', label='CAUGHT FIRE OR SMOKED', label_at='caught')
    photo(ls(82), 'Burned_out_Lightning_cable', bg='blur', label='USB CABLES + PHONE CHARGERS', label_at='usb', credit=CR(F('Burned_out_Lightning_cable')) + ' (illustrative)')
    vid(ls(83), M(*PARCEL), ss=2.0, mv='in', label='AMAZON: PRODUCTS MEET ITS SAFETY STANDARDS', label_at='meet')
    vid(w(83, 'concerns'), M(*WAREHOUSE), ss=5.0, mv='r', label='CONCERNS "THOROUGHLY INVESTIGATED"', label_at='thoroughly')
    big(ls(84), [("AMAZON'S OWN", WHITE, 120), ('CHARGERS', YEL, 200, 'chargers'), ('WERE RISKY', RED, 150, 'risky')], bg='maroon')
    vid(ls(85), M(*ONLINE), ss=8.0, mv='in', label='SOLD BY STRANGERS?', label_at='strangers')
    teaser(w(85, "that's"), sil=F('cube.png'))

    # ------------------------------------------------------------ #6 COUNTERFEIT APPLE CHARGERS
    item(ls(86), 6, 'COUNTERFEIT', 'APPLE CHARGERS', '2016')
    case(w(86, 'sued'), 'APPLE v. MOBILE STAR', [('FILED', 'OCTOBER 2016', 0.1), ('DEFENDANT', 'MOBILE STAR', 'mobile')], stamp='LAWSUIT', stamp_at='star+0.3', stamp_size=100)
    vid(ls(87), M(*ONLINE), ss=4.0, mv='in', label='APPLE QUIETLY BOUGHT...', label_at='quietly')
    vid(w(87, 'apple', 1), M(*ONLINE), ss=6.0, mv='in', label='"APPLE" CHARGERS + CABLES ON AMAZON', label_at='chargers')
    vid(w(87, 'products'), M(*PARCEL), ss=3.0, mv='in', label='SOLD AS "GENUINE"', label_at='genuine')
    stat(ls(88), [('~90%', 'WERE\nCOUNTERFEIT', RED, '90')], size=250, xshift=110, title='ACCORDING TO THE LAWSUIT')
    big(ls(89), [('"AN IMMEDIATE', WHITE, 120, 'immediate'), ('THREAT"', RED, 240, 'threat'), ('TO CONSUMER SAFETY', WHITE, 100, 'consumer')], bg='dark')
    vid(ls(90), M(*LAB), ss=2.0, mv='in', label='DECEMBER 2016 · U.K.', label_at='december')
    big(w(90, 'trading'), [('U.K. TRADING STANDARDS', WHITE, 110, 'trading'), ('RAN A TEST', YEL, 220, 'test')], bg='navy')
    vid(ls(91), M(*ONLINE), ss=1.0, mv='in', label='BOUGHT ONLINE', label_at='bought')
    stat(w(91, '400'), [('400', 'COUNTERFEIT APPLE\nCHARGERS', YEL, '400')], size=250, xshift=150)
    mp(w(91, 'from'), kind='world', hl=[], title='FROM SELLERS IN 8 COUNTRIES', labels=[(W / 2, H - 140, '8 COUNTRIES', '8')])
    photo(ls(92), 'UL_Headquarter', bg='blur', label='SAFETY COMPANY UL', label_at='ul', note='tested every\nsingle one', note_at='every', note_xy=(W * 0.76, H * 0.22, -7))
    big(ls(93), [('397', RED, 330, '397'), ('FAILED', WHITE, 170, 'failed')], bg='dark')
    stat(ls(94), [('99%+', 'FAILED THE\nSAFETY TEST', RED, '99')], size=280, xshift=110)
    toon(ls(95), 'inside', mode='compare', b_at=0.0, thin_at=0.0, none_at='enough', x_at=0.4, la='GENUINE', lb='NOT ENOUGH GAP')
    vid(w(95, 'so'), M(*SPARK), ss=6.0, mv='in', grade='red', label='RISK OF ELECTRIC SHOCK', label_at='risk')
    big(ls(96), [('12', RED, 300, '12'), ('SO BADLY BUILT...', WHITE, 110, 'badly')], bg='dark')
    big(w(96, 'ul'), [('UL:', WHITE, 110), ('RISK OF LETHAL', WHITE, 110, 'risk'), ('ELECTROCUTION', YEL, 160, 'lethal')], bg='maroon')
    vid(ls(97), M(*SLEEP), ss=2.0, mv='in', grade='desat')
    vid(ls(98), M(*CITYNIGHT), ss=3.0, mv='in', grade='desat', label='APRIL 2014', label_at='april')
    case(w(98, '28'), 'APRIL 2014', [('AGE', '28', '28'), ('MOTHER OF', 'TWO', 'two'), ('FOUND', 'DEAD', 'dead')])
    photo(w(98, 'gosford'), 'Gosford_City_Centre_at_the_Waterfront', label='GOSFORD, NEAR SYDNEY', label_at='gosford')
    mp(w(98, 'sydney'), kind=(140, 160, -40, -25), src='c50', hl=['AUS'], hl_at=0.1, title='GOSFORD, AUSTRALIA', pins=[(151.34, -33.43, 'GOSFORD', 0.2)])
    vid(ls(99), M(51134, 4855), ss=2.0, mv='in', grade='desat', label='WEARING HEADPHONES', label_at='headphones')
    vid(w(99, 'laptop'), M(1781, 1808, 41183), ss=6.0, mv='in', grade='desat', label='LAPTOP ON HER LAP', label_at='laptop')
    big(w(99, 'burns'), [('BURNS ON HER', WHITE, 120), ('CHEST AND EARS', RED, 170, 'chest')], bg='dark')
    vid(ls(100), M(41201, 41192), ss=1.0, mv='in', label='NSW FAIR TRADING', label_at='fair')
    cut(w(100, 'faulty'), 'cube.png', h=560, stamp='UNAPPROVED', stamp_at='unapproved', stamp_size=110, stamp_xy=(W / 2 + 300, H / 2 - 80), credit=CR(F('cube.png')) + ' (illustrative)')
    stat(ls(101), [('$4.95', 'THE CHARGER\nREPORTEDLY COST', YEL, '4.95')], size=230, xshift=150, countup=False)
    vid(ls(102), M(*POLICE), ss=1.0, mv='in', label='THE MARKET STALL WAS RAIDED', label_at='raided')
    cut(w(102, 'seized'), 'cube.png', h=520, stamp='SEIZED', stamp_at='seized', stamp_size=120, stamp_xy=(W / 2 + 280, H / 2 - 60), credit=CR(F('cube.png')) + ' (illustrative)')
    vid(ls(103), M(*POLICE), ss=4.0, mv='in', grade='desat', label='LEFT TO THE CORONER', label_at='coroner')
    big(w(103, 'but'), [('THE WARNING', WHITE, 120), ('WAS CLEAR', YEL, 220, 'clear')], bg='dark')
    big(ls(104), [('A CHEAP CHARGER', WHITE, 110), ('MIGHT SAVE YOU', WHITE, 90, 'save'), ('$20', GREEN, 230, '20')], bg='dark')
    big(w(104, 'or'), [('OR COST YOU', WHITE, 120), ('EVERYTHING', RED, 220, 'everything')], bg='maroon')
    # mid-video like + subscribe reminder
    vid(ls(105), M(*HANDS), ss=8.0, mv='in', label='QUICK FAVOR', label_at='favor')
    vid(w(105, 'look'), M(*BEDPHONE), ss=8.0, mv='in', label='THE CHARGER NEXT TO YOUR BED?', label_at='bed')
    toon(w(105, 'hit'), 'subcta', like_at='like', sub_at='subscribe', title='QUICK FAVOR', sub='IT REALLY HELPS THE CHANNEL', sub_at2='really')
    vid(ls(106), M(*TAKEOFF), ss=2.0, mv='in', label='NEXT UP: A PHONE SO DANGEROUS...', label_at='dangerous')
    teaser(w(106, 'it'), sil=F('note7_front.png'), kicker='BANNED FROM EVERY U.S. PLANE')

    # ------------------------------------------------------------ #7 SAMSUNG GALAXY NOTE 7
    item(ls(107), 7, 'SAMSUNG', 'GALAXY NOTE 7', '2016')
    photo(ls(108), 'cpsc_16266aSP', bg='blur', top='AUGUST 2016', top_at='august', label='REVIEWERS LOVED IT', label_at='loved', credit=CPSC)
    lst(w(108, 'a', 2), 'GALAXY NOTE 7', [('GIANT CURVED SCREEN', 'giant'), ('A STYLUS', 'stylus'), ('IRIS SCANNER', 'iris')], size=80)
    vid(ls(109), M(*HANDS), ss=6.0, mv='in', label='WITHIN DAYS', label_at='within')
    vid(w(109, 'burned'), M(*FIRE), ss=1.0, mv='in', label='BURNED, MELTED PHONES', label_at='burned')
    toon(ls(110), 'runaway', heat_at=-2, dur=2.5, title='WHILE CHARGING. OR JUST SITTING.')
    big(ls(111), [('SEPTEMBER 2,', WHITE, 140, 'september'), ('2016', YEL, 220, 'september')], bg='navy')
    head(w(111, 'samsung'), 'SAMSUNG', 'SEPTEMBER 2, 2016', 'Samsung stops sales of the Galaxy Note 7 and announces a global recall',
         img='cpsc_16266bSP', stamp='RECALL', stamp_at='recall', size=58)
    stat(w(111, 'about'), [('2.5 MILLION', 'PHONES\nWORLDWIDE', YEL, '2.5')], size=190, xshift=160)
    photo(ls(112), 'RP160550_-_20160912_142403', bg='blur', top='IN THE U.S.', top_at=0.1, credit=CPSC)
    photo(w(112, 'cpsc'), 'RP160550_-_20160912_142426', bg='pixel', label='THE CPSC MADE IT OFFICIAL', label_at='official', credit=CPSC)
    stat(w(112, 'about'), [('~1 MILLION', 'PHONES\nIN THE U.S.', YEL, 'one')], size=200, xshift=160)
    stat(w(112, '97'), [('97%', 'HAD THE\nBAD BATTERY', RED, '97')], size=260, xshift=120)
    big(ls(113), [('A STRANGE', WHITE, 130), ('FIX', YEL, 300, 'fix')], bg='navy')
    mp(ls(114), kind='world', hl=['KOR', 'AUS'], hl_at='korea', title='SOFTWARE UPDATE', pins=[(127.8, 36.3, 'SOUTH KOREA', 'korea'), (134, -25, 'AUSTRALIA', 'australia')])
    toon(w(114, 'stopped'), 'cap', mode='cap', fill_at=-0.6, l2_at=9)
    toon(ls(115), 'cap', mode='cap', fill_at=-2.0, l2_at='less')
    cut(ls(116), 'note7_front.png', h=700, label='REPLACEMENT PHONES', label_at='replacement', label_xy=(W / 2, 140))
    big(w(116, 'and'), [('SAMSUNG:', WHITE, 120), ('"SAFE"', GREEN, 280, 'safe')], bg='navy')
    vid(ls(117), M(*SMOKE), ss=3.0, mv='in', grade='red', label='THE REPLACEMENTS SMOKED TOO', label_at='replacements')
    vid(ls(118), M(*AIRPORT), ss=2.0, mv='in', label='OCTOBER 5, 2016', label_at='october')
    vid(w(118, 'plane'), M(*TAKEOFF), ss=4.0, mv='in', label='SOUTHWEST PLANE · LOUISVILLE', label_at='louisville')
    vid(w(118, 'evacuated'), M(*AIRPORT), ss=8.0, mv='in', label='EVACUATED AT THE GATE', label_at='evacuated')
    vid(w(118, 'replacement'), M(*SMOKE), ss=6.0, mv='in', grade='cold', label='A REPLACEMENT NOTE 7 SMOKING', label_at='smoking')
    big(ls(119), [('6 DAYS LATER', WHITE, 110), ('KILLED', RED, 280, 'killed'), ('FOR GOOD', WHITE, 130, 'good')], bg='dark')
    vid(ls(120), M(*AIRPORT), ss=5.0, mv='in', label='OCTOBER 14, 2016', label_at='october')
    head(w(120, 'department'), 'U.S. DEPARTMENT OF TRANSPORTATION', 'OCTOBER 14, 2016', 'U.S. Department of Transportation Bans All Samsung Galaxy Note7 Phones from Airline Flights',
         img='note7_front', stamp='BANNED', stamp_at='banned', size=54, head_color='#1F3A6B')
    mp(w(120, 'every'), kind='us', hl=['USA'], hl_at='every', title='EVERY FLIGHT', labels=[(W / 2, H - 140, 'TO · FROM · WITHIN THE U.S.', 'within')])
    photo(w(120, 'even'), 'Sign_prohibiting', bg='blur', label='EVEN SWITCHED OFF', label_at='switched')
    vid(w(120, 'even', 1), M(*LUGGAGE), ss=2.0, mv='in', label='EVEN IN CHECKED BAGS', label_at='checked')
    photo(ls(121), 'Samsung_Galaxy_Note_7_rear', bg='blur', label='PHONES PEOPLE REFUSED TO RETURN', label_at='refused')
    big(w(121, 'samsung'), [('ONE STEP', WHITE, 140, 'step'), ('FURTHER', YEL, 230, 'further')], bg='dark')
    vid(ls(122), M(*HANDS), ss=4.0, mv='in', label='DECEMBER · U.S. UPDATE', label_at='december')
    toon(w(122, 'stopped'), 'cap', mode='zero', x_at='charging')
    vid(ls(123), M(*NEWS), ss=4.0, mv='in', label='JANUARY 2017', label_at='january')
    head(w(123, 'samsung'), 'SAMSUNG', 'JANUARY 23, 2017', 'Samsung Electronics Announces Cause of Galaxy Note7 Incidents in Press Conference', img='cpsc_16266bSP', size=56)
    stat(w(123, 'after'), [('700', 'RESEARCHERS', YEL, '700')], size=250, xshift=140)
    stat(w(123, 'more'), [('200,000+', 'PHONES TESTED', WHITE, '200')], size=200, xshift=160)
    stat(w(123, '30'), [('30,000', 'BATTERIES', WHITE, '30')], size=220, xshift=150)
    big(ls(124), [('2 BATTERY DEFECTS', YEL, 160, 'two'), ('2 SUPPLIERS', WHITE, 160, 'suppliers')], bg='navy')
    toon(ls(125), 'cap', mode='squeeze', sq_at='squeezed', l2_at=99)
    vid(w(125, 'which'), M(*SPARK), ss=2.0, mv='in', grade='red', label='A SHORT CIRCUIT', label_at='short')
    big(w(125, 'replacements'), [('THE REPLACEMENTS:', WHITE, 110), ('WELDING DEFECTS', RED, 170, 'welding')], bg='dark')
    cut(ls(126), 'note7_blue.png', h=700, stamp='FIRE RISK', stamp_at='fire', stamp_size=120, stamp_xy=(W / 2 + 330, H / 2 - 40))
    vid(ls(127), M(*HACKER), ss=2.0, mv='in', label="IT DOESN'T WANT TO BURN YOUR PHONE", label_at='burn')
    teaser(w(127, 'wants'), sil=F('lcable.png'), kicker='IT WANTS YOUR COMPUTER')

    # ------------------------------------------------------------ #8 THE O.MG CABLE
    item(ls(128), 8, 'THE', 'O.MG CABLE', '2019')
    cut(w(128, 'kind'), 'lcable.png', h=640, label='AN ORDINARY LIGHTNING CABLE?', label_at='kind', label_xy=(W / 2, 140))
    big(ls(129), [("IT'S CALLED", WHITE, 110), ('THE O.MG CABLE', YEL, 200, 'o.mg')], bg='dark')
    vid(ls(130), M(*HACKER), ss=4.0, mv='in', label='2019 · A SECURITY RESEARCHER', label_at='security')
    big(w(130, 'known'), [('KNOWN AS', WHITE, 120), ('"MG"', YEL, 300, 'mg')], bg='dark')
    vid(w(130, 'hand-made'), M(*CIRCUIT), ss=6.0, mv='in', label='HAND-MADE CABLES', label_at='hand-made')
    photo(w(130, 'def'), 'DEF_CON_27_5674433', bg='blur', label='DEF CON', label_at='def')
    photo(w(130, 'biggest'), 'Defcon_27_ctf', bg='blur', label='ONE OF THE BIGGEST HACKING CONFERENCES', label_at='hacking')
    stat(ls(131), [('~4 HOURS', 'TO BUILD\nEACH ONE', YEL, 'four')], size=200, xshift=150, countup=False)
    toon(ls(132), 'omg', mode='reveal', xray_at='hidden', l1='TINY IMPLANT + ITS OWN WI-FI')
    vid(ls(133), M(*LAPTOP), ss=3.0, mv='in', label='PLUG IT INTO A COMPUTER...', label_at='plug')
    toon(w(133, 'attacker'), 'omg', mode='attack', atk_at=0.1, type_at='run')
    vid(w(133, 'as'), M(*HACKER), ss=6.0, mv='in', label='AS IF AT YOUR KEYBOARD', label_at='keyboard')
    toon(ls(134), 'omg', mode='attack', atk_at=-2, type_at=-2, lines=['> keylogger: ON', '> p a s s w o r d', '> 1 2 3 4 5 6'], l2='IT COULD LOG WHAT YOU TYPE', l2_at='log')
    vid(ls(135), M(*FACTORY), ss=4.0, mv='in', label='MASS PRODUCTION', label_at='mass')
    vid(w(135, 'sold'), M(*HACKER), ss=4.0, mv='in', label='SOLD BY HAK5', label_at='hak5')
    vid(ls(136), M(*LAPTOP), ss=1.0, mv='in', label='A TOOL FOR SECURITY TESTING', label_at='tool')
    vid(w(136, 'so'), M(*SERVER), ss=2.0, mv='in', label='HOW EASY IS IT TO HACK?', label_at='easy')
    big(ls(137), [('A SCARY', WHITE, 140), ('POINT', RED, 260, 'point')], bg='dark')
    photo(ls(138), 'Lightning_Cable', bg='pixel', note='can you tell?', note_at='tell', rot=1.4)
    vid(ls(139), M(*AIRPORT), ss=4.0, mv='in', label="A CHARGER YOU'VE DEFINITELY USED", label_at='definitely')
    photo(w(139, 'at'), 'Mobile_Charging_at_Airport', bg='blur', label='AT AN AIRPORT', label_at='airport')

    # ------------------------------------------------------------ #9 PUBLIC CHARGING STATIONS
    item(ls(140), 9, 'PUBLIC', 'CHARGING STATIONS', '2023')
    photo(ls(141), 'Phone_recharge_station', bg='blur', label='FREE CHARGING STATIONS', label_at='airports')
    photo(w(141, 'hotels'), 'Mall_of_Berlin', bg='blur', label='MALLS', label_at='shopping', anim='slideL')
    photo(w(141, 'free'), 'Phone_charging_kiosk', bg='blur', label='FREE POWER', label_at='free', note='battery\ndying?', note_at='dying', note_xy=(W * 0.78, H * 0.22, -7))
    vid(ls(142), M(*CITYNIGHT), ss=2.0, mv='in', label='APRIL 6, 2023', label_at='april')
    big(w(142, 'the'), [('THE FBI', YEL, 220, 'fbi'), ('DENVER OFFICE', WHITE, 120, 'denver')], bg='navy')
    vid(w(142, 'posted'), M(*HANDS), ss=6.0, mv='in', label='A WARNING, POSTED ONLINE', label_at='warning')
    big(w(142, 'avoid'), [('AVOID', RED, 240, 'avoid'), ('FREE CHARGING STATIONS', WHITE, 110, 'free')], bg='dark')
    sh(ls(143), 'quote', text='Bad actors have figured out ways to use public USB ports to introduce malware and monitoring software onto devices.',
       who='FBI DENVER, APRIL 2023', at=0.1, reveal=2.6, hl=['malware', 'monitoring'], size=62)
    vid(w(143, 'ports'), M(*HACKER), ss=8.0, mv='in', label='MALWARE + MONITORING SOFTWARE', label_at='malware')
    vid(w(143, 'software'), M(*CODE), ss=4.0, mv='in', grade='cold')
    big(ls(144), [('5 DAYS LATER:', WHITE, 110), ('THE FCC', YEL, 220, 'fcc')], bg='dark')
    big(w(144, 'think'), [('THINK TWICE', YEL, 200, 'think'), ('BEFORE USING PUBLIC', WHITE, 100, 'public'), ('CHARGING STATIONS', WHITE, 100, 'stations')], bg='navy')
    big(ls(145), [('THE TRICK:', WHITE, 110), ('JUICE', YEL, 230, 'juice'), ('JACKING', RED, 230, 'jacking')], bg='dark')
    photo(ls(146), 'Charger_tip_close', bg='blur', label='A USB PORT', label_at='usb')
    toon(w(146, 'carry'), 'juice', mode='data', power_at=0.1, data_at='data', skull_at=99)
    vid(ls(147), M(*HACKER), ss=10.0, mv='in', label='A HACKED PORT? A CABLE LEFT BEHIND?', label_at='hacked')
    toon(w(147, 'could'), 'juice', mode='data', power_at=-1, data_at=-1, skull_at='talk')
    vid(ls(148), M(*NEWS), ss=6.0, mv='in', label='TO BE FAIR...', label_at='fair')
    big(w(148, 'in'), [('IN THE REAL WORLD:', WHITE, 110), ('EXTREMELY RARE', GREEN, 190, 'extremely')], bg='navy')
    vid(ls(149), M(*CODE), ss=3.0, mv='in', label='FBI: A ROUTINE REMINDER', label_at='routine')
    big(w(149, 'not'), [('NOT A RESPONSE TO', WHITE, 100), ('A SPECIFIC ATTACK', YEL, 150, 'specific')], bg='dark')
    vid(ls(150), M(*HANDS), ss=10.0, mv='in', label='CHEAP AND SIMPLE', label_at='cheap')
    lst(w(150, 'use'), 'SAFER CHARGING', [('YOUR OWN CHARGER', 'own'), ('A WALL OUTLET', 'outlet')], size=90)
    toon(w(150, 'charge-only'), 'juice', mode='block', power_at=-1, data_at=0.2)
    big(ls(151), [('PUBLIC PORTS', WHITE, 130), ('MIGHT STEAL', RED, 180, 'steal'), ('YOUR DATA', WHITE, 130, 'data')], bg='dark')
    teaser(ls(152), sil=F('ikea.png'))

    # ------------------------------------------------------------ #10 IKEA ASKSTORM
    item(ls(153), 10, 'IKEA', 'ÅSKSTORM CHARGER', '2020')
    photo(w(153, 'a'), 'cpsc_ikea-charger.png', bg='blur', label='A 40-WATT USB CHARGER', label_at='40', credit=CPSC)
    photo(ls(154), 'IKEA_Portland', bg='blur', top='SOLD 2020 TO 2023', top_at='2020')
    stat(w(154, 'for'), [('~$30', 'PRICE', YEL, '30')], size=260, xshift=80, countup=False)
    vid(ls(155), M(*STORE), ss=6.0, mv='in', label='GRAB IT AT CHECKOUT', label_at='checkout')
    head(ls(156), 'IKEA · RECALL', 'JANUARY 2024', 'IKEA recalls ÅSKSTORM 40W USB charger worldwide', img='cpsc_ikea-charger.png', stamp='RECALLED', stamp_at='recalled', size=60)
    cut(ls(157), 'ikea.png', h=560, label='THE CABLE COULD WEAR OUT', label_at='wear', label_xy=(W / 2, 140))
    photo(ls(158), 'HK_while_damaged_cable', bg='blur', label='ONCE IT WEARS THROUGH...', label_at='wears', credit=CR(F('HK_while_damaged_cable')) + ' (illustrative)')
    vid(w(158, 'live'), M(*SPARK), ss=8.0, mv='in', grade='red', label='LIVE WIRES EXPOSED', label_at='live')
    stat(ls(159), [('17', 'INCIDENT\nREPORTS', YEL, '17')], size=260, xshift=110, title='IKEA SAID')
    stat(w(159, 'including'), [('5', 'BURNS', RED, '5'), ('4', 'ELECTRIC\nSHOCKS', RED, '4')], size=200, xshift=90)
    mp(ls(160), kind='us', hl=['USA'], hl_at='u.s.', title='IN THE U.S.', labels=[(W / 2, H - 150, 'ABOUT 22,600 SOLD', '22')])
    mp(w(160, 'and'), kind='canada', hl=['CAN'], hl_at='canada', title='CANADA', labels=[(W / 2, H - 150, '10,000 MORE', '10')])
    head(ls(161), "AUSTRALIA'S RECALL NOTICE", 'JANUARY 2024', 'IKEA ÅSKSTORM USB charger recall: risk of burns or death from electric shock', img='cpsc_ikea-charger-label.png', size=60)
    big(w(161, 'it'), [('BURNS', RED, 200, 'burns'), ('OR DEATH', WHITE, 170, 'death'), ('FROM ELECTRIC SHOCK', YEL, 110, 'electric')], bg='dark')
    photo(w(161, 'if'), 'HK_while_damaged_cable', bg='pixel', zoomto=(0.5, 0.5, 1.6, 0.0), note='a damaged\ncable', note_at='damaged', note_xy=(W * 0.76, H * 0.22, -7), credit=CR(F('HK_while_damaged_cable')) + ' (illustrative)')
    cut(ls(162), 'ikea.png', h=560, stamp='FULL REFUND', stamp_at='refund', stamp_color=GREEN, stamp_size=110, stamp_xy=(W / 2 + 300, H / 2 - 60), label='STOP USING IT', label_at='stop', label_xy=(W / 2, 140))
    big(ls(163), [('IKEA RECALLED', WHITE, 130), ('THOUSANDS', YEL, 220, 'thousands')], bg='dark')
    teaser(ls(164), sil=F('anker.png'), kicker='MORE THAN A MILLION')

    # ------------------------------------------------------------ #11 ANKER POWERCORE 10000
    item(ls(165), 11, 'ANKER', 'POWERCORE 10000', '2016')
    photo(ls(166), 'Anker_Store', bg='blur', label='ONE OF THE BEST-KNOWN CHARGER BRANDS', label_at='best')
    cut(w(166, 'this'), 'anker.png', h=520, label='ONE OF ITS MOST POPULAR', label_at='popular', label_xy=(W / 2, 140))
    vid(ls(167), M(*ONLINE), ss=2.0, mv='in', label='ABOUT $27 ONLINE', label_at='27')
    sh(w(167, 'from'), 'timeline', title='ON SALE', events=[('2016', 'FIRST SOLD', '2016'), ('2022', 'LAST SOLD', '2022')])
    head(ls(168), 'U.S. CONSUMER PRODUCT SAFETY COMMISSION', 'JUNE 2025', 'Anker recalls PowerCore 10000 power banks due to fire and burn hazards', img='cpsc_A1263', stamp='RECALLED', stamp_at='recalled', size=58, credit=CPSC)
    stat(w(168, 'about'), [('1.16 MILLION', 'IN THE U.S.', YEL, '1.16')], size=200, xshift=140)
    toon(ls(169), 'runaway', heat_at=0.0, dur=2.6, title='THE BATTERY COULD OVERHEAT')
    stat(w(169, 'and'), [('19', 'REPORTS OF FIRES\nAND EXPLOSIONS', RED, '19')], size=260, xshift=120)
    stat(ls(170), [('2', 'MINOR BURNS', YEL, 'two')], size=260, xshift=110)
    stat(w(170, 'and'), [('$60,000+', 'PROPERTY DAMAGE', RED, '60')], size=200, xshift=170)
    big(ls(171), [('AN UNUSUAL', WHITE, 130), ('RULE', YEL, 280, 'rule')], bg='navy')
    vid(ls(172), M(*HANDS), ss=12.0, mv='in', label='TO GET A REPLACEMENT', label_at='replacement')
    toon(w(172, 'write'), 'recallsteps', img=F('anker.png'), write_at='write', photo_at='photo', dispose_at=99, facility_at=99, credit=CPSC)
    toon(w(172, 'dispose'), 'recallsteps', img=F('anker.png'), write_at=-2, photo_at=-2, dispose_at=0.1, facility_at='recycling', credit=CPSC)
    vid(w(172, 'not'), M(*TRASH), ss=2.0, mv='in', label='NOT IN THE TRASH', label_at='trash')
    toon(ls(173), 'truck', fire_at='fire', l1='DAMAGED BATTERY + GARBAGE TRUCK = FIRE')
    big(ls(174), [("AND IT WASN'T", WHITE, 130), ('OVER', RED, 280, 'over')], bg='dark')
    vid(ls(175), M(*NEWS), ss=8.0, mv='in', label='SEPTEMBER 2025', label_at='september')
    head(w(175, 'announced'), 'U.S. CONSUMER PRODUCT SAFETY COMMISSION', 'SEPTEMBER 2025', 'Another Anker power bank recall', img='cpsc_anker.png', stamp='RECALLED AGAIN', stamp_at='recall', stamp_size=90, size=64, credit=CPSC)
    photo(w(175, 'about'), 'cpsc_anker.png', bg='blur', maxh=560, label='~481,000 MORE POWER BANKS', label_at='481', credit=CPSC)
    big(w(175, 'across'), [('5', YEL, 300, 'five'), ('MORE MODELS', WHITE, 150, 'models')], bg='dark')
    stat(ls(176), [('33', 'REPORTS OF FIRES\nAND EXPLOSIONS', RED, '33')], size=260, xshift=120, title='THIS TIME')
    vid(ls(177), M(*WAREHOUSE), ss=4.0, mv='in', label='NOT THE ONLY BRAND', label_at='only')
    vid(w(177, 'pulling'), M(*PARCEL), ss=4.0, mv='in', label='POWER BANKS PULLED OFF THE MARKET', label_at='pulling')
    vid(ls(178), M(*FIRE), ss=4.0, mv='in', label='A FIRE AT HOME...', label_at='home')
    big(ls(179), [('THE SCARIEST PLACE', WHITE, 110), ('TO CATCH FIRE?', RED, 180, 'fire')], bg='dark')
    vid(w(179, 'inside'), M(*TAKEOFF), ss=2.0, mv='in', label='INSIDE A PASSENGER JET', label_at='passenger')

    # ------------------------------------------------------------ #12 POWER BANKS ON PLANES
    item(ls(180), 12, 'POWER BANKS', 'ON PLANES', '2025')
    photo(w(180, 'air'), 'HL7753', bg='blur', top='JANUARY 28, 2025', top_at=0.1, label='AIR BUSAN', label_at='air', credit=CR(F('HL7753')) + ' (file photo, not the aircraft involved)')
    mp(w(180, 'busan', 1), kind=(110, 135, 18, 40), src='c50', hl=['KOR'], hl_at='busan', title='BUSAN  >  HONG KONG',
       pins=[(129.0, 35.18, 'BUSAN', 'busan'), (114.17, 22.32, 'HONG KONG', 'hong')])
    stat(ls(181), [('170', 'PASSENGERS', YEL, '170'), ('6', 'CREW', WHITE, '6')], size=200, xshift=110, title='ON BOARD')
    toon(ls(182), 'cabin', fire_at='fire', l2='NEAR THE BACK OF THE PLANE', l2_at='back')
    toon(ls(183), 'cabin', fire_at=-3, l2='SMOKE FILLED THE CABIN', l2_at='smoke')
    photo(w(183, 'everyone'), 'Evacuation_slide_on_door', bg='blur', label='EVACUATED DOWN THE SLIDES', label_at='evacuated', credit=CR(F('Evacuation_slide_on_door')) + ' (illustrative)')
    stat(ls(184), [('7', 'MINOR INJURIES', YEL, 'seven')], size=260, xshift=110)
    stat(w(184, 'but'), [('176', 'GOT OUT ALIVE', GREEN, '176')], size=260, xshift=130)
    vid(ls(185), M(*FIRE), ss=8.0, mv='in', grade='red', label="THE PLANE DIDN'T", label_at='plane')
    big(w(185, 'fire'), [('THE FIRE', WHITE, 130), ('DESTROYED', RED, 230, 'destroyed'), ('THE AIRCRAFT', WHITE, 130, 'aircraft')], bg='dark')
    big(ls(186), [('MARCH:', WHITE, 110), ('MOST LIKELY CAUSE', YEL, 150, 'likely')], bg='navy')
    cut(w(186, 'power', off=-0.35), 'amzpb.png', h=520, rot=-6, label='A POWER BANK IN THAT OVERHEAD BIN', label_at='power', label_xy=(W / 2, 140), credit='Image: U.S. CPSC (illustration, not the actual power bank)')
    toon(ls(187), 'runaway', heat_at=-2.0, dur=3.0, title='INSULATION INSIDE BROKE DOWN')
    big(w(187, 'remains'), [('ITS REMAINS:', WHITE, 110), ('BURN MARKS', RED, 220, 'burn')], bg='dark')
    vid(ls(188), M(*TAKEOFF), ss=6.0, mv='in', label='NOT A ONE-OFF', label_at='one')
    vid(w(188, 'power'), M(*LUGGAGE), ss=2.0, mv='in', label='MORE AND MORE OFTEN', label_at='more')
    big(ls(189), [('THE RULES', WHITE, 140), ('CHANGED', YEL, 240, 'changing')], bg='dark')
    photo(ls(190), 'HL7753', bg='pixel', zoomto=(0.5, 0.5, 1.3, 0.0), top='AIR BUSAN: NO POWER BANKS IN OVERHEAD BINS', top_at='banned', credit=CR(F('HL7753')) + ' (file photo)')
    mp(w(190, 'then'), kind=(118, 138, 30, 42), src='c50', hl=['KOR'], hl_at='south', title='SOUTH KOREA: ALL ITS AIRLINES')
    vid(ls(191), M(*AIRPORT), ss=8.0, mv='in', label='JUNE 2025', label_at='june')
    mp(w(191, 'china'), kind='china', hl=['CHN'], hl_at='china', title='CHINA: DOMESTIC FLIGHTS')
    big(w(191, 'called'), [('NO "3C" SAFETY MARK?', YEL, 140, '3c'), ('NOT ON BOARD', WHITE, 140, 'domestic')], bg='dark')
    vid(ls(192), M(*TAKEOFF), ss=3.0, mv='in', label='OCTOBER 2025', label_at='october')
    vid(w(192, 'emirates'), M(*AIRPORT), ss=6.0, mv='in', label='EMIRATES', label_at='emirates')
    big(w(192, 'using'), [('NO USING', WHITE, 130, 'using'), ('POWER BANKS', YEL, 200, 'power'), ('ON BOARD', WHITE, 130, 'board')], bg='navy')
    vid(ls(193), M(*AIRPORT), ss=6.0, mv='in', label='THE BATTERY IN YOUR BAG?', label_at='battery')
    vid(w(193, 'battery'), M(*LUGGAGE), ss=4.0, mv='in', label='NOW YOU KNOW WHY', label_at='know')

    # ------------------------------------------------------------ OUTRO
    vid(ls(194), M(*CITYNIGHT), ss=4.0, mv='in', label='TODAY', label_at='today')
    sh(w(194, 'has'), 'photos', items=[dict(img=F('note7_front.png'), label='BANNED', label_at='banned', at=0.0),
                                      dict(img=F('anker.png'), label='RECALLED', label_at='recalled', at=0.0),
                                      dict(img=F('ikea.png'), label='PULLED', label_at='pulled', at=0.0)],
       bg='gridglow', maxh=480, credit='Images: U.S. CPSC')
    vid(ls(195), M(*BEDPHONE), ss=3.0, mv='in', grade='desat', label='THE UNCOMFORTABLE PART', label_at='uncomfortable')
    big(w(195, 'millions'), [('MILLIONS', YEL, 240, 'millions'), ('NEVER RETURNED', RED, 150, 'never')], bg='dark')
    vid(ls(196), M(*COUCH), ss=4.0, mv='in', label='IN DRAWERS. IN CARS.', label_at='drawers')
    vid(w(196, 'and'), M(*SLEEP), ss=4.0, mv='in', label='RIGHT NEXT TO BEDS', label_at='beds')
    vid(ls(197), M(*HANDS), ss=1.0, mv='in', label='TAKE 10 SECONDS', label_at='ten')
    photo(w(197, 'look'), 'Dark_scene_of_charger_in_socket', bg='blur', label='LOOK AT YOUR CHARGER', label_at='look')
    lst(w(197, 'is'), 'CHECK YOUR CHARGER', [('IS IT GENUINE?', 'genuine'), ('HAS IT BEEN RECALLED?', 'recalled'), ('IS THE CABLE FALLING APART?', 'cable')], size=74)
    vid(ls(198), M(*BEDPHONE), ss=2.0, mv='in')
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
        if d > 4.0 and s['type'] not in ('title',): flag = '  <<< LONG'
        if d < 0.9: flag = '  <<< SHORT'
        if flag: bad += 1
        print(f"{s['start']:7.2f} {d:5.2f} {s['type']:14s} {str(s.get('clip') or os.path.basename(str(s.get('img', ''))) or s.get('l2', '') or s.get('title', ''))[:40]}{flag}")
    print(len(shots), 'shots; avg', T.TOTAL / len(shots), 'flagged', bad)
    print('MISSING assets:', sorted(set(MISSING)))
    print('NO CLIP for pools:', len(NOCLIP))
    print('clip use:', sorted(USE.items(), key=lambda x: -x[1])[:15])
