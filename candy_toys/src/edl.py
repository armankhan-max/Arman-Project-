"""shot list for 'The Most Controversial Candy Toys Ever Sold'"""
import json, os, re
import timing as T
import scenes
from core import S, W, H, RED, YEL, WHITE, INK, GREEN, CREAM

A = f'{S}/assets'
PRE = f'{A}/pre'

# ------------------------------------------------------------------ asset helpers + credits
_OV = json.load(open(f'{A}/ov/index.json'))
_SEARCH = ['ov', 'cut']
CUT_SRC = {'egg': 'kinder_surprise_07', 'drum': 'toxic_waste_candy_00', 'poprocks': 'pop_rocks_01',
           'cigbox': 'candy_cigarettes_00', 'bears': 'haribo_gummy_bears_00', 'gpk': 'garbage_pail_kids_06'}


def F(sub):
    hits = []
    for d in _SEARCH:
        for f in sorted(os.listdir(f'{A}/{d}')):
            if sub in f and f.lower().endswith(('.jpg', '.jpeg', '.png')):
                hits.append(f'{A}/{d}/{f}')
    if not hits:
        raise KeyError(f'asset not found: {sub}')
    return hits[0]


def ov_credit(key):
    v = _OV[key]
    art = (v.get('creator') or '').strip()
    if len(art) > 30: art = art[:30].rsplit(' ', 1)[0]
    src = {'flickr': 'Flickr', 'wikimedia': 'Wikimedia Commons'}.get(v.get('source'), v.get('source') or '')
    lic = (v.get('license') or '').lower(); ver = v.get('license_version') or ''
    if lic == 'pdm': return f'Image: {art + " / " if art else ""}{src} (public domain)'
    if lic == 'cc0': return f'Image: {art + " / " if art else ""}{src} (CC0)'
    return f'Photo: {art} / {src}, CC {lic.upper()} {ver}'.strip()


def CR(path):
    b = os.path.basename(path).rsplit('.', 1)[0]
    d = os.path.basename(os.path.dirname(path))
    if d == 'ov': return ov_credit(b)
    if d == 'cut': return ov_credit(CUT_SRC[b])
    return None


PRE_CR = 'Footage: Prelinger Archives (public domain)'
def pre(name): return f'{PRE}/{name}.mp4'
def mmss(s):
    m, x = s.split(':'); return int(m) * 60 + float(x)

# ------------------------------------------------------------------ anchors
CUT = -0.10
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
def vcard(t, clip, ss, **k):
    if '/pre/' in str(clip): k.setdefault('credit', PRE_CR)
    return sh(t, 'vcard', clip=str(clip), ss=ss, **k)
def mp(t, **k): return sh(t, 'map', **k)
def toon(t, name, **k): return sh(t, 'toon_' + name, **k)
def lst(t, title, items, **k): return sh(t, 'list', title=title, items=items, **k)
def case(t, title, fields, **k): return sh(t, 'case', title=title, fields=fields, **k)

EMPH_WORDS = '''banned ban illegal contraband seized fines egg eggs border choke choking salmonella explode exploded rumor rumors myth
lead toxic cancer cyanide poison poisonous murder weapon executed guilty died death deaths deadly dangerous danger nicotine thc
cannabis edibles coma seizures recalled recall pulled sued lawsuit disgusting banned spider spiders smokers smoke cigarettes
konjac airway throat maltitol laxative viral billions million dollars thousands halloween debt insurance father stranger never
bitter twice cleared failed subscribe kids children child'''.split()

PAK = (60, 80, 22, 38)
BEL = (1.5, 7.5, 49.0, 52.0)
PNW = (-130, -114, 44, 52)
NYV = (-81, -70, 39, 46)
TXV = (-108, -88, 25, 37.5)

