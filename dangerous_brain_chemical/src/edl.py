"""shot list for 'The Most Dangerous Brain Chemical Ever Discovered'"""
import json, os, re, glob
import timing as T
import scenes
from core import S, W, H, RED, YEL, WHITE, INK, GREEN, CREAM

A = f'{S}/assets'
PRE = f'{A}/pre'
BLUE = '#3B82F6'

# ------------------------------------------------------------------ asset helpers + credits
_CIDX = json.load(open(f'{A}/commons/index.json'))
_CCR = {}
for _t, _v in _CIDX.items():
    _CCR['c_' + re.sub(r'[^A-Za-z0-9]+', '_', _t[5:])[:60]] = (_v.get('artist') or '', _v.get('license') or '')

_SEARCH = ['commons', 'img', 'cut']

def F(sub):
    """find unique asset by substring"""
    hits = []
    for d in _SEARCH:
        if not os.path.isdir(f'{A}/{d}'): continue
        for f in sorted(os.listdir(f'{A}/{d}')):
            if sub in f and f.lower().endswith(('.jpg', '.jpeg', '.png')):
                hits.append(f'{A}/{d}/{f}')
    if not hits:
        if os.environ.get('EDL_LAX'): return f'{A}/img/wc_reward_art.jpg'
        raise KeyError(f'asset not found: {sub}')
    return hits[0]

def CR(path):
    b = os.path.basename(path)
    d = os.path.basename(os.path.dirname(path))
    if d == 'commons':
        art, lic = _CCR.get(b.rsplit('.', 1)[0], ('', ''))
        art = re.sub(r'<[^>]+>', '', art).strip()
        art = re.sub(r'\s+', ' ', art)
        if 'Wellcome' in art or b.startswith('c_Title_page') or 'Wellcome' in b: art = 'Wellcome Collection'
        if len(art) > 34: art = art[:34].rsplit(' ', 1)[0]
        if lic.lower() in ('public domain', 'no restrictions', 'pd'):
            return f'Image: {art + " / " if art else ""}Wikimedia Commons (public domain)'
        if lic == 'CC0':
            return f'Image: {art + " / " if art else ""}Wikimedia Commons (CC0)'
        return f'Photo: {art} / Wikimedia Commons, {lic}'
    if d == 'img':
        if '_pd' in b: return 'Image: Wellcome Collection (public domain)'
        if 'reward_art' in b: return 'Image: Wellcome Collection (CC0)'
        return 'Image: Wellcome Collection, CC BY 4.0'
    return None

PRE_CR = 'Footage: Prelinger Archives (public domain)'

def pre(name): return f'{PRE}/{name}.mp4'
MH = pre('mental_hospital')
MOT = pre('Motivati1948')
SPR = pre('social_problems_in_rats')
CMP = pre('competition_and_dominance')
SUBN = pre('SubjectN1951')
NARC = pre('Narcotic1967_2')
TT = pre('TestTube1941')
ALC = pre('Alcohola1949')

def mmss(s):
    m, x = s.split(':'); return int(m) * 60 + float(x)

# ------------------------------------------------------------------ anchors
CUT = -0.10  # cut a hair before the word lands

def ls(i, off=CUT): return T.line_start(i) + off
def w(i, key, occ=0, off=CUT):
    try:
        return T.word_time(i, key, occ) + off
    except KeyError as e:
        if os.environ.get('EDL_LAX'):
            print('BADWORD', e); return T.line_start(i) + 0.5
        raise

SH = []
def sh(t, typ, **p):
    p['start'] = t; p['type'] = typ
    SH.append(p)
    return p

# shortcuts -------------------------------------------------------------
def vid(t, clip, ss=0.0, mv='in', **k):
    if '/pre/' in str(clip): k.setdefault('credit', PRE_CR); k.setdefault('grade', 'bw')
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
def item(t, n, l1, l2, year=None): return sh(t, 'item', n=n, l1=l1, l2=l2, year=year, flash=True)
def teaser(t, sil=None, **k):
    if sil: k['sil'] = F(sil)
    return sh(t, 'teaser', **k)
def head(t, src, date, txt, **k):
    if 'img' in k and not k['img'].startswith('/'): k['img'] = F(k['img'])
    return sh(t, 'headline', src=src, date=date, text=txt, **k)
def vcard(t, clip, ss, **k):
    if '/pre/' in str(clip): k.setdefault('credit', PRE_CR); k.setdefault('grade', 'bw')
    return sh(t, 'vcard', clip=str(clip), ss=ss, **k)
def case(t, title, fields, **k):
    if 'img' in k and not k['img'].startswith('/'):
        k['img'] = F(k['img']); k.setdefault('credit', CR(k['img']))
    return sh(t, 'case', title=title, fields=fields, **k)
def quote(t, txt, who, **k): return sh(t, 'quote', text=txt, who=who, **k)
def mp(t, **k): return sh(t, 'map', **k)
def toon(t, name, **k): return sh(t, 'toon_' + name, **k)
def mol(t, m='dopamine', **k): return sh(t, 'toon_molecule', mol=m, **k)

EMPH_WORDS = '''dopamine rat rats lever button brain pill pills gamblers gambling dangerous molecule frozen statues limp nobel parkinson's
parkinsons thousands hungry food starving electrified exhausted pleasure crazy humans infamous euphoria unethical success terrifying scarier
amphetamine voices paranoid schizophrenia receptors hypothesis meaning message miracle wrong tics manic hallucinating freeze control
heroin poison destroyed permanent overnight mptp cocaine flood five percent dead hijack volume flat drug juice promise prediction chance
slot unpredictable wanting liking chase sugar starve casino savings eleven shopping hypersexuality one six euros court warnings refresh
like dopamine-driven guilt villain balance pain cookie crash anxious restless empty month evil survive controls pocket subscribe
nine 1,500 37 30 17 3,000 82,000 200,000 1954 1970 1957 1910 1975 1982 1988 1997 2005 2010 2012 2017 2000 1969 1973 1958 1995 2003 1985'''.split()

