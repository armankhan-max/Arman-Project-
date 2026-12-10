"""shot list for 'The Most Controversial Baby Products Ever Sold'"""
import json, os, re, glob
import timing as T
import scenes
from core import S, W, H, RED, YEL, WHITE, INK, GREEN, CREAM

A = f'{S}/assets'
PRE = f'{A}/pre'

# ------------------------------------------------------------------ asset helpers + credits
_CIDX = json.load(open(f'{A}/commons/index.json'))
_CCR = {}
for _t, _v in _CIDX.items():
    _CCR['c_' + re.sub(r'[^A-Za-z0-9]+', '_', _t[5:])[:60]] = (_v.get('artist') or '', _v.get('license') or '')

_SEARCH = ['commons', 'img', 'wc2', 'cpsc', 'misc', 'patent', 'ama', 'cut']

def F(sub):
    """find unique asset by substring"""
    hits = []
    for d in _SEARCH:
        for f in sorted(os.listdir(f'{A}/{d}')):
            if sub in f and f.lower().endswith(('.jpg', '.jpeg', '.png')):
                hits.append(f'{A}/{d}/{f}')
    if not hits:
        raise KeyError(f'asset not found: {sub}')
    return hits[0]

WC_PD = ('V0040200', 'crgkw27f', 'knott', 'almanac')

def CR(path):
    b = os.path.basename(path)
    d = os.path.basename(os.path.dirname(path))
    if d == 'commons':
        art, lic = _CCR.get(b.rsplit('.', 1)[0], ('', ''))
        art = re.sub(r'<[^>]+>', '', art).strip()
        if 'Patent Office' in art: art = 'U.S. Patent Office'
        if 'National Library of Medicine' in art: art = 'U.S. National Library of Medicine'
        if len(art) > 34: art = art[:34].rsplit(' ', 1)[0]
        if lic.lower() in ('public domain', 'no restrictions', 'pd'):
            return f'Image: {art + " / " if art else ""}Wikimedia Commons (public domain)'
        if lic == 'CC0':
            return f'Image: {art + " / " if art else ""}Wikimedia Commons (CC0)'
        return f'Photo: {art} / Wikimedia Commons, {lic}'
    if d in ('img', 'wc2'):
        if any(k in b for k in WC_PD): return 'Image: Wellcome Collection (public domain)'
        return 'Image: Wellcome Collection, CC BY 4.0'
    if d == 'cpsc': return 'Image: U.S. Consumer Product Safety Commission'
    if d == 'misc': return 'Image: U.S. National Library of Medicine (public domain)'
    if d == 'patent': return 'U.S. Patent 1,448,235 (1923), public domain'
    if d == 'ama': return 'AMA, "Nostrums and Quackery" (1911), public domain'
    if d == 'cut':
        if b.startswith('powder1'): return 'Image: Alf van Beem / Wikimedia Commons (CC0)'
        if b.startswith('powder2'): return 'Image: Austin Kirk / Wikimedia Commons (public domain)'
        if b.startswith('bottle'): return 'Image: Wellcome Collection, CC BY 4.0'
        return 'Image: U.S. Consumer Product Safety Commission'
    return None

PRE_CR = 'Footage: Prelinger Archives (public domain)'

def pre(name): return f'{PRE}/{name}.mp4'

def mmss(s):
    m, x = s.split(':'); return int(m) * 60 + float(x)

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
def vcard(t, clip, ss, **k):
    if '/' in str(clip) and '/pre/' in str(clip): k.setdefault('credit', PRE_CR)
    return sh(t, 'vcard', clip=str(clip), ss=ss, **k)
def doc(t, key, **k):
    path = F(key); k.setdefault('credit', CR(path))
    return sh(t, 'doc', img=path, **k)
def mp(t, **k): return sh(t, 'map', **k)
def toon(t, name, **k): return sh(t, 'toon_' + name, **k)

EMPH_WORDS = '''deaths died death cancer banned banning ban recalled recall morphine opioid asbestos killers cage walker walkers stairs
bacteria murder smarter geniuses apologize apology strangled choked formula arsenic lead melamine executed sugar court jury billion
million dollars poison deadly dangerous danger hammock angle incline airway flat window fourth talc cornstarch bankruptcy rejected
lawsuits sued refunds disney apple shake shaking amber necklace nestle nestlé boycott unicef contaminated water diarrhea panic alarming
kidney stones protein nitrogen sanlu olympic olympics hospitalized prison tragedy recalled subscribe syrup cocaine instantaneous label
pediatricians pediatrician doctor fridge milk feeding tube'''.split()