# ================================================================== THE CUT LIST
def plan():
    SH.clear()
    # ------------------------------------------------------------ COLD OPEN
    vid(0.0, 42894, ss=0.3, mv='in', label='A CHOCOLATE EGG', label_at='chocolate')
    cut(w(0, 'stopped'), 'egg.png', h=640, label='STOPPED AT THE U.S. BORDER', label_at='border', label_xy=(W / 2, 140),
        stamp='BANNED', stamp_at='border+0.25', stamp_xy=(W / 2 + 330, H / 2 + 40), stamp_size=130, cap=True)
    vid(ls(1), 5090, ss=1.0, mv='in', grade='red', label='A CANDY KIDS FEARED', label_at='candy')
    cut(w(1, 'make'), 'poprocks', h=660, stamp='EXPLODE?', stamp_at='explode', stamp_xy=(W / 2 + 320, H / 2 - 40), stamp_size=140, cap=True)
    vid(ls(2), 33882, ss=2.0, mv='in', label='A HALLOWEEN TREAT', label_at='halloween')
    big(w(2, 'turned'), [('TURNED INTO A', WHITE, 90), ('MURDER', RED, 280, 'murder'), ('WEAPON', WHITE, 200, 'weapon')], bg='dark')
    sh(ls(3), 'thumb', line='not for kids.',
       prods=[(F('cigbox'), 430, 720, 430, 0.0), (F('egg.png'), W / 2, 690, 540, 0.25), (F('drum'), 1480, 735, 400, 0.5)])
    vid(ls(4), 100588, ss=1.0, mv='in', label='STAY FOR #12', label_at='last', grade='cold')
    sh(T.TITLE_START - 0.05, 'title', subject='CANDY TOYS')

    # ------------------------------------------------------------ #1 KINDER SURPRISE
    item(ls(5), 1, 'KINDER', 'SURPRISE', '1974')
    cut(ls(6), 'egg.png', h=700, label='THE KINDER SURPRISE', label_at='kinder', label_xy=(W / 2, 140))
    mp(ls(7), kind='europe', hl=['ITA'], hl_at='italian', title='FERRERO · ITALY')
    photo(w(7, 'launched'), 'kinder_surprise_01', bg='blur', top='1974', top_at='1974', note='genius.', note_at='genius', note_xy=(W * 0.8, H * 0.82, -6))
    vid(ls(8), 42893, ss=0.5, mv='in', label='MILK CHOCOLATE SHELL', label_at='milk')
    toon(w(8, 'inside'), 'egg', mode='open', open_at='capsule', toy_at='toy')
    photo(ls(9), 'kinder_egg_toy_01', bg='blur', label='BUILD IT YOURSELF', label_at='build', rot=1.5)
    photo(w(9, 'out'), 'kinder_egg_toy_03', bg='pixel', note='tiny pieces', note_at='tiny', note_xy=(W * 0.78, H * 0.2, -8), rot=-1.5)
    vid(ls(10), 48600, ss=1.0, mv='in', label='KIDS WENT CRAZY', label_at='crazy')
    big(w(10, 'today'), [('FERRERO SELLS', WHITE, 100), ('BILLIONS', YEL, 260, 'billions'), ('EVERY YEAR', WHITE, 120, 'every')], bg='navy')
    mp(ls(11), kind='us', hl=['USA'], hl_at='united', title="IN THE U.S.: YOU CAN'T BUY ONE")
    big(ls(12), [('AN AMERICAN', WHITE, 100), ('FOOD LAW', WHITE, 150, 'food'), ('1938', YEL, 260, '1938')], bg='navy')
    case(w(12, 'says'), 'U.S. FOOD LAW · 1938', [('RULE', 'NO NON-FOOD OBJECTS', 'non'), ('HIDDEN INSIDE', 'CANDY', 'candy')], stamp='NOT ALLOWED', stamp_at='candy+0.4')
    toon(ls(13), 'egg', mode='law', b_at='toy', stamp='ILLEGAL', stamp_at='exactly')
    vid(ls(14), 42196, ss=1.0, mv='in', label='TINY TOY PARTS', label_at='tiny')
    vid(w(14, 'small'), 4524, ss=1.0, mv='in', label='CHOKING RISK', label_at='choke')
    photo(ls(15), 'peace_arch_border_03', bg='blur', label='U.S. BORDER', label_at='border', stamp='CONTRABAND', stamp_at='contraband', stamp_size=110)
    vid(ls(16), 4642, ss=1.0, mv='in', label='2011 · U.S. CUSTOMS', label_at='2011')
    stat(w(16, 'more'), [('60,000+', 'KINDER EGGS\nSEIZED', YEL, '60')], size=210, xshift=180, title='IN ONE YEAR')
    vid(w(16, 'luggage'), 31155, ss=2.0, mv='in', label='FROM LUGGAGE + MAIL', label_at='luggage')
    stat(ls(17), [('$2,500', 'FINE\nPER EGG', RED, '2500')], size=230, xshift=140, title='TRAVELERS WARNED: UP TO', bg='maroon')
    big(w(17, 'per'), [('PER', WHITE, 150, 'per'), ('EGG.', RED, 300, 'egg')], bg='dark')
    mp(ls(18), kind=PNW, pins=[(-122.33, 47.61, 'SEATTLE', 'seattle')], hl=['CAN'], hl_at='canada', states=['Washington'], title='2012 · DRIVING HOME FROM CANADA')
    photo(w(18, 'held'), 'peace_arch_border_06', bg='blur', label='HELD FOR HOURS', label_at='hours')
    big(w(18, 'over'), [('OVER', WHITE, 120), ('6', RED, 320, 'six'), ('CHOCOLATE EGGS', WHITE, 120, 'chocolate')], bg='maroon')
    vid(ls(19), 4642, ss=8.0, mv='r', label='A FULL BORDER INSPECTION', label_at='full')
    cut(w(19, 'and'), 'egg.png', h=640, label='THE "CONTRABAND"', label_at='contraband', label_xy=(W / 2, 140), stamp='CHOCOLATE', stamp_at='chocolate', stamp_xy=(W / 2 + 320, H / 2 + 60), stamp_size=110, stamp_color=INK)
    big(ls(20), [('SO FERRERO FOUND', WHITE, 110), ('A LOOPHOLE', YEL, 230, 'loophole')], bg='dark')
    photo(ls(21), 'kinder_joy_04', bg='blur', top='2018', top_at='2018', label='KINDER JOY · USA', label_at='joy')
    photo(w(21, 'same'), 'kinder_joy_01', bg='pixel', note='same idea', note_at='same', note_xy=(W * 0.78, H * 0.2, -8), rot=1.4)
    toon(w(21, 'candy'), 'egg', mode='joy', b_at='separate', title='TWO SEPARATE SEALED HALVES')
    photo(ls(22), 'kinder_joy_05', bg='blur', note='no problem.', note_at='problem', note_xy=(W * 0.78, H * 0.82, -6), stamp='LEGAL', stamp_at='problem', stamp_color=GREEN, stamp_size=120)
    stat(ls(23), [('$164 MILLION', 'FIRST\nYEAR', YEL, '164')], size=170, xshift=260, title='KINDER JOY IN THE U.S.')
    vid(ls(24), 41117, ss=1.0, mv='in', grade='cold', label="BUT IT WASN'T OVER", label_at='wasn')
    mp(ls(25), kind=BEL, src='c50', hl=['BEL'], hl_at=0.2, pins=[(5.81, 49.68, 'ARLON', 0.6)], title='APRIL 2022 · BELGIUM')
    vid(w(25, 'shut'), 1947, ss=2.0, mv='in', label='FERRERO FACTORY SHUT DOWN', label_at='shut')
    vid(w(25, 'salmonella', off=-0.3), 3955, ss=1.0, mv='in', label='SALMONELLA OUTBREAK', label_at='salmonella')
    photo(w(25, 'linked'), 'kinder_surprise_04', bg='blur', label='LINKED TO KINDER', label_at='kinder', rot=-1.4)
    stat(ls(26), [('~150', 'CASES ACROSS\nEUROPE', RED, '150')], size=230, xshift=120, bg='maroon')
    vid(w(26, 'most'), 4710, ss=1.0, mv='in', grade='desat', label='MOSTLY YOUNG CHILDREN', label_at='young')
    vid(ls(27), 48595, ss=0.5, mv='in', label='RIGHT BEFORE EASTER', label_at='easter')
    vid(w(27, 'biggest', off=-0.35), 48603, ss=1.0, mv='in', label='THE BIGGEST EGG SEASON', label_at='biggest')
    photo(ls(28), 'kinder_surprise_06', bg='pixel', note='a toy inside', note_at='toy', note_xy=(W * 0.78, H * 0.2, -8), rot=1.5)
    teaser(ls(29), sil=F('cigbox'))

    # ------------------------------------------------------------ #2 CANDY CIGARETTES
    item(ls(30), 2, 'CANDY', 'CIGARETTES', 'EARLY 1900s')
    photo(w(31, 'chalky'), 'candy_cigarettes_04', bg='blur', label='A STICK OF CHALKY SUGAR', label_at='sugar')
    toon(w(31, 'dusted'), 'cig', blow_at='blow')
    vcard(ls(32), pre('EatforHe1954'), 48.0, grade='bw', label='SINCE THE EARLY 1900s', label_at='early', cap=True)
    photo(ls(33), 'candy_cigarettes_00', bg='blur', top='FOR DECADES', top_at='decades')
    cut(w(33, 'real', off=-0.3), 'cigbox', h=620, label='LIKE REAL CIGARETTE PACKS', label_at='real', label_xy=(W / 2, 140))
    photo(w(33, 'same'), 'candy_cigarettes_06', bg='pixel', note='same names.\nsame logos.', note_at='names', note_xy=(W * 0.78, H * 0.22, -6), rot=-1.5)
    big(ls(34), [('CAMEL.', WHITE, 150, 'camel'), ('LUCKY STRIKE.', YEL, 150, 'lucky'), ('CHESTERFIELD.', WHITE, 150, 'chesterfield')], bg='navy')
    photo(w(34, 'printed'), 'candy_cigarettes_05', bg='blur', label='ON A BOX OF CANDY', label_at='box')
    vid(w(34, 'sold'), 10386, ss=1.0, mv='in', label='FOR POCKET CHANGE', label_at='pocket')
    big(ls(35), [('NOT AN', WHITE, 140), ('ACCIDENT.', RED, 240, 'accident')], bg='maroon')
    vid(ls(36), 41485, ss=2.0, mv='in', grade='bw', label='TOBACCO COMPANIES KNEW', label_at='knew')
    big(w(36, 'and'), [('AND THEY WERE', WHITE, 110), ('HAPPY', RED, 260, 'happy'), ('ABOUT IT.', WHITE, 120, 'about')], bg='dark')
    vcard(ls(37), pre('EatforHe1954'), mmss('2:08'), grade='bw', label='PRETEND AT 8...', label_at='eight', cap=True)
    vid(w(37, 'might'), 3925, ss=1.0, mv='in', label='...BUY AT 18', label_at='eighteen')
    vcard(ls(38), pre('EatforHe1954'), mmss('6:40'), grade='bw', label='THE 1950s', label_at='1950s', cap=True)
    mp(ls(39), kind='us', states=['North Dakota'], hl=[], hl_at=0.3, title='1953 · NORTH DAKOTA')
    cut(w(39, 'banned'), 'cigbox', h=620, stamp='BANNED', stamp_at='banned', stamp_xy=(W / 2 + 320, H / 2 + 40), stamp_size=140)
    sh(w(39, 'lasted', off=-0.5), 'timeline', title='NORTH DAKOTA', events=[('1953', 'BANNED', 0.05), ('1967', 'BAN ENDS', '1967')])
    big(ls(40), [('CONGRESS TRIED', WHITE, 110, 'congress'), ('1970', YEL, 260, '1970')], bg='navy')
    big(w(40, 'again'), [('AGAIN IN', WHITE, 120), ('1991', YEL, 260, '1991')], bg='navy')
    big(w(40, 'both'), [('BOTH', WHITE, 150), ('FAILED.', RED, 260, 'failed')], bg='maroon')
    big(ls(41), [('THEN CAME', WHITE, 120), ('THE RESEARCH', YEL, 200, 'research')], bg='dark')
    vid(ls(42), 4767, ss=1.0, mv='in', label='2007 STUDY', label_at='2007')
    vid(w(42, 'adults'), 928, ss=2.0, mv='in', grade='bw', label='CANDY CIGARETTES AS KIDS', label_at='candy')
    big(w(42, 'more'), [('MORE LIKELY', YEL, 180, 'more'), ('TO BECOME SMOKERS', WHITE, 110, 'smokers')], bg='maroon')
    mp(ls(43), kind='world', hl=['CAN', 'FIN', 'NOR', 'SAU'], hl_at='canada', title='BANNED OR RESTRICTED')
    cut(w(43, 'saudi'), 'cigbox', h=600, stamp='RESTRICTED', stamp_at='restricted', stamp_xy=(W / 2 + 300, H / 2 + 40), stamp_size=110)
    vid(ls(44), 10377, ss=1.0, mv='in', label='STILL SOLD IN THE U.S.', label_at='still')
    photo(w(44, 'they'), 'candy_cigarettes_04', bg='pixel', note='now: "candy sticks"', note_at='sticks', note_xy=(W * 0.5, H * 0.86, -4), rot=1.5)
    vcard(ls(45), pre('EatforHe1954'), mmss('1:44'), grade='bw', label='DECADES OF WORRY', label_at='decades', cap=True)
    teaser(ls(46), sil=F('poprocks'))

    # ------------------------------------------------------------ #3 POP ROCKS
    item(ls(47), 3, 'POP', 'ROCKS', '1975')
    photo(w(48, 'crystals'), 'pop_rocks_00', bg='blur', label='HARD CANDY CRYSTALS', label_at='crystals')
    toon(w(48, 'pressurized'), 'pop', mode='crystal', burst_at=1.2)
    vid(ls(49), 10372, ss=1.0, mv='in', label='CRACKLE · POP · FIZZ', label_at='crackle')
    toon(ls(50), 'pop', mode='crystal', burst_at=1.0)
    vid(w(50, 'when'), 5091, ss=1.0, mv='in', label='SPIT MELTS THE CANDY', label_at='melts')
    big(w(50, 'those'), [('BUBBLES BURST.', WHITE, 120, 'burst'), ("THAT'S THE", WHITE, 100, 'that'), ('POP!', YEL, 300, 'pop')], bg='dark')
    vid(ls(51), 4719, ss=1.0, mv='in', label='GENERAL FOODS CHEMIST', label_at='general')
    sh(w(51, 'process'), 'timeline', title='POP ROCKS', events=[('1950s', 'INVENTED', '1950s'), ('1975', 'IN STORES', '1975')])
    photo(w(51, 'finally'), 'pop_rocks_05', bg='blur', label='FINALLY IN STORES', label_at='stores', rot=1.5)
    vid(ls(52), 1226, ss=1.0, mv='in', label='KIDS LOVED IT', label_at='loved', crop=(0, 0.06, 1, 0.32))
    big(w(52, 'rumor', off=-0.45), [('THEN, THE', WHITE, 120), ('RUMOR', RED, 280, 'rumor')], bg='dark')
    toon(ls(53), 'pop', mode='myth', b_at='soda', c_at='stomach')
    vid(w(53, 'stomach'), 5090, ss=2.0, mv='in', grade='red', label='STOMACH EXPLODES?!', label_at='explode')
    big(ls(54), [('AND IT GOT', WHITE, 130), ('WORSE.', RED, 270, 'worse')], bg='maroon')
    vid(ls(55), 4569, ss=1.0, mv='in', grade='vintage', label='A REAL KID?', label_at='real')
    big(w(55, 'little'), [('"LITTLE MIKEY"', YEL, 200, 'mikey'), ('FROM THE LIFE CEREAL ADS', WHITE, 80, 'life')], bg='navy')
    big(ls(56), [('MIKEY WAS', WHITE, 120), ('FINE.', GREEN, 290, 'fine'), ('ALIVE AND WELL', WHITE, 100, 'alive')], bg='dark')
    vid(ls(57), 48264, ss=1.0, mv='in', grade='vintage', label='SCHOOLYARDS ALL OVER AMERICA', label_at='schoolyards')
    vid(ls(58), 41203, ss=1.0, mv='in', grade='warm', label='GENERAL FOODS FIGHTS BACK', label_at='fight')
    vid(ls(59), 31137, ss=1.0, mv='in', label='1979', label_at='1979')
    lst(w(59, 'school', off=-0.3), 'GENERAL FOODS · 1979', [('LETTERS TO PRINCIPALS', 'principals'), ('OPEN LETTER TO PARENTS', 'open'), ('NEWSPAPER ADS', 'ads')], size=72)
    vid(w(59, 'major'), 41192, ss=1.0, mv='in', label='MAJOR NEWSPAPERS', label_at='major')
    cut(ls(60), 'poprocks', h=640, label='THE TRUTH: LESS GAS THAN...', label_at='less', label_xy=(W / 2, 140))
    vid(w(60, 'half', off=-0.3), 50520, ss=0.5, mv='in', label='½ A CAN OF SODA', label_at='half')
    toon(ls(61), 'pop', mode='myth', b_at=0.0, c_at=0.0, x_at='fine')
    big(ls(62), [('THE DAMAGE', WHITE, 130), ('WAS DONE.', RED, 230, 'done'), ('EARLY 1980s', YEL, 120, 'early')], bg='maroon')
    cut(w(62, 'general'), 'poprocks', h=620, stamp='PULLED', stamp_at='pulled', stamp_xy=(W / 2 + 320, H / 2 + 40), stamp_size=140)
    vid(ls(63), 10374, ss=1.0, mv='in', label='BACK ON SHELVES · NEW OWNER', label_at='back')
    big(ls(64), [('ONE OF THE MOST FAMOUS', WHITE, 90, 'famous'), ('CANDY MYTHS', YEL, 230, 'myths'), ('OF ALL TIME', WHITE, 110, 'all')], bg='navy')
    big(ls(65), [('NEARLY KILLED', WHITE, 130, 'killed'), ('BY A RUMOR', RED, 220, 'rumor')], bg=('blur', F('pop_rocks_00')))
    teaser(ls(66))
    big(w(66, 'even'), [('EVEN THOUGH', WHITE, 110), ('IT WAS "SAFE"', GREEN, 150, 'safe')], bg='dark')

    # ------------------------------------------------------------ #4 NESTLE MAGIC
    item(ls(67), 4, 'NESTLÉ', 'MAGIC', 'MID-1990s')
    vid(w(68, 'hollow', off=-0.3), 42893, ss=2.0, mv='in', grade='warm', label='A HOLLOW CHOCOLATE BALL', label_at='hollow')
    toon(w(68, 'inside'), 'egg', mode='open', l1='HOLLOW CHOCOLATE', l2='PLASTIC CAPSULE', l3='A DISNEY FIGURE', open_at=0.2, toy_at='disney')
    vid(ls(69), 4569, ss=5.0, mv='r', label='MICKEY · MINNIE · MORE', label_at='mickey')
    mp(ls(70), kind='us', hl=['USA'], hl_at='american', title='MID-1990s · U.S. STORES')
    cut(w(70, 'basically'), 'egg.png', h=640, label="AMERICA'S ANSWER TO KINDER", label_at='answer', label_xy=(W / 2, 140))
    big(ls(71), [('REMEMBER', WHITE, 130), ('1938?', YEL, 270, '1938')], bg='navy')
    toon(w(71, 'critics'), 'egg', mode='law', b_at=0.2, stamp='EXACTLY THIS', stamp_at='stop')
    vid(ls(72), 41187, ss=1.0, mv='in', label='COMPLAINTS', label_at='complaining')
    big(ls(73), [('A TOY. INSIDE CANDY.', WHITE, 110, 'toy'), ('SOLD TO KIDS.', YEL, 160, 'sold')], bg='dark')
    vid(w(73, 'what'), 4536, ss=1.0, mv='in', label='WHAT IF A CHILD CHOKED?', label_at='choked')
    big(ls(74), [('1997', YEL, 250, '1997'), ('CONSUMER PRODUCT', WHITE, 90, 'consumer'), ('SAFETY COMMISSION', WHITE, 90, 'safety')], bg='navy')
    vid(w(74, 'tested', off=-0.3), 4733, ss=2.0, mv='in', label='THE TOYS GET TESTED', label_at='tested')
    case(ls(75), 'CPSC VERDICT · 1997', [('FEDERAL SAFETY RULES', 'NOT BROKEN', 'break')])
    big(w(75, 'based', off=-0.2), [('SIZE + SHAPE:', WHITE, 120, 'size'), ('NOT A CHOKING HAZARD', GREEN, 130, 'choking')], bg='dark',
        stamp='CLEARED', stamp_at='hazard', stamp_color=GREEN, stamp_xy=(W / 2 + 380, H / 2 + 230), stamp_size=110)
    big(ls(76), [("BUT IT DIDN'T", WHITE, 120), ('MATTER.', RED, 260, 'matter')], bg='maroon')
    vid(ls(77), 10377, ss=4.0, mv='in', stamp='PULLED', stamp_at='pulled', stamp_size=150, stamp_xy=(W / 2, H / 2 - 40))
    big(ls(78), [('2000', YEL, 240, '2000'), ('"THE WONDER BALL"', WHITE, 130, 'wonder')], bg='navy')
    vid(ls(79), 10383, ss=1.0, mv='in', label='NO TOY. JUST MORE CANDY.', label_at='no')
    vid(ls(80), 4502, ss=1.0, mv='in', grade='cold', label='RUMOR: A CHILD CHOKED', label_at='rumor')
    big(ls(81), [('NEVER', WHITE, 140), ('CONFIRMED.', YEL, 220, 'confirmed')], bg='dark')
    big(ls(82), [('PULLED', RED, 230, 'pulled'), ('AFTER BEING CLEARED', GREEN, 110, 'cleared')], bg='dark')
    teaser(ls(83), sil=F('gpk'))

    # ------------------------------------------------------------ #5 GARBAGE PAIL KIDS
    item(ls(84), 5, 'GARBAGE PAIL', 'KIDS', '1985')
    photo(w(85, 'card'), 'garbage_pail_kids_03', bg='blur', top='1985', top_at='1985', label='TOPPS', label_at='topps')
    cut(w(85, 'stickers'), 'gpk.png', h=700, label='STICKERS + BUBBLE GUM', label_at='gum', label_xy=(W / 2, 140))
    photo(ls(86), 'garbage_pail_kids_00', bg='pixel', stamp='DISGUSTING', stamp_at='disgusting', stamp_size=120, rot=-1.4)
    photo(ls(87), 'garbage_pail_kids_02', bg='blur', label='CUTE, CHUBBY KIDS', label_at='cute')
    big(w(87, 'vomiting'), [('VOMITING.', YEL, 170, 'vomiting'), ('MELTING.', WHITE, 170, 'melting'), ('EXPLODING.', RED, 170, 'exploding')], bg=('blur', F('garbage_pail_kids_02')))
    photo(ls(88), 'garbage_pail_kids_04', bg='blur', label='ADAM BOMB · NASTY NICK', label_at='adam', rot=1.5)
    photo(ls(89), 'garbage_pail_kids_05', bg='blur', label='EVERY PACK: A SURPRISE', label_at='surprise', rot=1.4)
    vid(w(89, 'kids'), 42196, ss=4.0, mv='in', label='TRADED LIKE CRAZY', label_at='traded')
    big(ls(90), [('A PARODY', YEL, 230, 'parody'), ('OF THE BIGGEST TOY CRAZE', WHITE, 90, 'biggest')], bg='dark')
    photo(w(90, 'cabbage', off=-0.3), 'cabbage_patch_kids_d_00', bg='blur', label='CABBAGE PATCH KIDS', label_at='cabbage')
    big(ls(91), [('ONE OF THE ARTISTS', WHITE, 100), ('ART SPIEGELMAN', YEL, 180, 'art')], bg='dark')
    big(w(91, 'later'), [('LATER WON A', WHITE, 110, 'later'), ('PULITZER PRIZE', YEL, 180, 'pulitzer'), ('FOR "MAUS"', WHITE, 130, 'maus')], bg='navy')
    vid(ls(92), 42179, ss=1.0, mv='in', label='KIDS LOVED THEM', label_at='loved')
    big(w(92, 'parents'), [('PARENTS + TEACHERS:', WHITE, 100, 'parents'), ('NO.', RED, 320, 'not')], bg='maroon')
    vid(ls(93), 101323, ss=2.0, mv='in', stamp='BANNED', stamp_at='banned', stamp_size=150, stamp_xy=(W / 2, H / 2 - 40), label='CLASSROOMS + PLAYGROUNDS', label_at='classrooms')
    photo(ls(94), 'cabbage_patch_kids_d_02', bg='blur', stamp='SUED', stamp_at='sued', stamp_size=150, rot=1.4)
    case(ls(95), 'THE LAWSUIT', [('TOPPS', 'SETTLED · 1987', 'settled'), ('THE DESIGNS', 'CHANGED', 'changed')], stamp='SETTLED', stamp_at='changed+0.4')
    photo(w(95, 'characters'), 'garbage_pail_kids_06', bg='pixel', note='less like\ncabbage patch', note_at='less', note_xy=(W * 0.78, H * 0.22, -6), rot=-1.4)
    photo(ls(96), 'garbage_pail_kids_07', bg='blur', label='1987: THEIR OWN MOVIE', label_at='movie', rot=-1.4)
    big(ls(97), [('ONE OF THE', WHITE, 110), ('WORST MOVIES', RED, 200, 'worst'), ('EVER MADE', WHITE, 130, 'ever')], bg='dark')
    big(ls(98), [("BUT HERE'S THE", WHITE, 110), ('TWIST', YEL, 300, 'twist')], bg='navy')
    photo(ls(99), 'garbage_pail_kids_01', bg='blur', label='ORIGINAL 1985 STICKERS', label_at='original', rot=1.4)
    cut(w(99, 'now'), 'gpk.png', h=680, label="NOW: COLLECTOR'S ITEMS", label_at='collector', label_xy=(W / 2, 140))
    big(w(99, 'rare'), [('RARE ONES:', WHITE, 110, 'rare'), ('THOUSANDS', YEL, 220, 'thousands'), ('OF DOLLARS', WHITE, 130, 'dollars')], bg=('blur', F('garbage_pail_kids_01')))
    photo(ls(100), 'garbage_pail_kids_02', bg='pixel', note='gross?', note_at='gross', note_xy=(W * 0.78, H * 0.2, -8), rot=-1.6, zoomto=(0.5, 0.45, 1.4, 0.1))
    teaser(ls(101))

    # ------------------------------------------------------------ #6 JELLY CUPS
    item(ls(102), 6, 'MINI FRUIT', 'JELLY CUPS', '2001')
    vid(w(103, 'plastic', off=-0.3), 40329, ss=1.0, mv='in', label='LITTLE PLASTIC JELLY CUPS', label_at='plastic')
    vid(w(103, 'often'), 40816, ss=1.0, mv='in', label='OFTEN WITH FRUIT INSIDE', label_at='fruit')
    vid(w(103, 'sold'), 40815, ss=1.0, mv='in', label='BIG COLORFUL BAGS', label_at='colorful')
    vid(ls(104), 40329, ss=6.0, mv='in', label='PEEL. SQUEEZE.', label_at='squeeze')
    big(ls(105), [('FOR A SMALL CHILD:', WHITE, 100, 'small'), ('ONE SLURP', YEL, 230, 'slurp')], bg='dark')
    big(ls(106), [('THE', WHITE, 120), ('PROBLEM.', RED, 260, 'problem')], bg='maroon')
    vid(ls(107), 40816, ss=6.0, mv='in', label='MANY OF THESE JELLIES...', label_at='many')
    big(w(107, 'konjac', off=-0.2), [('KONJAC', YEL, 280, 'konjac'), ('A PLANT-BASED GELLING AGENT', WHITE, 72, 'plant')], bg='navy')
    toon(ls(108), 'jelly', mode='compare', b_at='konjac')
    big(w(108, 'stays', off=-0.3), [('FIRM.', YEL, 220, 'firm'), ('SLIPPERY.', RED, 220, 'slippery')], bg='dark')
    vid(ls(109), 40329, ss=9.0, mv='in', label='ONE SQUEEZE', label_at='squeezes')
    toon(w(109, 'whole', off=-0.3), 'jelly', mode='throat', shoot_at='shoot', block_at=99)
    toon(ls(110), 'jelly', mode='throat', shoot_at=0.0, block_at='block')
    vid(ls(111), 4538, ss=1.0, mv='in', grade='cold', label='HARD TO GET OUT', label_at='hard')
    vid(ls(112), 4554, ss=1.0, mv='in', grade='desat', label='CHOKING DEATHS', label_at='choking')
    vid(w(112, 'in'), 41764, ss=1.0, mv='in', grade='cold', label='CHILDREN + ELDERLY', label_at='children')
    big(ls(113), [('2001', YEL, 260, '2001'), ('THE FDA', WHITE, 160, 'fda')], bg='navy')
    big(w(113, 'about'), [('WARNING:', WHITE, 120), ('KONJAC CANDY', YEL, 210, 'konjac')], bg='dark')
    mp(w(113, 'started'), kind='us', hl=['USA'], hl_at=0.2, title='STOPPED AT THE BORDER')
    mp(ls(114), kind=(110, 156, -45, -9), hl=['AUS'], hl_at='australia', title='AUSTRALIA')
    big(w(114, 'permanently'), [('PERMANENTLY', WHITE, 140, 'permanently'), ('BANNED', RED, 270, 'banned')], bg='maroon')
    vid(ls(115), 31155, ss=4.0, mv='in', label='STILL SLIPPING THROUGH', label_at='slipping')
    big(ls(116), [('2020', YEL, 240, '2020'), ('ONE BRAND RECALLED', WHITE, 110, 'recalled')], bg='navy')
    stat(w(116, 'from'), [('~25', 'COUNTRIES', RED, '25')], size=260, xshift=40, title='RECALLED FROM ABOUT')
    vid(w(116, 'over'), 4536, ss=5.0, mv='in', grade='cold', label='SAME CHOKING RISK', label_at='choking')
    big(ls(117), [('EVEN TODAY:', WHITE, 110, 'today'), ('NEW RECALLS', RED, 220, 'recalling')], bg='dark')
    vid(ls(118), 40329, ss=12.0, mv='in', label='LOOKED HARMLESS', label_at='harmless')
    teaser(ls(119))
    cut(w(119, 'even', off=-0.3), 'drum', h=620, label='IN A TOXIC WASTE BARREL', label_at='toxic', label_xy=(W / 2, 140))

    # ------------------------------------------------------------ #7 TOXIC WASTE
    item(ls(120), 7, 'TOXIC', 'WASTE', '2011')
    photo(w(121, 'sour', off=-0.3), 'toxic_waste_candy_03', bg='blur', label='SUPER SOUR CANDY', label_at='sour')
    cut(w(121, 'hazard', off=-0.4), 'drum', h=620, label='A HAZARD SYMBOL', label_at='hazard', label_xy=(W / 2, 140))
    big(ls(122), [("SO SOUR IT'S", WHITE, 120, 'sour'), ('"DANGEROUS"', RED, 220, 'dangerous')], bg='dark')
    photo(ls(123), 'toxic_waste_candy_00', bg='pixel', top='2011', top_at='2011', label='ONE OF THESE CANDIES...', label_at='candies', rot=1.4)
    vid(w(123, 'hiding', off=-0.3), 4733, ss=6.0, mv='in', label='HIDING A REAL PROBLEM', label_at='real')
    big(ls(124), [('LEAD.', RED, 300, 0.0), ("CAN'T SEE IT.", WHITE, 80, 'see'), ("CAN'T SMELL IT.", WHITE, 80, 'smell'), ("CAN'T TASTE IT.", YEL, 80, 'taste')], bg='maroon')
    mp(ls(126), kind='us', states=['California'], hl=[], hl_at=0.4, title='JANUARY 2011 · CALIFORNIA')
    vid(w(126, 'tested'), 4767, ss=4.0, mv='in', label='"NUCLEAR SLUDGE" CHEW BARS', label_at='nuclear')
    big(ls(127), [('MORE THAN', WHITE, 110), ('2×', RED, 320, 'twice'), ('THE LEAD LIMIT', WHITE, 110, 'lead')], bg='dark')
    sh(w(127, 'recommends', off=-0.4), 'bars', title='LEAD IN CANDY (PARTS PER MILLION)', x0=700, vmax=0.3, unit='PPM',
       bars=[('FDA RECOMMENDED MAX', 0.1, GREEN, 0.05), ('NUCLEAR SLUDGE BARS', 0.24, RED, 0.5)])
    mp(ls(128), kind=PAK, hl=['PAK'], hl_at='pakistan', title='MADE IN PAKISTAN')
    cut(w(128, 'every'), 'drum', h=620, label='EVERY FLAVOR · SINCE 2007', label_at='every', label_xy=(W / 2, 140), stamp='RECALLED', stamp_at='recalled', stamp_xy=(W / 2 + 320, H / 2 + 40), stamp_size=130)
    big(ls(129), [('2 MONTHS LATER', YEL, 170, 'two'), ('ANOTHER ONE', WHITE, 130, 'another')], bg='navy')
    vid(w(129, 'short'), 42587, ss=1.0, mv='in', label='SHORT CIRCUITS GUM · LEAD', label_at='short', stamp='PULLED', stamp_at='lead', stamp_size=120, stamp_xy=(W / 2 + 300, H / 2))
    big(ls(130), [('NO ILLNESSES', GREEN, 170, 'illnesses'), ('REPORTED', WHITE, 120, 'reported')], bg='dark')
    vid(w(130, 'but'), 4569, ss=8.0, mv='in', label='LEAD + KIDS = DANGER', label_at='kids')
    big(ls(131), [('NO KNOWN', WHITE, 120, 'no'), ('SAFE LEVEL', RED, 230, 'safe')], bg='navy')
    vid(w(131, 'it'), 4710, ss=4.0, mv='in', grade='desat', label='BRAIN HARM · LOWER IQ', label_at='brain')
    vcard(ls(132), pre('PartyMag1938'), 48.0, grade='bw', label='A LONG HISTORY', label_at='history', cap=True)
    big(ls(133), [('2004', YEL, 240, '2004'), ('THE ORANGE COUNTY REGISTER', WHITE, 80, 'orange')], bg='navy')
    photo(w(133, 'found'), 'mexican_candy_01', bg='blur', stamp='HIGH LEAD', stamp_at='lead', stamp_size=110, label='IMPORTED MEXICAN CANDIES', label_at='imported')
    photo(ls(134), 'mexican_candy_03', bg='pixel', note='chili + tamarind', note_at='chili', note_xy=(W * 0.5, H * 0.86, -4), rot=1.4)
    big(ls(135), [('2006', YEL, 250, 'two'), ('FDA GUIDANCE', WHITE, 130, 'fda')], bg='navy')
    stat(w(135, 'no'), [('0.1 PPM', 'MAX LEAD\nIN CANDY', YEL, '0.1')], size=220, xshift=180, countup=False)
    vid(w(135, 'likely'), 10381, ss=1.0, mv='in', label='CANDY FOR SMALL CHILDREN', label_at='small')
    cut(ls(136), 'drum', h=640, label='THE JOKE: TOXIC WASTE', label_at='toxic', label_xy=(W / 2, 140))
    big(ls(137), [('THE PROBLEM:', WHITE, 110, 'problem'), ('ACTUALLY TOXIC', RED, 200, 'actually')], bg='maroon')
    teaser(ls(138))

    # ------------------------------------------------------------ #8 BUBBLE YUM
    item(ls(139), 8, 'BUBBLE', 'YUM', '1975')
    photo(w(140, 'life'), 'life_savers_02', bg='blur', top='1975', top_at='1975', label='FROM LIFE SAVERS', label_at='life', rot=1.4)
    vid(w(140, 'first'), 10372, ss=4.0, mv='in', label='THE FIRST SOFT BUBBLE GUM', label_at='soft')
    big(w(140, 'no'), [('NO MORE', WHITE, 110), ('ROCK-HARD', YEL, 210, 'rock'), ('BRICKS', WHITE, 150, 'brick')], bg='dark')
    vid(ls(141), 1226, ss=4.0, mv='in', label='A MASSIVE HIT', label_at='massive', crop=(0, 0.06, 1, 0.32))
    mp(ls(142), kind=NYV, pins=[(-74.0, 40.71, 'NEW YORK', 0.5)], states=['New York'], hl=[], hl_at=0.2, title='AROUND 1977')
    photo(w(142, 'started'), 'bubble_yum_00', bg='blur', label='KIDS STARTED WHISPERING', label_at='whispering')
    big(ls(143), [('WHY IS IT', WHITE, 130), ('SO SOFT?', YEL, 240, 'soft')], bg='navy')
    vid(ls(144), 1477, ss=1.0, mv='in', grade='red', label='SPIDER EGGS', label_at='spider')
    vid(ls(145), 42587, ss=3.0, mv='in', label='KIDS DARED EACH OTHER', label_at='dared', crop=(0, 0.14, 1, 0.32))
    vid(w(145, 'some'), 1488, ss=2.0, mv='in', label='SOME REFUSED TO TOUCH IT', label_at='refused')
    big(ls(146), [('SOME SAID:', WHITE, 110), ('CANCER', RED, 260, 'cancer'), ('TOO', WHITE, 120, 'too')], bg='maroon')
    photo(ls(147), 'bubble_yum_01', bg='blur', label='NOBODY KNOWS WHERE IT STARTED', label_at='nobody')
    vid(w(147, 'but'), 1482, ss=3.0, mv='in', label='IT SPREAD FAST', label_at='spread')
    big(ls(148), [('NEW YORK SALES', WHITE, 120, 'sales'), ('DROPPED', RED, 250, 'drop')], bg='dark')
    big(ls(149), [('SO LIFE SAVERS', WHITE, 120), ('WENT BIG', YEL, 240, 'big')], bg='navy')
    vid(ls(150), 41192, ss=3.0, mv='in', label='FULL-PAGE ADS', label_at='full')
    stat(w(150, 'about'), [('~30', 'NEWSPAPERS', YEL, '30')], size=260, xshift=40)
    vid(w(150, 'including'), 41203, ss=6.0, mv='in', label='INCLUDING THE NEW YORK TIMES', label_at='new')
    sh(ls(151), 'quote', text='Someone is telling your kids very bad lies about a very good product.', who='LIFE SAVERS AD (1977)', at=0.3, hl=['lies', 'good'], size=70)
    vid(ls(152), 31137, ss=4.0, mv='in', label='PARENT GROUPS + PRINCIPALS', label_at='parent')
    vcard(w(152, 'stop', off=-0.4), pre('EatforHe1954'), mmss('7:44'), grade='bw', label='STOP IT IN THE CLASSROOM', label_at='classrooms', cap=True)
    big(ls(153), [('IT WORKED.', GREEN, 210, 'worked'), ('MOSTLY.', WHITE, 150, 'mostly')], bg='dark')
    vid(w(153, 'bubble'), 10372, ss=7.0, mv='in', label='STILL SOLD TODAY', label_at='still')
    photo(ls(154), 'bubble_yum_00', bg='pixel', label='GREW UP IN THE 70s?', label_at='70s', rot=-1.4, zoomto=(0.5, 0.45, 1.3, 0.1))
    vid(w(154, 'spider'), 1482, ss=8.0, mv='in', grade='red')
    big(ls(155), [('NEVER', RED, 260, 'never'), ('ANY SPIDERS', WHITE, 150, 'spiders')], bg='dark')
    teaser(ls(156), sil=F('bears.png'))
    vid(w(156, 'internet', off=-0.4), 41201, ss=8.0, mv='in', label='THE INTERNET LOVED IT', label_at='loved')

    # ------------------------------------------------------------ #9 HARIBO SUGAR-FREE
    item(ls(157), 9, 'SUGAR-FREE', 'GUMMY BEARS', '2014')
    photo(ls(158), 'haribo_07', bg='blur', label='HARIBO · GERMANY', label_at='german')
    big(w(158, 'invented'), [('INVENTED THE GUMMY BEAR', WHITE, 90, 'invented'), ('1922', YEL, 260, '1922')], bg='navy')
    vid(ls(159), 40794, ss=1.0, mv='in', label='A SUGAR-FREE VERSION', label_at='sugar')
    big(w(159, 'all'), [('ALL THE FUN.', YEL, 160, 'all'), ('NONE OF THE SUGAR.', WHITE, 110, 'none')], bg='dark')
    photo(ls(160), 'haribo_05', bg='blur', label='LOOKED JUST LIKE THE REGULAR BAG', label_at='just')
    photo(w(160, 'same'), 'gummy_bears_01', bg='blur', note='same cute bears', note_at='cute', note_xy=(W * 0.5, H * 0.86, -4))
    vid(ls(161), 40812, ss=1.0, mv='in', label='TO REPLACE THE SUGAR...', label_at='replace')
    big(w(161, 'sweetener', off=-0.3), [('A SWEETENER:', WHITE, 110), ('MALTITOL', YEL, 250, 'maltitol')], bg='dark')
    cut(ls(162), 'bears.png', h=560, label='A SUGAR ALCOHOL', label_at='sugar', label_xy=(W / 2, 140), note='not fully\nabsorbed', note_at='absorb', note_xy=(W * 0.8, H * 0.3, -8))
    toon(ls(163), 'gut', water_at='water', ferment_at='ferment')
    photo(ls(164), 'gummy_bears_05', bg='blur', label='SMALL AMOUNTS: FINE', label_at='small')
    photo(w(164, 'eat'), 'gummy_bears_06', bg='pixel', label='A WHOLE BAG?', label_at='whole', rot=1.4)
    big(ls(165), [('CRAMPS.', WHITE, 150, 'cramps'), ('BLOATING.', WHITE, 150, 'bloating'), ('URGENT.', RED, 220, 'urgent')], bg='maroon')
    vid(ls(166), 42133, ss=1.0, mv='in', label='2014 · THE AMAZON REVIEWS', label_at='reviews')
    big(ls(167), [('HUNDREDS', YEL, 230, 'hundreds'), ('OF HORROR STORIES', WHITE, 120, 'horror')], bg='dark')
    vid(ls(168), 41201, ss=1.0, mv='in', label='IT WENT VIRAL', label_at='viral')
    vid(w(168, 'news'), 41190, ss=1.0, mv='in', label='NEWS SITES WROTE ABOUT IT', label_at='news')
    vid(w(168, 'people'), 42123, ss=1.0, mv='in', label='BOUGHT JUST TO READ THE REVIEWS', label_at='read')
    photo(ls(169), 'haribo_04', bg='blur', label='THE LISTING CARRIED A WARNING', label_at='warning')
    big(w(170, 'may', off=-0.2), [('MAY CAUSE', WHITE, 110), ('STOMACH DISCOMFORT', YEL, 140, 'stomach'), ('LAXATIVE EFFECT', RED, 160, 'laxative')], bg='dark')
    cut(ls(171), 'bears.png', h=560, stamp='NEVER BANNED', stamp_at='banned', stamp_xy=(W / 2 + 300, H / 2 + 40), stamp_size=110, stamp_color=INK)
    big(w(171, 'dose', off=-0.45), [('THE DOSE', YEL, 230, 'dose'), ('WAS THE PROBLEM', WHITE, 120, 'problem')], bg='navy')
    vid(ls(172), 40816, ss=1.0, mv='in', label='MOSTLY FUNNY', label_at='funny')
    teaser(ls(173))

    # ------------------------------------------------------------ #10 E-LIQUIDS
    item(ls(174), 10, 'CANDY-LOOKING', 'E-LIQUIDS', '2010s')
    photo(w(174, 'liquid'), 'e_liquid_bottles_00', bg='blur', label='LIQUID NICOTINE FOR VAPES', label_at='nicotine')
    photo(ls(175), 'vape_juice_03', bg='pixel', label='WHAT SOME LOOKED LIKE', label_at='looked', rot=1.4)
    toon(ls(176), 'lookalike', kind='bottle', a=('JUICE', 'APPLE'), col='#3BAA3B', q='WHICH ONE IS JUICE?', ra='JUICE', rb='NICOTINE', reveal_at='lollipops', stamp='NICOTINE')
    photo(w(176, 'sour'), 'warheads_candy_03', bg='blur', label='EVEN FAMOUS SOUR CANDY', label_at='sour')
    big(ls(177), [('COTTON CANDY.', YEL, 150, 'cotton'), ('GUMMY BEAR.', WHITE, 150, 'gummy'), ('BUBBLE GUM.', RED, 150, 'bubble')], bg='dark')
    big(ls(178), [('ONE WAS CALLED', WHITE, 100), ('"SOUR SMURF SAUCE"', YEL, 170, 'sour')], bg='navy')
    photo(w(178, 'looked'), 'warheads_candy_02', bg='blur', label='LOOKED LIKE WARHEADS', label_at='warheads')
    photo(ls(179), 'e_liquid_bottles_02', bg='blur', stamp='CONCENTRATED NICOTINE', stamp_at='concentrated', stamp_size=80)
    vid(ls(180), 4543, ss=0.5, mv='in', grade='cold', label='POISONOUS FOR SMALL KIDS', label_at='poisonous')
    big(w(180, 'it', 0), [('SEIZURES.', WHITE, 150, 'seizures'), ('COMA.', WHITE, 150, 'coma'), ('HEART PROBLEMS.', RED, 150, 'heart')], bg='maroon')
    mp(ls(181), kind=NYV, states=['New York'], hl=[], hl_at='york', title='2014 · NEW YORK')
    vid(w(181, 'died'), 41764, ss=6.0, mv='in', grade='desat', label='A 1-YEAR-OLD DIED', label_at='died')
    big(ls(182), [('2012 – 2017', YEL, 210, '2012')], bg='navy')
    vid(w(182, 'u.s'), 4554, ss=6.0, mv='in', label='U.S. POISON CENTERS', label_at='poison')
    stat(w(182, '8000'), [('8,000+', 'NICOTINE\nEXPOSURES', RED, '8000')], size=220, xshift=120)
    vid(w(182, 'children'), 4536, ss=9.0, mv='in', grade='cold', label='KIDS UNDER 6', label_at='six')
    big(ls(183), [('MAY 2018', YEL, 190, 'may'), ('FDA + FTC', WHITE, 160, 'fda')], bg='navy')
    stat(w(183, 'warning'), [('13', 'COMPANIES\nWARNED', RED, '13')], size=280, xshift=40, title='WARNING LETTERS')
    big(ls(184), [('STOP MAKING NICOTINE', WHITE, 110, 'stop'), ('LOOK LIKE CANDY.', RED, 180, 'candy')], bg='dark')
    photo(ls(185), 'e_liquid_bottles_03', bg='blur', stamp='PULLED', stamp_at='pulled', stamp_size=150)
    big(ls(186), [('IT HAPPENED', WHITE, 120), ('AGAIN.', RED, 260, 'again')], bg='maroon')
    photo(w(186, '2023', off=-0.3), 'e_cigarette_00', bg='blur', top='2023', top_at='2023', label='FDA WARNS SELLERS', label_at='warned')
    lst(w(186, 'disguised', off=-0.3), 'VAPES DISGUISED AS...', [('TOYS', 'toys'), ('DRINK BOXES', 'drink'), ('EVEN PHONES', 'phones')], size=80)
    vid(ls(187), 40581, ss=1.0, mv='in', label='NOT THE ONLY DRUG', label_at='drug', crop=(0, 0.0, 1, 0.32))
    teaser(ls(188))

    # ------------------------------------------------------------ #11 COPYCAT EDIBLES
    item(ls(189), 11, 'COPYCAT', 'CANNABIS EDIBLES', '2020s')
    vid(w(189, 'same'), 10376, ss=1.0, mv='in', label='SAME COLORS · SAME FONTS', label_at='fonts')
    toon(w(189, 'names', off=-0.6), 'lookalike', kind='bag', a=('GUMMIES', 'FRUIT FLAVOR'), reveal_at='cannabis')
    mp(ls(191), kind='us', hl=['USA'], hl_at='legal', title='LEGAL IN MORE STATES')
    photo(w(191, 'some'), 'marijuana_edibles_05', bg='blur', label='COPYING FAMOUS BRANDS', label_at='copying')
    photo(ls(192), 'marijuana_edibles_07', bg='pixel', label='LIKE SKITTLES OR SOUR PATCH KIDS', label_at='skittles', rot=1.4)
    toon(w(192, 'chips'), 'lookalike', kind='bag', a=('CHIPS', 'NACHO'), col='#F07A1A', q='WHICH ONE IS A SNACK?', ra='SNACK', rb='THC EDIBLE', reveal_at='doritos')
    vid(ls(193), 4569, ss=10.0, mv='in', label='TO A KID: NO DIFFERENCE', label_at='difference')
    vid(ls(194), 40812, ss=6.0, mv='in', grade='warm', label='A BRIGHT BAG OF GUMMIES', label_at='bright')
    photo(ls(195), 'marijuana_edibles_05', bg='pixel', label='COPYCAT PACKS', label_at='copycat', rot=-1.4, zoomto=(0.5, 0.45, 1.3, 0.1))
    big(w(195, 'many'), [('MANY TIMES', RED, 210, 'many'), ('AN ADULT DOSE OF THC', WHITE, 100, 'thc')], bg='maroon')
    vid(ls(196), 41764, ss=10.0, mv='in', label='THE EMERGENCY ROOM', label_at='emergency')
    vid(w(196, 'some'), 4538, ss=5.0, mv='in', grade='cold', label='TROUBLE BREATHING', label_at='breathe')
    big(w(196, 'slip', off=-0.4), [('SOME SLIP INTO', WHITE, 110), ('A COMA', RED, 260, 'coma')], bg='dark')
    big(ls(197), [('MORE', YEL, 220, 'more'), ('AND MORE', WHITE, 160, 'and', )], bg='navy')
    head(ls(198), 'PEDIATRICS', 'JANUARY 2023', 'Pediatric Edible Cannabis Exposures and Acute Toxicity: 2017–2021', size=64, head_color='#1F3A6B', credit='Source: Pediatrics (2023)')
    big(w(198, 'children'), [('CHILDREN', WHITE, 140), ('6 AND UNDER', YEL, 220, 'six')], bg='dark')
    vid(ls(199), 4554, ss=10.0, mv='in', label='2017', label_at='2017')
    stat(w(199, '207', off=-0.3), [('207', 'EDIBLE EXPOSURES\nIN 2017', YEL, '207')], size=250, xshift=60)
    stat(ls(200), [('207', '2017', '#8A8A8A', 0.0), ('3,054', '2021', RED, '3054')], size=200, xshift=120, title='REPORTED EDIBLE EXPOSURES')
    big(ls(201), [('AN INCREASE OF', WHITE, 100), ('+1,300%', RED, 290, '1300')], bg='maroon')
    big(ls(202), [('CANDY COMPANIES', WHITE, 120), ('SUED', RED, 280, 'sued')], bg='dark')
    mp(w(202, 'states'), kind='us', hl=['USA'], hl_at='banning', title='STATES BAN KID-APPEALING PACKS')
    vid(ls(203), 42133, ss=5.0, mv='in', label='SOLD OUTSIDE LICENSED STORES', label_at='outside')
    photo(w(203, 'so'), 'marijuana_edibles_07', bg='blur', stamp='STILL OUT THERE', stamp_at='still', stamp_size=100)
    sh(ls(204), 'photos', items=[dict(img=F('e_liquid_bottles_00'), label='NICOTINE', label_at='nicotine', at=0.0), dict(img=F('marijuana_edibles_05'), label='WEED', label_at='weed', at='weed-0.4')],
       bg='gridglow', maxh=520, title='DRESSED AS CANDY', credit=CR(F('marijuana_edibles_05')))
    teaser(ls(205))
    big(w(205, 'real'), [('A REAL CANDY.', WHITE, 150, 'real'), ('A REAL WEAPON.', RED, 170, 'weapon')], bg='dark')

    # ------------------------------------------------------------ #12 THE CANDY MAN
    item(ls(206), 12, 'THE', 'CANDY MAN', '1974')
    mp(w(206, 'deer', off=-0.3), kind=TXV, states=['Texas'], hl=[], hl_at=0.1, pins=[(-95.12, 29.70, 'DEER PARK', 0.3)], title='HALLOWEEN 1974')
    vid(ls(207), 100588, ss=6.0, mv='in', grade='cold', label="TIMOTHY O'BRYAN, 8", label_at='timothy')
    photo(w(207, 'with'), 'trick_or_treat_02', bg='blur', label='WITH HIS SISTER + FATHER', label_at='sister')
    vid(ls(208), 33894, ss=1.0, mv='in', label='A "SPECIAL TREAT"', label_at='special')
    toon(w(208, 'giant'), 'straw', cy_at=99, staple_at=99, l1='GIANT 21-INCH PIXY STIX')
    photo(w(208, 'long'), 'pixy_stix_04', bg='blur', label='PAPER STRAWS OF SWEET POWDER', label_at='powder')
    vid(ls(209), 100565, ss=2.0, mv='in', label='"FROM A HOUSE NEARBY"', label_at='house')
    photo(ls(210), 'halloween_candy_04', bg='blur', label='ONE TREAT BEFORE BED', label_at='one')
    photo(w(210, 'he'), 'pixy_stix_04', bg='pixel', label='HE PICKED THE PIXY STIX', label_at='pixy', rot=1.4, zoomto=(0.5, 0.45, 1.5, 0.1))
    big(ls(211), [('IT TASTED', WHITE, 140, 'tasted'), ('BITTER.', RED, 270, 'bitter')], bg='dark')
    vid(w(211, 'within'), 41764, ss=3.0, mv='in', grade='desat', label='WITHIN MINUTES', label_at='minutes')
    vid(ls(212), 33889, ss=2.0, mv='in', grade='cold', crop=(0, 0.52, 1, 0.32))
    toon(ls(213), 'straw', cy_at='cyanide', staple_at=99, l1='THE POWDER')
    big(w(213, 'enough'), [('ENOUGH TO KILL', WHITE, 120, 'enough'), ('2 ADULTS', RED, 250, 'two')], bg='maroon')
    vid(ls(214), 33884, ss=2.0, mv='in', label="EVERY PARENT'S NIGHTMARE", label_at='nightmare')
    vid(w(214, 'stranger', off=-0.3), 100565, ss=9.0, mv='in', grade='red', label='A STRANGER?', label_at='stranger')
    vid(ls(215), 4736, ss=1.0, mv='in', label='THERE WAS NO STRANGER', label_at='no')
    vid(ls(216), 32778, ss=1.0, mv='in', label="ASKING WHERE TO BUY CYANIDE", label_at='cyanide')
    case(ls(217), 'THE CANDY MAN', [('SUSPECT', "RONALD CLARK O'BRYAN", 'ronald'), ('RELATION', "THE BOY'S FATHER", 0.3), ('OPENED', '5 PIXY STIX', 'five')], stamp='FATHER', stamp_at='ronald+1.2', stamp_size=110)
    toon(w(217, 'filled', off=-0.3), 'straw', cy_at='cyanide', staple_at='stapled', l1='5 PIXY STIX')
    lst(ls(218), 'THE 5 POISONED STRAWS', [('1 → HIS SON', 'son'), ('1 → HIS DAUGHTER', 'daughter'), ('3 → OTHER KIDS', 'three')], size=76)
    big(w(218, 'luckily'), [('NONE OF THEM', WHITE, 130, 'none'), ('ATE THEIRS', GREEN, 220, 'ate')], bg='dark')
    big(ls(219), [('WHY?', RED, 360, 'why')], bg='dark')
    stat(ls(220), [('$100,000', 'IN\nDEBT', RED, '100')], size=220, xshift=160, title='DEEP IN DEBT', bg='maroon')
    case(w(220, 'and', 0), 'LIFE INSURANCE', [('POLICIES ON', 'HIS OWN CHILDREN', 0.3)], stamp='MOTIVE', stamp_at='children+0.4')
    vid(ls(221), 32771, ss=1.0, mv='in', label='1975 · THE TRIAL', label_at='1975')
    big(w(221, 'guilty', off=-0.3), [('GUILTY', RED, 270, 'guilty'), ('IN LESS THAN AN HOUR', WHITE, 100, 'less')], bg='maroon')
    big(ls(222), [('"THE CANDY MAN"', YEL, 210, 'candy'), ('THE MAN WHO KILLED HALLOWEEN', WHITE, 80, 'killed')], bg='dark')
    photo(ls(223), 'huntsville_unit_00', bg='blur', label='EXECUTED · 1984', label_at='executed')
    vid(ls(224), 33882, ss=10.0, mv='in', label='HALLOWEEN WAS NEVER THE SAME', label_at='never')
    photo(ls(225), 'halloween_candy_06', bg='blur', label='PARENTS CHECKED EVERY PIECE', label_at='checking')
    photo(w(225, 'some'), 'trick_or_treat_07', bg='pixel', label='HOSPITALS X-RAYED CANDY', label_at='x', rot=1.4)
    big(ls(226), [('ONE FATHER.', WHITE, 140, 'father'), ('ONE CANDY.', WHITE, 140, 'candy'), ('A MURDER WEAPON.', RED, 160, 'murder')], bg=('blur', F('pixy_stix_04')))

    # ------------------------------------------------------------ OUTRO
    cut(ls(227), 'egg.png', h=640, label='BANNED AT THE BORDER', label_at='banned', label_xy=(W / 2, 140))
    cut(ls(228), 'cigbox', h=600, label='TAUGHT KIDS TO SMOKE', label_at='smoke', label_xy=(W / 2, 140))
    vid(w(228, 'jelly'), 40329, ss=3.0, mv='in', label="BLOCKED A CHILD'S AIRWAY", label_at='airway')
    photo(ls(229), 'marijuana_edibles_05', bg='blur', label='CANDY → DRUG', label_at='drug')
    big(ls(230), [('REAL DANGERS.', RED, 170, 'real'), ('SCARY RUMORS.', YEL, 170, 'scary')], bg='dark')
    vid(ls(231), 33894, ss=6.0, mv='in')
    vid(ls(232), 10386, ss=5.0, mv='in', label="KIDS DON'T READ THE LABEL", label_at='read')
    big(w(232, 'grown'), [('GROWN-UPS', WHITE, 150, 'grown'), ('HAVE TO.', YEL, 220, 'have')], bg='navy')
    sh(ls(233), 'outro', sub_at='subscribe', credit='Music: Kevin MacLeod (incompetech.com), CC BY 4.0')


