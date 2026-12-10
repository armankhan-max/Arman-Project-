"""shot list for 'The Deadliest Gaming Headsets Ever Sold'"""
import json, os, re, glob
import timing as T
import scenes
from core import S, W, H, RED, YEL, WHITE, INK, GREEN, CREAM

A = f'{S}/assets'
_OV = json.load(open(f'{A}/ov/dl.json')) if os.path.exists(f'{A}/ov/dl.json') else {}
_OVF = {v['file']: v for v in _OV.values()}
_SEARCH = ['ov', 'cpsc', 'cut', 'img']
LIC = {'by': 'CC BY', 'by-sa': 'CC BY-SA', 'cc0': 'CC0', 'pdm': 'public domain'}

def F(sub):
    hits = []
    for d in _SEARCH:
        if not os.path.isdir(f'{A}/{d}'): continue
        for f in sorted(os.listdir(f'{A}/{d}')):
            if sub in f and f.lower().endswith(('.jpg', '.jpeg', '.png')):
                if d == 'ov' and f not in _OVF: continue
                hits.append(f'{A}/{d}/{f}')
    if not hits: raise KeyError(f'asset not found: {sub}')
    return hits[0]

def short(a, n=30):
    a = re.sub(r'\s+from\s+.*$', '', (a or '').strip())
    a = re.sub(r'^https?://\S+', '', a).strip()
    return a if len(a) <= n else a[:n].rsplit(' ', 1)[0]

def CR(path):
    b = os.path.basename(path); d = os.path.basename(os.path.dirname(path))
    if d == 'ov':
        m = _OVF[b]; lic = LIC[m['license']]; ver = m.get('ver') or ''
        lic_s = lic if m['license'] in ('cc0', 'pdm') else f'{lic} {ver}'
        src = 'Wikimedia Commons' if m.get('source') == 'wikimedia' else ('Flickr' if m.get('source') == 'flickr' else (m.get('source') or ''))
        art = short(m.get('creator'))
        return f'Photo: {art + " / " if art else ""}{src}, {lic_s}'.strip()
    if d == 'cpsc': return 'Image: U.S. Consumer Product Safety Commission'
    if d == 'cut':
        return CUTCR.get(b.rsplit('.', 1)[0])
    return None

CUTSRC = {'vb': 'ov_vb_console.jpg', 'q2': 'ov_q2_meta.jpg', 'gvr': 'ov_gvr_b.jpg', 'hp_senn': 'ov_hp_senn.jpg', 'hp': 'ov_hp_cc0.jpg',
          'phone_buds': 'ov_earbuds_phone.jpg', 'charger': 'ov_charger.jpg', 'hs_ps3': 'ov_hs_ps3.jpg', 'xbox': 'ov_xbox1.jpg', 'hs': 'ov_hs_razer2.jpg'}
CUTCR = {k: CR(f'{A}/ov/{v}') for k, v in CUTSRC.items()}
for k in ('tb_headset', 'n7', 'q2_foam'): CUTCR[k] = 'Image: U.S. Consumer Product Safety Commission'

def mmss(s):
    m, x = s.split(':'); return int(m) * 60 + float(x)

CUT = -0.10
def ls(i, off=CUT): return T.line_start(i) + off
WERR = []
def w(i, key, occ=0, off=CUT):
    try: return T.word_time(i, key, occ) + off
    except KeyError as e:
        WERR.append(str(e)); return T.line_start(i) + 0.5

SH = []
def sh(t, typ, **p):
    p['start'] = t; p['type'] = typ
    SH.append(p); return p

def CP(n): return f'{A}/cpsc/{n}'
def CU(n): return f'{A}/cut/{n}.png'
def vid(t, clip, ss=0.0, mv='in', **k): return sh(t, 'vid', clip=str(clip), ss=ss, mv=mv, **k)
def photo(t, key, **k):
    path = F(key) if not key.startswith('/') else key
    k.setdefault('credit', CR(path))
    return sh(t, 'photo', img=path, **k)
def cut(t, key, **k):
    path = CU(key) if os.path.exists(CU(key)) else F(key)
    k.setdefault('credit', CR(path))
    return sh(t, 'cut', img=path, **k)
def big(t, rows, **k): return sh(t, 'big', rows=rows, **k)
def stat(t, items, **k): return sh(t, 'stat', items=items, **k)
def item(t, n, l1, l2, year=None): return sh(t, 'item', n=n, l1=l1, l2=l2, year=year)
def teaser(t, **k): return sh(t, 'teaser', **k)
def head(t, src, date, txt, **k):
    if 'img' in k and not k['img'].startswith('/'): k['img'] = F(k['img'])
    return sh(t, 'headline', src=src, date=date, text=txt, **k)
def mp(t, **k): return sh(t, 'map', **k)
def toon(t, name, **k): return sh(t, 'toon_' + name, **k)
def lst(t, items, **k): return sh(t, 'list', items=items, **k)
def case(t, title, fields, **k): return sh(t, 'case', title=title, fields=fields, **k)

EMPH_WORDS = '''deadliest deadly death died dead killed kill exploded exploding explosion fire burning burns burnt melted mold recalled recall
warnings warning headaches dizziness red permanent electrocuted shock voltage mains million billion thousands dollars percent rashes
hives itchy swelling banned never invisible glass blood trains train horn distraction viral skit volume louder chemicals hazardous
bpa bps phthalates phthalate temu explosive charges forehead nervegear office subscribe lithium overheat overheating soot blisters
singed injuries hospital emergency 85 decibels hair loud cheap faulty unsafe rare safe silicone foam'''.split()

JPN = (126, 150, 28, 46)
SEA = (92, 122, -3, 22)
EUR = (-12, 62, 34, 66)