# ================================================================== THE CUT LIST
def plan():
    SH.clear()
    # ------------------------------------------------------------ COLD OPEN
    vid(0.0, 4225, ss=0.5, mv='in', grade='desat')
    cut(w(0, 'linked'), 'rnp.png', h=640, label='~100 INFANT DEATHS', label_at='hundred', label_xy=(W / 2, 140), cap=True)
    cut(ls(1), 'powder1', h=660, label='IN COURT OVER CANCER', label_at='court', label_xy=(W / 2, 140), cap=True)
    cut(ls(2), 'walker_pink', h=640, stamp='BANNED', stamp_at='banned', stamp_xy=(W / 2 + 330, H / 2 - 60), stamp_size=130, cap=True)
    sh(ls(3), 'thumb')
    sh(T.TITLE_START - 0.05, 'title')

    # ------------------------------------------------------------ #1 ROCK 'N PLAY
    vid(ls(4), 49972, ss=1.0, mv='in')
    big(w(4, 'almost'), [('ALMOST', WHITE, 90), ('5,000,000', YEL, 230, 'five'), ('HOMES', WHITE, 120, 'homes')], bg='dark')
    item(ls(5), 1, "FISHER-PRICE", "ROCK 'N PLAY SLEEPER", '2009')
    photo(ls(6), 'rnp_2019_rgb', bg='blur', top='LAUNCHED IN 2009', top_at='launched', label="FISHER-PRICE ROCK 'N PLAY", label_at=0.6, note='parents loved it', note_at='loved')
    cut(ls(7), 'rnp23', h=640, note='a hammock\non legs', note_at='hammock', note_xy=(W * 0.78, H * 0.3, -8))
    photo(ls(8), 'rnp_2023b', bg='pixel', note='at an angle', note_at='angle', note_xy=(W * 0.79, H * 0.24, -8), arrow=(W * 0.74, H * 0.3, W * 0.58, H * 0.42), arrow_at='angle', rot=1.6)
    vid(w(8, 'gently'), 49970, ss=0.5, mv='r')
    vid(w(8, 'exhausted'), 51324, ss=1.0, mv='in')
    vid(w(8, 'only'), 4226, ss=2.0, mv='in')
    stat(ls(9), [('4.7 MILLION', 'UNITS\nSOLD', YEL, '4.7'), ('$200 MILLION+', 'FOR\nFISHER-PRICE', WHITE, '200')], size=150, xshift=120)
    vid(w(9, 'dollars', off=-0.25), 18262, ss=2.0, mv='out')
    photo(ls(10), 'rnp_2019b', bg='pixel', circle=(W / 2, H / 2 - 20, 330, 230), circle_at='angle', note='the angle', note_at='angle', note_xy=(W * 0.8, H * 0.22, -8))
    vid(ls(11), 4753, ss=0.5, mv='in', label='SINCE THE 1990s', label_at='1990s')
    toon(w(11, 'babies'), 'incline', mode='compare', b_at='propped', x_at='propped', title='SAFE SLEEP RULE')
    vid(ls(12), 49950, ss=8.0, mv='in')
    vid(w(12, 'roll'), 49963, ss=1.0, mv='l')
    toon(w(12, 'head'), 'incline', mode='slump', slump_at='slump')
    vid(ls(13), 41192, ss=0.0, mv='in', label='APRIL 2019', label_at='april')
    head(ls(14), 'U.S. CONSUMER PRODUCT SAFETY COMMISSION', 'APRIL 12, 2019', "Fisher-Price Recalls Rock 'n Play Sleepers Due to Reports of Deaths",
         img='rnp_2019_rgb', stamp='RECALLED', stamp_at='recalled', credit='Source: CPSC')
    big(w(14, 'after'), [('MORE THAN', WHITE, 90), ('30', RED, 300, '30'), ('BABIES DIED', WHITE, 120, 'died'), ('SINCE 2009', YEL, 80, 'since')], bg='maroon')
    photo(ls(15), 'Capitol_Building_Full', top='2021', top_at='2021', label='CONGRESSIONAL INVESTIGATION', label_at='congressional')
    head(w(15, 'found'), 'U.S. HOUSE OVERSIGHT COMMITTEE', 'JUNE 2021', "Infant Deaths in Inclined Sleepers: Fisher-Price's Rock 'n Play Reveals Corporate Irresponsibility and Weak Regulation",
         size=48, head_color='#1F3A6B', credit='Source: House Committee on Oversight and Reform')
    vid(ls(16), 4779, ss=0.5, mv='in', label='BEFORE LAUNCH', label_at=0.2)
    sh(w(16, 'one'), 'case', title='THE DESIGN', fields=[('DOCTORS CONSULTED', '1', 'one'), ('SPECIALTY', 'FAMILY DOCTOR', 'family'), ('PEDIATRICIAN?', 'NO', 'pediatrician')],
       img=F('rnp_2019_rgb'), stamp='NOT A PEDIATRICIAN', stamp_at='pediatrician+0.4', stamp_size=80, credit='Source: House Oversight Committee report (2021)')
    vid(ls(17), 4767, ss=1.0, mv='in', stamp='NO CLINICAL RESEARCH', stamp_at='clinical', stamp_size=100, stamp_xy=(W / 2, H / 2 - 60))
    big(ls(18), [('THE REPORT:', WHITE, 80), ('IGNORED', RED, 240, 'ignored'), ('SAFETY WARNINGS', WHITE, 120, 'safety')], bg=('blur', F('rnp_2019_rgb')))
    vid(w(18, 'even'), 2846, ss=3.0, mv='in')
    head(ls(19), "FISHER-PRICE'S POSITION", '', 'The sleeper was safe when used according to its instructions and warnings.', size=58, head_color=INK, img='rnp_2023b')
    sh(ls(20), 'photos', items=[dict(img=F('rnp_2023.jpg'), label='HOMES', label_at='homes', at=0.0), dict(img=F('rnp_2019b'), label='GARAGES', label_at='garages', at='garages-0.6'),
                                dict(img=F('rnp_2023b'), label='RESALE SITES', label_at='resale', at='resale-0.5')], bg='dark', maxh=520, title='MILLIONS STILL OUT THERE', credit=CR(F('rnp_2023')))
    head(ls(21), 'U.S. CONSUMER PRODUCT SAFETY COMMISSION', 'JANUARY 2023', "Fisher-Price Reannounces Recall of 4.7 Million Rock 'n Play Sleepers; At Least Eight Deaths Reported After Recall",
         size=46, img='rnp_2023.jpg', stamp='AGAIN', stamp_at='again', credit='Source: CPSC')
    stat(ls(22), [('~100', 'DEATHS\nLINKED', RED, '100')], size=230, xshift=80, bg='maroon', title='BY 2023')
    big(w(22, 'including'), [('AT LEAST', WHITE, 90), ('8', RED, 280, 'eight'), ('AFTER THE RECALL', WHITE, 110, 'after')], bg='dark')
    photo(ls(23), 'US_Capitol_Building_at_night', top='2022', top_at='2022', label='SAFE SLEEP FOR BABIES ACT', label_at='safe')
    mp(w(23, 'banned'), kind='us', hl=['USA'], hl_at='inclined', title='INCLINED SLEEPERS: BANNED', labels=[(W / 2, H - 140, 'NATIONWIDE', 'completely')])
    photo(ls(24), 'bumper_9564_0', bg='blur', label='PADDED CRIB BUMPERS', label_at='padded', stamp='BANNED TOO', stamp_at='bumpers', stamp_size=100)
    vid(ls(25), 49971, ss=2.0, mv='in')
    teaser(ls(26))

    # ------------------------------------------------------------ #2 MRS WINSLOW'S
    item(ls(27), 2, "MRS. WINSLOW'S", 'SOOTHING SYRUP', '1840s')
    photo(ls(28), 'teething_371380318', top='1840s', top_at='1840s', label="MRS. WINSLOW'S SOOTHING SYRUP", label_at=0.5)
    mp(w(28, 'two'), kind=(-100, -62, 30, 50), pins=[(-68.77, 44.80, 'BANGOR, MAINE', 'bangor')], title='TWO BUSINESSMEN · BANGOR, MAINE', hl=[], states=['Maine'], hl_at='maine')
    photo(w(28, 'recipe'), 'teething_DPLA_27ba', bg='blur', label='"MRS. CHARLOTTE WINSLOW"', label_at='charlotte', rot=1.8)
    photo(w(28, 'woman'), '1876_ADVERT', bg='pixel', maxw=1300, note='"experienced\nnurse"', note_at='experienced', note_xy=(W * 0.5, H * 0.83, -4), note_size=64)
    photo(ls(29), 'teething_DPLA_ee12', bg='blur', zoomto=(0.3, 0.5, 1.5, 0.2), rot=-1)
    vcard(ls(30), pre('PsychogenicD'), 586.0, grade='bw', label='TEETHING. CRYING. NO SLEEP?', label_at='teething', cap=True)
    toon(w(30, 'one'), 'syrup', mode='spoon', spoon_at='spoonful')
    vid(ls(31), 4226, ss=5.0, mv='in')
    toon(ls(32), 'syrup', mode='dose', n_at='65')
    photo(ls(33), 'teething_DPLA_27ba', bg='pixel', zoomto=(0.3, 0.35, 1.6, 'popular'), label="ONE OF THE 1800s' BESTSELLERS", label_at='popular', rot=-2.2)
    toon(w(33, 'basically'), 'syrup', mode='sugar', b_at='opioid', c_at='sugar')
    vid(ls(34), 49956, ss=1.0, mv='in', grade='vintage')
    photo(w(34, 'nothing'), '1876_ADVERT', bg='blur', zoomto=(0.65, 0.4, 1.7, 'nothing+0.3'), note='morphine?\nnot listed', note_at='label', note_xy=(W * 0.78, H * 0.78, -6))
    vcard(ls(35), pre('PsychogenicD'), 900.0, grade='bw', cap=True)
    toon(ls(36), 'breath')
    doc(ls(37), 'p322', focus=(0.5, 0.62, 2.0), focus_at=0.3, hl=[(0.12, 0.505, 0.78, 0.03, 'reports'), (0.12, 0.6, 0.78, 0.03, 'asleep')], top='REPORTED DEATHS', label='"MRS. WINSLOW\'S SOOTHING SYRUP"', label_at='asleep')
    vid(ls(38), 2856, ss=1.0, mv='in')
    mp(ls(39), kind=(-100, -62, 30, 50), pins=[(-73.75, 42.65, 'ALBANY, NY', 'albany')], title='1885 · ALBANY, NEW YORK', hl=[], states=['New York'], hl_at='albany')
    photo(w(39, 'cocaine'), 'nlm_cd_hi', bg='blur', maxw=1250, top='1885', top_at=0.1, label='COCAINE TOOTHACHE DROPS', label_at='cocaine')
    photo(w(39, '15'), 'nlm_cd_hi', bg='pixel', maxw=1250, zoomto=(0.75, 0.6, 2.0, 0.0), anim='none', note='15¢ a bottle', note_at='cents', note_xy=(W * 0.5, H * 0.86, -4))
    photo(ls(40), 'nlm_cd_hi', bg='blur', maxw=1250, zoomto=(0.2, 0.55, 1.8, 'two'), note='two little kids', note_at='kids', note_xy=(W * 0.72, H * 0.2, -6), anim='slideL')
    photo(w(40, 'promise'), 'nlm_cd_hi', bg='blur', maxw=1250, zoomto=(0.72, 0.43, 2.1, 0.1), anim='none', label='"INSTANTANEOUS CURE!"', label_at='instantaneous')
    vcard(ls(41), pre('Pharmaci1946'), mmss('3:12'), grade='bw', top='CHANGE', top_at='change', cap=True)
    big(w(41, '1906'), [('1906', YEL, 230, '1906'), ('PURE FOOD AND DRUG ACT', WHITE, 100, 'pure')], bg='navy')
    vcard(w(41, 'forced'), pre('Pharmaci1946'), 314.0, grade='bw', label='INGREDIENTS ON THE LABEL', label_at='ingredients', cap=True)
    doc(ls(42), 'title.jpg', focus=(0.5, 0.2, 1.6), focus_at='american', top='1911', label='AMERICAN MEDICAL ASSOCIATION', label_at='american')
    doc(w(42, 'section'), 'p321', focus=(0.47, 0.15, 2.6), focus_at='report', hl=[(0.31, 0.138, 0.32, 0.025, 'blunt')])
    big(ls(43, off=-0.15), [('"BABY KILLERS."', RED, 230, 0.05)], bg=('blur', F('p321')), outline=True)
    sh(ls(44), 'timeline', title="MRS. WINSLOW'S", events=[('1840s', 'ON SALE', 0.1), ('1906', 'LABEL LAW', 0.4), ('1911', '"BABY KILLERS"', 0.7), ('1930', 'FINALLY PULLED', '1930')])
    big(ls(45), [('MORE THAN', WHITE, 90), ('80 YEARS', YEL, 250, '80'), ('ON SALE', WHITE, 120, 'sale')], bg='maroon')
    vid(ls(46), 4226, ss=8.0, mv='l', grade='warm')
    vid(ls(47), 924, ss=4.0, mv='in')
    vid(w(47, 'fresh'), 254, ss=2.0, mv='u', label='FROM THE 4TH FLOOR', label_at='fourth')

    # ------------------------------------------------------------ #3 BABY CAGE
    item(ls(48), 3, 'THE', 'BABY CAGE', '1922')
    toon(w(49, 'exactly'), 'cage', cage_at=0.2, label='A WIRE CAGE', label_at='wire', pan=0)
    toon(w(50, 'with'), 'cage', cage_at=-5, pan_at='hanging', hlabel='OVER THE STREET', mood='calm')
    mp(ls(51), kind=(-128, -102, 39, 53), pins=[(-117.43, 47.66, 'SPOKANE, WA', 'spokane')], title='1922 · EMMA READ', hl=[], states=['Washington'], hl_at='spokane')
    doc(w(51, 'filed'), 'pg-3', focus=(0.45, 0.2, 3.4), focus_at=0.1, hl=[(0.27, 0.19, 0.36, 0.016, 0.5), (0.345, 0.213, 0.215, 0.018, 'portable')], label='"PORTABLE BABY CAGE"', label_at='portable')
    photo(w(51, 'approved'), 'p1.png', bg='cream', maxh=860, rot=1.2, stamp='APPROVED 1923', stamp_at='approved', stamp_xy=(W / 2 + 280, H / 2 + 260), stamp_size=100)
    vcard(ls(52), pre('PsychogenicD'), 830.0, grade='bw', label='BABIES NEEDED "AIRING OUT"', label_at='aired', cap=True)
    vid(ls(53), 49950, ss=1.0, mv='in', grade='warm', label='FRESH AIR + SUNLIGHT', label_at='fresh')
    vid(ls(54), 49955, ss=2.0, mv='r')
    vid(w(54, 'but'), 254, ss=8.0, mv='u', label='A TINY CITY APARTMENT?', label_at='tiny')
    toon(ls(55), 'cage', cage_at=0.0, pan=0, mood='sleep')
    sh(ls(56), 'case', title='FIRST LADY', fields=[('WHO', 'ELEANOR ROOSEVELT', 'eleanor'), ('LATER', 'FIRST LADY OF THE U.S.', 'first')], stamp='TRIED IT', stamp_at='tried')
    toon(ls(57), 'cage', cage_at=-5, pan=0, label='1908 · ANNA', label_at='anna', mood='sleep')
    big(ls(58), [('THE NEIGHBORS', WHITE, 100), ('THREATENED TO REPORT HER', WHITE, 70, 'threatened'), ('CRUELTY', RED, 230, 'cruelty')], bg='maroon')
    vid(ls(59), 4457, ss=2.0, mv='in', grade='vintage', label='1930s · LONDON', label_at='1930s')
    mp(ls(60), kind='uk', pins=[(-0.17, 51.49, 'CHELSEA BABY CLUB', 'chelsea')], title='1930s · CHELSEA, LONDON', hl=[])
    vid(w(60, 'members'), 4265, ss=3.0, mv='u', grade='bw', label='NO GARDEN? HAVE A CAGE', label_at='gardens')
    toon(w(60, 'photos'), 'cage', cage_at=-5, pan_at='several', hlabel='SEVERAL STORIES UP', mood='calm')
    big(ls(61), [('SO WHY DID THEY', WHITE, 100), ('DISAPPEAR?', YEL, 200, 'disappear')], bg='dark')
    photo(ls(62), 'p2.png', bg='cream', maxh=860, rot=-1.4, stamp='NEVER BANNED', stamp_at='banned', stamp_color=INK, stamp_xy=(W / 2 + 260, H / 2 + 200), stamp_size=100)
    vid(ls(63), 41161, ss=2.0, mv='in', label='A BUSY STREET', label_at='busy')
    toon(w(63, 'might'), 'cage', cage_at=-5, pan_at=0.1, hlabel='NOT THE BEST IDEA', mood='cry')
    photo(ls(64), 'pg-1', bg='cream', maxh=880, zoomto=(0.4, 0.4, 1.5, 0.3), anim='up', note='obvious danger', note_at='danger', note_xy=(W * 0.78, H * 0.2, -8), note_color=RED)
    vid(ls(65), 49950, ss=6.0, mv='in')
    teaser(w(65, 'in', 1), sil=F('powder2'))

    # ------------------------------------------------------------ #4 JOHNSON'S BABY POWDER
    item(ls(66), 4, "JOHNSON'S", 'BABY POWDER', 'SINCE 1894')
    photo(ls(67), 'talc_pic1', bg='blur', top='SINCE 1894', top_at='1894', label="JOHNSON'S BABY POWDER", label_at=0.3, maxh=720)
    vid(w(67, 'smell'), 49959, ss=1.0, mv='in')
    vcard(ls(68), pre('MennenBabyMa'), 30.0, grade='bw', label='AFTER EVERY DIAPER CHANGE', label_at='diaper', cap=True)
    cut(ls(69), 'powder1', h=640, label='MADE FROM TALC', label_at='talc', label_xy=(W / 2, 140), cap=True)
    photo(w(69, 'soft'), 'Talc_GeoDIL', bg='blur', label='TALC: A SOFT MINERAL', label_at='soft', note='mined from\nthe ground', note_at='mined', note_xy=(W * 0.8, H * 0.22, -8))
    photo(ls(70), 'c_Talc_jpg', bg='pixel', zoomto=(0.5, 0.5, 1.4, 0.3), note='talc deposits...', note_at='deposits', note_xy=(W * 0.5, H * 0.18, -4), label='...CAN FORM NEXT TO ASBESTOS', label_at='asbestos')
    photo(ls(71), 'asbestfaser', bg='blur', label='ASBESTOS (UNDER A MICROSCOPE)', label_at=0.2, stamp='CAUSES CANCER', stamp_at='cancer', stamp_size=120, stamp_xy=(W / 2, H / 2))
    photo(ls(72), 'Old_Courthouse', top='JULY 2018', top_at='july', label='ST. LOUIS, MISSOURI', label_at='louis')
    big(w(72, '22'), [('22', YEL, 300, '22'), ('WOMEN', WHITE, 130, 'women')], bg='dark')
    photo(w(72, 'ovarian'), 'Powder_massage', bg='blur', label='"OVARIAN CANCER"', label_at='ovarian', rot=1.5)
    stat(ls(73), [('$4.69 BILLION', '', YEL, '4.69')], size=200, xshift=420, title='THE JURY ORDERED J&J TO PAY', countup=True)
    vid(ls(74), 41188, ss=1.0, mv='in', label='5 MONTHS LATER', label_at='five')
    head(w(74, 'published'), 'REUTERS INVESTIGATION', 'DECEMBER 14, 2018', 'J&J knew for decades that asbestos lurked in its Baby Powder', size=60, img='talc_pic4', credit='Source: Reuters')
    big(w(74, 'since'), [('SINCE AT LEAST', WHITE, 100), ('1971', YEL, 270, '1971')], bg='navy')
    photo(w(74, 'sometimes'), 'asbestfaser', bg='blur', zoomto=(0.5, 0.5, 1.5, 0.2), label='"SMALL AMOUNTS" OF ASBESTOS', label_at='small', anim='slideR')
    sh(ls(75), 'stock', title='J&J STOCK', date='DEC 14, 2018', drop='-10%')
    vid(w(75, 'wiping'), 18303, ss=1.0, mv='in', label='TENS OF BILLIONS WIPED OUT', label_at='tens')
    photo(ls(76), 'Johnson_HQ', bg='blur', top='J&J RESPONDS', top_at=0.2, label='JOHNSON & JOHNSON HQ', label_at=0.5)
    sh(w(76, 'one'), 'quote', text='one-sided, false and inflammatory', who='JOHNSON & JOHNSON', at='one', hl=['false', 'inflammatory'], size=78)
    photo(w(76, 'always'), 'talc_pic2', bg='blur', label='J&J: SAFE, NO ASBESTOS', label_at='safe', rot=2)
    photo(ls(77), 'Old_Courthouse', bg='pixel', top='APPEAL', top_at='appeals', label='ST. LOUIS AWARD CUT', label_at='cut', rot=1.5)
    stat(w(77, 'award'), [('$4.69 BILLION', 'ORIGINAL\nAWARD', '#8A8A8A', 0.1), ('$2.1 BILLION', 'AFTER\nAPPEAL', YEL, '2.1')], size=150, xshift=170)
    photo(w(77, '2021'), 'United_States_Supreme_Court_Building_at_night', top='2021', top_at='2021', label='U.S. SUPREME COURT', label_at='supreme', stamp='APPEAL REFUSED', stamp_at='refused', stamp_size=96)
    photo(ls(78), 'talc_pic4', bg='blur', top='2020', top_at='2020', label='TALC BABY POWDER: DISCONTINUED', label_at='stopped', rot=1.4)
    mp(w(78, 'in', 1), kind='world', hl=['USA', 'CAN'], hl_at=0.1, title='2020 · TALC POWDER PULLED', labels=[(W / 2, H - 120, 'U.S. + CANADA', 'canada')])
    mp(w(78, 'by'), kind='world', hl=['*'], hl_at='worldwide', title='2023 · WORLDWIDE')
    cut(w(78, 'and', 1), 'powder2', h=700, label='NOW: CORNSTARCH', label_at='cornstarch', label_xy=(W / 2, 140))
    vid(ls(79), 10396, ss=1.0, mv='in')
    big(ls(80), [('TENS OF THOUSANDS', YEL, 160, 'tens'), ('OF LAWSUITS', WHITE, 120, 'sued')], bg='dark')
    toon(w(80, 'three'), 'spinoff', s_at='spin', b_at='bankruptcy')
    toon(ls(81), 'spinoff', s_at=-5, b_at=-5, rejected='rejected')
    vid(ls(82), 52040, ss=2.0, mv='in')
    teaser(ls(83), sil=F('walker_teal'))

    # ------------------------------------------------------------ #5 BABY WALKER
    item(ls(84), 5, 'THE', 'BABY WALKER', 'SINCE THE 1400s')
    cut(w(85, 'middle'), 'walker_teal', h=640, note='a seat', note_at='seat', note_xy=(W * 0.24, H * 0.32, -6), label='PLASTIC RING ON WHEELS', label_at='wheels', label_xy=(W / 2, 140), cap=True)
    vid(ls(86), 49952, ss=0.5, mv='l')
    toon(w(86, 'suddenly'), 'walker', mode='zoom', label='ZOOM')
    photo(ls(87), 'V0040200', bg='blur', top='CENTURIES OLD', top_at=0.2, label='SINCE AT LEAST THE 1400s', label_at='1400s', maxw=1250)
    photo(ls(88), 'Amerikaanse_baby', bg='pixel', zoomto=(0.5, 0.45, 1.4, 0.2), rot=1.5)
    toon(ls(89), 'walker', mode='zoom', label='FASTER THAN YOU')
    toon(w(89, 'with'), 'walker', mode='reach', h_at='height', labels=[('THE STOVE', 1150, 300, 'stove'), ('HOT COFFEE', 1530, 300, 'coffee'), ('THE STAIRS', 1360, 420, 'stairs')])
    head(ls(90), 'PEDIATRICS', '2018', 'Infant Walker–Related Injuries in the United States', size=66, img='walker_3198_2', credit='Source: Pediatrics (2018)')
    big(w(90, 'between'), [('BETWEEN', WHITE, 90), ('1990 – 2014', YEL, 210, '1990')], bg='navy')
    stat(w(90, 'more'), [('230,000+', 'BABIES UNDER\n15 MONTHS', YEL, '230')], size=190, xshift=200, title='TREATED IN U.S. EMERGENCY ROOMS')
    vid(w(90, 'emergency'), 4779, ss=2.0, mv='in', label='WALKER-RELATED INJURIES', label_at='walker')
    stat(ls(91), [('90%+', 'HEAD OR NECK\nINJURIES', RED, '90')], size=230, xshift=160, bg='maroon')
    big(ls(92), [('ALMOST', WHITE, 90), ('3 OUT OF 4', YEL, 230, 'three')], bg='dark')
    toon(w(92, 'rolled'), 'walker', mode='stairs', fall_at='straight')
    vid(ls(93), 49945, ss=1.0, mv='in')
    big(w(93, 'some'), [('SOME RESEARCH:', WHITE, 90), ('THEY CAN', WHITE, 120, 'they'), ('DELAY WALKING', RED, 190, 'delay')], bg='maroon')
    mp(ls(94), kind='canada', src='c50', hl=['CAN'], hl_at='canada', title='APRIL 2004 · CANADA')
    cut(w(94, 'first'), 'walker_black', h=600, label='FIRST COUNTRY TO BAN THEM', label_at='first', label_xy=(W / 2, 140), stamp='BANNED', stamp_at='ban', stamp_xy=(W / 2 + 330, H / 2 + 60), stamp_size=130)
    big(ls(95), [('NOT JUST', WHITE, 100), ('SELLING NEW ONES', YEL, 170, 'selling')], bg='dark')
    sh(w(95, 'importing'), 'list', title='ALSO ILLEGAL IN CANADA', items=[('IMPORTING', 'importing'), ('ADVERTISING', 'advertising'), ('SELLING USED ONES', 'old'), ('EVEN AT A GARAGE SALE', 'garage')], size=70)
    stat(ls(96), [('$100,000', 'MAX\nFINE', YEL, '100,000'), ('6 MONTHS', 'IN\nJAIL', RED, 'six')], size=160, xshift=150)
    photo(ls(97), 'walker_10959_1', bg='blur', label='STILL SOLD IN THE U.S.', label_at='still', maxh=680)
    photo(ls(98), 'walker_9241_0', bg='blur', top='2010', top_at='2010', label='STRICTER SAFETY STANDARDS', label_at='stricter', maxh=680)
    vid(w(98, 'but'), 4753, ss=4.0, mv='in', label='PEDIATRICIANS: BAN THEM', label_at='pediatricians')
    vid(ls(99), 50044, ss=1.0, mv='in')
    teaser(w(99, 'what'), sil=F('bottle_cut'))

    # ------------------------------------------------------------ #6 VICTORIAN FEEDING BOTTLE
    item(ls(100), 6, 'VICTORIAN', 'FEEDING BOTTLE', '1860s')
    photo(ls(101), 'M0013729', bg='blur', top='c. 1860', top_at=0.2, note='looks harmless', note_at='harmless', note_xy=(W * 0.8, H * 0.85, -6))
    toon(w(101, 'glass'), 'tube', mode='parts', labels=[('GLASS BOTTLE', 560, 760, 'glass'), ('LONG RUBBER TUBE', 1320, 260, 'tube'), ('TEAT', 1680, 880, 'teat')])
    photo(ls(102), 'tyjmx9qr', bg='blur', note='kind of genius', note_at='genius', note_xy=(W * 0.5, H * 0.14, -4), rot=1.6)
    vid(w(102, 'the', 1), 50044, ss=4.0, mv='in')
    toon(ls(103), 'tube', mode='clean', l_at='impossible')
    vid(ls(104), 52203, ss=2.0, mv='in', grade='warm', label='HOURS. SOMETIMES DAYS.', label_at='hours')
    big(w(104, 'in', 1), [('SUMMER HEAT.', YEL, 150, 'summer'), ('NO FRIDGE.', RED, 210, 'without')], bg='maroon')
    vid(ls(105), 3775, ss=1.0, mv='in')
    toon(w(105, 'straight'), 'tube', mode='germs')
    vcard(ls(106), pre('PsychogenicD'), 890.0, grade='bw', cap=True, label='DIARRHEA · INFECTIONS', label_at='diarrhea')
    photo(ls(107), 'p626x5rc', bg='pixel', zoomto=(0.75, 0.45, 1.6, 'deadly'), rot=-1.5)
    big(ls(108, off=-0.15), [('"MURDER', RED, 230, 0.0), ('BOTTLES."', RED, 230, 0.15)], bg=('blur', F('p626x5rc')))
    vid(ls(109), 4779, ss=3.5, mv='in', grade='bw', label='DOCTORS CONDEMNED THEM', label_at='doctors')
    sh(w(109, 'cheap'), 'list', title='STILL SOLD BECAUSE...', items=[('CHEAP', 'cheap'), ('CONVENIENT', 'convenient'), ('ON SHELVES INTO THE 1900s', 'stores')], size=72)
    vid(ls(110), 49949, ss=3.0, mv='in')
    teaser(ls(111))

    # ------------------------------------------------------------ #7 BABY EINSTEIN
    item(ls(112), 7, 'BABY', 'EINSTEIN', '2000s')
    toon(w(113, 'videos'), 'tv')
    vid(w(113, 'toys'), 49945, ss=5.0, mv='r')
    toon(ls(114), 'tv', mode='smarter', s_at='smarter')
    big(ls(115), [('2001', YEL, 220, '2001'), ('DISNEY BUYS BABY EINSTEIN', WHITE, 90, 'disney')], bg='navy')
    vid(w(115, 'videos'), 10468, ss=2.0, mv='in', label='MILLIONS OF HOMES', label_at='millions')
    photo(ls(116), 'Washington_Red_Square', top='2007', top_at='2007', label='UNIVERSITY OF WASHINGTON', label_at='university')
    head(w(116, 'published'), 'THE JOURNAL OF PEDIATRICS', '2007', 'Associations between Media Viewing and Language Development in Children Under Age 2 Years', size=56, head_color='#1F3A6B', credit='Source: J. Pediatrics (2007)')
    stat(ls(117), [('1 HOUR', 'OF BABY VIDEOS\nPER DAY', WHITE, 'hour'), ('8–16', 'MONTHS\nOLD', YEL, '8')], size=150, xshift=60, countup=False)
    big(w(117, 'understood'), [('UNDERSTOOD', WHITE, 100), ('6 TO 8', RED, 250, '6'), ('FEWER WORDS', WHITE, 130, 'fewer')], bg='maroon')
    vid(ls(118), 41193, ss=1.0, mv='in', label='DISNEY: RETRACT THE PRESS RELEASE', label_at='retract')
    photo(ls(119), 'Washington_Red_Square', bg='pixel', rot=1.6, stamp='REFUSED', stamp_at='refused', stamp_size=150, stamp_xy=(W / 2, H / 2))
    photo(ls(120), 'Federal_Trade_Commission', top='A COMPLAINT', top_at='complaint', label='FEDERAL TRADE COMMISSION', label_at='federal')
    big(w(120, 'over'), [('"EDUCATIONAL"', YEL, 170, 'educational'), ('CLAIMS?', WHITE, 170, 'claims')], bg='dark')
    vid(ls(121), 100886, ss=2.0, mv='in', label='CLASS ACTION THREAT', label_at='class')
    vid(ls(122), 18262, ss=6.0, mv='in', label='2009: REFUNDS', label_at='refunds')
    toon(w(122, '15.99'), 'refund', step=0.35, max_at='four')
    head(ls(123), "DISNEY'S POSITION", '', 'No admission of wrongdoing. The refund was just its standard customer policy.', size=58, head_color=INK)
    vid(ls(124), 4307, ss=1.0, mv='in')
    vid(ls(125), 49957, ss=1.0, mv='in')
    teaser(ls(126))

    # ------------------------------------------------------------ #8 BABY SHAKER
    vid(ls(127), 1711, ss=1.0, mv='in', label='APRIL 2009', label_at='april')
    toon(w(127, '99'), 'phone', mode='cry', price=True, price_at='99', label='THE IPHONE APP STORE', label_at='app')
    item(ls(128), 8, 'BABY', 'SHAKER', '2009')
    toon(ls(129), 'phone', mode='cry', label='THE GOAL?', label_at='goal')
    toon(ls(130), 'phone', mode='shake', label='SHAKE UNTIL THE CRYING STOPS', label_at='shake')
    toon(ls(131), 'phone', mode='x', x_at='two', label='YOU WIN?', label_at='win')
    vid(ls(132), 49965, ss=2.0, mv='in', grade='bw')
    big(w(132, 'brain'), [('BRAIN DAMAGE.', RED, 170, 'brain'), ('EVEN DEATH.', WHITE, 150, 'death')], bg='maroon')
    vid(ls(133), 4915, ss=2.0, mv='in')
    big(ls(134), [('IT LASTED ABOUT', WHITE, 90), ('2 DAYS', YEL, 260, 'two')], bg='dark')
    sh(w(134, 'deeply'), 'quote', text='deeply offensive and should not have been approved', who='APPLE', at='deeply', hl=['offensive'], size=70)
    vid(ls(135), 1787, ss=2.0, mv='in', label='THE FORMAL APOLOGY', label_at='formal')
    sh(w(135, 'we'), 'quote', text='We sincerely apologize for this mistake.', who='APPLE', at='we', hl=['apologize'], size=78)
    vid(ls(136), 2865, ss=2.0, mv='in', grade='warm')
    teaser(w(136, 'like'))

    # ------------------------------------------------------------ #9 AMBER NECKLACES
    item(ls(137), 9, 'AMBER', 'TEETHING NECKLACES')
    vid(ls(138), 2865, ss=7.0, mv='l', grade='warm', label='AMBER BEADS', label_at='amber')
    toon(ls(139), 'necklace', mode='claim', a_at='releases')
    big(w(139, 'succinic'), [('SUCCINIC ACID', YEL, 190, 'succinic'), ('"NATURAL PAIN RELIEVER"', WHITE, 80, 0.3)], bg='dark')
    toon(w(139, 'soaks'), 'necklace', mode='claim', a_at=-5, q='soothes')
    vid(ls(140), 4733, ss=2.0, mv='in', stamp='NO EVIDENCE', stamp_at='no', stamp_size=140, stamp_xy=(W / 2, H / 2 - 60))
    vid(ls(141), 4915, ss=5.0, mv='r', label='HUGELY POPULAR ONLINE', label_at='popular')
    vid(w(141, 'natural'), 1776, ss=1.0, mv='in', label='A "NATURAL" ALTERNATIVE', label_at='natural')
    vid(ls(142), 4225, ss=5.0, mv='in')
    toon(ls(143), 'necklace', mode='sleep')
    head(ls(144), 'U.S. FOOD & DRUG ADMINISTRATION', 'DECEMBER 20, 2018',
         'FDA warns against use of teething necklaces, bracelets, and other jewelry marketed for relieving teething pain or providing sensory stimulation', size=46, head_color='#1F3A6B', credit='Source: U.S. FDA')
    toon(w(144, 'after'), 'necklace', mode='warn', s_at='strangled', c_at=99)
    big(ls(145), [('ANOTHER REPORT:', WHITE, 90), ('A 7-MONTH-OLD', YEL, 190, '7')], bg='navy')
    toon(w(145, 'choked'), 'necklace', mode='warn', s_at=-5, c_at='choked')
    big(ls(146), [("THE FDA'S ADVICE:", WHITE, 90), ("DON'T USE THEM.", RED, 180, 'don'), ('AT ALL.', YEL, 150, 'all')], bg='navy')
    vid(ls(147), 4837, ss=2.0, mv='in', label='STILL SOLD ONLINE', label_at='still')
    vid(ls(148), 2865, ss=10.0, mv='out', grade='warm')
    vid(ls(149), 49949, ss=8.0, mv='in')
    teaser(w(149, 'the', 0))

    # ------------------------------------------------------------ #10 NESTLÉ
    item(ls(150), 10, 'NESTLÉ', 'BABY FORMULA MARKETING', '1970s')
    mp(w(150, 'growing'), kind='globalsouth', hl=['Africa', 'Asia', 'South America', 'Central America'], hl_at='africa', title='1960s–70s · NESTLÉ EXPANDS',
       labels=[(W * 0.55, H * 0.62, 'AFRICA', 'africa'), (W * 0.78, H * 0.38, 'ASIA', 'asia'), (W * 0.22, H * 0.66, 'LATIN AMERICA', 'latin')])
    photo(ls(151), 'Nestle_Vevey', top='NESTLÉ · VEVEY, SWITZERLAND', top_at=0.1, label='ACCORDING TO CRITICS...', label_at='critics')
    vcard(ls(152), pre('Nursing1942'), 422.0, grade='bw', label='SO-CALLED "MILK NURSES"', label_at='milk', cap=True)
    toon(w(152, 'handed'), 'nurse', mode='visit', n_at=-5, can_at=0.2, f_at='free')
    vid(ls(153), 49949, ss=10.0, mv='in')
    toon(w(153, 'so'), 'nurse', mode='dry', buy_at='buying')
    vid(ls(154), 18312, ss=2.0, mv='in', label='FORMULA NEEDS CLEAN WATER', label_at='clean')
    vid(w(154, 'only'), 3963, ss=2.0, mv='in', label='CONTAMINATED', label_at='contaminated')
    toon(ls(155), 'dilute', b_at='watered')
    vcard(ls(156), pre('PsychogenicD'), 766.0, grade='bw', cap=True, label='SICK + HUNGRY', label_at='hungry')
    vid(ls(157), 3963, ss=8.0, mv='in', label='UNICEF', label_at='unicef')
    big(w(157, '6'), [('6 TO 25×', RED, 230, '6'), ('MORE LIKELY TO DIE OF DIARRHEA', WHITE, 66, 'die')], bg='maroon')
    vid(w(157, 'than'), 49954, ss=1.0, mv='in')
    vid(ls(158), 100886, ss=1.0, mv='in', label='1974 · A BRITISH CHARITY', label_at='1974')
    big(w(158, 'the', 0), [('THE REPORT:', WHITE, 80), ('"THE BABY KILLER"', RED, 170, 'baby')], bg='dark')
    mp(w(159, 'swiss', off=-0.3), kind='europe', hl=['CHE'], hl_at='swiss', title='A SWISS GROUP TRANSLATES IT')
    big(w(159, 'nestl', off=-0.25), [('"NESTLÉ', RED, 200, 0.0), ('KILLS BABIES"', RED, 200, 'kills')], bg='dark')
    big(ls(160), [('NESTLÉ SUED FOR LIBEL', WHITE, 110, 'sued'), ('...AND WON', YEL, 180, 'won')], bg='navy')
    stat(ls(161), [('300', 'SWISS FRANCS\nFINE', YEL, '300')], size=230, xshift=60, title='THE ACTIVISTS WERE FINED JUST')
    sh(w(161, 'but'), 'quote', text='must modify its publicity methods fundamentally', who='THE JUDGE', at='must', hl=['fundamentally'], size=78)
    big(ls(162), [('JULY 4, 1977', YEL, 160, 'july'), ('BOYCOTT NESTLÉ', RED, 190, 'boycott')], bg='dark')
    mp(w(162, 'launched'), kind='world', pins=[(-98, 39, 'U.S.', 'united')], hl=['USA', 'CAN', 'GBR', 'IRL', 'FRA', 'DEU', 'NLD', 'BEL', 'CHE', 'SWE', 'NOR', 'FIN', 'DNK', 'ITA', 'AUS', 'NZL', 'MEX', 'PHL'], hl_at='spread', title='THE BOYCOTT SPREADS')
    photo(ls(163), 'Organisation_headquarters', top='1981', top_at='1981', label='WORLD HEALTH ORGANIZATION', label_at='world')
    sh(w(163, 'code'), 'case', title='WHO CODE · 1981', fields=[('ADOPTED', 'INTERNATIONAL CODE', 'adopted'), ('RESTRICTS', 'FORMULA MARKETING', 'restricting')], img=F('Organization_Flag'), stamp='ADOPTED', stamp_at='marketed', credit=CR(F('Organization_Flag')))
    stat(ls(164), [('118', 'VOTED\nYES', GREEN, '118'), ('1', 'VOTED\nNO', RED, '1')], size=180, xshift=60, title='THE VOTE')
    mp(w(164, 'only'), kind='world', hl=['USA'], hl_at='united', title='THE ONLY "NO" VOTE')
    photo(ls(165), 'Nestle_Vevey', bg='pixel', label='NESTLÉ SAYS IT SUPPORTS THE CODE', label_at='supports', rot=1.5)
    big(w(165, 'but'), [('STILL BOYCOTTED', RED, 180, 'boycotting'), ('ALMOST 50 YEARS LATER', WHITE, 100, '50')], bg='maroon')
    vid(ls(166), 101152, ss=3.0, mv='in')
    teaser(w(166, 'it', 0))

    # ------------------------------------------------------------ #11 BABY FOOD
    item(ls(167), 11, 'BABY FOOD', 'HEAVY METALS', '2021')
    photo(w(167, 'subcommittee'), 'US_Capitol_Building_at_night', top='FEBRUARY 2021', top_at=0.1, label='HOUSE SUBCOMMITTEE REPORT', label_at='report', rot=1.6)
    head(ls(168), 'HOUSE OVERSIGHT SUBCOMMITTEE', 'FEB 4, 2021', 'Baby Foods Are Tainted with Dangerous Levels of Arsenic, Lead, Cadmium, and Mercury',
         size=56, head_color='#1F3A6B', note='internal test results', note_at='internal', note_xy=(W * 0.5, H * 0.9, -3), credit='Source: U.S. House Oversight Subcommittee')
    vid(ls(169), 4767, ss=5.0, mv='in')
    vid(ls(170), 4719, ss=1.0, mv='in', label='BEECH-NUT', label_at='beech')
    stat(w(170, 'tested'), [('913 PPB', 'ARSENIC', RED, '913')], size=220, xshift=230, title='BEECH-NUT INGREDIENTS, AS HIGH AS')
    stat(w(170, 'and', 0), [('886.9 PPB', 'LEAD', YEL, '887')], size=220, xshift=230, title='AND ALMOST')
    vid(ls(171), 49941, ss=2.0, mv='in', label='NURTURE (HAPPYBABY)', label_at='nurture')
    stat(w(171, 'sold'), [('641 PPB', 'LEAD', RED, '641')], size=220, xshift=230, title='NURTURE PRODUCTS, AS HIGH AS')
    vid(ls(172), 49974, ss=2.0, mv='in', label="HAIN (EARTH'S BEST ORGANIC)", label_at='hain')
    stat(w(172, 'sold'), [('129 PPB', 'ARSENIC', RED, '129')], size=220, xshift=230, title="HAIN BABY FOOD, UP TO")
    sh(ls(173), 'bars', title='PARTS PER BILLION', x0=640, vmax=1000, unit='PPB',
       bars=[('BEECH-NUT ARSENIC', 913, RED, 0.1), ('BEECH-NUT LEAD', 886.9, RED, 0.3), ('NURTURE LEAD', 641, RED, 0.5), ('HAIN ARSENIC', 129, RED, 0.7)],
       limit=(10, 'FDA BOTTLED WATER LIMIT: 10', '10'))
    vid(ls(174), 49957, ss=4.0, mv='in')
    vid(w(174, 'because'), 49948, ss=1.0, mv='in', label='BRAINS STILL DEVELOPING', label_at='brains')
    sh(ls(175), 'case', title='THE REPORT', fields=[('ALSO FOUND', 'FOODS SOLD OVER', 'sold'), ('THE COMPANIES\' OWN', 'INTERNAL LIMITS', 'internal')], stamp='OVER LIMIT', stamp_at='limits')
    vid(ls(176), 41147, ss=1.0, mv='in', label='"OUR FOOD IS SAFE"', label_at='safe')
    vid(w(176, 'occur'), 18312, ss=6.0, mv='in', label='METALS OCCUR NATURALLY', label_at='naturally')
    vid(ls(177), 52228, ss=3.0, mv='in', label='JUNE 2021 · RICE CEREAL RECALL', label_at='recalled')
    big(w(177, 'stopped'), [('BEECH-NUT', WHITE, 110), ('STOPS SELLING', RED, 170, 'stopped'), ('INFANT RICE CEREAL', YEL, 110, 'rice')], bg='dark')
    big(ls(178), [('GERBER', WHITE, 210, 'gerber'), ('THE BIGGEST NAME IN BABY FOOD', YEL, 70, 'biggest')], bg='navy', stamp='NO RECALL', stamp_at='recall', stamp_xy=(W / 2 + 380, H / 2 + 230), stamp_size=110)
    sh(ls(179), 'timeline', title='LEAD IN BABY FOOD', events=[('FEB 2021', 'HOUSE REPORT', 0.2), ('JUN 2021', 'BEECH-NUT RECALL', 0.5), ('JAN 2025', 'FDA LEAD LIMITS', '2025')])
    big(w(179, 'even'), [('AND EVEN THOSE ARE', WHITE, 90), ('JUST', WHITE, 120, 'just'), ('RECOMMENDATIONS', YEL, 170, 'recommendations')], bg='dark')
    vid(ls(180), 2846, ss=10.0, mv='in')
    mp(w(180, 'china'), kind='china', hl=['CHN'], hl_at='china', title='CHINA · 2008')

    # ------------------------------------------------------------ #12 SANLU
    item(ls(181), 12, 'SANLU', 'INFANT FORMULA', '2008')
    vid(w(182, 'it'), 49955, ss=6.0, mv='in', label="ONE OF CHINA'S BEST-SELLING FORMULAS", label_at='best')
    vid(w(182, 'parents'), 49954, ss=3.0, mv='in')
    vid(ls(183), 1673, ss=2.0, mv='in', label='THE SUPPLY CHAIN', label_at='supply')
    toon(ls(184), 'nitro', mode='water', fail_at='fail')
    toon(ls(185), 'nitro', mode='nitrogen', n_at='nitrogen')
    big(ls(186), [('SO SUPPLIERS ADDED', WHITE, 90), ('MELAMINE', RED, 250, 'melamine')], bg='dark')
    vid(w(186, 'an'), 5285, ss=4.0, mv='in', label='INDUSTRIAL CHEMICAL · USED IN PLASTICS', label_at='industrial')
    toon(ls(187), 'nitro', mode='melamine', pass_at='rich')
    toon(ls(188), 'kidney', at_='kidney')
    vid(w(188, 'and'), 50044, ss=2.0, mv='in', grade='desat', label='IN BABY FORMULA', label_at='formula')
    vid(ls(189), 4563, ss=4.0, mv='in', label='DECEMBER 2007: COMPLAINTS', label_at='december')
    sh(ls(190), 'timeline', title='SANLU', events=[('DEC 2007', 'FIRST\nCOMPLAINTS', 0.1), ('AUG 2008', 'BEIJING\nOLYMPICS', 'beijing'), ('SEP 2008', 'PUBLIC\nTOLD', 'september')])
    vid(w(190, 'beijing'), 43617, ss=2.0, mv='in', label='BEIJING OLYMPICS · AUGUST 2008', label_at='olympic')
    stat(ls(191), [('300,000', 'CHILDREN\nAFFECTED', YEL, '300,000')], size=210, xshift=200, title='BY THE END')
    stat(w(191, 'about'), [('54,000', 'HOSPITALIZED', WHITE, '54,000')], size=210, xshift=160)
    big(w(191, 'and'), [('6', RED, 330, 'six'), ('BABIES DIED', WHITE, 130, 'died')], bg='maroon')
    vid(ls(192), 4733, ss=8.0, mv='in')
    stat(w(192, 'formula'), [('22', 'CHINESE COMPANIES\nTESTED POSITIVE', RED, '22')], size=260, xshift=0)
    big(w(192, 'at', 0), [('AT LEAST', WHITE, 90), ('11 COUNTRIES', YEL, 200, '11'), ('STOPPED CHINESE DAIRY IMPORTS', WHITE, 70, 'stopped')], bg='navy')
    big(ls(193), [('THE PUNISHMENT', WHITE, 110), ('WAS BRUTAL.', RED, 200, 'brutal')], bg='dark')
    sh(ls(194), 'case', title='SANLU', fields=[('COMPANY', 'BANKRUPT', 'bankrupt'), ('CHAIRWOMAN', 'LIFE IN PRISON', 'life')], stamp='SENTENCED', stamp_at='sentenced')
    big(ls(195), [('NOVEMBER 2009', YEL, 170, 'november'), ('TWO MEN', WHITE, 170, 'two')], bg='dark')
    sh(w(195, 'one', 0), 'case', title='NOVEMBER 2009', fields=[('MAN #1', 'SOLD TAINTED MILK', 'sold'), ('MAN #2', 'MADE THE MELAMINE POWDER', 'made')], stamp='EXECUTED', stamp_at='executed', stamp_size=140)

    # ------------------------------------------------------------ OUTRO
    sh(ls(196), 'photos', items=[dict(img=F('rnp_2019_rgb'), label='RECALLED', label_at='recalled', at=0.1), dict(img=F('walker_10959_1'), label='BANNED', label_at='banned', at='banned-0.4')],
       bg='gridglow', maxh=560, title='TODAY')
    sh(w(196, 'rebranded', off=-0.35), 'photos', items=[dict(img=F('talc_pic1'), label='REBRANDED', label_at='rebranded', at=0.0), dict(img=F('teething_371380318'), label='PULLED FROM SHELVES', label_at='pulled', at='pulled-0.4')],
       bg='gridglow', maxh=560, title='TODAY')
    vid(ls(197), 49970, ss=3.0, mv='in')
    vid(ls(198), 10396, ss=6.0, mv='r')
    big(w(198, 'they', 0), [('WRITTEN AFTER', WHITE, 140, 'written'), ('A TRAGEDY.', RED, 220, 'tragedy')], bg='dark')
    vid(ls(199), 101247, ss=1.0, mv='in', label='GOES VIRAL?', label_at='viral')
    cut(w(199, 'maybe'), 'rnp.png', h=620, stamp='RECALLED?', stamp_at='recalled', stamp_xy=(W / 2 + 300, H / 2 - 40), stamp_size=130, label='CHECK FIRST', label_at='check', label_xy=(W / 2, 140))
    vid(ls(200), 49971, ss=8.0, mv='in')
    sh(w(200, 'make'), 'outro', sub_at='subscribe', credit='Music: Kevin MacLeod (incompetech.com), CC BY 4.0')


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
        if d > 5.5: flag = '  <<< LONG'
        if d < 0.9: flag = '  <<< SHORT'
        if flag: bad += 1
        print(f"{s['start']:7.2f} {d:5.2f} {s['type']:14s} {str(s.get('clip') or os.path.basename(str(s.get('img', ''))) or s.get('l2', '') or s.get('title', ''))[:40]}{flag}")
    print(len(shots), 'shots; avg', T.TOTAL / len(shots), 'flagged', bad)
