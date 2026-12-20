"""shot list for 'The Most Dangerous Noodles Ever Sold'"""
import json, os, re, glob
import timing as T
import scenes
from core import S, W, H, RED, YEL, WHITE, INK, GREEN, CREAM

A = f'{S}/assets'

# ------------------------------------------------------------------ asset helpers + credits
_CIDX = json.load(open(f'{A}/commons/index.json'))
_CCR = {}
for _t, _v in _CIDX.items():
    _CCR['c_' + re.sub(r'[^A-Za-z0-9]+', '_', _t[5:])[:60]] = (_v.get('artist') or '', _v.get('license') or '')

_SEARCH = ['commons', 'cut', 'img']
_CUTSRC = {}
MISSING = set()   # cut file stem -> commons file it was made from

def F(sub):
    """find unique asset by substring"""
    hits = []
    for d in _SEARCH:
        if not os.path.isdir(f'{A}/{d}'): continue
        for f in sorted(os.listdir(f'{A}/{d}')):
            if sub in f and f.lower().endswith(('.jpg', '.jpeg', '.png')):
                hits.append(f'{A}/{d}/{f}')
    if not hits:
        if os.environ.get('EDL_LAX'):
            MISSING.add(sub); return f'{A}/commons/MISSING_{sub}'
        raise KeyError(f'asset not found: {sub}')
    return hits[0]

def _clean_artist(art):
    art = re.sub(r'<[^>]+>', '', art).strip()
    art = re.sub(r'https?://\S+', '', art).strip()
    art = art.split('\n')[0].strip()
    if art.lower().startswith('flickr - '): art = art[9:]
    if len(art) > 34: art = art[:34].rsplit(' ', 1)[0]
    return art

def CR(path):
    b = os.path.basename(path)
    d = os.path.basename(os.path.dirname(path))
    if d == 'cut':
        src = _CUTSRC.get(b.rsplit('.', 1)[0])
        if not src:
            m = os.path.join(A, 'cut', b.rsplit('.', 1)[0] + '.src')
            if os.path.exists(m): src = open(m).read().strip()
        if src: return CR(f'{A}/commons/{src}')
        return None
    if d == 'commons':
        art, lic = _CCR.get(b.rsplit('.', 1)[0], ('', ''))
        art = _clean_artist(art)
        if lic.lower() in ('public domain', 'no restrictions', 'pd'):
            return f'Image: {art + " / " if art else ""}Wikimedia Commons (public domain)'
        if lic == 'CC0':
            return f'Image: {art + " / " if art else ""}Wikimedia Commons (CC0)'
        return f'Photo: {art} / Wikimedia Commons, {lic}'
    return None

# ------------------------------------------------------------------ anchors
CUT = -0.10  # cut a hair before the word lands

def ls(i, off=CUT): return T.line_start(i) + off
def le(i, off=0.0): return T.line_end(i) + off

def w(i, key, occ=0, off=CUT):
    try:
        return T.word_time(i, key, occ) + off
    except KeyError:
        # fall back to the word's position in the written line, scaled to the spoken duration
        toks = T.L[i]['text'].split()
        k = re.sub(r'[^a-z0-9]', '', str(key).lower())
        n = 0
        for j, tk in enumerate(toks):
            if re.sub(r'[^a-z0-9]', '', tk.lower()).startswith(k):
                if n == occ:
                    return T.line_start(i) + T.L[i]['dur'] * j / max(1, len(toks)) + off
                n += 1
        raise

SH = []
def sh(t, typ, **p):
    p['start'] = t; p['type'] = typ
    SH.append(p)
    return p

# shortcuts -------------------------------------------------------------
def vid(t, clip, ss=0.0, mv='in', **k): return sh(t, 'vid', clip=str(clip), ss=ss, mv=mv, **k)
def photo(t, key, **k):
    path = F(key) if not key.startswith('/') else key
    k.setdefault('credit', CR(path))
    k.setdefault('bg', 'blur')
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
        k['img'] = F(k['img'])
        k.setdefault('credit', CR(k['img']))
    return sh(t, 'headline', src=src, date=date, text=txt, **k)
def doc(t, key, **k):
    path = F(key); k.setdefault('credit', CR(path))
    return sh(t, 'doc', img=path, **k)
def mp(t, **k): return sh(t, 'map', **k)
def toon(t, name, **k): return sh(t, 'toon_' + name, **k)
def case(t, title, fields, **k): return sh(t, 'case', title=title, fields=fields, **k)
def tl(t, title, events): return sh(t, 'timeline', title=title, events=events)
def lst(t, title, items, **k): return sh(t, 'list', title=title, items=items, **k)
def quote(t, txt, **k): return sh(t, 'quote', text=txt, **k)

# map views (lon0, lon1, lat0, lat1)
V_IN = (62, 100, 5, 37)
V_KR = (116, 136, 30, 44)
V_ASIA = (90, 142, -12, 44)
V_SEA = (93, 128, -11, 27)
V_TW = (108, 132, 16, 32)
V_CN = (95, 136, 18, 54)
V_EU = (-12, 32, 40, 62)
V_US = (-127, -65, 23, 51)
V_JP = (126, 146, 29, 44)

EMPH_WORDS = '''spicy banned ban recalled recall lead killed died dead death deaths poison poisoning poisoned toxin toxic acid cancer carcinogen
capsaicin children child kids burns burned scald boiling tipped msg glutamate umami salt sodium fat tallow benzopyrene
ethylene oxide formalin formaldehyde borax bodies bongkrekic antidote liver kidneys brain nine six twelve
maggi nestle nestlé buldak samyang nongshim neoguri indomie sedaap lucky taipei denmark india korea china indonesia vietnam
million billion dollars tonnes destroyed prank twist panic syndrome viral challenge fire stomach camera instant
subscribe danger dangerous deadly hazardous unsafe charged court overturned cleared'''.split()