# ================================================================== THE CUT LIST
def plan():
    SH.clear()
    # ------------------------------------------------------------ COLD OPEN
    vid(0.0, 52068, ss=2.0, mv='in', grade='cold')
    cut(w(0, 'health'), 'vb', h=440, label='HEALTH WARNINGS ON THE BOX', label_at='health', label_xy=(W / 2, 140), cap=True)
    cut(ls(1), 'q2_foam', h=520, label='RASHES ON THEIR FACES', label_at='rashes', label_xy=(W / 2, 140), cap=True)
    cut(ls(2), 'hp_senn', h=480, stamp='EXPLODED', stamp_at='exploded', stamp_xy=(W / 2 + 300, H / 2 - 60), stamp_size=130, cap=True)
    vid(w(2, 'in'), 40101, ss=1.0, mv='in', label='MID-FLIGHT', label_at='flight')
    sh(ls(3), 'thumb', prods=[(CU('vb'), 430, 730, 330, 0.0), (CU('q2'), W / 2, 700, 380, 0.25), (CU('tb_headset'), 1480, 735, 470, 0.5)],
       line='game over.', credit='Images: HapasFine / Flickr, CC BY 2.0 · abx.justin / Flickr, CC BY-SA 2.0 · U.S. CPSC')
    sh(T.TITLE_START - 0.05, 'title', rows=('THE', 'DEADLIEST', 'GAMING HEADSETS', 'EVER SOLD'))

    # ------------------------------------------------------------ #1 VIRTUAL BOY
    cut(ls(4), 'vb', h=460, stamp='FORGOTTEN?', stamp_at='forgot', stamp_xy=(W / 2 + 300, H / 2 - 120), stamp_size=110, cap=True)
    item(ls(5), 1, 'NINTENDO', 'VIRTUAL BOY', '1995')
    mp(ls(6), kind=JPN, hl=['JPN'], hl_at='japan', title='JULY 1995 · JAPAN')
    mp(w(6, 'north'), kind='us', hl=['USA'], hl_at='america', title='AUGUST 1995 · NORTH AMERICA')
    stat(w(6, '180'), [('$180', 'AT\nLAUNCH', YEL, '180')], size=220, xshift=120)
    photo(ls(7), 'vb_dp4', bg='blur', label='NOTHING LIKE IT BEFORE', label_at='console', rot=1.5)
    toon(w(7, 'real'), 'vboy', title='"REAL 3D GAMES"')
    photo(ls(8), 'vb_lambert', bg='pixel', label='PRESS YOUR FACE INTO IT', label_at='press', rot=-1.5)
    photo(w(8, 'sitting'), 'vb_v1', bg='blur', note='on a little\nstand', note_at='stand', note_xy=(W * 0.78, H * 0.25, -8), rot=1.2)
    big(ls(9), [('EVERYTHING WAS', WHITE, 100), ('RED', RED, 300, 'red'), ('ON BLACK.', WHITE, 140, 'black#1')], bg='dark')
    photo(ls(10), 'vb_dp3', bg='blur', label='WITHIN MINUTES', label_at='minutes', rot=-1.2)
    toon(ls(11), 'vboy', syms=[('HEADACHES', 'headaches'), ('EYE STRAIN', 'eye'), ('DIZZINESS', 'dizziness'), ('SORE NECKS', 'sore')])
    big(ls(12), [('NINTENDO', WHITE, 130), ('KNEW.', RED, 260, 'knew')], bg='maroon')
    mp(ls(13), kind='us', pins=[(-71.06, 42.36, 'BOSTON', 'boston')], hl=[], title='BEFORE LAUNCH: AN EYE RESEARCHER')
    photo(w(13, 'study'), 'vb_kate', bg='blur', label='COULD IT HURT YOUNG EYES?', label_at='young', rot=1.4)
    mp(ls(14), kind=JPN, hl=['JPN'], hl_at=0.2, title='JAPAN: STRICT SAFETY LAWS')
    case(w(14, 'print'), 'VIRTUAL BOY', [('PRINTED ON THE BOX', 'HEALTH WARNINGS', 'health')], img=F('vb_console'), stamp='WARNING', stamp_at='box', credit=CR(F('vb_console')))
    big(ls(15), [('AUTOMATIC', WHITE, 120, 'automatic'), ('PAUSE', YEL, 280, 'pause')], bg='navy')
    photo(w(15, 'reminding'), 'vb_dsc', bg='blur', label='"TAKE A BREAK"', label_at='break', rot=-1.6)
    big(ls(16), [('CHILDREN', WHITE, 120), ('UNDER 7', RED, 260, 'seven'), ("SHOULDN'T PLAY", WHITE, 110, 'play')], bg='maroon')
    stat(ls(17), [('3,000,000', 'HOPED\nTO SELL', WHITE, 'three')], size=190, xshift=200)
    sh(ls(18), 'bars', title='VIRTUAL BOY · UNITS', x0=520, vmax=3.3, unit='MILLION',
       bars=[('THE HOPE', 3.0, '#8A8A8A', 0.0), ('ACTUALLY SOLD', 0.77, RED, '770')])
    sh(ls(19), 'timeline', title='VIRTUAL BOY', events=[('JUL 1995', 'JAPAN\nLAUNCH', 0.1), ('AUG 1995', 'NORTH\nAMERICA', 0.4), ('DEC 1995', 'DEAD IN\nJAPAN', 'december')])
    big(w(19, 'just'), [('JUST', WHITE, 110), ('5 MONTHS', RED, 250, 'five')], bg='dark')
    stat(ls(20), [('22', 'GAMES.\nEVER.', YEL, '22')], size=300, xshift=60)
    photo(ls(21), 'vb_mh2', bg='blur', label="NO SERIOUS INJURIES", label_at='seriously', rot=1.2)
    vid(ls(22), 43597, ss=1.0, mv='in', label='ONE LESSON', label_at='lesson')
    vid(w(22, 'put'), 43567, ss=3.0, mv='in', label="A SCREEN ON YOUR FACE", label_at='screen')
    big(w(22, 'and'), [('YOUR BODY', WHITE, 130), ('FIGHTS BACK', RED, 210, 'fight')], bg='dark')
    big(ls(23), [('NOT EVEN', WHITE, 120), ('THE FIRST', YEL, 240, 'first')], bg='navy')
    case(ls(24), 'SEGA VR', [('STATUS', 'CANCELLED', 'cancelled'), ('REACHED STORES?', 'NEVER', 'stores')], stamp='CANCELLED', stamp_at='stores+0.3')
    vid(w(24, 'after', off=-0.4), 25592, ss=1.0, mv='in', label='HEADACHES + MOTION SICKNESS', label_at='headaches')
    vid(ls(25), 43526, ss=2.0, mv='in')
    teaser(w(25, 'made'), sil=CU('tb_headset'))

    # ------------------------------------------------------------ #2 TURTLE BEACH
    item(ls(27), 2, 'TURTLE BEACH', 'XO FOUR STEALTH', '2015')
    photo(ls(28), 'tb_x4', bg='blur', label='TURTLE BEACH', label_at='turtle', maxh=820, rot=-1.5)
    vid(w(28, 'biggest'), 43532, ss=1.0, mv='in', label='ONE OF THE BIGGEST NAMES', label_at='biggest')
    cut(w(28, 'and'), 'tb_headset', h=600, label='2015', label_at='2015', label_xy=(W / 2, 140))
    photo(w(28, 'brand'), 'xbox2', bg='blur', label='FOR THE NEW XBOX ONE', label_at='xbox', rot=1.3)
    lst(ls(29), [('BEST BUY', 'best'), ('GAMESTOP', 'gamestop'), ('TARGET', 'target'), ('WALMART', 'walmart'), ('AMAZON', 'amazon')], title='SOLD AT', size=62)
    stat(w(29, 'for'), [('$100', 'ABOUT', YEL, 'hundred')], size=260, xshift=120)
    big(ls(30), [('JUNE → SEPTEMBER 2015', YEL, 120, 'june'), ('TENS OF THOUSANDS', WHITE, 140, 'tens')], bg='dark')
    vid(w(30, 'went'), 43524, ss=2.0, mv='in', label='OUT TO GAMERS', label_at='gamers')
    vid(ls(31), 51605, ss=3.0, mv='in', label='THE REPORTS', label_at='reports')
    photo(ls(32), 'mold2', bg='pixel', label='MOLD', label_at='mold', rot=-1.4)
    vid(w(33, 'on'), 51607, ss=2.0, mv='in', label='AGAINST YOUR EARS', label_at='ears')
    vid(w(33, 'hold'), 43599, ss=0.5, mv='in', label='AN INCH FROM YOUR MOUTH', label_at='mouth')
    vid(w(33, 'for'), 43535, ss=4.0, mv='in', label='FOR HOURS', label_at='hours')
    head(ls(34), 'U.S. CONSUMER PRODUCT SAFETY COMMISSION', 'OCTOBER 20, 2015', 'XO FOUR Stealth Gaming Headsets Recalled By Turtle Beach Due to Risk of Exposure to Mold',
         size=52, img=CP('tb_headset.jpg'), stamp='RECALLED', stamp_at='recalled', credit='Source: CPSC')
    stat(w(34, 'recalled'), [('59,500', 'HEADSETS\nRECALLED', RED, '59')], size=230, xshift=160)
    photo(ls(35), 'mold2', bg='blur', zoomto=(0.5, 0.5, 1.5, 0.2), label='MOLD SPORES', label_at='spores', anim='slideR')
    big(w(35, 'respiratory'), [('RISK OF', WHITE, 100), ('RESPIRATORY', YEL, 150, 'respiratory'), ('INFECTIONS', RED, 200, 'infections')], bg='maroon')
    vid(w(35, 'especially'), 4779, ss=6.0, mv='in', label='CHRONIC HEALTH PROBLEMS', label_at='chronic')
    stat(ls(36), [('6', 'REPORTS\nOF MOLD', YEL, 'six')], size=300, xshift=40)
    big(w(36, 'thankfully'), [('NO INJURIES', GREEN, 190, 'injuries'), ('REPORTED', WHITE, 110, 'reported')], bg='dark')
    cut(ls(37), 'tb_headset', h=600, stamp='STOP USING', stamp_at='stop', stamp_xy=(W / 2 + 330, H / 2 - 80), stamp_size=110, label='FREE REPLACEMENT', label_at='free', label_xy=(W / 2, 140))
    photo(ls(38), CP('tb_box.jpg'), bg='blur', label='IS YOURS SAFE?', label_at='safe', rot=-1.2)
    photo(ls(39), CP('tb_serial.jpg'), bg='pixel', note='look for the\ngreen dot', note_at='green', note_xy=(W * 0.78, H * 0.22, -8), rot=1.2)
    vid(ls(40), 25584, ss=1.0, mv='in', label='GROSS', label_at='gross')
    photo(ls(41), 'mold1', bg='pixel', label='AT LEAST YOU CAN SEE IT', label_at='see', rot=-1.2)
    big(ls(42), [('COMPLETELY', WHITE, 130), ('INVISIBLE', YEL, 240, 'invisible')], bg='navy')
    teaser(ls(43), sil=F('kid_hp.'))

    # ------------------------------------------------------------ #3 KIDS' HEADPHONES
    item(ls(44), 3, '"VOLUME-LIMITED"', "KIDS' HEADPHONES", '2016')
    vid(w(44, 'headphones'), 101253, ss=1.0, mv='in', label='MADE JUST FOR CHILDREN', label_at='children')
    photo(ls(45), 'kid_hp.', bg='blur', label='BRIGHT COLORS', label_at='bright', rot=1.4)
    big(w(45, 'and'), [('ONE BIG', WHITE, 130), ('PROMISE', YEL, 250, 'promise')], bg='dark')
    sh(ls(46), 'quote', text='Volume limited. Safe for little ears.', who='ON THE BOX', at=0.05, hl=['limited', 'safe'], size=84)
    stat(ls(47), [('85 dB', 'THE MAGIC\nNUMBER', YEL, '85')], size=250, xshift=160)
    photo(ls(48), 'dbmeter', bg='blur', label='LIMIT FOR LONG SESSIONS', label_at='limit', rot=-1.3)
    vid(ls(49), 42678, ss=1.0, mv='in', label='GAMES', label_at='games')
    vid(w(49, 'tablets'), 101250, ss=1.0, mv='in', label='TABLETS. LONG CAR RIDES.', label_at='tablets')
    big(ls(50), [('DECEMBER', WHITE, 130), ('2016', YEL, 260, '2016')], bg='dark')
    case(w(50, 'the', 0), 'THE TEST', [('WHO', 'THE WIRECUTTER', 'wirecutter'), ('OWNED BY', 'THE NEW YORK TIMES', 'new')])
    vid(w(50, 'decided'), 101260, ss=1.0, mv='in', label='TESTING THE PROMISE', label_at='test')
    vid(ls(51), 51605, ss=8.0, mv='in', label='NOT GREAT', label_at='great')
    stat(ls(52), [('1 IN 3', 'WENT LOUDER\nTHAN 85 dB', RED, 'third')], size=230, xshift=170, title='UP TO')
    toon(w(52, 'went'), 'db', vals=[(82, 'PAIR A'), (84, 'PAIR B'), (94, 'PAIR C')], over_at='louder', title="KIDS' HEADPHONES TESTED")
    vid(ls(53), 4719, ss=1.0, mv='in', label='LATER RESEARCH', label_at='later')
    vid(ls(54), 101251, ss=1.0, mv='in', label='PLUGGED INTO A LAPTOP', label_at='laptop')
    toon(w(54, 'they'), 'db', vals=[(85, 'LIMIT?'), (96, 'LAPTOP'), (103, 'MAX')], over_at='past', title='WELL PAST SAFE LEVELS')
    big(ls(55), [('VAGUE.', WHITE, 220, 'vague'), ('UNCLEAR.', YEL, 220, 'unclear')], bg='dark')
    big(ls(56), [('EVEN IN', WHITE, 120), ('2023', YEL, 280, '2023')], bg='navy')
    case(w(56, 'testers'), 'SOUNDGUYS', [('TESTED', "KIDS' HEADPHONES", 'kids'), ('FOUND', 'MANY STILL TOO LOUD', 'many')])
    vid(w(56, 'still'), 101260, ss=5.0, mv='in', label="DIDN'T MEET THE STANDARD", label_at='standard')
    vid(ls(57), 25592, ss=6.0, mv='in')
    big(ls(58), [('HEARING LOSS IS', WHITE, 110), ('PERMANENT.', RED, 240, 'permanent')], bg='maroon')
    toon(ls(59), 'ear', dmg_at='grow')
    photo(ls(60), 'kid_hp.', bg='pixel', label="CAN'T TELL YOU IT'S TOO LOUD", label_at='loud', rot=-1.5)
    vid(w(60, 'they'), 42688, ss=1.0, mv='in', label='VOLUME UP', label_at='up')
    vid(ls(61), 101331, ss=1.0, mv='in', label='PAID EXTRA FOR SAFETY', label_at='extra')
    cut(ls(62), 'hp_senn', h=480, stamp="DIDN'T GET IT", stamp_at='get', stamp_xy=(W / 2 + 280, H / 2 - 60), stamp_size=110)
    vid(ls(63), 52312, ss=2.0, mv='in', label='YOUR HEAD ON FIRE?', label_at='fire')
    teaser(ls(64), sil=CU('gvr'))
    cut(w(65, 'phone'), 'n7', h=640, stamp='EXPLODING', stamp_at='exploding', stamp_xy=(W / 2 + 300, H / 2 - 40), stamp_size=120)

    # ------------------------------------------------------------ #4 GEAR VR + NOTE 7
    item(ls(66), 4, 'SAMSUNG', 'GEAR VR + NOTE 7', '2016')
    photo(ls(67), 'gvr_b', bg='blur', top='AUGUST 2016', top_at='august', label='A BRAND NEW GEAR VR', label_at='brand', rot=1.3)
    stat(w(67, '99'), [('$99', 'BRAND NEW\nVERSION', YEL, '99')], size=260, xshift=80)
    vid(ls(68), 51604, ss=1.0, mv='in', label='NO EXPENSIVE GAMING PC', label_at='expensive')
    toon(ls(69), 'gearvr', in_at='slide', phone='PHONE', title='SLIDE IN YOUR PHONE')
    photo(w(69, 'strap'), 'gvr_a', bg='blur', label='STRAP IT TO YOUR FACE', label_at='strap', rot=-1.2)
    vid(w(69, 'and'), 43561, ss=2.0, mv='in', label='VIRTUAL REALITY', label_at='virtual')
    photo(ls(70), 'gvr_booth', bg='blur', label='MADE FOR ONE PHONE', label_at='one', rot=1.2)
    cut(ls(71), 'n7', h=660, label='GALAXY NOTE 7', label_at='galaxy', label_xy=(W / 2, 140))
    photo(ls(72), 'n7_disp1', bg='blur', label='FIRST BIG FLAGSHIP WITH USB-C', label_at='usb', rot=-1.3)
    cut(w(72, 'the', 1), 'gvr', h=520, stamp="DIDN'T FIT", stamp_at='fit', stamp_xy=(W / 2 + 280, H / 2 - 80), stamp_size=110)
    photo(ls(73), 'gvr_note', bg='blur', label='LAUNCHED ALONGSIDE IT', label_at='alongside', rot=1.3)
    photo(w(73, 'both'), 'n7_target', bg='pixel', label='SAME DAY', label_at='same', rot=-1.2)
    big(w(73, 'august'), [('AUGUST 19', YEL, 230, 'august'), ('2016', WHITE, 160, '2016')], bg='dark')
    vid(ls(74), 3759, ss=4.0, mv='in', label='WITHIN WEEKS', label_at='weeks')
    stat(ls(75), [('92', 'REPORTS OF\nOVERHEATING', RED, '92')], size=280, xshift=60, title='IN THE U.S. ALONE')
    toon(w(75, 'batteries'), 'battery', heat_at='overheating', fire=False, title='NOTE 7 BATTERY')
    stat(ls(76), [('26', 'REPORTS\nOF BURNS', RED, '26'), ('55', 'PROPERTY\nDAMAGE', YEL, '55')], size=200, xshift=40)
    vid(w(76, 'including', 1), 52312, ss=10.0, mv='in', label='FIRES IN CARS AND A GARAGE', label_at='cars')
    head(ls(77), 'U.S. CONSUMER PRODUCT SAFETY COMMISSION', 'SEPTEMBER 15, 2016', 'Samsung Recalls Galaxy Note7 Smartphones Due to Serious Fire and Burn Hazards',
         size=54, img=CP('n7_a.jpg'), stamp='RECALLED', stamp_at='recalled', credit='Source: CPSC')
    stat(w(77, 'about'), [('1,000,000', 'NOTE 7s\nRECALLED', RED, 'one')], size=190, xshift=180)
    photo(ls(78), 'n7_disp2', bg='blur', label='REPLACEMENT PHONES', label_at='replacement', rot=1.2)
    vid(ls(79), 684, ss=1.0, mv='in', label='THE REPLACEMENTS TOO', label_at='replacements')
    cut(ls(80), 'n7', h=640, stamp='KILLED', stamp_at='killed', stamp_xy=(W / 2 + 300, H / 2 - 40), stamp_size=130)
    head(w(80, 'the', 1), 'U.S. CONSUMER PRODUCT SAFETY COMMISSION', 'OCTOBER 13, 2016',
         'Samsung Expands Recall of Galaxy Note7 Smartphones Based on Additional Incidents with Replacement Phones; Serious Fire and Burn Hazards', size=44, img=CP('n7_b.jpg'), credit='Source: CPSC')
    stat(w(80, 'about'), [('1.9 MILLION', 'PHONES', RED, '1.9')], size=190, xshift=200, title='U.S. RECALL')
    photo(ls(81), 'n7_aircraft', bg='blur', label='BANNED FROM EVERY FLIGHT', label_at='banned', rot=-1.3)
    cut(ls(82), 'gvr', h=520, stamp='NEVER RECALLED', stamp_at='never', stamp_color=INK, stamp_xy=(W / 2 + 260, H / 2 - 80), stamp_size=100)
    vid(ls(83), 52069, ss=2.0, mv='in', label='WHAT IT WAS DESIGNED TO DO', label_at='designed')
    toon(ls(84), 'gearvr', in_at=0.1, phone='NOTE 7', title='ONE OF THE MOST DANGEROUS PHONES OF THE DECADE')
    vid(w(84, 'a', 0), 52068, ss=6.0, mv='in', label='CENTIMETERS FROM YOUR EYES', label_at='centimeters')
    toon(w(84, 'while'), 'gearvr', in_at=-1.0, phone='NOTE 7', hot_at='hot', hot_lab='WORKING HARD. GETTING HOT.')
    photo(ls(85), 'n7_notice', bg='blur', label='PULLED IN TIME', label_at='pulled', rot=1.3)
    vid(ls(86), 4204, ss=4.0, mv='in', label='A FLIGHT TO AUSTRALIA', label_at='australia')
    teaser(w(86, 'pair'), sil=CU('hp_senn'))

    # ------------------------------------------------------------ #5 MID-FLIGHT
    item(ls(87), 5, 'MID-FLIGHT', 'EXPLODING HEADPHONES', '2017')
    mp(w(87, 'a', 0), kind=(85, 170, -48, 52), pins=[(116.4, 39.9, 'BEIJING', 'beijing'), (144.96, -37.81, 'MELBOURNE', 'melbourne')], hl=[], title='FEBRUARY 19, 2017')
    photo(ls(88), 'cabin_delta', bg='blur', label='ABOUT TWO HOURS IN', label_at='two', rot=-1.2)
    vid(w(88, 'with'), 2684, ss=2.0, mv='in', label='BATTERY-POWERED HEADPHONES', label_at='battery')
    vid(ls(89), 52304, ss=0.3, mv='in')
    vid(ls(90), 3463, ss=1.0, mv='in', label='THREW THEM TO THE FLOOR', label_at='threw')
    vid(w(90, 'they'), 684, ss=5.0, mv='in', label='SPARKING. ON FIRE.', label_at='sparking')
    vid(ls(91), 52312, ss=6.0, mv='in')
    photo(ls(92), 'cabin_delta', bg='pixel', zoomto=(0.4, 0.5, 1.5, 0.2), label='FLIGHT ATTENDANTS', label_at='flight', note='a bucket\nof water', note_at='bucket', note_xy=(W * 0.78, H * 0.24, -8))
    toon(ls(93), 'battery', heat_at=0.1, swell_at=0.3, fire_at='melted', fire_lab='MELTED TO THE FLOOR', title='THE BATTERY + THE COVER')
    vid(ls(94), 40101, ss=4.0, mv='in', label='THE REST OF THE FLIGHT', label_at='rest')
    big(w(94, 'coughing'), [('COUGHING', WHITE, 170, 'coughing'), ('AND CHOKING', RED, 170, 'choking')], bg='dark')
    lst(w(94, 'melted'), [('MELTED PLASTIC', 'melted'), ('ELECTRONICS', 'electronics'), ('BURNT HAIR', 'burnt')], title='THE SMELL')
    photo(ls(95), 'mel_jetstar', bg='blur', label='LANDED IN MELBOURNE', label_at='landed', rot=1.2)
    case(w(95, 'her', 1), 'THE INJURIES', [('FACE', 'BLACK WITH SOOT', 0.0), ('HAIR', 'SINGED', 'singed'), ('HAND', 'COVERED IN BLISTERS', 'blisters')])
    big(ls(96), [('AUSTRALIAN TRANSPORT', WHITE, 100, 'australian'), ('SAFETY BUREAU', YEL, 170, 'safety'), ('INVESTIGATED', WHITE, 110, 'investigated')], bg='navy')
    toon(ls(97), 'battery', heat_at=0.2, fire_at='caught', fire_lab='MOST LIKELY CAUGHT FIRE', title='ATSB: THE BATTERIES')
    big(ls(98), [('THE BRAND?', WHITE, 130), ('NEVER NAMED', RED, 210, 'never')], bg='maroon')
    vid(ls(99), 51739, ss=2.0, mv='in')
    vid(ls(100), 51607, ss=6.0, mv='in', label='WIRELESS HEADSETS', label_at='wireless')
    photo(w(100, 'runs'), 'bat_lipo', bg='blur', label='LITHIUM BATTERY', label_at='lithium', rot=-1.3)
    vid(ls(101), 43536, ss=2.0, mv='in', label='USUALLY FINE', label_at='perfectly')
    toon(ls(102), 'battery', tags=[('DAMAGED', 'damaged'), ('OVERCHARGED', 'overcharged'), ('BADLY MADE', 'badly')], heat_at='overheat', fire=False)
    photo(w(102, 'it', 0), 'bat_iphone', bg='pixel', label='OVERHEAT IN SECONDS', label_at='seconds', rot=1.4)
    vid(ls(103), 43540, ss=2.0, mv='in', label='STRAPPED TO YOUR HEAD', label_at='strapped')
    vid(ls(104), 3759, ss=8.0, mv='in')
    teaser(ls(105), sil=CU('q2'))

    # ------------------------------------------------------------ #6 MOSCOW
    item(ls(106), 6, 'THE MOSCOW', 'VR ACCIDENT', '2017')
    mp(ls(107), kind=EUR, pins=[(37.62, 55.75, 'MOSCOW', 0.1)], hl=['RUS'], hl_at=0.1, title='DECEMBER 2017 · RUSSIA')
    vid(w(107, 'man'), 43563, ss=1.0, mv='in', label='44 YEARS OLD', label_at=0.1)
    photo(w(107, 'in', 0), 'mos_block', bg='blur', label='HIS APARTMENT', label_at='apartment', rot=1.2)
    vid(ls(108), 52071, ss=2.0, mv='in', label='SOMEWHERE ELSE', label_at='somewhere')
    toon(ls(109), 'room', hit_at=99, table_at='glass', bubble_at=0.3)
    photo(ls(110), 'glass_table', bg='blur', label='A GLASS TABLE', label_at='glass', rot=-1.2)
    toon(ls(111), 'room', hit_at='crashed', bubble=False, stamp='CRASH')
    photo(ls(112), 'glass1', bg='pixel', label='DIED AT THE SCENE', label_at='died', rot=1.4)
    vid(ls(113), 32790, ss=1.0, mv='in', grade='cold', label='FOUND ON DECEMBER 21', label_at='december')
    vid(ls(114), 32786, ss=1.0, mv='in', label='RUSSIAN INVESTIGATORS', label_at='russian')
    mp(w(114, 'reported'), kind='world', hl=['RUS'], hl_at=0.1, title='REPORTED AROUND THE WORLD')
    big(w(114, 'first'), [('THE FIRST DEATH', RED, 170, 'first'), ('LINKED TO VR GAMING', WHITE, 110, 'linked')], bg='maroon')
    vid(ls(115), 43565, ss=1.0, mv='in', label='WHICH HEADSET? UNKNOWN', label_at='which')
    big(ls(116), [("NOT ONE BRAND", WHITE, 130, 'one'), ('THE WHOLE IDEA', RED, 190, 'whole')], bg='dark')
    vid(ls(117), 43568, ss=1.0, mv='in', label='FORGET THE ROOM', label_at='forget')
    vid(ls(119), 4779, ss=1.0, mv='in', label='U.S. EMERGENCY ROOMS', label_at='emergency')
    stat(w(119, 'an'), [('125', 'VR INJURIES\n(ESTIMATE)', YEL, '125')], size=280, xshift=60, title='2017')
    vid(ls(120), 101255, ss=1.0, mv='in', label='CHEAPER. MILLIONS SOLD.', label_at='cheaper')
    sh(w(120, 'that'), 'bars', title='U.S. ER INJURIES LINKED TO VR (ESTIMATED)', x0=330, vmax=1450, unit='',
       bars=[('2017', 125, YEL, 0.0), ('2021', 1336, RED, '1336')])
    big(ls(121), [('BROKEN BONES', RED, 200, 'broken'), ('MOST COMMON', WHITE, 130, 'common')], bg='dark')
    lst(w(121, 'then'), [('CUTS', 'cuts'), ('BRUISES', 'bruises'), ('SPRAINS', 'sprains')], title='THEN', size=72)
    vid(ls(122), 101254, ss=1.0, mv='in', label='KIDS: FACES', label_at='faces')
    vid(w(122, 'adults'), 43562, ss=2.0, mv='in', label='ADULTS: KNEES, FINGERS, WRISTS', label_at='knees')
    vid(ls(123), 40448, ss=1.0, mv='in', label='PUNCHING WALLS', label_at='punch')
    toon(w(123, 'they'), 'room', hit_at='trip', bubble=False, stamp='TRIP')
    vid(w(123, 'they', 1), 264, ss=6.0, mv='in', label='FORGOTTEN FURNITURE', label_at='furniture')
    vid(ls(124), 43565, ss=8.0, mv='in', label='ONLY THE ONES IN HOSPITAL', label_at='hospital')
    vid(ls(125), 39789, ss=1.0, mv='in')
    teaser(ls(126), sil=CU('phone_buds'))

    # ------------------------------------------------------------ #7 CHARGING PHONE
    item(ls(127), 7, 'HEADPHONES ON A', 'CHARGING PHONE', '2018–2020')
    vid(w(127, 'playing'), 43385, ss=1.0, mv='in', label='HEADPHONES IN', label_at='headphones')
    photo(ls(128), 'charger.', bg='blur', label='PLUG IN THE CHARGER', label_at='plug', rot=1.2)
    vid(ls(129), 31406, ss=1.0, mv='in', label='EVERY SINGLE NIGHT', label_at='night')
    mp(ls(130), kind=SEA, hl=['MYS'], hl_at='malaysia', title='2018 · MALAYSIA')
    vid(w(130, 'found'), 31416, ss=2.0, mv='in', grade='cold', label='16 YEARS OLD', label_at=0.1)
    photo(w(130, 'connected'), 'earbuds_phone', bg='blur', label='CONNECTED TO A CHARGING PHONE', label_at='charging', rot=-1.2)
    photo(ls(131), 'cables', bg='pixel', label='THE SAME CHARGING CABLE', label_at='same', stamp='SHOCK', stamp_at='shock', stamp_size=110)
    mp(ls(132), kind=SEA, pins=[(100.98, 13.36, 'CHONBURI', 'chonburi')], hl=['THA'], hl_at='thailand', title='SEPTEMBER 2019 · THAILAND')
    case(w(132, 'a', 0), 'SASTRA MO-IN', [('AGE', '25', '25'), ('FOUND', 'DEAD IN HIS BED', 'dead')])
    vid(ls(133), 43533, ss=1.0, mv='in', label='PLAYED CONSTANTLY', label_at='constantly')
    vid(w(133, 'often'), 31413, ss=1.0, mv='in', label='GADGETS STILL PLUGGED IN', label_at='plugged')
    cut(ls(134), 'phone_buds', h=460, label='ONE CHARGING. ONE WITH HEADPHONES.', label_at='another', label_xy=(W / 2, 140))
    big(ls(135), [('POST-MORTEM:', WHITE, 120, 'post'), ('ELECTROCUTED', RED, 220, 'electrocuted')], bg='maroon')
    mp(ls(136), kind=SEA, hl=['THA'], hl_at='thailand', title='FEBRUARY 2020 · THAILAND')
    case(w(136, 'named'), 'KRITSADA SUPOL', [('AGE', '24', 0.1), ('FOUND', 'DEAD', 'found')])
    photo(w(136, 'with'), 'earbuds_phone', bg='pixel', label='EARPHONES CONNECTED', label_at='earphones', rot=1.2)
    photo(w(136, 'while'), 'charger.', bg='pixel', label='CHARGING ON A CHEAP CABLE', label_at='cheap', rot=-1.3)
    vid(ls(137), 32790, ss=5.0, mv='in', grade='cold', label='POLICE: ELECTROCUTED', label_at='electrocuted')
    big(ls(138), [('HOW IS THAT', WHITE, 130), ('EVEN POSSIBLE?', YEL, 200, 'possible')], bg='dark')
    toon(w(138, 'a', 0), 'shock', fail_at=99, safe_at='five', title='A PHONE CHARGER')
    cut(ls(139), 'charger', h=520, label='BETWEEN THE WALL AND THE PHONE', label_at='wall', label_xy=(W / 2, 140))
    photo(ls(140), 'cables', bg='blur', zoomto=(0.5, 0.5, 1.5, 0.2), label='CHEAP OR BROKEN CHARGER', label_at='cheap', anim='slideR')
    toon(w(140, 'and'), 'shock', fail_at='mains', title='WHEN A CHARGER FAILS')
    toon(ls(141), 'shock', fail_at=-1.0, title='THE PATH OF THE CURRENT')
    vid(w(141, 'and'), 100578, ss=1.0, mv='in', label='INTO THE PERSON', label_at='person')
    big(ls(142), [('VERY', WHITE, 140), ('RARE', GREEN, 280, 'rare')], bg='dark')
    lst(w(143, 'faulty', off=-0.45), [('A FAULTY CABLE', 'faulty'), ('A CHEAP CHARGER', 'cheap'), ('AN UNSAFE OUTLET', 'unsafe')], title='USUALLY INVOLVED')
    photo(ls(144), 'charger.', bg='blur', note='$1 online?', note_at='dollar', note_xy=(W * 0.76, H * 0.22, -7), rot=-1.2)
    vid(w(144, 'maybe'), 31416, ss=6.0, mv='in', label="DON'T FALL ASLEEP WEARING IT", label_at='asleep')
    vid(ls(145), 101254, ss=4.0, mv='in')
    teaser(ls(146), sil=CU('q2'))

    # ------------------------------------------------------------ #8 QUEST 2
    item(ls(147), 8, 'OCULUS', 'QUEST 2 FOAM', '2021')
    photo(ls(148), 'q2_meta', bg='blur', top='OCTOBER 2020', top_at='october', label='OCULUS QUEST 2', label_at=0.3, rot=1.2)
    stat(w(148, 'for'), [('$299', 'AT\nLAUNCH', YEL, '299')], size=260, xshift=80)
    vid(ls(149), 40459, ss=1.0, mv='in', label='NO WIRES. NO PC.', label_at='wires')
    vid(w(149, 'just'), 52074, ss=1.0, mv='in', label='JUST PLAY', label_at='play')
    photo(ls(150), 'q2_point', bg='blur', label='ONE OF THE BEST-SELLING VR HEADSETS', label_at='best', rot=-1.2)
    vid(ls(151), 101271, ss=1.0, mv='in', label='SOON AFTER LAUNCH', label_at='soon')
    toon(ls(152), 'face', off_at=0.2, tags=[('RED', 'red'), ('ITCHY', 'itchy'), ('BURNING', 'burning')])
    lst(ls(153), [('RASHES', 'rashes'), ('SWELLING', 'swelling'), ('HIVES', 'hives'), ('BUMPS', 'bumps')], title='REPORTED', size=70)
    cut(w(153, 'right'), 'q2_foam', h=560, label='THE FOAM FACE PAD', label_at='foam', label_xy=(W / 2, 140))
    big(ls(154), [('JULY', WHITE, 140), ('2021', YEL, 270, '2021')], bg='dark')
    head(w(154, 'which'), 'U.S. CONSUMER PRODUCT SAFETY COMMISSION', 'JULY 27, 2021',
         'Facebook Technologies Recalls Removable Foam Facial Interfaces for Oculus Quest 2 Virtual Reality Headsets Due to Skin Irritation Hazard',
         size=46, img=CP('q2_foam1.png'), stamp='RECALLED', stamp_at='recalled', credit='Source: CPSC')
    stat(ls(155), [('4,000,000', 'FOAM PADS\nIN THE U.S.', RED, 'four')], size=200, xshift=170, title='ABOUT')
    mp(w(155, 'plus', off=-0.35), kind=(-168, -50, 22, 78), hl=['CAN'], hl_at='canada', title='+172,600 IN CANADA')
    stat(ls(156), [('5,716', 'REPORTS OF SKIN\nIRRITATION', YEL, '5716')], size=230, xshift=150)
    vid(w(156, 'skin'), 4515, ss=8.0, mv='in', label='SKIN IRRITATION', label_at='skin')
    stat(ls(157), [('45', 'NEEDED MEDICAL\nATTENTION', RED, '45')], size=300, xshift=40, bg='maroon')
    photo(ls(158), 'q2_meta', bg='pixel', stamp='SALES PAUSED', stamp_at='paused', stamp_size=110, rot=-1.2)
    photo(ls(159), CP('q2_foam2.png'), bg='cream', label='FREE SILICONE COVER', label_at='silicone', maxh=760)
    big(ls(160), [('FROM AUGUST 24', YEL, 180, 'august'), ('IN EVERY NEW BOX', WHITE, 120, 'box')], bg='navy')
    vid(ls(161), 101085, ss=5.0, mv='in', label='MANUFACTURING: "SAFE"', label_at='safe')
    big(w(161, 'and'), [('THE RATE OF REPORTS:', WHITE, 100), ('"SMALL"', YEL, 260, 'small')], bg='dark')
    vid(ls(162), 101271, ss=6.0, mv='in', label="DIDN'T FEEL SMALL", label_at='feel')
    big(ls(163), [('A QUESTION', WHITE, 130), ('NOBODY ASKED', YEL, 200, 'nobody')], bg='navy')
    cut(ls(164), 'q2_foam', h=520, label='IF THE FOAM DID THAT...', label_at='foam', label_xy=(W / 2, 140))
    cut(w(164, 'what'), 'tb_headset', h=600, label='WHAT ABOUT THE PLASTIC?', label_at='plastic', label_xy=(W / 2, 140))
    vid(ls(165), 43598, ss=1.0, mv='in', label='HOLD THAT THOUGHT', label_at='hold')
    vid(ls(166), 4855, ss=1.0, mv='in', label='SILENCE', label_at='silence')
    teaser(w(166, 'and', 0), sil=CU('hp_senn'))

    # ------------------------------------------------------------ #9 OUTSIDE
    item(ls(167), 9, 'NOISE-BLOCKING', 'HEADPHONES OUTSIDE', '2012 STUDY')
    vid(w(167, 'built'), 44742, ss=1.0, mv='in', label='ONE THING REALLY WELL', label_at='one')
    big(ls(168), [('BLOCK OUT', WHITE, 140), ('THE WORLD', YEL, 230, 'world')], bg='dark')
    lst(ls(169), [('NOISE CANCELING', 'noise'), ('CLOSED BACKS', 'closed'), ('THICK PADDING', 'thick')], title='BUILT TO ISOLATE')
    vid(w(169, 'you'), 99899, ss=1.0, mv='in', label="CAN'T HEAR A THING", label_at='doorbell')
    vid(ls(170), 43526, ss=8.0, mv='in', label='GREAT IN YOUR BEDROOM', label_at='bedroom')
    vid(ls(171), 2988, ss=1.0, mv='in', label='NOT SO GREAT OUTSIDE', label_at='outside')
    big(ls(172), [('IN', WHITE, 120), ('2012', YEL, 280, '2012')], bg='navy')
    mp(w(172, 'researchers'), kind='us', pins=[(-76.94, 38.99, 'UNIVERSITY OF MARYLAND', 'university')], hl=[], states=['Maryland'], hl_at='maryland', title='THE STUDY')
    vid(w(172, 'looked'), 98, ss=1.0, mv='in', label='EVERY CASE THEY COULD FIND', label_at='every')
    toon(w(172, 'pedestrian'), 'ped', bubble_at=0.3, label='HIT BY A CAR OR TRAIN', label_at='car')
    vid(w(172, 'while'), 4855, ss=5.0, mv='in', label='WEARING HEADPHONES', label_at='headphones')
    stat(ls(173), [('116', 'CASES\n2004 – 2011', YEL, '116')], size=300, xshift=60)
    big(ls(174), [('~70%', RED, 300, '70'), ('DIED', WHITE, 160, 'died')], bg='maroon')
    vid(ls(175), 3025, ss=1.0, mv='in', label='MORE THAN HALF: TRAINS', label_at='half')
    vid(ls(176), 44742, ss=6.0, mv='in', label='MOSTLY YOUNG MEN, UNDER 30', label_at='young')
    stat(ls(177), [('29%', 'HAD A\nWARNING', YEL, '29')], size=280, xshift=60)
    photo(w(177, 'horn'), 'rail_night', bg='blur', label='A HORN. A WHISTLE. A SHOUT.', label_at='horn', rot=1.2)
    big(ls(178), [("THEY DIDN'T", WHITE, 130), ('HEAR IT.', RED, 240, 'hear')], bg='dark')
    vid(ls(179), 1594, ss=2.0, mv='in', label='RISING EVERY YEAR', label_at='rising')
    sh(w(179, 'from'), 'bars', title='CASES PER YEAR', x0=560, vmax=52, unit='', bars=[('START OF STUDY', 16, YEL, '16'), ('END OF STUDY', 47, RED, '47')])
    vid(ls(180), 41192, ss=1.0, mv='in', label='ONLY THE ONES IN THE NEWS', label_at='news')
    photo(ls(181), 'tracks', bg='blur', label="COULDN'T PROVE EVERY CRASH", label_at='prove', rot=-1.2)
    big(ls(182), [('TWO BIG', WHITE, 140), ('PROBLEMS', RED, 230, 'problems')], bg='dark')
    lst(ls(183), [("YOU CAN'T HEAR IT COMING", 'hear'), ('YOUR ATTENTION IS ELSEWHERE', 'attention')], title='THE RESEARCHERS', size=66)
    photo(ls(184), 'avp_store', bg='blur', label='THE MOST EXPENSIVE ONE', label_at='expensive', rot=1.2)
    teaser(ls(185))

    # ------------------------------------------------------------ #10 VISION PRO
    item(ls(186), 10, 'APPLE', 'VISION PRO', '2024')
    photo(ls(187), 'avp_store', bg='pixel', top='FEBRUARY 2, 2024', top_at='february', label='LAUNCH DAY', label_at='launched', rot=-1.2)
    stat(w(187, 'and'), [('$3,499', '', YEL, '3499')], size=280, xshift=300, title='THE PRICE?')
    big(ls(188), [('NOT A "VR HEADSET"', WHITE, 110, 'vr'), ('A "SPATIAL COMPUTER"', YEL, 160, 'spatial')], bg='navy')
    vid(ls(189), 52071, ss=6.0, mv='in', label='APPS FLOAT AROUND YOU', label_at='apps')
    big(ls(190), [('WITHIN', WHITE, 130), ('DAYS', YEL, 280, 'days')], bg='dark')
    vid(w(190, 'the', 0), 4111, ss=1.0, mv='in', label='THE WORST POSSIBLE WAY', label_at='worst')
    big(ls(191), [('A VIDEO WENT', WHITE, 110), ('VIRAL', RED, 290, 'viral')], bg='maroon')
    photo(w(191, 'of'), 'ct_parked', bg='blur', label='TESLA CYBERTRUCK', label_at='tesla', rot=1.2)
    vid(w(191, 'while'), 42039, ss=1.0, mv='in', label='WEARING A VISION PRO', label_at='vision')
    vid(w(191, 'tapping'), 52074, ss=6.0, mv='in', label='TAPPING THE AIR', label_at='tapping')
    vid(ls(192), 72, ss=1.0, mv='in', label='BEHIND THE WHEEL', label_at='wheel')
    photo(ls(193), 'buttigieg', bg='blur', label='U.S. TRANSPORTATION SECRETARY', label_at='transportation', rot=-1.2)
    big(w(193, 'had'), [('HAD TO POST', WHITE, 120, 'post'), ('A REMINDER', YEL, 220, 'reminder')], bg='navy')
    vid(ls(194), 42037, ss=5.0, mv='in', label='EVERY DRIVER-ASSIST SYSTEM', label_at='every')
    big(w(194, 'human'), [('A HUMAN DRIVER', WHITE, 120, 'human'), ('IN CONTROL', YEL, 200, 'control'), ('AT ALL TIMES', RED, 150, 'times')], bg='dark')
    stat(ls(195), [('24 MILLION+', 'VIEWS', YEL, '24')], size=210, xshift=220, title='THE ORIGINAL CLIP')
    vid(ls(196), 72, ss=8.0, mv='in', label='THE MAN WHO MADE IT', label_at='man')
    big(w(196, 'said'), [('"A', WHITE, 140), ('SKIT"', YEL, 260, 'skit')], bg='dark')
    stat(w(196, 'only'), [('30–40', 'SECONDS\nWHILE DRIVING', RED, '30')], size=240, xshift=120)
    photo(ls(197), 'avp_store', bg='blur', zoomto=(0.3, 0.4, 1.5, 0.2), label="APPLE'S OWN SAFETY GUIDE", label_at='safety', anim='slideL')
    big(w(197, 'never'), [('NEVER USE IT', RED, 210, 'never'), ('WHILE OPERATING A MOVING VEHICLE', WHITE, 74, 'operating')], bg='maroon')
    vid(ls(198), 42039, ss=8.0, mv='in', label='THE ROAD, THROUGH CAMERAS', label_at='cameras')
    big(w(198, 'is'), [('STILL A', WHITE, 130), ('DISTRACTION', RED, 220, 'distraction')], bg='dark')
    toon(ls(199), 'drive', go_at='one')
    vid(ls(200), 4272, ss=1.0, mv='in', label='NO DEATHS REPORTED', label_at='killed')
    vid(ls(201), 43541, ss=1.0, mv='in')
    teaser(ls(202), sil=CU('tb_headset'))

    # ------------------------------------------------------------ #11 VOLUME
    item(ls(203), 11, 'YOUR GAMING', 'HEADSET VOLUME', '2025')
    stat(ls(204), [('3 BILLION', 'PEOPLE PLAY\nVIDEO GAMES', YEL, 0.0)], size=200, xshift=120, title='AROUND')
    vid(w(204, 'with'), 43599, ss=0.5, mv='in', label='HEADSET ON. FOR HOURS.', label_at='hours')
    lst(ls(205), [('FOOTSTEPS', 'footsteps'), ('GUNSHOTS', 'gunshots'), ('EXPLOSIONS', 'explosions'), ('TEAMMATES YELLING', 'teammates')], title='IN YOUR EARS', size=66)
    vid(ls(206), 43535, ss=8.0, mv='in', label='LOUDER = ADVANTAGE?', label_at='louder')
    vid(w(206, 'you'), 51608, ss=1.0, mv='in', label='TURN IT UP', label_at='turn')
    big(ls(207), [("THAT'S THE", WHITE, 130), ('TRAP', RED, 300, 'trap')], bg='dark')
    big(ls(208), [('THE WORLD HEALTH', WHITE, 110, 'world'), ('ORGANIZATION', YEL, 160, 'organization')], bg='navy')
    stat(w(208, 'more'), [('1 BILLION+', 'YOUNG PEOPLE\nAT RISK', RED, 'billion')], size=200, xshift=190)
    vid(w(208, 'because'), 51739, ss=6.0, mv='in', label='UNSAFE LISTENING', label_at='unsafe')
    big(ls(209), [('UNTIL 2025', YEL, 210, '2025'), ('NO SAFE LISTENING STANDARD', WHITE, 90, 'standard')], bg='dark')
    vid(w(209, 'for'), 43538, ss=1.0, mv='in', label='FOR VIDEO GAMES', label_at='video')
    lst(ls(210), [('CONSOLES', 'consoles', 'consoles+0.3'), ('GAMES', 'games', 'games+0.3'), ('GAMING HEADSETS', 'headsets', 'headsets+0.3')], title='NO STANDARD FOR')
    big(ls(211), [('FEBRUARY', WHITE, 140), ('2025', YEL, 280, '2025')], bg='navy')
    case(w(211, 'the', 0), 'WHO + ITU', [('WHO', 'WORLD HEALTH ORGANIZATION', 'who'), ('ITU', 'INTERNATIONAL TELECOM UNION', 'international')], stamp='FINALLY', stamp_at='finally')
    vid(w(211, 'the', 1), 42667, ss=1.0, mv='in', label='FIRST GLOBAL STANDARD', label_at='first')
    vid(w(211, 'video'), 43524, ss=6.0, mv='in', label='VIDEO GAMES + ESPORTS', label_at='esports')
    lst(ls(212), [('VOLUME LIMITS', 'volume'), ('WARNINGS', 'warnings'), ('TRACKING YOUR SOUND EXPOSURE', 'tracking')], title='THE STANDARD ASKS FOR', size=64)
    vid(w(212, 'much'), 51609, ss=1.0, mv='in', label='SOUND EXPOSURE OVER TIME', label_at='time')
    big(ls(213), [('A RECOMMENDATION.', YEL, 140, 'recommendation'), ('NOT A LAW.', RED, 210, 'law')], bg='dark')
    vid(ls(214), 51605, ss=12.0, mv='in')
    big(ls(215), [("IT DOESN'T HURT", WHITE, 120, 'hurt'), ('NO PAIN.', WHITE, 170, 'pain'), ('NO WARNING.', RED, 170, 'warning')], bg='maroon')
    photo(ls(216), 'tinnitus', bg='blur', label='RINGING', label_at='ringing', rot=-1.2)
    vid(ls(217), 43531, ss=1.0, mv='in', label='SOMETIMES IT GOES AWAY', label_at='goes')
    photo(ls(218), 'audiogram', bg='pixel', label='DAMAGE CAN STAY. IT ADDS UP.', label_at='stay', rot=1.2)
    toon(ls(219), 'ear', dmg_at='gone', stamp="THEY DON'T COME BACK")
    cut(ls(220), 'tb_headset', h=600, label='THE DEADLIEST PART?', label_at='deadliest', label_xy=(W / 2, 140))
    big(ls(221), [('THE VOLUME', WHITE, 140), ('SLIDER', RED, 280, 'slider')], bg='dark')
    cut(ls(222), 'q2_foam', h=540, label='REMEMBER THIS?', label_at='remember', label_xy=(W / 2, 140))
    teaser(ls(223), sil=CU('hp_senn'))

    # ------------------------------------------------------------ #12 CHEMICALS
    item(ls(224), 12, 'EVERY HEADPHONE', 'TESTED', '2026')
    mp(w(224, 'a', 0), kind=EUR, hl=['CZE'], hl_at='czech', title='ARNIKA · CZECH REPUBLIC')
    case(w(224, 'working'), 'TOXFREE LIFE FOR ALL', [('FUNDED BY', 'THE EU', 'eu'), ('SCALE', 'NEVER DONE BEFORE', 'nobody')])
    vid(w(224, 'did', off=-0.3), 4719, ss=3.0, mv='in', label='AT THIS SCALE', label_at='scale')
    stat(ls(225), [('81+', 'HEADPHONES', YEL, '81'), ('50+', 'BRANDS', WHITE, '50')], size=220, xshift=40)
    sh(w(225, 'including'), 'photos', items=[dict(img=F('hp_sony'), label='SONY', label_at='sony', at=0.0), dict(img=F('earbuds.'), label='APPLE', label_at='apple', at='apple-0.3'),
                                             dict(img=F('hp_senn'), label='SENNHEISER', label_at='sennheiser', at='sennheiser-0.4')], bg='dark', maxh=470, title='INCLUDING', credit=CR(F('hp_sony')))
    vid(ls(226), 101085, ss=1.0, mv='in', label='TAKEN APART', label_at='apart')
    stat(ls(227), [('180', 'PLASTIC SAMPLES\nTESTED', YEL, '180')], size=280, xshift=40)
    big(ls(228), [('EVERY SINGLE PAIR', WHITE, 130, 'every'), ('HAZARDOUS', RED, 200, 'hazardous'), ('CHEMICALS', WHITE, 140, 'chemicals')], bg='maroon')
    toon(ls(229), 'chem', mols=['BPA', 'BPA', 'BPA'], heat_at=99, title='BISPHENOL A (BPA)')
    stat(w(229, 'was'), [('98%', 'OF SAMPLES\nHAD BPA', RED, '98')], size=280, xshift=40)
    stat(ls(230), [('> 3/4', 'HAD BPS\n(ITS REPLACEMENT)', YEL, 'three')], size=240, xshift=60, countup=False)
    lst(ls(231), [('PHTHALATES', 'phthalates'), ('FLAME RETARDANTS', 'flame')], title='ALSO FOUND')
    vid(ls(232), 4719, ss=6.0, mv='in', label='LINKED TO HORMONE DISRUPTION', label_at='hormone')
    big(ls(233), [('MOSTLY SMALL', WHITE, 160, 'small'), ('AND LEGAL', GREEN, 190, 'legal')], bg='dark')
    photo(ls(234), 'kid_hp2', bg='blur', label="ONE PAIR OF CHILDREN'S HEADPHONES", label_at='children', rot=-1.2)
    big(w(234, 'sold'), [('SOLD ON', WHITE, 120), ('TEMU', '#FF7A1A', 260, 'temu')], bg='dark')
    sh(w(234, 'about'), 'bars', title='PHTHALATE LEVEL', x0=660, vmax=5.6, unit='×', bars=[('EU LIMIT', 1, GREEN, 0.0), ("KIDS' PAIR (TEMU)", 5, RED, 'five')])
    toon(ls(235), 'chem', heat_at='heat', heat_lab='HEAT + SWEAT', title='FROM THE PLASTIC ONTO YOUR SKIN')
    vid(ls(236), 51627, ss=1.0, mv='in', label='HOW GAMERS USE A HEADSET', label_at='gamers')
    vid(ls(237), 51603, ss=1.0, mv='in', label='HOURS AT A TIME', label_at='hours')
    vid(w(237, 'hot'), 25584, ss=5.0, mv='in', label='HOT AND SWEATY', label_at='hot')
    vid(ls(238), 43527, ss=1.0, mv='in', label='TO BE FAIR', label_at='fair')
    big(ls(239), [('NO IMMEDIATE', WHITE, 140, 'immediate'), ('HEALTH RISK', GREEN, 210, 'health')], bg='dark')
    photo(ls(240), 'pellets.', bg='blur', label="WHAT'S INSIDE THE PLASTIC", label_at='inside', rot=1.2)
    big(w(240, 'not'), [('NOT HOW MUCH', WHITE, 130, 'not'), ('GETS INTO YOUR BODY', YEL, 150, 'body')], bg='navy')
    vid(ls(241), 43532, ss=6.0, mv='in', label='LONG-TERM EXPOSURE', label_at='long')
    vid(w(241, 'is'), 42688, ss=4.0, mv='in', label='ESPECIALLY TEENAGERS', label_at='teenagers')
    photo(ls(242), 'hs_ps3', bg='blur', label='THE QUESTION FROM EARLIER', label_at='question', rot=-1.2)
    vid(ls(243), 51607, ss=10.0, mv='in', label='ON YOUR HEAD, EVERY DAY', label_at='head')
    big(ls(244), [('WHAT IS IT', WHITE, 140), ('MADE OF?', YEL, 250, 'made')], bg='dark')

    # ------------------------------------------------------------ OUTRO
    sh(ls(245), 'photos', items=[dict(img=CP('tb_headset.jpg'), label='RECALLED', label_at='recalled', at=0.0), dict(img=CP('q2_foam2.png'), label='FIXED', label_at='fixed', at='fixed-0.3'),
                                 dict(img=F('vb_console'), label='FORGOTTEN', label_at='forgotten', at='forgotten-0.4')], bg='gridglow', maxh=440, title='TODAY', credit=CR(F('vb_console')))
    photo(ls(246), 'vb_v2', bg='blur', label="A COLLECTOR'S ITEM", label_at='collector', rot=1.2)
    photo(w(246, 'the', 1), CP('q2_foam2.png'), bg='cream', label='SILICONE COVERS', label_at='silicone', maxh=700)
    cut(w(246, 'the', 2), 'n7', h=640, stamp='GONE', stamp_at='gone', stamp_xy=(W / 2 + 280, H / 2 - 40), stamp_size=140)
    big(ls(247), [('ONE MORE HEADSET', WHITE, 120, 'one'), ('NEVER SOLD.', RED, 210, 'never'), ('ON PURPOSE.', YEL, 140, 'purpose')], bg='dark')
    photo(ls(248), 'pl_ces', bg='blur', top='NOVEMBER 2022', top_at='november', label='PALMER LUCKEY', label_at='palmer', rot=-1.2)
    photo(w(248, 'the'), 'pl_rift.', bg='blur', label='FOUNDED OCULUS', label_at='founded', rot=1.2)
    toon(w(248, 'revealed'), 'luckey', charges_at=99, sensor_at=99)
    toon(ls(249), 'luckey', charges_at='three', sensor_at=99)
    toon(ls(250), 'luckey', charges_at=-1, sensor_at='sensor')
    toon(ls(251), 'luckey', charges_at=-1, sensor_at=-1, flash_at='flash', stamp='GAME OVER')
    big(w(251, 'and'), [('KILL YOU', RED, 260, 'kill'), ('IN REAL LIFE', WHITE, 150, 'real')], bg='maroon')
    big(ls(252), [('INSPIRED BY', WHITE, 100), ('"NERVEGEAR"', YEL, 200, 'nervegear'), ('SWORD ART ONLINE', WHITE, 110, 'sword')], bg='navy')
    photo(ls(253), 'pl_look', bg='blur', label='"A PIECE OF OFFICE ART"', label_at='office', rot=-1.2)
    photo(ls(254), 'pl_hold', bg='pixel', label="NEVER USED IT HIMSELF", label_at='used', rot=1.2)
    toon(w(254, 'because'), 'luckey', charges_at=-1, sensor_at=-1, flash_at=99)
    big(ls(255), [('THE DEADLIEST HEADSET', WHITE, 120), ('WAS NEVER SOLD', RED, 190, 'never')], bg='dark')
    vid(ls(256), 43526, ss=10.0, mv='in', label='THE ONES WE WEAR EVERY DAY', label_at='every')
    vid(w(256, 'without'), 51739, ss=10.0, mv='in')
    lst(ls(257), [('CHECK YOUR CHARGERS', 'check'), ('TURN DOWN THE VOLUME', 'turn'), ('CLEAR SOME SPACE', 'clear')], title='SO')
    vid(w(257, 'and'), 43597, ss=4.0, mv='in', label='TAKE A BREAK', label_at='break')
    vid(ls(258), 52069, ss=6.0, mv='in')
    sh(w(258, 'make'), 'outro', sub_at='subscribe', credit='Music: Kevin MacLeod (incompetech.com), CC BY 4.0')