def build():
    plan()
    scenes.EMPH.clear(); scenes.EMPH.update(EMPH_WORDS)
    shots = sorted(SH, key=lambda s: s['start'])
    shots[0]['start'] = 0.0
    for a, b in zip(shots, shots[1:]):
        a['end'] = b['start']
    shots[-1]['end'] = T.TOTAL
    # chapter chip on footage shots
    chap = None
    for s in shots:
        if s['type'] == 'item': chap = s['n']
        if s['type'] == 'outro' or (chap and s['start'] > T.line_start(227) - 0.2): chap = None
        if s['type'] in ('vid', 'vcard') and chap: s['chap'] = chap
    return shots

if __name__ == '__main__':
    shots = build()
    bad = 0
    for s in shots:
        d = s['end'] - s['start']
        flag = ''
        if d > 4.0 and s['type'] not in ('title', 'outro'): flag = '  <<< LONG'
        if d < 0.9: flag = '  <<< SHORT'
        if flag: bad += 1
        print(f"{s['start']:7.2f} {d:5.2f} {s['type']:14s} {str(s.get('clip') or os.path.basename(str(s.get('img', ''))) or s.get('l2', '') or s.get('title', ''))[:40]}{flag}")
    print(len(shots), 'shots; avg', T.TOTAL / len(shots), 'flagged', bad)