# ================================================================== THE CUT LIST
def plan():
    SH.clear()
    # ------------------------------------------------------------ COLD OPEN
    vid(0.0, SPR, ss=48.0, mv='in', label='1954', label_at='1954')
    toon(w(0, 'thousands'), 'rat', mode='lever', counter=(2000, 'PRESSES / HOUR'), count_at=0.1)
    toon(w(0, 'ignored'), 'rat', mode='food', x_at=0.3)
    vcard(ls(1), MH, 17.6, label='1970', label_at='1970', cap=True)
    toon(w(1, 'button'), 'button')
    vid(w(1, 'did'), MH, ss=mmss('10:12'), mv='in')
    vid(ls(2), 1776, ss=1.0, mv='in', label='2000s', label_at='2000s')
    vid(w(2, 'turned'), 4163, ss=3.0, mv='r', grade='warm')
    vid(w(2, 'compulsive'), 5245, ss=2.0, mv='in')
    mol(ls(3), title='ONE TINY MOLECULE', title_size=96, title_y=170, glow='#4A1A0C')
    sh(w(3, 'this'), 'toon_thumb', nopunch=True)
    sh(T.TITLE_START - 0.05, 'toon_title', nopunch=True, flash=True)

    # ------------------------------------------------------------ #1 DOPAMINE IS BORN
    vid(ls(4), 28886, ss=1.0, mv='in', grade='warm')
    vid(w(4, 'back'), 10396, ss=2.0, mv='r', grade='vintage')
    item(ls(5), 1, 'DOPAMINE', 'THE MOLECULE NOBODY WANTED', '1910')
    photo(w(5, 'wellcome'), 'wc_wprl_lab', bg='blur', top='LONDON', top_at='london', label='WELLCOME LABORATORIES', label_at=0.3, rot=-1.5)
    photo(w(5, 'george'), 'wc_barger_pd', bg='pixel', label='GEORGE BARGER', label_at='george', rot=2.0, maxh=760)
    photo(w(5, 'james'), 'wc_wprl_staff_pd', bg='blur', label='LAB STAFF, INCLUDING JAMES EWINS', label_at='james', rot=-1.2)
    mol(w(5, 'strange'), build=1.6, glow='#3A1410')
    mol(ls(6), title='DOPAMINE', title_at='dopamine', formula='C8H11NO2', formula_at='dopamine', flash=True)
    big(ls(7), [('FOR ALMOST', WHITE, 90), ('50 YEARS', YEL, 240, 'fifty'), ('NOBODY CARED', WHITE, 120, 'nobody')], bg='dark')
    vid(ls(8), 4719, ss=2.0, mv='in', label='"JUST A STEPPING STONE"', label_at='stepping')
    sh(w(8, 'something'), 'timeline', title='THE OLD IDEA', events=[('L-DOPA', 'STEP 1', 0.1), ('DOPAMINE', '"JUST A STEP"', 0.5), ('NORADRENALINE', 'THE REAL STAR', 'noradrenaline')])
    mp(ls(9), kind=(-14, 34, 46, 71), hl=['SWE'], hl_at=0.35, pins=[(13.19, 55.70, 'LUND, SWEDEN · 1957', 'swedish')], title='1957')
    photo(w(9, 'arvid'), 'Arvid_Carlsson_2011a_cropped', bg='blur', label='ARVID CARLSSON', label_at='arvid', rot=1.8, maxh=740)
    photo(w(9, 'experiment'), 'Scientist_with_laboratory_rats', bg='pixel', label='ANIMAL EXPERIMENTS', label_at=0.2, rot=-2.0)
    big(ls(10), [('A DRUG CALLED', WHITE, 90), ('RESERPINE', YEL, 220, 'reserpine')], bg='navy')
    toon(w(10, 'reserpine', off=0.85), 'synapse', mode='none', none_at=0.1, none_label='DOPAMINE: EMPTY', title='RESERPINE')
    toon(ls(11), 'figure', seq=[('frozen', 0.0)], label='FROZEN')
    toon(w(11, 'frozen'), 'dial', title='DOPAMINE', moves=[(0.5, 0.0), (0.05, 0.25)])
    vid(ls(12), MH, ss=555.4, mv='in', label='INJECTED', label_at='injected')
    mol(w(12, 'l'), m='ldopa', title='L-DOPA', title_size=110, title_at=0.0)
    mol(w(12, 'turns'), m='dopamine', title='→ DOPAMINE', title_size=110, title_at='dopamine')
    toon(ls(13), 'dial', title='DOPAMINE', moves=[(0.05, 0.0), (0.5, 'woke')])
    toon(w(13, 'they'), 'figure', seq=[('frozen', 0.0), ('awake', 0.15)])
    mp(ls(14), kind='uk', hl=['GBR'], hl_at='british', pins=[(-0.13, 51.5, 'LONDON · 1957', 'british')], title='KATHLEEN MONTAGU')
    toon(w(14, 'found'), 'brain', mode='reward', title='DOPAMINE · INSIDE THE BRAIN')
    sh(ls(15), 'list', items=[('A STEPPING STONE', 0.1, 'all'), ('A MESSENGER', 'messenger')], title='DOPAMINE WAS…', size=96)
    toon(w(15, 'one'), 'synapse', mode='normal', title='A MESSENGER')
    photo(ls(16), 'Arvid_Carlsson_2011a_cropped', bg='pixel', top='1960', top_at='1960', label='PRESENTS THE IDEA', label_at='presented', rot=-2.2, zoomto=(0.5, 0.35, 1.5, 0.0), maxh=740)
    vcard(w(16, 'meeting'), MH, 686.0, label='A MEETING IN LONDON', label_at='meeting', cap=True)
    big(w(16, 'most'), [('MOST EXPERTS', WHITE, 130), ("DIDN'T BUY IT.", RED, 200, 'buy')], bg='dark')
    vcard(ls(17), MH, 157.0, cap=True)
    photo(w(17, 'parkinson'), 'Parkinson_s_disease_1880s', bg='blur', label="PARKINSON'S DISEASE", label_at='parkinson', rot=1.5)
    toon(w(17, 'brain'), 'brain', mode='dying', pct=True, kill=0.8, title='RUNNING OUT OF DOPAMINE')
    photo(ls(18), 'Nobel_prize_medal_awarded', bg='blur', top='2000', top_at='2000', label='THE NOBEL PRIZE', label_at='nobel', rot=-1.6)
    photo(w(18, 'won'), 'Arvid_Carlsson_2011a_cropped', bg='gridglow', stamp='NOBEL PRIZE', stamp_at='nobel', stamp_size=100, rot=1.2, maxh=720)
    vid(ls(19), 4733, ss=4.0, mv='in')
    vid(w(19, 'seen'), 4767, ss=2.0, mv='in')
    big(w(19, 'take'), [('TAKE', WHITE, 140), ('CONTROL', RED, 260, 'control')], bg='dark', flash=True)
    teaser(ls(20), sil='sil_rat')

    # ------------------------------------------------------------ #2 THE PLEASURE BUTTON
    item(ls(21), 2, 'THE RAT EXPERIMENT', 'THE PLEASURE BUTTON', '1954')
    photo(w(21, 'mcgill'), 'Aug_31_2022', bg='blur', label='MCGILL UNIVERSITY · MONTREAL', label_at='mcgill', rot=-1.4)
    case(w(21, 'james'), 'McGILL, 1954', [('RESEARCHER', 'JAMES OLDS', 'james'), ('RESEARCHER', 'PETER MILNER', 'peter'), ('SUBJECTS', 'LAB RATS', 'rats')])
    vcard(w(21, 'implanting'), MOT, mmss('11:05'), label='TINY ELECTRODES', label_at='electrodes', cap=True)
    toon(ls(22), 'brain', mode='electrode', title='ONE ELECTRODE', note='wrong place', note_at='wrong', note_xy=(W * 0.8, H * 0.3, -8))
    vcard(ls(23), MOT, mmss('7:50'), label='A LITTLE ZAP', label_at='zap', cap=True)
    vcard(w(23, 'kept'), SPR, 63.0, note='same corner', note_at='corner', cap=True)
    big(w(23, 'as'), [('AS IF IT WANTED', WHITE, 110), ('MORE.', YEL, 260, 'more')], bg='maroon')
    vcard(ls(24), SPR, 104.5, label='THE LEVER', label_at='lever', cap=True)
    toon(w(24, 'one'), 'rat', mode='lever', title='ONE PRESS = ONE ZAP')
    vcard(ls(25), MOT, mmss('3:30'), cap=True)
    toon(ls(26), 'rat', mode='lever', counter=(2000, 'PRESSES / HOUR'), count_at='thousands')
    toon(ls(27), 'rat', mode='food', x_at='ignored', title='HUNGRY RATS')
    vcard(ls(28), MOT, mmss('1:44'), note='starving', note_at='starving', cap=True)
    big(w(28, 'and'), [('IT CHOOSES', WHITE, 130), ('THE BUTTON', RED, 230, 'button')], bg='dark')
    toon(ls(29), 'rat', mode='grid', grid_at='electrified', title='ELECTRIFIED FLOOR')
    vcard(w(29, 'just'), SPR, 97.0, label='JUST TO REACH THE LEVER', label_at='reach', cap=True)
    vid(ls(30), 28886, ss=3.0, mv='in', label='HOUR AFTER HOUR', label_at='hour')
    toon(w(30, 'until'), 'rat', mode='exhaust', ex_at='exhausted')
    big(ls(31), [('THE PRESS CALLED IT', WHITE, 84), ('"THE PLEASURE', YEL, 170, 'pleasure'), ('CENTER"', YEL, 170, 'center')], bg='navy')
    toon(ls(32), 'brain', mode='reward', title='THE REWARD CIRCUIT')
    mol(w(32, 'one'), title='DOPAMINE', title_at=0.0, flash=True)
    vcard(ls(33), CMP, 62.0, cap=True)
    big(w(33, 'nobody'), [('WERE THEY', WHITE, 120), ('ENJOYING IT?', YEL, 220, 'enjoying')], bg='dark')
    big(ls(34), [('THEY JUST', WHITE, 130), ("COULDN'T STOP.", RED, 190, 'stop')], bg='maroon', flash=True)
    teaser(ls(35), sil='sil_head')

    # ------------------------------------------------------------ #3 PATIENT B-19
    item(ls(36), 3, 'PATIENT B-19', 'THE HUMAN BUTTON', '1970')
    photo(ls(37), 'Easter_Sunrise_Service_Tulane', bg='blur', top='1950s', top_at='1950s', label='TULANE UNIVERSITY · NEW ORLEANS', label_at=0.2, rot=-1.6)
    case(w(37, 'dr'), 'DR. ROBERT G. HEATH', [('ROLE', 'HEAD OF PSYCHIATRY', 'head'), ('PLACE', 'TULANE UNIVERSITY', 0.6), ('METHOD', 'BRAIN ELECTRODES', 'implanted')])
    toon(w(37, 'deep'), 'brain', mode='electrode', title='DEEP BRAIN ELECTRODES')
    vcard(ls(38), MH, 192.0, label='PSYCHIATRIC PATIENTS', label_at='psychiatric', cap=True)
    vcard(w(38, 'some'), MH, 252.0, label='A STATE MENTAL HOSPITAL (1950s)', label_at='state', cap=True)
    vcard(ls(39), MH, 147.3, cap=True)
    case(w(39, 'man'), 'PATIENT B-19', [('AGE', '24', 0.0), ('NAME', 'NEVER RELEASED', 'known'), ('CODE', 'B-19', 'patient')], stamp='CASE FILE', stamp_at='patient')
    big(ls(40), [('1970', YEL, 220, '1970'), ('ELECTRODES IN', WHITE, 110, 'electrodes')], bg='navy')
    toon(w(40, 'nine'), 'brain', mode='nine', title='9 DIFFERENT AREAS', a_at=0.1)
    toon(ls(41), 'button', title='A BOX WITH BUTTONS')
    vid(ls(42), 28886, ss=5.0, mv='in', label='ONE 3-HOUR SESSION', label_at='three')
    toon(w(42, 'b'), 'button', counter=(1500, 'PRESSES IN 3 HOURS'), count_at=0.0, title='PATIENT B-19')
    vid(ls(43), 101740, ss=2.0, mv='in', grade='warm', label='WAVES OF EUPHORIA', label_at='euphoria')
    vcard(w(43, 'and'), MH, 432.0, label='PROTESTED EVERY TIME', label_at='protested', cap=True)
    vid(ls(44), 402, ss=3.0, mv='in')
    big(ls(45), [('THE REAL GOAL:', WHITE, 90), ('CHANGE HIS', WHITE, 140, 'change'), ('SEXUALITY', RED, 210, 'change')], bg='maroon')
    vcard(w(45, 'heath'), MH, 540.0, cap=True)
    vcard(ls(46), MH, 447.5, stamp='UNETHICAL', stamp_at='unethical', stamp_size=130, cap=True)
    case(w(46, 'the', 1), 'PATIENT B-19', [('RECRUITED WHILE', 'UNDER LEGAL PRESSURE', 'recruited'), ('CONSENT?', 'QUESTIONABLE', 'pressure')])
    head(ls(47), 'J. BEHAVIOR THERAPY & EXPERIMENTAL PSYCHIATRY', '1972', 'Septal stimulation for the initiation of heterosexual behavior in a homosexual male',
         size=52, head_color='#1F3A6B', stamp='"SUCCESS"', stamp_at='success', credit='Moan & Heath (1972)')
    big(ls(48), [("IT DIDN'T CHANGE", WHITE, 130), ('WHO HE WAS.', YEL, 200, 'who')], bg='dark')
    vcard(ls(49), SPR, 277.0, label='ONE TERRIFYING THING', label_at='terrifying', cap=True)
    toon(w(49, 'people'), 'button', title='HUMANS')
    toon(w(49, 'like'), 'rat', mode='lever', title='RATS')
    vid(ls(50), 100577, ss=2.0, mv='in', grade='cold')
    mol(w(50, 'this'), title='THE SAME CHEMICAL', title_size=100, title_at=0.0, tint='#E5322B', glow='#4A0C0C')
    teaser(ls(51), sil='sil_brain')

    # ------------------------------------------------------------ #4 THE MADNESS CHEMICAL
    item(ls(52), 4, 'DOPAMINE HYPOTHESIS', 'THE MADNESS CHEMICAL', '1975')
    photo(w(52, 'popular'), 'benzedrine_tubes', bg='blur', label='BENZEDRINE · AN AMPHETAMINE', label_at='stimulant', rot=1.6)
    mol(w(52, 'amphetamine'), m='amph', title='AMPHETAMINE', title_size=110, title_at=0.0, tint='#FF5A1F')
    vcard(ls(53), SUBN, mmss('15:24'), label='TOO MUCH, TOO LONG', label_at='too', cap=True)
    vid(w(53, 'hearing'), 100571, ss=1.0, mv='in', label='HEARING VOICES', label_at='voices')
    vid(ls(54), 100565, ss=4.0, mv='in', label='PARANOID', label_at='paranoid', grade='cold')
    vid(w(54, 'watching'), 41764, ss=3.0, mv='in')
    vid(w(54, 'plotting'), 100576, ss=6.0, mv='in', grade='cold')
    vid(ls(55), 43846, ss=4.0, mv='in')
    big(w(55, 'convinced'), [('"BUGS"', RED, 250, 'bugs'), ('UNDER THE SKIN', WHITE, 130, 'crawling')], bg='dark')
    mp(ls(56), kind='uk', hl=['GBR'], hl_at='british', pins=[(-0.13, 51.5, 'LONDON · 1958', 'british')], title='A BRITISH PSYCHIATRIST')
    head(w(56, 'described'), 'MAUDSLEY MONOGRAPHS · LONDON', '1958', 'Amphetamine Psychosis', size=72, head_color='#1F3A6B', credit='Connell (1958)')
    big(w(56, 'and'), [('ALMOST EXACTLY LIKE', WHITE, 100), ('SCHIZOPHRENIA', RED, 190, 'schizophrenia')], bg='maroon')
    toon(ls(57), 'synapse', mode='amph', title='AMPHETAMINE = DOPAMINE FLOOD', counter=True)
    photo(ls(58), 'Thorazine_advert', bg='blur', label='ANTIPSYCHOTICS (1950s)', label_at='antipsychotics', rot=-1.4)
    vcard(w(58, 'calming'), MH, 840.0, cap=True)
    big(w(58, 'but'), [('NOBODY KNEW', WHITE, 140), ('HOW.', YEL, 260, 'how')], bg='dark')
    mp(ls(59), kind='canada', hl=['CAN'], hl_at='toronto', pins=[(-79.38, 43.65, 'TORONTO · 1975', 'toronto')], title='1975')
    case(w(59, 'philip'), 'TORONTO, 1975', [('LAB OF', 'PHILIP SEEMAN', 'philip'), ('QUESTION', 'HOW DO THEY WORK?', 0.5), ('ANSWER', 'FOUND', 'answer')])
    toon(ls(60), 'synapse', mode='antagonist', fake_at='block', title='ANTIPSYCHOTICS', fake_label='RECEPTORS BLOCKED')
    toon(ls(61), 'meter', title='DOSE NEEDED TO WORK', bars=[('WEAK BLOCKER', 90, BLUE, 'stronger', 'BIG DOSE'), ('STRONG BLOCKER', 14, RED, 'smaller', 'TINY DOSE')], vmax=100)
    big(ls(62), [('THE', WHITE, 110), ('DOPAMINE', YEL, 210, 'dopamine'), ('HYPOTHESIS', WHITE, 150, 'hypothesis')], bg='navy', flash=True)
    toon(ls(63), 'dial', title='DOPAMINE', moves=[(0.5, 0.0), (0.95, 'much')])
    vid(w(63, 'starts'), MH, ss=29.8, mv='in', label='MEANING WHERE THERE IS NONE', label_at='meaning')
    toon(ls(64), 'meaning', title='EVERYTHING MEANS SOMETHING', ats=['car', 'glance', 'song'])
    vid(w(64, 'suddenly'), 3524, ss=20.0, mv='in', label='A MESSAGE?', label_at='message')
    vid(ls(65), 99927, ss=4.0, mv='in')
    big(w(65, 'far'), [('FAR MORE', WHITE, 120), ('COMPLICATED', YEL, 200, 'complicated')], bg='dark')
    vid(ls(66), 1776, ss=4.0, mv='l', label='ANTIPSYCHOTICS', label_at='antipsychotic')
    toon(w(66, 'antipsychotic'), 'synapse', mode='antagonist', fake_at=0.1, title='STILL THE MAIN TARGET')
    toon(ls(67), 'dial', title='TOO MUCH = BREAKS YOUR MIND', moves=[(0.5, 0.0), (0.95, 'break')])
    teaser(w(67, 'but'), sil='sil_figure')

    # ------------------------------------------------------------ #5 AWAKENINGS
    item(ls(68), 5, 'OLIVER SACKS', 'AWAKENINGS', '1969')
    photo(w(68, 'oliver'), 'OliverSacksByLuigiNovi', bg='blur', label='OLIVER SACKS', label_at='oliver', rot=1.6, maxh=740)
    mp(w(68, 'beth'), kind=(-80, -68, 38, 45), states=['New York'], hl=[], hl_at=0.1, pins=[(-73.86, 40.85, 'BETH ABRAHAM · THE BRONX', 0.2)], title='1969')
    vcard(ls(69), MH, 804.0, cap=True)
    toon(w(69, 'frozen'), 'figure', seq=[('frozen', 0.0)], label='FROZEN FOR DECADES')
    vcard(ls(70), ALC, 662.0, label='SURVIVORS', label_at='survived', cap=True)
    photo(w(70, 'epidemic'), 'Encephalitis_Lethargica', bg='blur', label='"SLEEPING SICKNESS"', label_at='sleeping', rot=-1.8)
    mp(w(70, 'swept'), kind='world', hl=['*'], hl_at='swept', title='ENCEPHALITIS LETHARGICA · 1917–1920s')
    vcard(ls(71), MH, 796.5, label='TRAPPED', label_at='trapped', cap=True)
    toon(w(71, 'awake'), 'figure', seq=[('frozen', 0.0)], label='AWAKE… BUT FROZEN')
    stat(ls(72), [('40 YEARS', 'LIKE THIS', YEL, 'forty')], size=210, xshift=60)
    toon(ls(73), 'brain', mode='dying', pct=True, kill=0.85, title='DOPAMINE CELLS: GONE')
    photo(ls(74), 'Oliver_Sacks_at_TED', bg='pixel', note='same drug', note_at='same', rot=-1.5, maxh=720)
    mol(w(74, 'l'), m='ldopa', title='L-DOPA', title_at=0.0, flash=True)
    toon(ls(75), 'figure', seq=[('frozen', 0.0), ('awake', 'stood')])
    vcard(w(75, 'walked'), MH, 948.0, cap=True)
    big(ls(76), [('IT LOOKED LIKE', WHITE, 110), ('A MIRACLE.', YEL, 230, 'miracle')], bg='navy')
    vid(ls(77), 100578, ss=1.0, mv='in')
    case(ls(78), 'LEONARD L. (AWAKENINGS)', [('BEFORE', 'FROZEN', 'frozen'), ('ON L-DOPA', 'FULL OF LIFE', 'full'), ('TIME', 'A FEW WEEKS', 'weeks')])
    toon(w(78, 'full'), 'figure', seq=[('frozen', 0.0), ('awake', 0.2)], label='FULL OF LIFE')
    toon(ls(79), 'figure', seq=[('awake', 0.0), ('tics', 'restless')])
    big(w(79, 'until'), [('THE DRUG', WHITE, 140), ('HAD TO STOP.', RED, 200, 'stopped')], bg='maroon')
    vcard(ls(80), NARC, mmss('11:05'), label='VIOLENT TICS', label_at='violent', cap=True)
    vid(w(80, 'manic'), 100571, ss=3.0, mv='in', label='MANIC · ANXIOUS', label_at='manic')
    vid(w(80, 'hallucinating'), 101019, ss=2.0, mv='in', label='HALLUCINATING', label_at='hallucinating')
    toon(ls(81), 'dial', title='L-DOPA', moves=[(0.05, 0.0), (0.5, 'woke'), (0.97, 'push')])
    vcard(w(81, 'and'), MH, 806.0, label='THE MIRACLE FADED', label_at='faded', cap=True)
    photo(ls(82), 'Oliver_Sacks_at_TED', bg='blur', top='1973', top_at='1973', rot=1.5, maxh=720)
    sh(w(82, 'awakenings'), 'timeline', title='AWAKENINGS', events=[('1969', 'L-DOPA', 0.1), ('1973', 'THE BOOK', '1973'), ('1990', 'THE MOVIE', 'hollywood')])
    mol(ls(83), title='SO FRAGILE', title_at='fragile', title_size=110)
    toon(w(83, 'too'), 'dial', title='HOW FRAGILE IT IS', sub=['FREEZE', '', 'LOSE CONTROL'], moves=[(0.5, 0.0), (0.05, 'little'), (0.96, 'much')])
    vid(ls(84), 4384, ss=1.0, mv='in', grade='cold', label='1982', label_at='1982')
    teaser(w(84, 'what'), sil='sil_syringe')

    # ------------------------------------------------------------ #6 THE FROZEN ADDICTS
    item(ls(85), 6, 'MPTP', 'THE FROZEN ADDICTS', '1982')
    mp(w(85, 'hospital'), kind=(-125, -113, 32, 42), states=['California'], hl=[], hl_at=0.1, pins=[(-121.89, 37.34, 'SAN JOSE, CALIFORNIA', 0.2)], title='SUMMER 1982')
    photo(ls(86), 'Valley_Medical_Center_1645', bg='blur', top='ONLY 42', top_at='42', label='SAN JOSE HOSPITAL', label_at=0.3, rot=1.3)
    toon(w(86, 'move'), 'figure', seq=[('frozen', 0.0)], label="COULDN'T MOVE OR SPEAK")
    vcard(ls(87), MH, 457.0, stamp='PSYCHIATRIC?', stamp_at='psychiatric', stamp_size=100, cap=True)
    case(ls(88), 'DR. J. WILLIAM LANGSTON', [('ROLE', 'NEUROLOGIST', 'neurologist'), ('FOUND', 'MORE FROZEN PATIENTS', 'more'), ('AGE', 'MOSTLY YOUNG', 'most')])
    toon(w(88, 'frozen'), 'people', n=5, k=5, at=0.2, title='FROZEN IN EXACTLY THE SAME WAY')
    big(w(88, 'most'), [('MOST OF THEM', WHITE, 120), ('YOUNG.', YEL, 250, 'young')], bg='dark')
    vcard(ls(89), NARC, mmss('2:51'), cap=True)
    photo(w(89, 'same'), 'Chasing', bg='blur', label='THE SAME BATCH OF SYNTHETIC HEROIN', label_at='batch', rot=-1.4)
    vid(ls(90), 3851, ss=3.0, mv='in', label='AN UNDERGROUND CHEMIST', label_at='underground')
    vcard(w(90, 'and'), ALC, 122.0, label='CONTAMINATED', label_at='contaminated', cap=True)
    mol(w(90, 'mptp'), m='mptp', title='MPTP', title_at=0.0, tint='#E5322B', glow='#4A0C0C')
    vid(ls(91), 3465, ss=2.0, mv='in', label='MPTP → A POISON', label_at='poison')
    toon(w(91, 'targets'), 'brain', mode='dying', kill=0.9, pct=True, title='TARGETS DOPAMINE CELLS')
    big(ls(92), [('IT DESTROYED', WHITE, 120), ('THEM.', RED, 260, 'them')], bg='maroon', flash=True)
    vcard(w(92, 'young'), NARC, mmss('7:40'), label="SEVERE PARKINSON'S · ALMOST OVERNIGHT", label_at='severe', cap=True)
    mp(ls(93), kind=(-82, -71, 36, 42.5), states=['Maryland'], hl=[], hl_at='maryland', pins=[(-76.64, 39.29, 'MARYLAND · 1976', 'maryland')], title='YEARS EARLIER')
    vcard(w(93, 'chemistry'), TT, 529.0, label='A 23-YEAR-OLD CHEMISTRY STUDENT', label_at='chemistry', cap=True)
    vcard(w(93, 'done'), SUBN, 336.0, label='DID IT TO HIMSELF', label_at='himself', cap=True)
    vcard(w(93, 'while'), ALC, 140.0, label='COOKING HIS OWN DRUGS', label_at='cooking', cap=True)
    vid(ls(94), 10396, ss=5.0, mv='r', label='AN OLD SCIENTIFIC PAPER', label_at='paper', grade='vintage')
    mol(ls(95), m='ldopa', title='L-DOPA', title_at='l')
    toon(w(95, 'some'), 'figure', seq=[('frozen', 0.0), ('awake', 'move')])
    big(ls(96), [('THE DAMAGE WAS', WHITE, 120), ('PERMANENT.', RED, 230, 'permanent')], bg='dark')
    vid(ls(97), 4767, ss=4.0, mv='in', label='EXPERIMENTAL BRAIN TISSUE TRANSPLANTS', label_at='experimental')
    mp(w(97, 'transplants'), kind='europe', hl=['SWE'], hl_at='sweden', pins=[(13.19, 55.70, 'LUND, SWEDEN', 'sweden')], title='SWEDEN')
    vid(ls(98), 4773, ss=4.0, mv='in')
    big(w(98, 'one'), [('ONE OF THE BIGGEST', WHITE, 90), ('BREAKTHROUGHS', YEL, 190, 'breakthroughs'), ("IN PARKINSON'S RESEARCH", WHITE, 80, 'research')], bg='navy')
    vid(w(98, 'scientists'), 4765, ss=1.0, mv='in', label='MPTP: STILL USED TODAY', label_at='still')
    toon(ls(99), 'dial', title='MPTP: DOPAMINE WIPED OUT', moves=[(0.5, 0.0), (0.04, 'wipes')])
    toon(w(99, 'some'), 'synapse', mode='amph', title='THE EXACT OPPOSITE')
    teaser(ls(100), sil='sil_molecule')

    # ------------------------------------------------------------ #7 THE DOPAMINE FLOOD
    item(ls(101), 7, 'COCAINE & AMPHETAMINE', 'THE DOPAMINE FLOOD', '1988')
    vid(w(101, 'measure'), 4765, ss=5.0, mv='in', label='MEASURING DOPAMINE', label_at='measure')
    photo(ls(102), 'Microdialysis_probe_placement_1', bg='blur', label='TINY PROBES IN THE BRAIN', label_at='probes', rot=-1.2)
    vcard(w(102, 'watched'), MOT, 683.0, label='IN REAL TIME', label_at='real', cap=True)
    vcard(ls(103), MOT, mmss('3:40'), top='1988 STUDY', top_at='1988', label='HUNGRY RAT · LEVER · FOOD', label_at='hungry', cap=True)
    toon(w(103, 'pressed'), 'rat', mode='lever', title='LEVER → FOOD')
    toon(w(103, 'dopamine'), 'meter', title='DOPAMINE vs NORMAL', vmax=600, bars=[('FOOD', 137, GREEN, '37', '+37%')])
    photo(ls(104), 'Amphetamine_Drug', bg='blur', label='COCAINE · AMPHETAMINE', label_at='cocaine', rot=1.4)
    toon(w(104, 'dopamine'), 'meter', title='DOPAMINE vs NORMAL', vmax=600, bars=[('FOOD', 137, GREEN, 0.0, '+37%'), ('COCAINE / AMPHETAMINE', 500, RED, 'five', 'x5')])
    mp(ls(105), kind='europe', hl=['ITA'], hl_at='italian', pins=[(9.11, 39.22, 'CAGLIARI, ITALY · 1988', 'italian')], title='THAT SAME YEAR')
    case(w(105, 'gaetano'), 'PNAS · 1988', [('SCIENTIST', 'GAETANO DI CHIARA', 'gaetano'), ('SCIENTIST', 'ASSUNTA IMPERATO', 'assunta'), ('QUESTION', 'WHAT DO ADDICTIVE DRUGS SHARE?', 'drugs')])
    big(w(105, 'showed'), [('DRUGS PEOPLE GET', WHITE, 120), ('ADDICTED TO', RED, 200, 'addicted')], bg='dark')
    vid(w(105, 'nicotine'), 1965, ss=2.0, mv='in', label='NICOTINE', label_at='nicotine')
    vid(w(105, 'alcohol'), 4726, ss=3.0, mv='in', label='ALCOHOL', label_at='alcohol')
    photo(w(105, 'opiates'), 'wc_opium_pd', bg='blur', label='OPIATES', label_at='opiates', rot=-1.6)
    toon(w(105, 'all'), 'brain', mode='reward', title='ALL RAISE DOPAMINE · SAME PLACE')
    photo(ls(106), 'wc_reward_art', bg='gridglow', label="THE BRAIN'S REWARD SYSTEM", label_at='reward', rot=1.2)
    toon(w(106, 'it'), 'brain', mode='reward', title='IT EVOLVED TO KEEP YOU ALIVE')
    sh(w(106, 'food'), 'list', items=[('FOOD', 0.05), ('WATER', 'water'), ('LOVE', 'love')], title='WHAT KEEPS YOU ALIVE', size=110)
    toon(ls(107), 'synapse', mode='cocaine', block_at='hijack', title='DRUGS HIJACK IT', counter=True)
    big(w(107, 'they'), [('HARDER THAN', WHITE, 120), ('ANYTHING IN NATURE', RED, 150, 'nature')], bg='dark')
    big(ls(108), [('THE BRAIN', WHITE, 140), ('FIGHTS BACK.', YEL, 230, 'fights')], bg='navy', flash=True)
    toon(ls(109), 'synapse', mode='cocaine', block_at=0.0, title='AGAIN AND AGAIN…')
    toon(w(109, 'the'), 'synapse', mode='down', down_at='turning', title='TURNING THE VOLUME DOWN')
    vid(ls(110), 4719, ss=6.0, mv='in', label='BRAIN SCANS', label_at='scans')
    toon(w(110, 'show'), 'meter', title='DOPAMINE RECEPTORS (D2)', vmax=120, bars=[('NO ADDICTION', 100, GREEN, 0.2, 'NORMAL'), ('ADDICTED', 70, RED, 'fewer', 'FEWER')])
    vid(ls(111), 372, ss=2.0, mv='in', grade='desat', label='FLAT', label_at='flat')
    vcard(w(111, 'conversation'), MH, 1033.0, cap=True)
    vid(w(111, 'sunset'), 3128, ss=3.0, mv='r', grade='desat')
    vcard(ls(112), SUBN, 50.0, label='ONLY THE DRUG', label_at='drug', cap=True)
    vcard(ls(113), CMP, 425.0, top='1985 STUDY', top_at='1985', label='UNLIMITED COCAINE', label_at='unlimited', cap=True)
    photo(w(113, 'given'), 'Lab_rat_180202_1', bg='blur', label='KEPT TAKING IT', label_at='kept', rot=1.4)
    vid(w(113, 'day'), 28886, ss=6.0, mv='in', label='DAY AND NIGHT', label_at='day')
    stat(w(113, 'within'), [('30 DAYS', 'NEARLY ALL DEAD', RED, '30')], size=220, xshift=120, bg='maroon')
    vid(ls(114), 4733, ss=10.0, mv='in', label='THE MOST SHOCKING DISCOVERY', label_at='shocking')
    big(w(114, 'wasn'), [("WASN'T ABOUT", WHITE, 130), ('DRUGS AT ALL', YEL, 200, 'drugs')], bg='dark')
    teaser(ls(115), sil='sil_juice')

    # ------------------------------------------------------------ #8 THE MONKEY & THE JUICE
    item(ls(116), 8, 'WOLFRAM SCHULTZ', 'THE MONKEY & THE JUICE', '1997')
    case(w(116, 'german'), 'WOLFRAM SCHULTZ', [('FROM', 'GERMANY', 'german'), ('RECORDED', 'DOPAMINE CELLS', 'wolfram'), ('IN', 'MONKEYS', 'wolfram')])
    photo(w(116, 'recorded'), 'juvenile_head', bg='blur', label='RHESUS MONKEY', label_at='monkeys', rot=1.5)
    photo(ls(117), 'male_Gokarna', bg='pixel', note='light → juice', note_at='light', rot=-1.4)
    toon(w(117, 'light'), 'spikes', title='THE SETUP', rows=[('BEFORE LEARNING', 'juice', 'juice')])
    toon(ls(118), 'spikes', title='DOPAMINE NEURON', rows=[('BEFORE LEARNING', 'juice', 0.0)])
    vid(w(118, 'makes'), 10428, ss=2.0, mv='in', label='JUICE IS GOOD', label_at='good')
    photo(ls(119), 'juvenile_head', bg='blur', note='learned the pattern', note_at='learned', rot=2.0, zoomto=(0.5, 0.4, 1.4, 0.0))
    toon(ls(120), 'spikes', title='AFTER LEARNING', rows=[('BEFORE LEARNING', 'juice', 0.0), ('AFTER LEARNING', 'light', 'stopped')])
    big(w(120, 'for', 2), [('THE PROMISE', WHITE, 140), ('OF JUICE', YEL, 230, 'juice')], bg='dark')
    toon(ls(121), 'spikes', title='NO JUICE?', rows=[('BEFORE LEARNING', 'juice', 0.0), ('AFTER LEARNING', 'light', 0.0), ('JUICE NEVER CAME', 'dip', 'never')])
    vid(ls(122), 4773, ss=12.0, mv='in', label='1997', label_at='1997')
    head(w(122, 'published'), 'SCIENCE', 'MARCH 14, 1997', 'A Neural Substrate of Prediction and Reward', size=64, head_color='#B3171C', credit='Schultz, Dayan & Montague (1997)')
    sh(ls(123), 'list', items=[('A PLEASURE SIGNAL', 0.1, 'prediction'), ('A PREDICTION SIGNAL', 'prediction')], title='DOPAMINE IS…', size=96)
    big(ls(124), [('IT FIRES HARDEST WHEN IT’S', WHITE, 80), ('BETTER THAN', WHITE, 150, 'better'), ('EXPECTED', YEL, 230, 'expected')], bg='navy')
    vid(ls(125), 5249, ss=2.0, mv='in')
    big(w(125, 'it’s'), [('HOOKED ON', WHITE, 130), ('THE CHANCE', RED, 230, 'chance'), ('OF A REWARD', WHITE, 110, 'reward')], bg='maroon', flash=True)
    head(ls(126), 'SCIENCE', '2003', 'Discrete Coding of Reward Probability and Uncertainty by Dopamine Neurons', size=54, head_color='#B3171C', credit='Fiorillo, Tobler & Schultz (2003)')
    stat(w(126, 'when'), [('50%', 'CHANCE OF JUICE', YEL, 'half')], size=240, xshift=100)
    vid(w(126, 'the', 1), 4426, ss=2.0, mv='in', label='UNCERTAINTY = DOPAMINE BUZZING', label_at='uncertainty')
    vid(ls(127), 4163, ss=8.0, mv='l', label='EVERY SLOT MACHINE ON EARTH', label_at='slot')
    photo(ls(128), 'Skinner_boxes', bg='blur', label="SKINNER'S EXPERIMENTS", label_at='skinner', rot=-1.5)
    toon(w(128, 'animals'), 'pigeon', counter=(0, 'PECKS'))
    vid(ls(129), 5230, ss=2.0, mv='in', label="YOU NEVER KNOW WHEN YOU'LL WIN", label_at='never')
    toon(w(129, 'so'), 'phone', mode='slot', pull_at='never', title='NEVER STOPS HOPING')
    vid(ls(130), 4767, ss=7.0, mv='in')
    teaser(w(130, 'what'), sil='sil_mouse')

    # ------------------------------------------------------------ #9 WANTING vs LIKING
    item(ls(131), 9, 'DOPAMINE-FREE MICE', 'WANTING VS LIKING', '1995')
    photo(w(131, 'university'), 'Denny_Hall', bg='blur', label='UNIVERSITY OF WASHINGTON · SEATTLE', label_at='university', rot=1.5)
    photo(w(131, 'created'), 'Lab_mice_436262', bg='pixel', label="MICE THAT COULDN'T MAKE DOPAMINE", label_at='created', rot=-1.6)
    photo(ls(132), 'White_lab_mice', bg='blur', label='AT BIRTH: FINE', label_at='birth', rot=1.6)
    toon(ls(133), 'mouse', mode='starve', weak_at='sluggish', bar='DOPAMINE')
    big(ls(134), [("THEY DIDN'T", WHITE, 140), ('WANT TO.', YEL, 240, 'want')], bg='dark')
    big(ls(135), [('LEFT ALONE, THEY', WHITE, 110), ('WOULD STARVE', RED, 210, 'starve')], bg='maroon')
    vid(ls(136), MH, ss=555.6, mv='in', label='A SHOT OF L-DOPA', label_at='shot')
    toon(w(136, 'and'), 'mouse', mode='ldopa', shot_at=0.0, bar='DOPAMINE')
    toon(w(136, 'even'), 'meter', title='HOW MUCH THEY ATE', vmax=140, bars=[('NORMAL MICE', 100, GREEN, 0.2, 'NORMAL'), ('AFTER L-DOPA', 130, YEL, 'more', 'EVEN MORE')])
    case(ls(137), 'KENT BERRIDGE', [('FIELD', 'PSYCHOLOGY', 'psychologist'), ('YEARS', 'EARLIER', 'kent'), ('SUBJECTS', 'RATS', 'tried')])
    vcard(w(137, 'tried'), SPR, 163.0, label='SOMETHING SIMILAR · WITH RATS', label_at='similar', cap=True)
    toon(ls(138), 'brain', mode='dying', kill=0.97, pct=True, title='DOPAMINE: ALMOST ALL GONE')
    vcard(ls(139), MOT, mmss('8:42'), cap=True)
    vid(ls(140), 5078, ss=3.0, mv='in', label='SUGAR', label_at='sugar')
    toon(w(140, 'their'), 'mouse', mode='sugar', like_at='pleasure', want_at=99)
    toon(ls(141), 'mouse', mode='sugar', like_at=0.0, want_at='want')
    head(ls(142), 'THE JOURNAL OF NEUROSCIENCE', '2003', 'Reward without Dopamine', size=70, head_color='#1F3A6B', credit='Cannon & Palmiter (2003)')
    vid(w(142, 'even'), 5078, ss=8.0, mv='in', label='STILL PREFERRED SUGAR WATER', label_at='preferred')
    vid(ls(143), 4733, ss=14.0, mv='in')
    sh(w(143, 'dopamine'), 'list', items=[('LIKING', 'liking', 'wanting'), ('WANTING', 'wanting')], title="DOPAMINE ISN'T ABOUT…", size=130)
    big(ls(144), [("IT DOESN'T MAKE YOU", WHITE, 100), ('HAPPY.', WHITE, 160, 'happy'), ('IT MAKES YOU CHASE.', RED, 170, 'chase')], bg='maroon', flash=True)
    vid(ls(145), 4801, ss=4.0, mv='in')
    vid(w(145, 'something'), 31413, ss=4.0, mv='in', label="SOMETHING YOU DON'T EVEN ENJOY", label_at='enjoy')
    vid(ls(146), 2856, ss=2.0, mv='in', label="THOUSANDS OF PARKINSON'S PATIENTS", label_at='thousands')
    teaser(w(146, 'because'), sil='sil_pill')

    # ------------------------------------------------------------ #10 THE GAMBLING PILL
    item(ls(147), 10, 'MIRAPEX & REQUIP', 'THE GAMBLING PILL', '2005')
    vid(w(147, 'prescribing'), 1776, ss=6.0, mv='in', label='LATE 1990s', label_at='late')
    big(w(147, 'dopamine'), [('DOPAMINE', WHITE, 160), ('AGONISTS', YEL, 240, 'agonists')], bg='navy')
    big(ls(148), [('MIRAPEX', WHITE, 170, 'mirapex'), ('REQUIP', YEL, 200, 'requip')], bg='dark')
    sh(w(148, 'instead'), 'list', items=[('MAKE DOPAMINE', 0.05, 'mimic'), ('MIMIC IT', 'mimic')], title='AGONISTS DON\'T…', size=110)
    toon(w(148, 'by'), 'synapse', mode='agonist', fake_at=0.2, title='SWITCHING ON RECEPTORS DIRECTLY')
    vcard(ls(149), MH, 181.0, label='LESS SHAKING, LESS STIFFNESS', label_at='shaking', cap=True)
    vid(w(149, 'but'), 4701, ss=3.0, mv='in', label='COMPLETELY DIFFERENT PEOPLE', label_at='different')
    vid(ls(150), 4100, ss=2.0, mv='in')
    vid(w(150, 'suddenly'), 4163, ss=14.0, mv='r', label="COULDN'T LEAVE THE CASINO", label_at='leave')
    photo(ls(151), 'Mayo_Clinic_Rochester', bg='blur', top='2005', top_at='2005', label='MAYO CLINIC', label_at='mayo', rot=-1.4)
    stat(w(151, 'eleven'), [('11', "PARKINSON'S PATIENTS", YEL, 'eleven')], size=260, xshift=100)
    vid(w(151, 'compulsive'), 5245, ss=6.0, mv='in', label='COMPULSIVE GAMBLING', label_at='compulsive')
    vid(ls(152), 18299, ss=3.0, mv='in', label='SAVINGS: GONE', label_at='savings')
    vid(w(152, 'the', 0), 2856, ss=6.0, mv='l', note='the cause?', note_at='cause', note_xy=(W * 0.75, H * 0.25, -8))
    sh(ls(153), 'list', items=[('COMPULSIVE SHOPPING', 'shopping'), ('BINGE EATING', 'binge'), ('HYPERSEXUALITY', 'hypersexuality')], title='OTHERS DEVELOPED', size=96)
    vid(ls(154), 1776, ss=12.0, mv='l', label='REDUCED OR STOPPED', label_at='reduced')
    toon(w(154, 'for'), 'dial', title='THE URGES', sub=['', '', ''], moves=[(0.95, 0.0), (0.25, 'urges')])
    head(ls(155), 'ARCHIVES OF NEUROLOGY', '2010', 'Impulse Control Disorders in Parkinson Disease: A Cross-Sectional Study of 3090 Patients', size=50, head_color='#1F3A6B', credit='Weintraub et al. (2010)')
    stat(w(155, 'more'), [('3,000+', "PARKINSON'S PATIENTS", WHITE, 0.0)], size=200, xshift=60)
    big(w(155, 'impulse'), [('IMPULSE CONTROL', YEL, 170, 'impulse'), ('PROBLEMS', WHITE, 150, 'problems')], bg='dark')
    stat(w(155, 'about'), [('17%', 'ON DOPAMINE AGONISTS', RED, '17')], size=260, xshift=100, bg='maroon')
    toon(ls(156), 'people', n=6, k=1, at='one', big='1 IN 6', title='IMPULSE CONTROL PROBLEMS')
    mp(ls(157), kind='europe', hl=['FRA'], hl_at='france', pins=[(-1.55, 47.22, 'NANTES, FRANCE', 'father')], title='FRANCE')
    case(w(157, 'didier'), 'DIDIER JAMBART', [('DRUG', 'REQUIP', 'requip'), ('HE SAID', 'COMPULSIVE GAMBLER', 'compulsive'), ('LOST', '~€82,000', 'lost')])
    vid(w(157, 'he', 0), 18262, ss=2.0, mv='in', label='~€82,000 LOST (HIS ESTIMATE)', label_at='lost')
    photo(ls(158), 'Bretagne_jpg', bg='blur', top='2012', top_at='2012', label='APPEALS COURT · RENNES', label_at='appeals', rot=-1.2)
    big(w(158, 'glaxosmithkline'), [("THE DRUG'S MAKER", WHITE, 90), ('GLAXOSMITHKLINE', YEL, 150, 'glaxosmithkline')], bg='navy', stamp='ORDERED TO PAY', stamp_at='pay', stamp_xy=(W / 2 + 300, H / 2 + 200), stamp_size=100)
    stat(w(158, 'almost'), [('~€200,000', 'TO DIDIER JAMBART', YEL, '200,000')], size=200, xshift=60)
    vid(w(158, 'ruling'), 1776, ss=9.0, mv='r', label="THE LEAFLET DIDN'T PROPERLY WARN", label_at='leaflet')
    big(ls(159), [('TODAY:', WHITE, 100), ('WARNINGS', YEL, 220, 'warnings'), ('COMPULSIVE BEHAVIORS', WHITE, 110, 'compulsive')], bg='dark')
    vid(ls(160), 5230, ss=5.0, mv='in', label="THEY DIDN'T CHOOSE TO GAMBLE", label_at='choose')
    toon(w(160, 'a'), 'dial', title='WANTING', moves=[(0.5, 0.0), (0.96, 'wanting')])
    vid(ls(161), 4908, ss=2.0, mv='in')
    photo(w(161, 'silicon'), 'Facebook_Headquarters_1_Hacker', bg='blur', label='SILICON VALLEY', label_at='silicon', rot=-1.4)
    teaser(w(161, 'without'), sil='sil_phone')

    # ------------------------------------------------------------ #11 THE SLOT MACHINE IN YOUR POCKET
    item(ls(162), 11, 'SOCIAL MEDIA', 'THE SLOT MACHINE IN YOUR POCKET', '2017')
    toon(w(162, 'refresh'), 'phone', mode='feed', title='PULL TO REFRESH')
    toon(ls(163), 'phone', mode='badges', b_at='like', title="YOU DON'T KNOW WHAT'S COMING")
    toon(ls(164), 'phone', mode='slot', pull_at='unpredictable', title='UNPREDICTABLE REWARD')
    photo(ls(165), 'Facebook_Like_Button', bg='blur', top='NOVEMBER 2017', top_at='november', rot=-1.6)
    photo(w(165, 'facebook'), 'Sean_Parker_2011', bg='blur', label="SEAN PARKER · FACEBOOK'S FOUNDING PRESIDENT", label_at='sean', rot=1.4, maxh=720)
    quote(w(165, 'said'), 'How do we consume as much of your time and conscious attention as possible?', 'SEAN PARKER, 2017', hl=['time', 'attention'], img=F('Sean_Parker_6256555049'), credit=CR(F('Sean_Parker_6256555049')))
    vid(ls(166), 4917, ss=2.0, mv='in', label='LIKES · COMMENTS', label_at='likes')
    quote(w(166, 'in'), "We need to sort of give you a little dopamine hit every once in a while.", 'SEAN PARKER, 2017', hl=['dopamine', 'hit'])
    quote(ls(167), "It's a social-validation feedback loop…", 'SEAN PARKER, 2017', hl=['social-validation'], size=72)
    quote(w(167, 'exploiting'), "…exploiting a vulnerability in human psychology.", 'SEAN PARKER, 2017', hl=['vulnerability'], size=72, bg='maroon')
    quote(ls(168), "God only knows what it's doing to our children's brains.", 'SEAN PARKER, 2017', hl=["children's", 'brains'], bg='maroon', size=70)
    vid(ls(169), 4917, ss=5.0, mv='in', label='A FEW WEEKS LATER', label_at='weeks')
    photo(w(169, 'chamath'), 'Chamath_Palihapitiya_2016', bg='blur', label='CHAMATH PALIHAPITIYA · FORMER FACEBOOK EXECUTIVE', label_at='chamath', rot=-1.3, maxh=720)
    quote(ls(170), 'The short-term, dopamine-driven feedback loops that we have created…', 'CHAMATH PALIHAPITIYA, 2017', hl=['dopamine-driven'], size=66)
    big(w(170, 'are'), [('…ARE DESTROYING', RED, 170, 'destroying'), ('HOW SOCIETY WORKS.', WHITE, 130, 'society')], bg='dark')
    big(ls(171), [('"TREMENDOUS', WHITE, 150, 'tremendous'), ('GUILT."', RED, 260, 'guilt')], bg='dark')
    toon(ls(172), 'phone', mode='badges', b_at='notifications', title='NOTIFICATIONS · RED BADGES')
    toon(w(172, 'autoplay'), 'phone', mode='feed', title='AUTOPLAY · INFINITE SCROLL')
    vid(ls(173), 39780, ss=3.0, mv='in', label='WHAT COMES NEXT?', label_at='next')
    vid(ls(174), 4773, ss=10.0, mv='in', label='SCIENTISTS STILL DEBATE', label_at='debate')
    vid(w(174, 'social'), 4801, ss=10.0, mv='in')
    big(w(174, 'the', 0), [('MORE COMPLICATED', WHITE, 130), ('THAN A HEADLINE', YEL, 170, 'headline')], bg='navy')
    sh(ls(175), 'photos', items=[dict(img=F('Sean_Parker_2011'), label='SEAN PARKER', at=0.0), dict(img=F('Chamath_Palihapitiya_2016'), label='CHAMATH PALIHAPITIYA', at=0.4)],
       bg='gridglow', maxh=560, title='THEY SAID IT OUT LOUD', credit='Photos: Wikimedia Commons (CC BY-SA)')
    vid(ls(176), 402, ss=8.0, mv='in', grade='cold')
    mol(w(176, 'is'), title='THE VILLAIN?', title_at=0.0, stamp='VILLAIN?', stamp_at='villain', stamp_xy=(W / 2 + 420, H / 2 + 220), stamp_size=110)

    # ------------------------------------------------------------ #12 THE DOPAMINE TRAP
    item(ls(177), 12, 'TODAY', 'THE DOPAMINE TRAP', '2021')
    photo(w(177, 'anna'), 'Stanford_University_Main_Quad', bg='blur', label='DR. ANNA LEMBKE · STANFORD', label_at='anna', rot=1.3)
    toon(w(177, 'balance'), 'balance', mode='tip', hit_at=99, title='PLEASURE / PAIN')
    vid(ls(178), 4384, ss=3.0, mv='in', label='A RUSH OF PLEASURE', label_at='rush')
    toon(w(178, 'the'), 'balance', mode='tip', hit_at=0.0, title='THE BRAIN PUSHES BACK')
    vid(ls(179), 10384, ss=1.0, mv='in', label='THE SECOND COOKIE', label_at='second')
    vid(w(179, 'why', 1), 4701, ss=8.0, mv='in', label='THE CRASH', label_at='crash')
    toon(ls(180), 'balance', mode='stuck', title='STUCK ON THE PAIN SIDE')
    vid(ls(181), 4401, ss=4.0, mv='in', label='CHEAPER · CLOSER', label_at='cheaper')
    vid(w(181, 'food'), 31155, ss=2.0, mv='in', label='FOOD DELIVERY', label_at='food')
    vid(w(181, 'online'), 42125, ss=2.0, mv='in', label='ONLINE SHOPPING', label_at='online')
    vid(w(181, 'endless'), 43385, ss=5.0, mv='in', label='ENDLESS VIDEOS', label_at='endless')
    vid(ls(182), 51399, ss=3.0, mv='in', label='ANXIOUS · RESTLESS', label_at='anxious')
    vid(w(182, 'empty'), 43846, ss=10.0, mv='in')
    big(ls(183), [('HER BOOK', WHITE, 90), ('DOPAMINE NATION', YEL, 190, 'dopamine')], bg='navy')
    stat(w(183, 'about'), [('~1 MONTH', 'AWAY FROM IT', YEL, 'month')], size=210, xshift=60)
    toon(w(183, 'to'), 'balance', mode='reset', title='LET THE BALANCE RESET')
    mol(ls(184), title='DOPAMINE', title_at=0.0, stamp='NOT EVIL', stamp_at='evil', stamp_xy=(W / 2 + 420, H / 2 + 220), stamp_size=110, stamp_color=GREEN)
    toon(ls(185), 'figure', seq=[('frozen', 0.0)], label="WITHOUT IT, YOU COULDN'T MOVE")
    vid(w(185, 'you', 1), 372, ss=4.0, mv='in', label="YOU WOULDN'T EAT", label_at='eat')
    vid(w(185, 'you', 2), 39780, ss=1.0, mv='in', label="YOU WOULDN'T GET OUT OF BED", label_at='bed')
    vid(ls(186), 1944, ss=10.0, mv='in', label='HUNT · EXPLORE · SURVIVE', label_at='hunt')
    vid(w(186, 'explore'), 3128, ss=6.0, mv='r')
    mol(ls(187), title='THE REASON YOU WANT', title_size=100, title_at=0.0, formula='ANYTHING AT ALL', formula_at='anything')
    big(ls(188), [("THAT'S EXACTLY WHAT MAKES IT", WHITE, 80), ('SO DANGEROUS.', RED, 230, 'dangerous')], bg='dark', flash=True)
    big(ls(189), [('WHOEVER CONTROLS', WHITE, 120), ('WHAT YOU WANT', YEL, 160, 'want'), ('CONTROLS YOU.', RED, 210, 'you', )], bg='maroon')

    # ------------------------------------------------------------ OUTRO
    vid(ls(190), 4801, ss=8.0, mv='in')
    vcard(w(190, 'remember'), SPR, 50.0, top='1954', top_at='1954', cap=True)
    toon(w(190, 'until'), 'rat', mode='exhaust', ex_at='exhausted')
    toon(ls(191), 'phone', mode='slot', pull_at='lever', title='YOUR LEVER FITS IN YOUR POCKET')
    mol(ls(192), title='A LITTLE DOPAMINE HIT?', title_size=100, title_at=0.0)
    sh(w(192, 'subscribe', off=-0.6), 'outro', sub_at='subscribe', credit='Music: Kevin MacLeod (incompetech.com), CC BY 4.0')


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
        if d > 3.6 and s['type'] not in ('toon_title', 'outro'): flag = '  <<< LONG'
        if d < 0.9: flag = '  <<< SHORT'
        if flag: bad += 1
        print(f"{s['start']:7.2f} {d:5.2f} {s['type']:14s} {str(s.get('clip') or os.path.basename(str(s.get('img', ''))) or s.get('l2', '') or s.get('title', ''))[:40]}{flag}")
    print(len(shots), 'shots; avg', T.TOTAL / len(shots), 'flagged', bad)