# ================================================================== B-ROLL POOLS (auto-split of long shots)
POOLS = {
    'intro': [52068, 43597, 43526, 43567],
    'i1': [('p', 'vb_dp1'), ('p', 'vb_stereo'), 25592, ('p', 'vb_liftarn'), ('p', 'vb_dp2'), 4111, ('p', 'vb_mh1')],
    'i2': [43526, ('p', 'xbox1'), 43532, 4719, 43531, ('p', 'rift_xbox'), 43533, 41192],
    'i3': [101253, 101251, 42678, 101260, 101250, 42688, 101331],
    'i4': [52068, ('p', 'n7_disp3'), 43561, ('p', 'gvr_note2'), 43562, 52069],
    'i5': [4204, 4368, 40101, 3361, 2684, ('p', 'cabin_delta')],
    'i6': [43563, 43547, 264, 52071, 43565, 40448, 101270, 32786],
    'i7': [43385, 31406, 39789, 31413, 51388, 31416],
    'i8': [40459, 52074, 101271, ('p', 'q2_girl2'), 43568, 52069, ('p', 'quest1')],
    'i9': [2988, 3025, 4855, 1594, 2013, 98, 44742, 99899, 4272],
    'i10': [72, 42039, 42037, 52071, 4272],
    'i11': [43535, 51608, 43538, 42667, 43540, 51627, 51609],
    'i12': [4719, 101085, ('p', 'pellets2'), 43527, 51603, ('p', 'hp_cc0')],
    'outro': [43567, ('p', 'pl_rift2'), 52068, 52069],
}
NOSPLIT = {'title', 'thumb', 'item', 'teaser', 'outro', 'list', 'bars', 'timeline', 'case'}
MAXD = 3.6
_DUR = {}
def clipdur(cid):
    if cid not in _DUR:
        import subprocess
        pth = f'{A}/mk/{cid}.mp4'
        if not os.path.exists(pth): _DUR[cid] = 0.0
        else:
            r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', pth], capture_output=True, text=True).stdout.strip()
            try: _DUR[cid] = float(r)
            except ValueError: _DUR[cid] = 0.0
    return _DUR[cid]