# ================================================================== THE CUT LIST
def plan():
    SH.clear()
    # ------------------------------------------------------------ COLD OPEN
    vid(0.0, 51239, ss=2.0, mv='in', grade='desat')
    cut(w(0, 'spicy'), 'cut_buldak', h=560, label='TOO SPICY FOR A WHOLE COUNTRY', label_at='entire', label_xy=(W / 2, 140), cap=True)
    cut(ls(1), 'cut_maggi', h=600, stamp='BANNED', stamp_at='banned', stamp_xy=(W / 2 + 330, H / 2 - 60), stamp_size=130, cap=True)
    cut(ls(2), 'cut_ckt', h=560, label='6 PEOPLE DEAD', label_at='killed', label_xy=(W / 2, 140), cap=True)
    sh(ls(3), 'thumb', prods=[(F('cut_cup'), 560, 560, 470, 0.0), (F('cut_maruchan'), 1380, 560, 460, 0.12),
                             (F('cut_sedaap'), 1580, 640, 360, 0.24), (F('cut_bowl'), W / 2, 760, 520, 0.36)],
       text='deadly.', tags=[('banned?', 230, 330, -8), ('recalled', 190, 620, 6), ('lead?', 250, 880, -10), ('toxic?', 1740, 330, 9), ('MSG?', 1760, 850, -6)],
       arrow=(1240, 300, 1080, 560))
    sh(T.TITLE_START - 0.05, 'title', red='DANGEROUS', subj='NOODLES')

    # ------------------------------------------------------------ #1 BULDAK
    vid(ls(4), 41175, ss=0.5, mv='in')
    item(ls(5), 1, 'SAMYANG BULDAK', '"FIRE NOODLES"', '2012')
    photo(ls(6), 'Korea_International_Ramyeon_Fair_Samyang', top='SOUTH KOREA · 2012', top_at='2012', label='SAMYANG BULDAK', label_at=0.3)
    mp(w(6, 'stir'), kind=V_KR, src='c50', hl=['KOR'], hl_at='korea', pins=[(126.98, 37.57, 'SEOUL', 0.2)], title='LAUNCHED 2012')
    photo(w(6, 'thick'), 'Buldak_Ramen_20210114_002', bg='pixel', note='thick red\nchili sauce', note_at='red', note_xy=(W * 0.78, H * 0.25, -8), rot=1.5)
    vid(ls(7), 51253, ss=0.5, mv='in')
    vid(ls(8), 4915, ss=1.0, mv='in', label='THEN THE INTERNET FOUND IT', label_at='internet')
    vid(ls(9), 41289, ss=2.0, mv='in', label='#FIRENOODLECHALLENGE', label_at='fire')
    vid(w(9, 'suddenly'), 41270, ss=3.0, mv='r')
    vid(w(9, 'sweating'), 44439, ss=1.0, mv='in', grade='warm')
    vid(w(9, 'gasping'), 50964, ss=1.0, mv='in', grade='warm')
    vid(ls(10), 51249, ss=2.0, mv='in')
    vid(w(10, 'streamers'), 41272, ss=2.0, mv='l', label='STACKED FOR VIEWS', label_at='stacked')
    mp(ls(11), kind='world', hl=['KOR'], hl_at='seoul', pins=[(126.98, 37.57, 'SEOUL', 'seoul')], title='FROM A NICHE SNACK...')
    mp(w(11, 'global'), kind='world', hl=['KOR', 'USA', 'CHN', 'IDN', 'MYS', 'PHL', 'GBR', 'FRA', 'DEU', 'BRA', 'MEX', 'AUS', 'IND', 'THA', 'VNM', 'CAN', 'JPN', 'SAU'], hl_at='global', title='...TO A GLOBAL OBSESSION')
    vid(ls(12), 18305, ss=1.0, mv='in', label="SAMYANG'S SALES EXPLODED", label_at='exploded')
    big(w(12, 'most'), [('MOST OF THE MONEY', WHITE, 110, 0.0), ('FROM OVERSEAS', YEL, 190, 'overseas')], bg='navy')
    toon(ls(13), 'heat', mode='meter', fill_at=0.1, level=0.55, title='TURNING UP THE HEAT')
    toon(ls(14), 'heat', mode='meter', fill_at='2x', level=0.78, marks=[('ORIGINAL', 0.4, '#FFC72C'), ('2X SPICY', 0.68, '#FF7A1A'), ('3X SPICY', 0.95, '#E5322B')], title='BULDAK HEAT LEVELS')
    photo(w(14, 'marketed'), 'Buldak_Ramen_20210114_004', bg='blur', label='"ONE OF THE HOTTEST IN THE WORLD"', label_at='hottest', rot=-1.6)
    vid(ls(15), 51255, ss=1.0, mv='in')
    vid(ls(16), 51258, ss=1.0, mv='in')
    vid(w(16, 'milk'), 51236, ss=2.0, mv='r', label='NO MILK ALLOWED', label_at='milk')
    vid(w(16, 'rite'), 51250, ss=4.0, mv='in')
    mp(ls(17), kind=V_EU, src='c50', hl=['DNK'], hl_at='denmark', pins=[(12.57, 55.68, 'COPENHAGEN', 'denmark')], title='JUNE 2024')
    big(w(17, 'nobody'), [('DENMARK DID', WHITE, 110, 0.0), ('SOMETHING', WHITE, 120, 'something'), ('NOBODY EXPECTED', YEL, 160, 'nobody')], bg='dark')
    head(ls(18), 'DANISH VETERINARY AND FOOD ADMINISTRATION', 'JUNE 2024', 'Recall: three Samyang Buldak noodle products, over a risk of acute capsaicin poisoning',
         img='Buldak_Ramen_20210114_001', stamp='RECALLED', stamp_at='recalled', size=52, head_color='#C8102E')
    lst(ls(19), 'WHY THE RECALL?', [('CONTAMINATED?', 'contaminated', 'contaminated+0.6'), ('MISLABELED?', 'mislabeled', 'mislabeled+0.6')], bg='dark')
    big(ls(20, off=-0.15), [('TOO', WHITE, 200, 'too'), ('SPICY.', RED, 330, 'spicy')], bg='maroon')
    toon(ls(21), 'heat', mode='kid', kid_at='capsaicin', title='CAPSAICIN')
    big(w(21, 'acute'), [('ACUTE', WHITE, 160, 0.0), ('POISONING', RED, 230, 'poisoning')], bg='maroon')
    stat(ls(22), [('113 MG', 'CAPSAICIN IN\nONE PACKET', RED, '113')], size=230, xshift=150, title='3X SPICY · AT LEAST')
    photo(w(22, 'in'), 'SAMYANG_INSTANT_NOODLES_HOT_CHICKEN_CHEESE_FLAVOUR_2', bg='pixel', note='one packet', note_at='packet', note_xy=(W * 0.78, H * 0.2, -6))
    big(ls(23), [('THE WARNING WAS FOR', WHITE, 90, 0.0), ('CHILDREN.', YEL, 260, 'children')], bg='dark')
    vid(ls(24), 3759, ss=2.0, mv='in', label='MORE THAN A BURN', label_at='burn')
    lst(ls(25), 'TOO MUCH CAPSAICIN', [('NAUSEA', 'nausea'), ('VOMITING', 'vomiting'), ('STOMACH PAIN', 'stomach'), ('BLOOD PRESSURE SPIKE', 'spike')], size=66)
    toon(ls(26), 'heat', mode='kid', kid_at='fraction', title='A SMALL BODY, A SMALLER LIMIT')
    vid(ls(27), 8741, ss=1.0, mv='in', label='THE INTERNET LAUGHED', label_at='laughed')
    vid(ls(28), 41201, ss=1.0, mv='in')
    vid(w(28, 'too'), 51241, ss=0.5, mv='in', label='"TOO HOT FOR DENMARK"', label_at='hot')
    photo(ls(29), 'Korea_International_Ramyeon_Fair_Samyang', bg='pixel', zoomto=(0.5, 0.5, 1.5, 0.0), label='SAMYANG: "NOT A QUALITY ISSUE"', label_at='quality')
    stat(w(29, 'its'), [('113 MG', 'DANISH LAB', RED, 0.15), ('27.8 MG', "SAMYANG'S LAB", WHITE, 'far')], size=150, xshift=60, title='SAME NOODLE, TWO LABS')
    tl(ls(30), 'THE BULDAK RECALL', [('JUN 11', 'RECALL', 0.1), ('JUL 2024', 'RE-RAN THE\nNUMBERS', 're'), ('2X & STEW', 'BACK ON\nSHELVES', 'two+0.2')])
    case(ls(31), 'DENMARK · JULY 2024', [('2X SPICY', 'LIFTED', 'two'), ('HOT CHICKEN STEW', 'LIFTED', 'products')], stamp='CLEARED', stamp_at='products+0.4', stamp_color=GREEN)
    photo(ls(32), 'Buldak_Ramen_20210114_004', bg='pixel', top='3X SPICY?', top_at=0.0, rot=2)
    cut(ls(33, off=-0.15), 'cut_buldak', h=560, stamp='STILL BANNED', stamp_at=0.25, stamp_xy=(W / 2 + 300, H / 2 - 60), stamp_size=120)
    vid(ls(34), 51257, ss=2.0, mv='in')
    big(w(34, 'least'), [('THE LEAST SCARY', WHITE, 130, 'least'), ('THING ON THIS LIST', YEL, 120, 'thing')], bg='dark')
    teaser(ls(35), sil=F('cut_cup'))

    # ------------------------------------------------------------ #2 CUP NOODLES
    item(ls(36), 2, 'THE INSTANT', 'NOODLE CUP', '1971')
    photo(ls(37), 'Cup_Noodles_Museum_Yokohama_9052316955', top='JAPAN · 1971', top_at='1971', label='NISSIN CUP NOODLES', label_at='nissin', rot=-1.5)
    toon(w(37, 'changed'), 'cup', mode='invent', cup_at='changed')
    photo(ls(38), 'Kikunae_Ikeda', bg='blur') if False else None
    photo(ls(38), 'Cup_Noodle_Museum_Yokohama', bg='blur', label='MOMOFUKU ANDO', label_at='momofuku', note="replica of his\nbackyard shed", note_at='invented', note_xy=(W * 0.76, H * 0.22, -6))
    big(w(38, 'invented'), [('INVENTED', WHITE, 110, 'invented'), ('INSTANT NOODLES', YEL, 160, 'instant'), ('1958', RED, 200, '1958')], bg='dark')
    photo(ls(39), 'Cup_Noodles_Museum_Yokohama_9052316955', bg='pixel', zoomto=(0.3, 0.6, 1.7, 0.0), label='1958: CHICKEN RAMEN', label_at='chicken')
    photo(w(39, 'block'), 'Instantnoodles', bg='blur', note='a block of\nfried noodles', note_at='block', note_xy=(W * 0.77, H * 0.24, -7), rot=1.4)
    vid(w(39, 'soaked'), 808, ss=1.0, mv='in')
    mp(ls(40), kind=V_US, hl=['USA'], hl_at='america', title='A TRIP TO AMERICA')
    toon(w(40, 'breaking'), 'cup', mode='invent', cup_at='cups', l1='NO RAMEN BOWLS?', l2='USE A CUP')
    photo(ls(41), 'Cup_Noodles_2', bg='gridglow' if False else 'blur', label='NOODLES IN THE CUP', label_at='cup', rot=-2)
    photo(ls(42), 'CupNoodles_Museum_02', bg='blur', label='TENS OF BILLIONS SOLD', label_at='tens', rot=1.5)
    photo(w(42, 'ando'), 'CupNoodles_Museum_01', bg='pixel', label='A NATIONAL HERO IN JAPAN', label_at='national', rot=-1.2)
    lst(ls(43), 'THE PITCH', [('NO POT', 'pot'), ('NO STOVE', 'stove'), ('NO BOWL', 'bowl')], size=86)
    vid(ls(44), 808, ss=4.0, mv='in', label='PEEL · POUR · WAIT 3 MIN', label_at='peel')
    photo(ls(45), 'Boxes_of_Nissin', bg='blur', label='ONE OF THE BEST-SELLING FOODS ON EARTH', label_at='best', rot=1)
    stat(ls(46), [('120 BILLION', 'SERVINGS OF INSTANT\nNOODLES A YEAR', YEL, '120')], size=200, xshift=230, title='TODAY')
    photo(w(46, 'noodles'), 'Instant_noodle_isle_2007', bg='blur', rot=-1.4)
    vid(ls(47), 3839, ss=1.0, mv='in', label='A HIDDEN PROBLEM', label_at='hidden')
    toon(ls(48), 'cup', mode='tip', tip_at=10, fall=False, label='BOILING WATER · TALL CUP')
    vid(ls(49), 4553, ss=2.0, mv='in', label='OFTEN MADE BY KIDS', label_at='kids')
    photo(ls(50), 'Bulfinch_Building_at_Massachusetts', bg='blur') if False else None
    mp(ls(50), kind=V_US, hl=['USA'], hl_at=0.1, pins=[(-87.63, 41.88, 'UNIVERSITY OF CHICAGO', 'chicago')], title='2023 · 10 YEARS OF CHILD SCALD BURNS')
    vid(w(50, 'ten'), 4766, ss=1.0, mv='in', label='CHILD SCALD BURNS', label_at='scald')
    stat(ls(51), [('790', 'CHILD SCALD BURNS', WHITE, 0.0)], size=230, xshift=150)
    stat(w(51, '245'), [('790', 'SCALD\nBURNS', WHITE, 0.0), ('245', 'FROM INSTANT\nNOODLES', RED, 0.1)], size=190, xshift=60)
    big(ls(52, off=-0.15), [('ALMOST', WHITE, 120, 0.0), ('1 IN 3', RED, 300, 'one')], bg='maroon')
    sh(ls(53), 'bars', title='SCALD BURNS IN THE STUDY', x0=640, vmax=790, unit='',
       bars=[('ALL SCALD BURNS', 790, INK, 0.1), ('INSTANT NOODLES', 245, RED, 0.4)])
    vid(ls(54), 4720, ss=0.5, mv='in', grade='desat', label='OFTEN ALONE', label_at='alone')
    vid(w(54, 'alone', off=-0.4), 4543, ss=0.5, mv='in', grade='desat')
    head(ls(55), "SHRINERS CHILDREN'S", 'STUDY', 'Researchers tested how easily instant soup containers tip over', size=56, head_color='#1F3A6B')
    photo(w(55, 'tested'), 'Cup_Noodle_Curry_2024', bg='pixel', label='THE CONTAINERS THEMSELVES', label_at='containers', rot=1.5)
    toon(ls(56), 'cup', mode='tip', tip_at='tipped', fall=True, label='TALL AND NARROW')
    big(w(56, 'just'), [('JUST', WHITE, 140, 0.0), ('23°', RED, 330, '23')], bg='maroon')
    toon(ls(57), 'cup', mode='tip', tip_at='over', fall=True, label='ONE BUMP IS ENOUGH')
    vid(w(57, 'hand'), 4792, ss=1.0, mv='in')
    big(ls(58), [("THEY DON'T SPLASH.", WHITE, 120, 0.0), ('THEY STICK.', RED, 240, 'stick')], bg='dark')
    photo(ls(59), 'shrimp_flavor_cooked', bg='pixel', zoomto=(0.5, 0.5, 2.0, 0.0), note='wet noodles\nhold the heat', note_at='cling', note_xy=(W * 0.76, H * 0.22, -6))
    vid(ls(60), 41192, ss=1.0, mv='in', label='FAMILIES SUED', label_at='sued')
    case(w(60, 'claiming'), 'THE LAWSUITS', [('CLAIM', 'CUPS TIP TOO EASILY', 'tip')], img=F('Cup_Noodles_2'))
    sh(ls(61), 'case', title='THE LAWSUITS', fields=[('CLAIM', 'CUPS TIP TOO EASILY', 0.0)], img=F('Cup_Noodles_2'), stamp='SETTLED', stamp_at='settled', credit=CR(F('Cup_Noodles_2')))
    vid(ls(62), 4795, ss=1.0, mv='in', label='BURN DOCTORS', label_at='burn')
    lst(ls(63), 'BURN DOCTORS SAY', [('LET IT COOL', 'cool'), ('USE A WIDE BOWL', 'wide'), ('NO KIDS CARRYING IT', 'never')], size=70)
    photo(ls(64), 'Cup_Noodles_2', bg='pixel', rot=2, note='only the outside', note_at='outside', note_xy=(W * 0.76, H * 0.24, -6))
    teaser(ls(65), sil=F('cut_block'))

    # ------------------------------------------------------------ #3 INSTANT RAMEN
    item(ls(66), 3, 'INSTANT RAMEN', 'THE REGULAR KIND', '1958')
    photo(ls(67), 'Instant_ramen_packages_in_H_Mart', bg='blur', label='CHEAP · FAST', label_at='cheap', rot=-1.2)
    vid(w(67, 'students'), 26092, ss=1.0, mv='in', label='"BASICALLY A FOOD GROUP"', label_at='food')
    photo(ls(68), 'Production_of_instant_noodles', bg='blur', label='FLASH-FRIED IN OIL', label_at='flash', rot=1.4)
    vid(w(68, 'which'), 808, ss=2.0, mv='in')
    photo(ls(69), 'Four_Seas_Instant_Noodle_a', bg='pixel', note='surprising\namount of fat', note_at='fat', note_xy=(W * 0.76, H * 0.24, -6))
    vid(ls(70), 4779, ss=0.5, mv='in', label='A FEW YEARS AGO', label_at='few')
    vid(w(70, 'inside'), 4733, ss=3.0, mv='in')
    case(ls(71), 'THE DOCTOR', [('NAME', 'DR. BRADEN KUO', 'braden'), ('SPECIALTY', 'GASTROENTEROLOGIST', 'gastroenterologist')])
    photo(w(71, 'massachusetts'), 'Front_Entrance_of_Massachusetts', bg='blur', label='MASSACHUSETTS GENERAL HOSPITAL', label_at=0.1)
    toon(ls(72), 'gut', break_at=99, note=False)
    vid(ls(73), 2856, ss=1.0, mv='in', label='SWALLOWED THE CAMERA', label_at='swallowed')
    photo(w(73, 'instant'), 'Cooking_instant_noodles', bg='pixel', rot=-1.6, label='MEAL 1: INSTANT RAMEN', label_at='instant')
    photo(ls(74), 'Alu_Mimi', bg='blur', rot=1.4, label='MEAL 2: HOMEMADE RAMEN', label_at='homemade')
    big(ls(75), [('THE FOOTAGE WAS', WHITE, 110, 0.0), ('STRANGE.', YEL, 240, 'strange')], bg='dark')
    toon(ls(76), 'gut', break_at='breaking')
    toon(ls(77), 'gut', break_at=99, note=True)
    vid(ls(78), 4911, ss=1.0, mv='in', label='THE VIDEO WENT VIRAL', label_at='viral')
    vid(w(78, 'decided'), 41175, ss=2.0, mv='r', label='"IT SITS IN YOUR STOMACH FOREVER"', label_at='stomach')
    big(ls(79), [('NOT TRUE.', RED, 260, 0.0)], bg='dark')
    quote(ls(80), 'Way too small to prove any harm.', who='Dr. Braden Kuo, on his own study', size=72)
    mp(ls(81), kind=V_KR, src='c50', hl=['KOR'], hl_at=0.2, title='2014 · A MUCH BIGGER STUDY')
    stat(ls(82), [('10,000+', 'SOUTH KOREAN\nADULTS STUDIED', YEL, 'ten')], size=220, xshift=180)
    photo(w(82, 'one'), 'Instant_noodles_on_a_shelf_03', bg='blur', label='ONE OF THE BIGGEST NOODLE-EATING COUNTRIES', label_at='biggest', rot=1.3)
    vid(ls(83), 41359, ss=0.5, mv='in', label='WOMEN · 2+ TIMES A WEEK', label_at='twice')
    stat(w(83, '68'), [('+68%', 'HIGHER ODDS OF\nMETABOLIC SYNDROME', RED, 0.05)], size=240, xshift=200)
    big(ls(84), [('A CLUSTER OF', WHITE, 120, 0.0), ('PROBLEMS', YEL, 230, 'problems')], bg='dark')
    lst(w(84, 'like'), 'METABOLIC SYNDROME', [('HIGH BLOOD PRESSURE', 'pressure'), ('HIGH BLOOD SUGAR', 'sugar'), ('BELLY FAT', 'belly')], size=66)
    big(w(84, 'raises'), [('HIGHER RISK OF', WHITE, 100, 0.0), ('HEART DISEASE', RED, 170, 'heart'), ('& DIABETES', YEL, 150, 'diabetes')], bg='maroon')
    big(ls(85), [('MEN?', WHITE, 200, 0.0), ('NO CLEAR LINK', YEL, 150, 'clear')], bg='navy')
    case(ls(86), 'THE 2014 STUDY', [('TYPE', 'ASSOCIATION', 'association'), ('PROOF?', 'NO', 'proof')])
    vid(ls(87), 41350, ss=1.0, mv='in')
    big(ls(88, off=-0.15), [('SALT.', WHITE, 360, 0.0)], bg='maroon')
    toon(ls(89), 'salt', fill_at='close', frac=0.9, lab='ONE PACKET')
    photo(ls(90), 'Cooking_instant_noodles', bg='pixel', zoomto=(0.5, 0.45, 2.2, 0.0), note='the flavor\nsachet', note_at='sachet', note_xy=(W * 0.75, H * 0.24, -8))
    big(ls(91), [('PRESERVATIVE:', WHITE, 110, 'preservative'), ('TBHQ', YEL, 300, 'tbhq')], bg='dark')
    vid(w(91, 'stop'), 4719, ss=2.0, mv='in', label='KEEPS FRIED OIL FROM GOING RANCID', label_at='rancid')
    case(ls(92), 'TBHQ', [('REGULATORS', 'SAFE IN SMALL AMOUNTS', 'safe')], stamp='APPROVED', stamp_at='allowed', stamp_color=GREEN)
    photo(ls(93), 'Four_Seas_Seaweed', bg='blur', label='SHELF LIFE: ABOUT A YEAR', label_at='year', rot=-1.5)
    vid(ls(94), 4705, ss=1.0, mv='in', label='FOR DECADES', label_at='decades')
    teaser(ls(95))

    # ------------------------------------------------------------ #4 MSG
    item(ls(96), 4, 'MSG', 'MONOSODIUM GLUTAMATE', '1908')
    photo(ls(97), 'Kikunae_Ikeda', bg='blur', top='1908', top_at='1908', label='KIKUNAE IKEDA', label_at='kikunae', rot=-1.6)
    mp(w(97, 'japanese'), kind=V_JP, src='c50', hl=['JPN'], hl_at='japanese', pins=[(139.69, 35.69, 'TOKYO', 'chemist')], title='JAPAN · 1908')
    vid(ls(98), 3806, ss=1.0, mv='in', grade='warm', label="HIS WIFE'S SEAWEED BROTH", label_at='seaweed')
    big(ls(99), [('GLUTAMATE', WHITE, 150, 0.0), ('UMAMI', YEL, 300, 'umami')], bg='dark')
    big(ls(100), [('GLUTAMATE IS', WHITE, 120, 0.0), ('NATURAL', GREEN, 260, 'naturally')], bg='dark')
    lst(w(100, 'in'), 'NATURAL GLUTAMATE', [('TOMATOES', 'tomatoes'), ('PARMESAN', 'parmesan'), ('MUSHROOMS', 'mushrooms'), ('BREAST MILK', 'breast')], size=66)
    photo(ls(101), 'MSG_crystals', bg='blur', label='TURNED INTO A POWDER', label_at='powder', rot=1.2)
    photo(ls(102), 'Ajinomoto_headquarters', bg='blur', top='1909', top_at='1909', label='AJINOMOTO', label_at='ajinomoto')
    photo(w(102, 'selling'), 'China_Namak', bg='pixel', label='SOLD IN LITTLE BOTTLES', label_at='bottles', rot=1.4)
    photo(w(102, 'magic'), 'Mononatriumglutamat', bg='pixel', note='"magic seasoning"', note_at='magic', note_xy=(W * 0.5, H * 0.85, -4))
    lst(ls(103), 'MSG TODAY', [('SOUPS', 'soups'), ('CHIPS', 'chips'), ('SAUCES', 'sauces')], size=80)
    photo(w(103, 'seasoning'), 'Cooking_instant_noodles', bg='blur', note='countless\nnoodle packets', note_at='countless', note_xy=(W * 0.76, H * 0.24, -6), rot=-1.3)
    tl(ls(104), 'THE MSG STORY', [('1908', 'DISCOVERED', 0.1), ('1909', 'ON SALE', 0.3), ('APR 1968', 'THE LETTER', 'april')])
    head(w(104, 'new'), 'NEW ENGLAND JOURNAL OF MEDICINE', 'APRIL 1968', 'A letter from a doctor describing symptoms after eating at Chinese restaurants', size=54, head_color=INK)
    vid(ls(105), 4261, ss=0.5, mv='in', label='AFTER EATING AT CHINESE RESTAURANTS', label_at='after')
    lst(w(105, 'numbness', off=-0.3), 'HIS SYMPTOMS', [('NUMBNESS', 'numbness'), ('WEAKNESS', 'weakness'), ('RACING HEART', 'racing')], size=80)
    lst(ls(106), 'HIS GUESSES', [('COOKING WINE?', 'wine'), ('SALT?', 'salt'), ('MSG?', 'msg')], size=80)
    vid(ls(107), 41193, ss=1.0, mv='in', label='A HEADLINE THAT STUCK FOR 50 YEARS', label_at='headline')
    big(ls(108, off=-0.15), [('"CHINESE RESTAURANT', WHITE, 150, 0.0), ('SYNDROME"', RED, 230, 'syndrome')], bg='maroon')
    vid(ls(109), 41188, ss=2.0, mv='in', label='THE PANIC SPREAD', label_at='panic')
    vid(ls(110), 4076, ss=1.0, mv='in', label='"NO MSG" SIGNS IN WINDOWS', label_at='signs')
    photo(ls(111), 'Instant_noodles_aisle', bg='blur', label='"NO MSG" ON THE LABEL', label_at='labels', rot=-1.3)
    big(ls(112), [('ONE OF THE MOST', WHITE, 110, 0.0), ('FEARED', RED, 280, 'feared'), ('INGREDIENTS', WHITE, 130, 'ingredients')], bg='dark')
    big(ls(113, off=-0.15), [("BUT HERE'S", WHITE, 130, 0.0), ('THE TWIST', YEL, 230, 'twist')], bg='navy')
    vid(ls(114), 4773, ss=2.0, mv='in', label='BLINDED STUDIES', label_at='blinded')
    stamp_shot = sh(w(114, 'couldn'), 'case', title='BLINDED STUDIES', fields=[('RESULT', "COULDN'T RELIABLY\nREPRODUCE IT", 'reliably')], stamp='NOT PROVEN', stamp_at='happen')
    vid(ls(115), 4834, ss=1.0, mv='in', label='"I\'M SENSITIVE TO MSG"', label_at='swore')
    vid(w(115, 'tell'), 4712, ss=1.0, mv='in')
    vid(ls(116), 4719, ss=8.0, mv='in', label='U.S. FDA', label_at=0.1)
    case(w(116, 'considers'), 'U.S. FDA', [('MSG', 'GENERALLY RECOGNIZED\nAS SAFE', 'generally')], stamp='GRAS', stamp_at='safe', stamp_color=GREEN)
    vid(ls(117), 41201, ss=4.0, mv='in', label='"THE LETTER WAS A PRANK"?', label_at='prank')
    case(w(117, 'although'), 'THE 1968 LETTER', [('A PRANK?', 'ONE MAN CLAIMED', 'claimed'), ("DOCTOR'S FAMILY", 'HE REALLY WROTE IT', 'family')])
    photo(ls(118), 'Monosodium_glutamate_crystals', bg='pixel', rot=-2)
    big(w(118, 'unfairly', off=-0.4), [('ONE OF THE MOST', WHITE, 110, 0.0), ('UNFAIRLY HATED', RED, 190, 'unfairly'), ('INGREDIENTS EVER', WHITE, 110, 'ingredients')], bg='dark')
    vid(ls(119), 42096, ss=1.0, mv='in')
    big(w(119, 'biggest'), [('THE BIGGEST', WHITE, 130, 'biggest'), ('NOODLE DISASTER', RED, 170, 'noodle'), ('IN HISTORY', WHITE, 110, 'history')], bg='maroon')

    # ------------------------------------------------------------ #5 MAGGI
    item(ls(120), 5, 'NESTLÉ', 'MAGGI NOODLES', '2015')
    photo(ls(121), 'Veg_Maggi_2', bg='blur', label='IN INDIA, IT WAS A CHILDHOOD', label_at='childhood', rot=-1.4)
    photo(ls(122), 'Tamhini_into_the_wild_camping_under_the_sky_1_01', bg='blur', label='"2-MINUTE NOODLES"', label_at='two', rot=1.2)
    photo(w(122, 'hostels'), 'Veg_maggi_with_masala', bg='pixel', note='late at night', note_at='late', note_xy=(W * 0.76, H * 0.24, -6), rot=-1.2)
    vid(ls(123), 42085, ss=2.0, mv='in', label='BY 2015', label_at=0.1)
    stat(w(123, 'controlled'), [('~80%', "OF INDIA'S INSTANT\nNOODLE MARKET", YEL, '80')], size=240, xshift=220, title='MAGGI BY 2015')
    mp(ls(124), kind=V_IN, src='c50', hl=['IND'], hl_at=0.1, states=['Uttar Pradesh'], pins=[(81.19, 26.93, 'BARABANKI', 'packets')], title='UTTAR PRADESH')
    case(ls(125), 'THE INSPECTOR', [('NAME', 'SANJAY SINGH', 'sanjay'), ('DISTRICT', 'BARABANKI', 'barabanki')])
    vid(ls(126), 4705, ss=3.0, mv='in', label='ROUTINE CHECKS', label_at='routine')
    photo(ls(127), 'Vegetable_Maggi_2', bg='pixel', label='"NO ADDED MSG"', label_at='msg', rot=-1)
    case(ls(128), 'LAB REPORT #1', [('MSG', 'FOUND', 'msg')], stamp='MSG FOUND', stamp_at='finding')
    big(ls(129), [('LAB #2 · KOLKATA', WHITE, 110, 0.0), ('TESTED FOR', WHITE, 110, 'tested'), ('LEAD', RED, 300, 'lead')], bg='dark')
    stat(ls(130), [('2.5', "INDIA'S LIMIT\n(PARTS PER MILLION)", WHITE, '2.5')], size=240, xshift=180)
    stat(ls(131), [('2.5', 'LIMIT', WHITE, 0.0), ('17.2', 'THE SAMPLE', RED, '17.2')], size=230, xshift=60, title='LEAD · PARTS PER MILLION')
    sh(ls(132, off=-0.15), 'bars', title='LEAD · PPM', x0=520, vmax=18, unit=' PPM',
       bars=[('LEGAL LIMIT', 2.5, GREEN, 0.0), ('MAGGI SAMPLE', 17.2, RED, 0.25)])
    vid(ls(133), 41192, ss=3.0, mv='in', label='THE STORY EXPLODED', label_at='exploded')
    mp(ls(134), kind=V_IN, src='c50', hl=['IND'], hl_at='banning', states=['Uttar Pradesh', 'Delhi', 'Gujarat', 'Uttarakhand', 'Tamil Nadu', 'Jammu and Kashmir', 'Bihar'], title='STATE AFTER STATE')
    head(ls(135), 'FSSAI · INDIA', 'JUNE 5, 2015', 'Maggi instant noodles banned nationwide', img='Veg_Maggi_3', stamp='BANNED', stamp_at='banned', size=64, head_color='#C8102E')
    quote(ls(136), 'Unsafe and hazardous for human consumption.', who="India's food regulator", size=70)
    vid(ls(137), 41201, ss=6.0, mv='in', label='EVEN BOLLYWOOD STARS', label_at='bollywood')
    vid(w(137, 'dragged'), 41193, ss=6.0, mv='r', label='LEGAL COMPLAINTS', label_at='legal')
    vid(ls(138), 4705, ss=5.0, mv='l', label='EVERY PACKET PULLED', label_at='pulled')
    stat(ls(139), [('~80%', 'BEFORE', WHITE, 0.05), ('~0%', 'AFTER', RED, 'zero')], size=230, xshift=60, title='MAGGI MARKET SHARE')
    big(ls(140, off=-0.15), [('THEN IT', WHITE, 130, 0.0), ('DESTROYED THEM', RED, 190, 'destroyed')], bg='dark')
    stat(ls(141), [('38,000', 'TONNES OF NOODLES', YEL, 0.0)], size=240, xshift=120)
    vid(w(141, 'burned'), 3759, ss=4.0, mv='in', label='BURNED IN CEMENT KILNS', label_at='burned')
    stat(ls(142), [('~$50M', 'THE COST', RED, 0.0)], size=260, xshift=120)
    case(ls(143), "NESTLÉ'S RESPONSE", [('MAGGI', 'ALWAYS SAFE', 'safe'), ('THE LABS', 'QUESTIONED', 'questioned')])
    big(ls(144), [("NESTLÉ'S GLOBAL CEO", WHITE, 120, 0.0), ('FLEW TO INDIA', YEL, 190, 'flew'), ('DAMAGE CONTROL', RED, 120, 'contain')], bg='dark')
    photo(ls(145), 'Bombay_High_Court_building_jpg', bg='blur', top='AUGUST 2015', top_at='august', label='BOMBAY HIGH COURT', label_at='bombay')
    photo(w(145, 'overturned'), 'Closeup_of_Bombay', bg='pixel', stamp='BAN OVERTURNED', stamp_at='overturned', stamp_size=100, rot=1.2)
    case(ls(146), 'NEW TESTS', [('RESULT', 'CLEAN', 'clean'), ('BACK IN STORES', 'NOVEMBER 2015', 'november')], stamp='BACK', stamp_at='back', stamp_color=GREEN)
    photo(ls(147), 'Tamhini_into_the_wild_camping_under_the_sky_1_03', bg='blur', label='FANS RUSHED BACK', label_at='rushed', rot=-1.3)
    vid(ls(148), 51256, ss=2.0, mv='in', label='WITHIN A YEAR', label_at='within')
    tl(ls(149), 'MAGGI', [('JUN 2015', 'BANNED', 0.1), ('NOV 2015', 'BACK', 0.4), ('2017', 'ASH TEST\nFAILED', '2017')])
    vid(w(149, 'failed'), 4767, ss=6.0, mv='in', label='THIS TIME: ASH CONTENT', label_at='ash')
    big(ls(150), [('NESTLÉ', WHITE, 150, 0.0), ('DISPUTED IT TOO', YEL, 170, 'disputed')], bg='navy')
    vid(ls(151), 41188, ss=8.0, mv='in')
    big(w(151, 'one'), [('DESTROYED BY', WHITE, 120, 0.0), ('ONE ACCUSATION', RED, 180, 'accusation')], bg='dark')
    mp(ls(152), kind=V_KR, src='c50', hl=['KOR'], hl_at='korea', title='KOREA · DECADES EARLIER')
    teaser(ls(153), sil=F('cut_block'))

    # ------------------------------------------------------------ #6 SAMYANG RAMEN 1989
    item(ls(154), 6, 'SAMYANG RAMEN', 'THE TALLOW SCANDAL', '1989')
    tl(ls(155), 'SAMYANG', [('1963', "KOREA'S FIRST\nINSTANT NOODLE", 0.1), ('1970s', 'KING OF THE\nMARKET', 'years'), ('1989', '?', 99)])
    photo(ls(156), 'Instant_noodles_on_a_shelf_03', bg='pixel', label='KING OF THE MARKET', label_at='king', rot=1.3)
    big(ls(157), [('NOVEMBER 3, 1989', YEL, 150, 0.0), ('AN ANONYMOUS LETTER', WHITE, 120, 'anonymous')], bg='dark')
    vid(w(157, 'anonymous'), 41192, ss=5.0, mv='in', grade='bw', label='AN ANONYMOUS LETTER', label_at='letter')
    photo(ls(158), 'Production_of_instant_noodles', bg='pixel', label='FRIED IN... WHAT?', label_at='frying', rot=1.3)
    quote(w(158, 'industrial', off=-0.3), 'Frying ramen in industrial-grade beef tallow.', who='The anonymous letter, as reported', size=68)
    lst(ls(159), 'THE CLAIM: "MEANT FOR..."', [('SOAP', 'soap'), ('LUBRICANTS', 'lubricants'), ('NOT FOOD', 'not')], size=86)
    vid(ls(160), 41193, ss=3.0, mv='in', label='THE COUNTRY WAS HORRIFIED', label_at='horrified')
    vid(ls(161), 41192, ss=2.0, mv='in', grade='bw', label='EXECUTIVES INDICTED', label_at='indicted')
    case(w(161, 'products'), 'THE 1989 SCANDAL', [('EXECUTIVES', 'INDICTED', 'indicted'), ('PRODUCTS', 'PULLED', 'pulled'), ('REPUTATION', 'COLLAPSED', 'collapsed')], stamp='SCANDAL', stamp_at='overnight')
    stat(ls(162), [('↓', 'SAMYANG', RED, 0.05), ('#1', 'NONGSHIM', YEL, 'nongshim')], size=230, xshift=60, title='MARKET SHARE')
    big(ls(163), [('BUT THERE WAS', WHITE, 120, 0.0), ('A PROBLEM', YEL, 200, 'problem')], bg='navy')
    big(ls(164), [('THE TALLOW WAS', WHITE, 120, 0.0), ('NOT DANGEROUS', GREEN, 190, 'dangerous')], bg='dark')
    case(ls(165), 'OFFICIALS SAID', [('TALLOW', 'HARMLESS TO EAT', 'harmless')], stamp='HARMLESS', stamp_at='harmless', stamp_color=GREEN)
    tl(w(165, 'eight'), 'THE TALLOW CASE', [('1989', 'ACCUSED', 0.0), ('1997', 'ALL CLEARED', '1997')])
    big(ls(166), [('TOO LATE.', RED, 280, 0.0)], bg='dark')
    photo(ls(167), 'Instant_noodles_on_a_shelf_03', bg='blur', label='SAMYANG LOST ITS THRONE', label_at='throne', rot=-1.2)
    big(w(167, 'korea'), [("KOREA'S NEW #1", WHITE, 130, 0.0), ('NONGSHIM', RED, 260, 'nongshim')], bg='navy')
    photo(ls(168), 'Korea_International_Ramyeon_Fair_Samyang', bg='blur', label='THE COMEBACK', label_at='clawed', rot=1.6)
    cut(w(168, 'little'), 'cut_buldak', h=540, label='A LITTLE RED PACKET OF FIRE', label_at='red', label_xy=(W / 2, 140))
    big(ls(169), [('2025', YEL, 260, 0.0), ('NOVEMBER 3RD', WHITE, 150, 'november')], bg='dark')
    tl(w(169, 'exact'), 'SAMYANG', [('NOV 3, 1989', 'THE LETTER', 0.0), ('NOV 3, 2025', 'NEW RAMEN', 'launched')])
    big(ls(170, off=-0.15), [('FRIED IN', WHITE, 130, 0.0), ('BEEF TALLOW.', YEL, 220, 'beef')], bg='maroon')
    photo(ls(171), 'Hotel_Nongshim', bg='pixel', label='NONGSHIM', label_at='crown', rot=-1.4)
    big(ls(172), [('THIS TIME, THE', WHITE, 110, 0.0), ('CHEMICAL WAS REAL', RED, 170, 'chemical')], bg='dark')

    # ------------------------------------------------------------ #7 NONGSHIM NEOGURI
    item(ls(173), 7, 'NONGSHIM', 'NEOGURI', '2012')
    photo(w(173, 'thick'), 'Nongshim_Neoguri_20201112_002', bg='blur', label='THICK, CHEWY SEAFOOD RAMEN', label_at='seafood', rot=-1.2)
    photo(ls(174), 'Korea_International_Ramyun_Fair_Shin', bg='blur', label='SHIN RAMYUN', label_at='shin')
    photo(ls(175), 'Korea_International_Ramyun_Fair_Shin', bg='pixel', zoomto=(0.72, 0.42, 1.9, 0.0), note='sold in 100+\ncountries', note_at='hundred', note_xy=(W * 0.3, H * 0.24, -6))
    photo(w(175, 'probably'), 'Nongshim_Shin_Ramyun_20210529_002', bg='blur', label='THE MOST FAMOUS KOREAN NOODLE', label_at='famous', rot=1.3)
    mp(ls(176), kind=V_KR, src='c50', hl=['KOR'], hl_at=0.1, pins=[(126.98, 37.57, 'SEOUL', 'lawmaker')], title='OCTOBER 2012')
    vid(ls(177), 4767, ss=3.0, mv='in', label='GOVERNMENT TESTS', label_at='government')
    big(w(177, 'benzopyrene'), [('BENZOPYRENE', RED, 210, 0.0), ('IN THE SOUP POWDER', WHITE, 100, 'soup')], bg='dark')
    case(ls(178), 'BENZOPYRENE', [('CLASS', 'KNOWN HUMAN CARCINOGEN', 'carcinogen')], stamp='CARCINOGEN', stamp_at='carcinogen', stamp_size=100)
    vid(ls(179), 1960, ss=1.0, mv='in', label='SMOKED · BURNED · CHARRED', label_at='smoked')
    vid(w(179, 'cigarette'), 3925, ss=1.0, mv='in', label="IT'S IN CIGARETTE SMOKE", label_at='cigarette')
    vid(ls(180), 1243, ss=2.0, mv='in', label='SMOKED BONITO FLAKES', label_at='bonito')
    photo(w(180, 'through'), 'Nongshim_Neoguri_20201112_001', bg='pixel', note='the soup\npowder', note_at='suppliers', note_xy=(W * 0.76, H * 0.24, -6))
    case(ls(181), 'KOREAN REGULATORS', [('FIRST', '"TOO SMALL TO HURT"', 'small')])
    case(ls(182), 'KOREAN REGULATORS', [('FIRST', '"TOO SMALL TO HURT"', 0.0), ('DAYS LATER', 'RECALL ORDERED', 'recall')], stamp='RECALL', stamp_at='recall')
    mp(ls(183), kind=V_TW, src='c50', hl=['TWN'], hl_at='taiwan', title='TAIWAN PULLS NEOGURI')
    mp(ls(184), kind=V_ASIA, src='c50', hl=['TWN', 'CHN', 'JPN', 'PHL'], hl_at='china', title='MORE COUNTRIES ACT')
    photo(ls(185), 'Nongshim_Neoguri_20201112_003', bg='blur', label='NONGSHIM: "OUR NOODLES ARE SAFE"', label_at='safe', rot=-1.2)
    case(w(185, 'later'), 'LATER TESTS · TAIWAN', [('LEVELS', 'WITHIN INTERNATIONAL\nLIMITS', 'within')], stamp='WITHIN LIMITS', stamp_at='limits', stamp_color=GREEN, stamp_size=90)
    big(ls(186, off=-0.15), [("IT DIDN'T", WHITE, 150, 0.0), ('MATTER.', RED, 260, 'matter')], bg='dark')
    big(ls(187), [('THE WORD', WHITE, 110, 0.0), ('"CANCER"', RED, 280, 'cancer')], bg='maroon')
    vid(ls(188), 4359, ss=2.0, mv='in')
    big(w(188, 'cancer'), [('ANOTHER CANCER-LINKED', WHITE, 100, 'cancer'), ('CHEMICAL', RED, 220, 'chemical')], bg='dark')

    # ------------------------------------------------------------ #8 ETHYLENE OXIDE
    item(ls(189), 8, 'ETHYLENE OXIDE', 'IN NOODLES', '2022')
    toon(ls(190), 'gas', gas_at=0.2, kill_at=99, title='ETHYLENE OXIDE GAS')
    vid(w(190, 'sterilize'), 4745, ss=1.0, mv='in', label='STERILIZES MEDICAL EQUIPMENT', label_at='sterilize')
    toon(ls(191), 'gas', gas_at=0.0, kill_at='kills')
    vid(w(191, 'exactly'), 4360, ss=2.0, mv='in', label='FUMIGATING SPICES & SEEDS', label_at='fumigate')
    vid(ls(192), 4733, ss=12.0, mv='in', label='THE PROBLEM', label_at='problem')
    case(w(192, 'classified'), 'ETHYLENE OXIDE', [('CLASS', 'HUMAN CARCINOGEN', 'carcinogen')], stamp='CARCINOGEN', stamp_at='carcinogen', stamp_size=100)
    lst(ls(193), 'LINKED TO', [('LYMPHOMA', 'lymphoma'), ('LEUKEMIA', 'leukemia')], size=96)
    mp(ls(194), kind=V_EU, src='c50', hl=['DNK', 'DEU', 'FRA', 'IRL', 'ITA', 'ESP', 'NLD', 'BEL', 'AUT', 'POL', 'SWE', 'FIN', 'PRT', 'GRC', 'CZE', 'HUN', 'ROU', 'BGR', 'HRV', 'SVK', 'SVN', 'LTU', 'LVA', 'EST', 'LUX'], hl_at='union', title='EUROPEAN UNION')
    toon(w(194, 'banned'), 'gas', gas_at=0.0, kill_at=99, stamp='BANNED IN FOOD', stamp_at='banned', title='IN THE EU')
    mp(ls(195), kind=V_SEA, src='c50', hl=['PHL'], hl_at='philippines', pins=[(120.98, 14.6, 'MANILA', 'lucky')], title='2022 · LUCKY ME! NOODLES')
    vid(w(195, 'european'), 4719, ss=6.0, mv='in', label='EUROPEAN TESTERS', label_at='european')
    vid(w(195, 'things'), 41201, ss=8.0, mv='in', label='THINGS MOVED FAST', label_at='moved')
    mp(ls(196), kind=V_EU, src='c50', hl=['IRL', 'FRA', 'DEU', 'DNK', 'BEL', 'NLD', 'ITA', 'ESP', 'AUT', 'LUX'], hl_at='ten', title='10+ EUROPEAN COUNTRIES RECALLED')
    lst(w(196, 'including', off=-0.2), 'RECALLED IN', [('IRELAND', 'ireland'), ('FRANCE', 'france'), ('GERMANY', 'germany'), ('DENMARK', 'denmark')], size=70)
    mp(ls(197), kind=V_SEA, src='c50', hl=['VNM'], hl_at='vietnamese', title='IRELAND ALSO RECALLED HAO HAO')
    vid(w(197, 'over'), 41201, ss=8.0, mv='in', label='SAME CHEMICAL', label_at='same')
    mp(ls(198), kind=V_TW, src='c50', hl=['TWN'], hl_at=0.2, pins=[(121.56, 25.04, 'TAIPEI', 'taipei')], title='APRIL 2023')
    vid(w(198, 'tested'), 4719, ss=6.0, mv='in', label='TESTED: INDOMIE', label_at='indomie')
    photo(ls(199), 'Instant_noodles_aisle', bg='pixel', label='ONE OF THE MOST POPULAR NOODLES ON EARTH', label_at='popular', rot=1.2)
    big(ls(200), [('THE SPECIAL', WHITE, 120, 0.0), ('CHICKEN FLAVOR', YEL, 170, 'special')], bg='dark')
    case(w(200, 'seasoning'), 'TAIPEI TEST · INDOMIE', [('SEASONING', 'ETHYLENE OXIDE', 'ethylene')], stamp='POSITIVE', stamp_at='positive')
    stamp_shot2 = case(ls(201), 'TAIPEI · INDOMIE', [('ACTION', 'PULLED FROM STORES', 'pulled')], stamp='PULLED', stamp_at='pulled')
    mp(ls(202), kind=V_SEA, src='c50', hl=['MYS'], hl_at='malaysia', title='MALAYSIA ORDERS A RECALL')
    photo(ls(203), 'Mie_Sedaap_Cup', bg='blur', label='MI SEDAAP', label_at='sedaap', rot=-1.4)
    stat(w(203, 'eleven'), [('11', 'SAMPLES WITH\nETHYLENE OXIDE', RED, 0.0)], size=280, xshift=150, title='MI SEDAAP · MALAYSIA')
    mp(ls(204), kind=V_SEA, src='c50', hl=['IDN'], hl_at='indonesia', title='INDONESIA PUSHED BACK')
    case(ls(205), "INDONESIA'S REGULATOR", [('LEVELS', 'WITHIN ITS OWN LIMITS', 'limits')])
    photo(w(205, 'noodles'), 'Mie_Sedaap_Laksa', bg='pixel', label='"SAFE TO EAT AT HOME"', label_at='safe', rot=-1.2)
    photo(ls(206), 'Mie_Sedaap_Mie_Goreng', bg='pixel', label='THE MAKERS: SAFE', label_at='makers', rot=1.2)
    big(ls(207), [("THAT'S THE", WHITE, 130, 0.0), ('SCARY PART', RED, 220, 'scary')], bg='dark')
    stat(ls(208), [('LEGAL', 'IN ONE COUNTRY', GREEN, 'legal'), ('BANNED', 'NEXT DOOR', RED, 'banned')], size=170, xshift=60)
    big(w(208, 'banned'), [('BANNED AS A', WHITE, 110, 0.0), ('CANCER RISK', RED, 200, 'cancer'), ('NEXT DOOR', YEL, 150, 'next')], bg='maroon')
    vid(ls(209), 4359, ss=7.0, mv='in', label='BY ACCIDENT', label_at='accident')
    big(ls(210), [('THE NEXT ONE WAS', WHITE, 110, 0.0), ('ON PURPOSE', RED, 220, 'purpose')], bg='maroon')

    # ------------------------------------------------------------ #9 FORMALIN NOODLES
    item(ls(211), 9, 'FORMALIN', 'NOODLES', '2005')
    vid(w(211, 'street'), 4178, ss=1.0, mv='in', label='STREET STALLS', label_at='stalls')
    photo(ls(212), 'Mie_Sedaap_Mie_Goreng', bg='blur') if False else None
    toon(ls(212), 'days', f_at=99)
    mp(ls(213), kind=V_SEA, src='c50', hl=['IDN'], hl_at='indonesia', title='LATE 2005 · INDONESIA')
    vid(w(213, 'food'), 4733, ss=8.0, mv='in', label='THE TESTS BEGIN', label_at='testing')
    vid(ls(214), 4720, ss=1.0, mv='in', grade='desat', label='THE COUNTRY STOPPED EATING', label_at='stop')
    big(ls(215, off=-0.15), [('FORMALIN.', RED, 330, 0.0)], bg='dark')
    case(ls(216), 'FORMALIN', [('WHAT IT IS', 'FORMALDEHYDE + WATER', 'formaldehyde')])
    vid(ls(217), 32790, ss=1.0, mv='in', grade='cold', label='USED TO PRESERVE DEAD BODIES', label_at='preserve')
    big(ls(218), [('ALSO BANNED:', WHITE, 120, 'banned'), ('BORAX', RED, 300, 'borax')], bg='maroon')
    lst(ls(219), 'ADDED TO', [('NOODLES', 'noodles'), ('TOFU', 'tofu'), ('FISH', 'fish')], size=90)
    vid(w(219, 'stop'), 4178, ss=6.0, mv='in', grade='warm', label='TO STOP SPOILING IN THE HEAT', label_at='spoiling')
    toon(ls(220), 'days', f_at=99)
    toon(ls(221), 'days', f_at='formalin')
    stat(ls(222), [('1 IN 3+', 'WET NOODLE SAMPLES\nTESTED POSITIVE', RED, 'third')], size=220, xshift=200, title='IN ONE CITY')
    case(ls(223), 'FORMALDEHYDE', [('CLASS', 'KNOWN HUMAN CARCINOGEN', 'carcinogen')], stamp='CARCINOGEN', stamp_at='carcinogen', stamp_size=100)
    lst(ls(224), 'IN LARGE AMOUNTS, IT BURNS', [('YOUR MOUTH', 'mouth'), ('YOUR THROAT', 'throat'), ('YOUR STOMACH', 'stomach')], size=80)
    vid(ls(225), 4736, ss=1.0, mv='in', label='RAIDS', label_at='raided')
    vid(w(225, 'stalls'), 1673, ss=2.0, mv='in')
    vid(ls(226), 4178, ss=8.0, mv='in', grade='desat', label='SALES CRASHED', label_at='crashed')
    big(w(226, 'honest'), [('HONEST VENDORS', WHITE, 130, 'honest'), ('RUINED TOO', RED, 200, 'ruined')], bg='dark')
    big(ls(227), [('IT NEVER FULLY', WHITE, 130, 0.0), ('WENT AWAY', YEL, 200, 'away')], bg='navy')
    vid(ls(228), 4786, ss=1.0, mv='in', label='YEARS LATER', label_at='years')
    case(w(228, 'finding'), 'SURPRISE INSPECTIONS', [('STILL FINDING', 'FORMALIN IN NOODLES', 'formalin')], stamp='POSITIVE', stamp_at='noodles')
    mp(ls(229), kind=V_SEA, src='c50', hl=['IDN', 'VNM'], hl_at='only', title='NOT THE ONLY ONE')
    mp(ls(230), kind=V_SEA, src='c50', hl=['VNM'], hl_at='vietnam', pins=[(105.85, 21.03, 'HANOI', 'vietnam')], title='VIETNAM · 2007')
    photo(w(230, 'national'), 'Beef_noodle_soup_Ph', bg='blur', label='PHỞ', label_at='pho', rot=-1.3)
    photo(ls(231), 'Life_on_the_streets_of_Hanoi_2', bg='blur', label='HANOI', label_at='hanoi', rot=1.2)
    stat(w(231, 'factories'), [('7 OF 10', 'RICE NOODLE FACTORIES\n(REPORTED)', RED, 'seven')], size=230, xshift=200)
    lst(ls(232), 'WHY ADD IT?', [('LASTS LONGER', 'longer'), ('SHINIER', 'shinier'), ('CHEWIER', 'chewier')], size=86)
    photo(ls(233), 'Pho_ga_noodle_soup_with_chicken', bg='pixel', label='CUSTOMERS DISAPPEARED', label_at='lost', rot=1.4)
    vid(w(233, 'factories'), 1675, ss=4.0, mv='in', label='FACTORIES SHUT DOWN', label_at='shut')
    big(ls(234), [('SLOWLY,', WHITE, 160, 'slowly'), ('OVER YEARS', YEL, 190, 'years')], bg='dark')
    teaser(ls(235), sil=F('cut_bowl'))

    # ------------------------------------------------------------ #10 SUANTANGZI
    item(ls(236), 10, 'SUANTANGZI', 'SOUR NOODLES', '2020')
    mp(w(236, 'northeast'), kind=V_CN, src='c50', hl=['CHN'], hl_at='china', states=['Heilongjiang'], title='NORTHEAST CHINA')
    vid(ls(237), 1669, ss=1.0, mv='in', grade='warm', label='FERMENTED CORN FLOUR', label_at='fermented')
    toon(w(237, 'rolled'), 'toxin', mode='grow', warm_at=99, damp_at=99, long_at=99, title='SUANTANGZI', rice=False)
    vid(ls(238), 4672, ss=2.0, mv='in', grade='warm', label='HOMEMADE FOR GENERATIONS', label_at='generations')
    mp(ls(239), kind=V_CN, src='c50', hl=['CHN'], hl_at=0.1, pins=[(130.97, 45.30, 'JIXI, HEILONGJIANG', 'jixi')], title='OCTOBER 5, 2020')
    big(w(239, 'province'), [('A FAMILY SAT DOWN', WHITE, 130, 'family'), ('FOR BREAKFAST', YEL, 190, 'breakfast')], bg='dark')
    toon(ls(240), 'family', eat=[], no_at=99, die_at=99, title='12 PEOPLE · ONE POT')
    toon(ls(241), 'family', no_at='three', die_at=99)
    vid(ls(242), 4780, ss=2.0, mv='in', grade='desat', label="THEY DIDN'T LIKE THE TASTE", label_at='taste')
    toon(ls(243), 'family', no_at=0.0, die_at=99, title='9 ATE IT')
    vid(ls(244), 4779, ss=1.0, mv='in', grade='desat', label='WITHIN HOURS', label_at='within')
    toon(ls(245), 'family', no_at=0.0, die_at='died')
    vid(ls(246), 4707, ss=1.0, mv='in', label='INVESTIGATORS', label_at='investigators')
    vid(w(246, 'fermented'), 1669, ss=6.0, mv='in', grade='cold', label='THE FERMENTED CORN FLOUR', label_at='corn')
    toon(ls(247), 'toxin', mode='grow', warm_at=0.2, damp_at=0.6, long_at=1.0, title='A BACTERIA GREW INSIDE', rice=False)
    big(w(247, 'bongkrekic'), [('BONGKREKIC', RED, 220, 'bongkrekic'), ('ACID', WHITE, 200, 'acid')], bg='dark')
    stat(ls(248), [('~1 YEAR', 'IN THE FREEZER\n(REPORTED)', YEL, 'year')], size=240, xshift=180)
    big(ls(249), [('A NIGHTMARE', RED, 260, 'nightmare')], bg='dark')
    mp(ls(250), kind=V_SEA, src='c50', hl=['IDN'], hl_at='java', pins=[(110.4, -7.6, 'JAVA', 'java')], title='TEMPE BONGKREK')
    big(w(250, 'coconut'), [('COCONUT-BASED', WHITE, 140, 0.0), ('FOOD FROM JAVA', YEL, 170, 'java')], bg='dark')
    case(w(250, 'poisoned'), 'TEMPE BONGKREK', [('MADE FROM', 'COCONUT', 'coconut'), ('PRODUCTION', 'EVENTUALLY BANNED', 'banned')], stamp='BANNED', stamp_at='banned')
    toon(ls(251), 'toxin', mode='cook', stay_at=0.2, l1='COOKING DOESN\'T DESTROY IT')
    toon(ls(252), 'toxin', mode='cook', stay_at=0.0, l1="COOKING DOESN'T DESTROY IT", l2='NO ANTIDOTE', l2_at='antidote')
    vid(ls(253), 3961, ss=1.0, mv='in', label='IT ATTACKS YOUR CELLS', label_at='attacks')
    toon(w(253, 'starting', off=-0.3), 'toxin', mode='cell', drain_at=0.1, organs=[('LIVER', 'liver'), ('KIDNEYS', 'kidneys'), ('BRAIN', 'brain')])
    big(ls(254), [('NEVER SOLD', WHITE, 170, 'never'), ('IN A STORE', YEL, 170, 'store')], bg='navy')
    vid(ls(255), 41188, ss=10.0, mv='in', label='A TOXIN MOST PEOPLE NEVER HEARD OF', label_at='toxin')
    mp(ls(256), kind=V_CN, src='c50', hl=['CHN'], hl_at=0.1, title='MAINLAND CHINA · 2010–2019')
    big(w(256, 'between'), [('2010', WHITE, 200, 0.0), ('TO 2019', YEL, 200, '2019')], bg='dark')
    stat(w(256, 'caused'), [('15', 'OUTBREAKS', YEL, 0.0), ('136', 'POISONED', WHITE, 'poisoning')], size=200, xshift=60)
    big(w(256, 'killing'), [('36', RED, 330, '36'), ('DEAD', WHITE, 160, 0.0)], bg='maroon')
    mp(ls(257), kind=V_TW, src='c50', hl=['TWN'], hl_at='restaurant', title='FOUR YEARS LATER')

    # ------------------------------------------------------------ #11 CHAR KWAY TEOW TAIPEI
    item(ls(258), 11, 'CHAR KWAY TEOW', 'TAIPEI', '2024')
    photo(w(258, 'flat'), 'Char_kway_teow_in_parit', bg='blur', label='STIR-FRIED FLAT RICE NOODLES', label_at='flat', rot=-1.3)
    mp(ls(259), kind=V_SEA, src='c50', hl=['MYS', 'SGP'], hl_at='malaysia', title='MALAYSIA & SINGAPORE')
    photo(ls(260), 'Malaysian_Char_Kuey', bg='blur', label='SMOKY · GREASY · WOK-FIRED', label_at='smoky', rot=1.4)
    vid(w(260, 'usually'), 4678, ss=2.0, mv='in')
    mp(ls(261), kind=V_TW, src='c50', hl=['TWN'], hl_at=0.1, pins=[(121.56, 25.04, 'TAIPEI', 'taipei')], title='MARCH 2024')
    case(w(261, 'polam'), 'THE RESTAURANT', [('NAME', 'POLAM KOPITIAM', 'polam'), ('WHERE', 'DEPARTMENT STORE\nFOOD COURT, TAIPEI', 'department')])
    vid(w(261, 'department'), 4672, ss=6.0, mv='in', label='A BUSY FOOD COURT', label_at='busy')
    tl(ls(262), 'POLAM KOPITIAM', [('MAR 19', 'FIRST DINERS', 0.1), ('MAR 24', 'DOZENS SICK', 'dozens')])
    lst(ls(263), 'SYMPTOMS', [('VOMITING', 'vomiting'), ('DIARRHEA', 'diarrhea'), ('ORGAN FAILURE', 'organs')], size=86)
    big(ls(264), [('2 MEN', RED, 280, 'two'), ('DIED WITHIN DAYS', WHITE, 110, 'died')], bg='maroon')
    vid(ls(265), 4747, ss=2.0, mv='in', label='DOCTORS WERE BAFFLED', label_at='baffled')
    vid(w(265, 'blood'), 4712, ss=4.0, mv='in', label='THE BLOOD TEST', label_at='blood')
    big(ls(266, off=-0.15), [('BONGKREKIC', RED, 230, 0.0), ('ACID.', WHITE, 230, 'acid')], bg='dark')
    mp(ls(267), kind=V_TW, src='c50', hl=['TWN'], hl_at=0.0, title='FIRST TIME EVER FOUND IN TAIWAN')
    photo(ls(268), 'Charkwayteow', bg='blur', label='ONE SHARED DISH', label_at='same', rot=-1.2)
    big(ls(269, off=-0.15), [('THE FLAT', WHITE, 160, 0.0), ('RICE NOODLES', YEL, 200, 'rice')], bg='maroon')
    vid(ls(270), 3966, ss=1.0, mv='in', label='A PERFECT HOME FOR BACTERIA', label_at='perfect')
    toon(w(270, 'bacteria'), 'toxin', mode='grow', warm_at='warm', damp_at='damp', long_at='long')
    case(ls(271), 'INVESTIGATORS', [('ALSO FOUND IN', "A SAMPLE FROM ONE\nOF THE COOKS", 'cooks')], stamp='POSITIVE', stamp_at='toxin')
    big(ls(272), [('THE SOURCE?', WHITE, 160, 0.0), ('NEVER FULLY EXPLAINED', YEL, 120, 'never')], bg='navy')
    toon(ls(273), 'toxin', mode='cook', stay_at=0.1, l1='NO AMOUNT OF COOKING')
    big(ls(274), [('IT HAD HAPPENED', WHITE, 130, 0.0), ('BEFORE', RED, 260, 'before')], bg='dark')
    mp(ls(275), kind=V_CN, src='c50', hl=['CHN'], hl_at=0.1, pins=[(113.26, 23.13, 'GUANGDONG', 'guangdong')], title='2018–2020')
    vid(w(275, 'factory'), 1675, ss=6.0, mv='in', label='FACTORY-MADE WET RICE NOODLES', label_at='factory')
    stat(w(275, 'five'), [('5', 'BONGKREKIC ACID POISONINGS\nFROM FACTORY WET RICE NOODLES', RED, 0.0)], size=300, xshift=260)
    lst(ls(276), 'THE NOODLES DID NOT...', [('LOOK SPOILED', 'look'), ('SMELL SPOILED', 'smell'), ('TASTE SPOILED', 'taste')], size=76)
    big(ls(277), [('THE DEATH TOLL', WHITE, 140, 0.0), ('KEPT RISING', RED, 220, 'rising')], bg='maroon')
    vid(ls(278), 4618, ss=1.0, mv='in', grade='desat', label='MORE THAN A MONTH IN HOSPITAL', label_at='month')
    stat(ls(279), [('6', 'DEAD', RED, 'six'), ('30+', 'POISONED', WHITE, 'thirty')], size=260, xshift=60, title='IN THE END')
    case(ls(280), 'POLAM KOPITIAM BRANCH', [('STATUS', 'SHUT DOWN', 'shut')], stamp='CLOSED', stamp_at='shut')
    case(ls(281), 'JANUARY 2025', [('CHARGED', '5 PEOPLE', 'five')], stamp='CHARGED', stamp_at='charged')
    vid(ls(282), 18296, ss=1.0, mv='in', label='RECORD COMPENSATION', label_at='record')
    photo(ls(283), 'Char_Kuey_Teow_Basah', bg='pixel', label='ONE PLATE OF NOODLES', label_at='plate', rot=1.4)
    big(w(283, 'modern', off=-0.5), [('ONE OF THE MOST', WHITE, 110, 0.0), ('MODERN CITIES', YEL, 190, 'modern'), ('IN ASIA', WHITE, 130, 'asia')], bg='dark')

    # ------------------------------------------------------------ OUTRO
    big(ls(284), [('SHOULD YOU BE', WHITE, 130, 0.0), ('SCARED?', YEL, 260, 'scared')], bg='dark')
    big(ls(285, off=-0.15), [('NO.', GREEN, 380, 0.0)], bg='dark')
    stat(ls(286), [('BILLIONS', 'OF BOWLS EVERY YEAR', YEL, 0.0)], size=220, xshift=120)
    vid(w(286, 'almost'), 51238, ss=2.0, mv='in', label='ALMOST ALL OF THEM: FINE', label_at='fine')
    vid(ls(287), 26099, ss=1.0, mv='in', label='STUDENTS', label_at='students')
    vid(w(287, 'soldiers'), 4857, ss=2.0, mv='in', label='FAMILIES', label_at='families')
    photo(ls(288), 'Instant_noodles_with_a_drink', bg='blur', label='CHEAP · EFFICIENT', label_at='cheapest', rot=-1.2)
    sh(ls(289), 'photos', items=[dict(img=F('cut_buldak'), label='TESTED', label_at='test', at=0.1), dict(img=F('cut_maggi'), label='RECALLED', label_at='recall', at='recall-0.3'),
                                 dict(img=F('cut_cup'), label='WARNING LABELS', label_at='warning', at='warning-0.4')], bg='gridglow', maxh=440, title='EVERY RULE')
    big(w(289, 'because', off=-0.15), [('BECAUSE A BOWL', WHITE, 130, 'bowl'), ("WASN'T", RED, 240, 'wasn')], bg='dark')
    toon(ls(290), 'cup', mode='tip', tip_at=99, fall=False, label='LET IT COOL')
    cut(w(290, 'skip'), 'cut_buldak', h=540, stamp='3X SPICY?', stamp_at='skip', stamp_xy=(W / 2 + 300, H / 2 - 60), stamp_size=110)
    sh(ls(291), 'outro', sub_at='subscribe', credit='Music: Kevin MacLeod (incompetech.com), CC BY 4.0')


def build():
    plan()
    scenes.EMPH.clear(); scenes.EMPH.update(EMPH_WORDS)
    shots = sorted([s for s in SH if s is not None], key=lambda s: s['start'])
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
        if d > 4.2 and s['type'] not in ('title', 'outro', 'thumb'): flag = '  <<< LONG'
        if d < 0.9: flag = '  <<< SHORT'
        if flag: bad += 1
        print(f"{s['start']:7.2f} {d:5.2f} {s['type']:14s} {str(s.get('clip') or os.path.basename(str(s.get('img', ''))) or s.get('l2', '') or s.get('title', ''))[:40]}{flag}")
    if MISSING: print('MISSING', sorted(MISSING))
    print(len(shots), 'shots; avg', T.TOTAL / len(shots), 'flagged', bad)