def sec_at(t):
    i = max([j for j in range(len(T.L)) if T.line_start(j) <= t + 0.15] or [0])
    return T.L[i]['sec']

_USE = {}
def pool_pick(sec, avoid=()):
    pool = [p for p in POOLS.get(sec, []) if (isinstance(p, tuple) or clipdur(str(p)) > 3)]
    if not pool: pool = [p for p in POOLS['intro'] if clipdur(str(p)) > 3]
    n = _USE.get(sec, 0); _USE[sec] = n + 1
    for k in range(len(pool)):
        c = pool[(n + k) % len(pool)]
        if c not in avoid: return c, n
    return pool[n % len(pool)], n

def make_broll(t, sec, avoid=()):
    c, n = pool_pick(sec, avoid)
    if isinstance(c, tuple):
        path = F(c[1])
        return dict(type='photo', start=t, img=path, credit=CR(path), bg=['blur', 'pixel'][n % 2], rot=[1.3, -1.3][n % 2], auto=True)
    return dict(type='vid', start=t, clip=str(c), ss=(n * 3.1) % max(1.0, clipdur(str(c)) - 4.5), mv=['in', 'l', 'r', 'in'][n % 4], auto=True)

def fix_missing(shots):
    for s in shots:
        if s['type'] == 'vid' and clipdur(s['clip']) <= 0:
            c, n = pool_pick(sec_at(s['start']))
            if isinstance(c, tuple):
                path = F(c[1])
                keep = {k: s[k] for k in ('start', 'label', 'label_at', 'top', 'top_at', 'stamp', 'stamp_at') if k in s}
                s.clear(); s.update(keep); s.update(type='photo', img=path, credit=CR(path), bg='blur', missing=True)
            else:
                s['missing_from'] = s['clip']; s['clip'] = str(c); s['ss'] = (n * 3.1) % max(1.0, clipdur(str(c)) - 4.5)

def autosplit(shots):
    WS = [a for a, b, ww, li in T.all_words()]
    changed = True
    while changed:
        changed = False
        shots.sort(key=lambda s: s['start'])
        for i, s in enumerate(shots):
            e = shots[i + 1]['start'] if i + 1 < len(shots) else T.TOTAL
            d = e - s['start']
            if d <= MAXD or s['type'] in NOSPLIT: continue
            cands = [a + CUT for a in WS if s['start'] + 1.9 < a + CUT < e - 1.0]
            if not cands: continue
            tt = min(cands, key=lambda a: abs(a - (s['start'] + min(2.6, d / 2))))
            prev = s.get('clip')
            shots.insert(i + 1, make_broll(tt, sec_at(tt), avoid=(prev,)))
            changed = True
            break
    return shots

def fix_ss(shots):
    for a, b in zip(shots, shots[1:] + [None]):
        e = b['start'] if b else T.TOTAL
        if a['type'] == 'vid':
            cd = clipdur(a['clip']); d = e - a['start']
            if a['ss'] + d * a.get('speed', 1.0) > cd - 0.2:
                a['ss'] = max(0.0, cd - 0.25 - d * a.get('speed', 1.0))

def build():
    plan()
    scenes.EMPH.clear(); scenes.EMPH.update(EMPH_WORDS)
    _USE.clear()
    shots = sorted(SH, key=lambda s: s['start'])
    shots[0]['start'] = 0.0
    fix_missing(shots)
    shots = autosplit(shots)
    shots[0]['start'] = 0.0
    fix_ss(shots)
    for a, b in zip(shots, shots[1:]):
        a['end'] = b['start']
    shots[-1]['end'] = T.TOTAL
    return shots

if __name__ == '__main__':
    shots = build()
    bad = 0
    from collections import Counter
    for s in shots:
        d = s['end'] - s['start']
        flag = ''
        if d > 4.0 and s['type'] not in ('title', 'outro'): flag = '  <<< LONG'
        if d < 0.9: flag = '  <<< SHORT'
        if d < 0: flag = '  <<< NEGATIVE'
        if s.get('missing_from'): flag += f"  (sub for {s['missing_from']})"
        if s.get('missing'): flag += '  (missing clip -> photo)'
        if flag: bad += 1
        print(f"{s['start']:7.2f} {d:5.2f} {s['type']:14s} {'A ' if s.get('auto') else '  '}{str(s.get('clip') or os.path.basename(str(s.get('img', ''))) or s.get('l2', '') or s.get('title', ''))[:40]}{flag}")
    print(len(shots), 'shots; avg', T.TOTAL / len(shots), 'flagged', bad)
    print('WERR', *WERR, sep='\n')
    print('types', Counter(s['type'] for s in shots).most_common())
