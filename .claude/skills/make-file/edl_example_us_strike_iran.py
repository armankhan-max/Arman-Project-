"""Shot list for 'Is the US About to Strike Iran? Here's What You'd See'.
All times wrapped in Abs() are absolute timeline seconds and are converted to shot-relative on build()."""
import json, os
import timing as T

S = os.environ.get('VIDEO_WORK')

class Abs(float):
    pass

def L(i, off=0.0): return Abs(T.line_start(i) + off)
def E(i, off=0.0): return Abs(T.line_end(i) + off)
def Wd(i, key, occ=0, off=0.0): return Abs(T.word_time(i, key, occ) + off)
def CH(sec, off=0.0): return Abs(T.CH_START[sec] + off)

MON = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC']
def sdate(name):
    m = json.load(open(f'{S}/assets/sat/{name}.json'))['date']
    y, mo, d = m.split('-')
    return f'{int(d)} {MON[int(mo) - 1]} {y}'
def SAT(name):   # standard chrome for a Sentinel-2 still
    return dict(tl=f'SENTINEL-2 · {sdate(name)}', bl=f'REAL · CONTAINS MODIFIED COPERNICUS SENTINEL DATA {sdate(name)[-4:]}')
EOX = dict(tl='SENTINEL-2 CLOUDLESS 2016', bl='REAL · SENTINEL-2 CLOUDLESS 2016 BY EOX (CC BY 4.0) · MODIFIED COPERNICUS DATA')
NE = 'MAP · NATURAL EARTH'
RECON = dict(tr='RECONSTRUCTION', tr_color='#9AA3AD')

SHOTS = []
def sh(start, type_, **kw):
    SHOTS.append(dict(start=float(start), type=type_, **kw))

# --------------------------------------------------------------- handy places (lon, lat)
IRAN_C = (53.5, 32.5)
TEHRAN = (51.39, 35.69); ISFAHAN = (51.83, 32.6); NATANZ = (51.73, 33.72); FORDOW = (50.99, 34.88)
BAGHDAD = (44.39, 33.30); JERUSALEM = (35.21, 31.77); BEIRUT = (35.50, 33.89)
WHITEMAN = (-93.55, 38.73); GUAM = (144.8, 13.4); DIEGO = (72.41, -7.31)
AL_UDEID = (51.31, 25.12); KUWAIT = (47.98, 29.37); BAHRAIN = (50.55, 26.07); JORDAN_B = (36.78, 31.83); PSAB = (47.58, 24.06)
HORMUZ = (56.4, 26.55); KHARG = (50.31, 29.24); BANDAR = (56.27, 27.18); WASH = (-77.04, 38.9)
SSEA = (62.5, 20.5)

def build_list():
    SHOTS.clear()
    # =========================================================== COLD OPEN
    sh(0.0, 'map', v0=(61.5, 21.6, 9), v1=(57.5, 27.0, 40), hl=('IRN',), hl_at=1.6, date='14 DEC 2026', bl=NE, tr='POSITIONS ILLUSTRATIVE',
       ships=[dict(ll=(61.2, 22.6), at=Wd(0, 'Three'), hd=305, sz=26), dict(ll=(62.6, 20.4), at=Wd(0, 'Three', off=0.25), hd=300, sz=26),
              dict(ll=(59.6, 21.4), at=Wd(0, 'Three', off=0.5), hd=310, sz=26)],
       pins=[dict(ll=IRAN_C, text='IRAN', at=1.8, dot=False, side='c', size=40)])
    sh(L(1, -0.15), 'quote', head_l='ANALYSIS · NOV 2026', head_r='INTERVIEW · TRANSCRIPT',
       quote='"The only time that we see the US concentrating three aircraft carriers in one particular region is ahead of major combat operations."',
       hl='major combat operations', src='MEGAN SUTCLIFFE, SIBYLLINE · TO THE NATIONAL, 6 NOV 2026', type_at=L(2, -0.3), type_end=E(2, -0.2), size=40, h=360,
       bgimg='eox_gulf')
    sh(L(3, -0.15), 'sat', img='natanz_2026', z=(1.05, 1.5), c0=(0.45, 0.45), c1=(0.41, 0.5), **SAT('natanz_2026'),
       labels=[dict(u=0.40, v=0.52, text='Pickaxe Mountain', sub='Kuh-e Kolang Gaz La', at=Wd(4, 'mountain'), lead=(60, -70))])
    sh(L(5, -0.15), 'map', v0=(35.2, 31.6, 9), v1=(35.0, 31.6, 7), hl=('ISR',), hl_at=0.2, bl=NE, date='13 DEC 2026',
       title=dict(text='"It\'s going to be up to them."', sub='The President, asked whether Israel should resume strikes', at=0.3, size=54))
    sh(L(6, -0.15), 'recon', sky='night', lights=True, seed=3, **RECON, tl='IRAN · NIGHT')
    sh(L(7, -0.15), 'map', v0=(-77.0, 38.9, 7), v1=(-77.03, 38.9, 3.2), bl=NE, hl=('USA',), hl_at=99,
       pins=[dict(ll=WASH, text='Washington', sub='a few rooms', at=0.4)])
    sh(L(8, -0.15), 'text', rows=[('A STRIKE THIS BIG', 70, '#FFFFFF'), ("CAN'T BE HIDDEN.", 70, '#E5432F')], at=0.1)
    sh(L(9, -0.15), 'map', v0=(-35, 42, 95), v1=(-30, 43, 82), bl=NE, tr='ILLUSTRATIVE',
       swarm=dict(n=26, srcs=[(-76, 39), (-72, 42), (-80, 34)], dsts=[(-6, 37), (7, 49), (0.5, 52)], at=0.1, stagger=0.06, dur=3.0))
    sh(L(10, -0.15), 'b2', sky='dusk', planes=[dict(x0=W_ * 0.25, y0=H_ * 0.4, x1=W_ * 0.42, y1=H_ * 0.37, sz=80)], **RECON)
    sh(Wd(10, 'sea', off=-0.08), 'map', v0=(61, 21, 14), v1=(61.2, 21, 11), ships=[dict(ll=(61.2, 21.0), at=0.0, hd=300, sz=30)], bl=NE)
    sh(Wd(10, 'space', off=-0.08), 'sat', img='al_udeid', z=(1.3, 1.45), c0=(0.45, 0.45), **SAT('al_udeid'))
    sh(L(11, -0.15), 'sat', img='pickaxe_2026', z=(1.0, 1.35), c0=(0.47, 0.45), c1=(0.45, 0.46), grade='sat', **SAT('pickaxe_2026'))
    sh(L(12, -0.1), 'title', img='natanz_2026')

    # =========================================================== FILE 01 · THE TELLS
    sh(CH('c1'), 'chapter', num='FILE 01 / 05', title='THE TELLS', sub='WHAT CAME BEFORE')
    sh(L(14, -0.15), 'sat', img='fordow_big_pre', z=(1.0, 1.18), c0=(0.6, 0.5), **SAT('fordow_big_pre'),
       labels=[dict(u=0.63, v=0.52, text='Fordow', sub='enrichment plant', at=0.5)])
    sh(L(15, -0.15), 'text', rows=[('JUNE 2025', 150, '#F2A43A', 600)], sub='TWELVE-DAY WAR', at=0.05)
    sh(L(16, -0.15), 'quote', head_l='ON THE RECORD · 19 JUN 2025', head_r='STATEMENT · TRANSCRIPT',
       quote='"I will make my decision whether or not to go within the next two weeks."', hl='within the next two weeks',
       src='PRESIDENT TRUMP · STATEMENT READ AT THE WHITE HOUSE', type_at=0.35, type_end=E(16, -0.3), size=46, h=300)
    sh(L(17, -0.15), 'map', v0=(-76, 39, 22), v1=(-70, 40, 30), bl=NE, date='MID-JUNE 2025', tr='ILLUSTRATIVE',
       swarm=dict(n=12, srcs=[(-76, 39), (-72, 42), (-80, 34)], dsts=[(-6, 37), (7, 49), (0.5, 52)], at=0.2, stagger=0.12, dur=6.0))
    sh(L(18, -0.15), 'map', v0=(-38, 43, 100), v1=(-30, 44, 88), bl=NE, date='MID-JUNE 2025', tr='ILLUSTRATIVE · ROUTES',
       swarm=dict(n=30, srcs=[(-76, 39), (-72, 42), (-80, 34)], dsts=[(-6, 37), (7, 49), (0.5, 52)], at=0.0, stagger=0.1, dur=3.2),
       counter=dict(n=30, prefix='≈', label='US TANKERS EASTBOUND · AS REPORTED', at=Wd(18, 'thirty', off=-0.6), dur=1.2))
    sh(L(19, -0.15), 'map', v0=(3, 46, 24), v1=(4, 46, 19), bl=NE, tr='ILLUSTRATIVE · FLIGHT TRACKER VIEW',
       traffic=dict(n=150, box=(-12, 34, 20, 58), seed=4, size=6),
       swarm=dict(n=9, srcs=[(-20, 45)], dsts=[(7, 49), (-6, 37), (0.5, 52)], at=0.0, stagger=0.15, dur=2.6, isz=10))
    sh(L(20, -0.15), 'text', rows=[('TELL 01', 30, '#F2A43A'), ('TANKERS', 120, '#FFFFFF', 600)], at=0.05)
    sh(L(21, -0.15), 'b2', sky='day', planes=[dict(x0=W_ * 0.2, y0=H_ * 0.42, x1=W_ * 0.5, y1=H_ * 0.36, sz=95)], horizon=False,
       name='LONG RANGE', name_sub='NEEDS AIR REFUELING', **RECON)
    sh(L(22, -0.15), 'text', rows=[('TELL 02', 30, '#F2A43A'), ('CARRIERS', 120, '#FFFFFF', 600)], at=0.05)
    sh(L(23, -0.15), 'map', v0=(90, 15, 62), v1=(86, 16, 58), bl=NE, date='JUNE 2025', tr='ROUTE ILLUSTRATIVE',
       routes=[dict(a=(114, 13), b=(63, 18), at=0.3, dur=3.4, icon='ship', isz=16, curve=0.08, color='#E39A3B')],
       pins=[dict(ll=(114, 13), text='USS Nimitz', sub='South China Sea', at=0.2)])
    sh(L(24, -0.15), 'text', rows=[('TELL 03', 30, '#F2A43A'), ('DIPLOMATS', 120, '#FFFFFF', 600)], at=0.05)
    sh(L(25, -0.15), 'map', v0=(46, 32, 20), v1=(44.6, 33.2, 9), hl=('IRQ',), hl_at=0.3, bl=NE, date='11 JUN 2025',
       pins=[dict(ll=BAGHDAD, text='US Embassy Baghdad', sub='non-emergency staff ordered out', at=0.8)])
    sh(L(26, -0.15), 'stat', value='2 DAYS', count=False, color='#E5432F', label='"TWO WEEKS" TURNED OUT TO BE', sub='19 JUNE → 21 JUNE 2025', at=Wd(26, 'two', 1, -0.2), label_at=0.2)
    sh(L(27, -0.15), 'sat', img='whiteman', z=(1.0, 1.25), c0=(0.55, 0.5), **SAT('whiteman'),
       labels=[dict(u=0.6, v=0.45, text='Whiteman Air Force Base', sub='Missouri · home of the B-2', at=Wd(27, 'Whiteman'), lead=(70, -90))])
    sh(L(28, -0.15), 'map', v0=(-125, 33, 80), v1=(-130, 30, 88), bl=NE, tr='ROUTE ILLUSTRATIVE',
       routes=[dict(a=WHITEMAN, b=(-165, 22), at=0.4, dur=4.0, icon='b2', isz=16, curve=-0.12, color='#9AA3AD')],
       pins=[dict(ll=WHITEMAN, text='Whiteman AFB', at=0.2), dict(ll=(-165, 22), text='Decoy', sub='flew west, in plain view', at=Wd(29, 'decoy', off=-0.1), color='#E5432F')])
    sh(L(30, -0.15), 'map', v0=(-25, 30, 150), v1=(-15, 32, 140), bl=NE, tr='ROUTE ILLUSTRATIVE',
       routes=[dict(a=WHITEMAN, b=FORDOW, at=0.3, dur=4.6, icon='b2', isz=18, curve=0.12, color='#F2A43A')],
       pins=[dict(ll=WHITEMAN, text='Missouri', at=0.2), dict(ll=FORDOW, text='Fordow', sub='≈18 hours later', at=Wd(30, 'eighteen', off=0.2))])
    sh(L(31, -0.15), 'recon', sky='night', seed=7, flashes=[dict(x=W_ * 0.55, at=Wd(31, 'hit'))], tl='22 JUN 2025 · ≈02:10 IRAN TIME', **RECON)
    sh(L(32, -0.15), 'grid', head='GBU-57 · MASSIVE ORDNANCE PENETRATOR · FIRST COMBAT USE', icon='bomb', cols=7, size=110, gap=56,
       groups=[(12, '#F2A43A', Wd(32, 'Fourteen'), '12 · FORDOW'), (2, '#5CCFE6', Wd(32, 'Fourteen', off=0.72), '2 · NATANZ')],
       label_y=[H_ - 170, H_ - 110], stagger=0.06)
    sh(L(34, -0.15), 'map', v0=(57, 26.5, 20), v1=(55.5, 28, 17), hl=('IRN',), hl_at=0.1, bl=NE, tr='ROUTES ILLUSTRATIVE', date='22 JUN 2025',
       arcs=[dict(a=(61.0, 22.6), b=ISFAHAN, at=Wd(34, 'fired', off=-0.2), n=24, stagger=0.08, dur=2.0, curve=0.15, color='#F2A43A')],
       pins=[dict(ll=ISFAHAN, text='Isfahan', at=0.3), dict(ll=(61.0, 22.6), text='US submarine', sub='Tomahawks · 2 dozen+', at=0.6, side='l')])
    sh(L(35, -0.15), 'stat', value=125, suffix='+', label='AIRCRAFT', sub='OPERATION MIDNIGHT HAMMER · PENTAGON BRIEFING', at=0.05)
    sh(L(36, -0.15), 'quote', head_l='PENTAGON BRIEFING · 22 JUN 2025', head_r='TRANSCRIPT',
       quote='"Iran\'s fighters did not fly, and it appears that Iran\'s surface-to-air missile systems did not see us."', hl='did not see us',
       src='GEN. DAN CAINE · CHAIRMAN OF THE JOINT CHIEFS OF STAFF', type_at=0.35, type_end=E(36, -0.3), size=42, h=330, bgimg='fordow_big')
    sh(L(37, -0.15), 'text', rows=[('FEBRUARY 2026', 130, '#F2A43A', 600)], sub='EIGHT MONTHS LATER', at=0.05)
    sh(L(38, -0.15), 'map', v0=(60, 21, 22), v1=(61, 21, 18), bl=NE, date='JAN 2026', tr='POSITION ILLUSTRATIVE',
       routes=[dict(a=(68, 10), b=(61.5, 21.5), at=0.0, dur=1.6, icon='ship', isz=18, curve=0.05, color='#E39A3B')],
       pins=[dict(ll=(61.5, 21.5), text='Carrier strike group', sub='January 2026', at=0.9)])
    sh(L(39, -0.15), 'map', v0=(30, 34, 22), v1=(31, 33.5, 18), bl=NE, date='FEB 2026', tr='POSITION ILLUSTRATIVE', hl=('ISR',), hl_at=0.2,
       routes=[dict(a=(14, 36), b=(32.5, 33.2), at=0.0, dur=2.6, icon='ship', isz=18, curve=0.05, color='#E39A3B')],
       pins=[dict(ll=(32.5, 33.2), text='Second carrier', sub='Eastern Mediterranean', at=Wd(39, 'eastern'), side='l')])
    sh(L(40, -0.15), 'map', v0=(40, 32, 26), v1=(39, 32.5, 22), bl=NE, date='FEB 2026',
       pins=[dict(ll=BEIRUT, text='Beirut', sub='staff told to leave', at=0.3, side='l'), dict(ll=JERUSALEM, text='Israel', sub='leave if you wish', at=0.9, side='l'),
             dict(ll=BAGHDAD, text='Baghdad', at=1.4)])
    sh(L(41, -0.15), 'map', v0=(53.5, 32.5, 30), v1=(53.5, 32.5, 26), hl=('IRN',), hl_at=0.1, bl=NE, date='22–23 FEB 2026',
       title=dict(text='"LEAVE IRAN"', sub='Several governments urge their citizens to get out', at=0.4, size=60))
    sh(L(42, -0.15), 'recon', sky='night', seed=5, tl='28 FEB 2026', **RECON,
       streaks=[dict(x=W_ * 0.3, at=0.3, dx=-160), dict(x=W_ * 0.62, at=0.9, dx=140), dict(x=W_ * 0.45, at=1.6, dx=60)],
       flashes=[dict(x=W_ * 0.7, at=Wd(42, 'struck'))])
    sh(L(43, -0.15), 'sat', img='tehran', grade='satdim', z=(1.0, 1.15), c0=(0.5, 0.5), **SAT('tehran'),
       title=dict(text='The war never really ended', sub='28 Feb 2026 → today', at=0.4, size=56))
    sh(L(44, -0.15), 'text', rows=[('THE TELLS', 60, '#F2A43A')], y=200, at=0.05, nocam=True,
       extra=[dict(text='01   TANKERS MOVING', y=360, x=520, at=L(45, -0.1), size=58),
              dict(text='02   BOMBERS MOVING', y=470, x=520, at=L(46, -0.1), size=58),
              dict(text='03   CARRIERS GATHERING', y=580, x=520, at=L(47, -0.1), size=58),
              dict(text='04   DIPLOMATS LEAVING', y=690, x=520, at=L(48, -0.1), size=58),
              dict(text="05   A PRESIDENT WHO \"HASN'T DECIDED\"", y=800, x=520, at=L(49, 0.1), size=58, color='#F2A43A')])

    # =========================================================== FILE 02 · DECEMBER
    sh(CH('c2'), 'chapter', num='FILE 02 / 05', title='DECEMBER', sub='WHERE THINGS STAND')
    sh(L(50, -0.15), 'sat', img='eox_gulf', z=(1.0, 1.15), c0=(0.55, 0.55), c1=(0.62, 0.62), grade='cool', **EOX,
       labels=[dict(u=0.35, v=0.28, text='Iran', dot=False, at=0.3, size=40)])
    sh(L(52, -0.15), 'map', v0=(64, 15, 34), v1=(62.5, 19, 24), bl=NE, date='16 NOV 2026', tr='ROUTE ILLUSTRATIVE', hl=('IRN',), hl_at=0.1,
       routes=[dict(a=(72, 6), b=(62.5, 20.5), at=0.2, dur=3.5, icon='ship', isz=18, curve=0.05, color='#E39A3B')],
       pins=[dict(ll=(62.5, 20.5), text='USS Theodore Roosevelt', sub='arrives in the Middle East', at=Wd(52, 'Middle'))])
    sh(L(53, -0.15), 'map', v0=(60.5, 21.5, 26), v1=(60.8, 21.0, 22), bl=NE, date='DEC 2026', tr='POSITIONS ILLUSTRATIVE', hl=('IRN',), hl_at=0,
       ships=[dict(ll=(62.5, 20.5), at=0.0, hd=300, text='Theodore Roosevelt', sub='since Nov'),
              dict(ll=(59.3, 23.6), at=Wd(53, 'Bush', off=-0.3), hd=315, text='George H.W. Bush', sub='since April', side='l'),
              dict(ll=(64.5, 17.0), at=Wd(53, 'Washington', off=-0.4), hd=300, text='George Washington', sub='since August')])
    sh(L(54, -0.15), 'stat', value=3, label='AIRCRAFT CARRIERS', sub='IN THE REGION · AP, NOV 2026', at=0.0, count_dur=0.4, label_at=0.15)
    sh(L(55, -0.15), 'stat', value=144, prefix='UP TO ', label='STRIKE FIGHTERS', sub='THREE AIR WINGS COMBINED · THE NATIONAL', at=0.1, size=170)
    sh(L(56, -0.15), 'quote', head_l='ANALYSIS · NOV 2026', head_r='INTERVIEW · TRANSCRIPT',
       quote='"This should not be read as a sign of imminent combat commitment."', hl='should not be read',
       src='LYNETTE NUSBACHER · STRATEGIST · TO THE NATIONAL', type_at=0.3, type_end=E(56, -0.1), size=46, h=300)
    sh(L(57, -0.15), 'text', rows=[('A REPLACEMENT?', 84, '#FFFFFF'), ('OR A MESSAGE.', 84, '#F2A43A')], at=0.05)
    sh(L(58, -0.15), 'sat', img='bandar_abbas', z=(1.05, 1.25), c0=(0.45, 0.6), **SAT('bandar_abbas'),
       labels=[dict(u=0.3, v=0.62, text='Bandar Abbas', sub="Iran's biggest port", at=0.3, lead=(60, -80))])
    sh(L(59, -0.15), 'map', v0=(55.5, 26, 13), v1=(56.5, 25.5, 10), bl=NE, date='SINCE 13 APR 2026', tr='BLOCKADE LINE ILLUSTRATIVE', hl=('IRN',), hl_at=0,
       routes=[dict(a=(56.6, 24.4), b=(61.5, 25.0), at=0.4, dur=1.4, color='#E5432F', dash=True, head=False, curve=0.0, w=3)],
       ships=[dict(ll=(57.8, 24.6), at=1.0, hd=60, sz=14), dict(ll=(59.0, 24.8), at=1.3, hd=80, sz=14), dict(ll=(60.4, 24.9), at=1.6, hd=100, sz=14)],
       pins=[dict(ll=BANDAR, text='Bandar Abbas', at=0.2), dict(ll=(59.0, 24.3), text='US naval blockade', sub='paused in summer, reinstated in July', at=Wd(59, 'stopping'), side='c', dot=False)])
    sh(L(60, -0.15), 'sat', img='kharg_2026', z=(1.1, 1.35), c0=(0.5, 0.5), **SAT('kharg_2026'),
       labels=[dict(u=0.52, v=0.25, text='Kharg Island', sub="Iran's main oil terminal", at=0.3, lead=(80, -40))],
       title=dict(text='No oil loaded since late August', sub='US Treasury, December 2026', at=Wd(60, 'loaded'), size=50))
    sh(L(61, -0.15), 'recon', sky='night', seed=11, streaks=[dict(x=W_ * 0.5, at=0.2, dx=200, dur=2.0)], **RECON)
    sh(L(62, -0.15), 'map', v0=(50, 28, 13), v1=(49.5, 28, 11), bl=NE, date='NOV–DEC 2026', tr='ROUTES ILLUSTRATIVE', hl=('IRN',), hl_at=0,
       arcs=[dict(a=(51.5, 29.8), b=KUWAIT, at=0.3, n=3, stagger=0.25, dur=1.6, curve=-0.2, color='#F2A43A'),
             dict(a=(52.5, 28.0), b=BAHRAIN, at=0.8, n=3, stagger=0.25, dur=1.4, curve=-0.2, color='#F2A43A')],
       pins=[dict(ll=KUWAIT, text='Kuwait', at=Wd(62, 'Kuwait'), side='l'), dict(ll=BAHRAIN, text='Bahrain', at=Wd(62, 'Bahrain'), side='l')])
    sh(L(63, -0.15), 'sat', img='eox_hormuz', z=(1.0, 1.15), c0=(0.5, 0.45), grade='cool', **EOX,
       labels=[dict(u=0.52, v=0.30, text='Strait of Hormuz', at=0.3, dot=False, size=38)],
       craters=[])
    sh(L(64, -0.15), 'text', rows=[('THEN THERE ARE', 56, '#9AA3AD'), ('THE WORDS.', 110, '#FFFFFF', 600)], at=0.05)
    sh(L(65, -0.15), 'quote', head_l='RADIO INTERVIEW · NOV 2026', head_r='TRANSCRIPT',
       quote='"If something does not work out, I would not hesitate."', hl='I would not hesitate',
       src='PRESIDENT TRUMP · TO HUGH HEWITT · AS REPORTED BY AP', type_at=0.3, type_end=E(65, -0.2), size=48, h=290)
    sh(L(66, -0.15), 'text', rows=[('9 DECEMBER 2026', 110, '#F2A43A', 600)], sub='WHITE HOUSE · HANUKKAH EVENT', at=0.05)
    sh(L(67, -0.15), 'quote', head_l='ON THE RECORD · 9 DEC 2026', head_r='REMARKS · TRANSCRIPT',
       quote='"We did sites that nobody thought were accessible. They\'re gone. And we perhaps have another one to do. Pickaxe Mountain."',
       hl='Pickaxe Mountain', src='PRESIDENT TRUMP · WHITE HOUSE · VIA IRAN INTERNATIONAL', type_at=0.3, type_end=E(69, -0.1), size=44, h=360,
       bgimg='pickaxe_2026')
    sh(L(70, -0.15), 'quote', head_l='13 DEC 2026 · ASKED IF ISRAEL SHOULD RESUME STRIKES', head_r='TRANSCRIPT',
       quote='"It\'s going to be up to them."', hl='up to them', src='PRESIDENT TRUMP · FLORIDA · VIA THE JERUSALEM POST',
       type_at=Wd(70, 'said', 0, -0.4), type_end=E(70, -0.1), size=56, h=270)
    sh(L(71, -0.15), 'text', rows=[('WILL AMERICA JOIN?', 96, '#FFFFFF', 600)], sub='HE WOULD NOT SAY', at=0.05)
    sh(L(72, -0.15), 'map', v0=(35.2, 31.7, 7), v1=(35.2, 31.7, 5), hl=('ISR',), hl_at=0, bl=NE, date='DEC 2026',
       pins=[dict(ll=JERUSALEM, text='Gadi Eisenkot', sub="Israel's new leader", at=Wd(72, 'Gadi', off=-0.2), side='l', lead=(-60, -60))],
       title=dict(text='Intelligence "does not justify an urgent attack"', sub='As reported, Israeli media', at=Wd(72, 'intelligence', off=-0.2), size=48))
    sh(L(73, -0.15), 'text', rows=[("WHAT'S MISSING?", 110, '#F2A43A', 600)], at=0.05)
    sh(L(74, -0.15), 'map', v0=(-38, 43, 100), v1=(-34, 44, 92), bl=NE, date='14 DEC 2026', tr='ILLUSTRATIVE',
       traffic=dict(n=50, box=(-75, 30, 10, 58), seed=9, size=6, speed=2.0),
       title=dict(text='No tanker surge reported', sub='No public reports as of mid-December', at=0.5, size=54))
    sh(L(75, -0.15), 'sat', img='diego_1', z=(1.1, 1.4), c0=(0.45, 0.45), **SAT('diego_1'),
       labels=[dict(u=0.42, v=0.52, text='Diego Garcia', sub='Indian Ocean · US-UK base', at=0.3, lead=(80, 90))],
       title=dict(text='No bomber buildup reported', sub='Image from 2024 · for location only', at=Wd(75, 'bombers'), size=50))
    sh(L(76, -0.15), 'map', v0=(44.4, 33.3, 12), v1=(44.4, 33.3, 8), hl=('IRQ',), hl_at=0, bl=NE, date='14 DEC 2026',
       pins=[dict(ll=BAGHDAD, text='No new ordered departure', sub='as of 14 Dec 2026', at=0.3)])
    sh(L(77, -0.15), 'text', bg='black', rows=[('NOT YET.', 120, '#FFFFFF', 600)], at=0.05)

    # =========================================================== FILE 03 · THE MOUNTAIN
    sh(CH('c3'), 'chapter', num='FILE 03 / 05', title='THE MOUNTAIN', sub='KUH-E KOLANG GAZ LA')
    TG = (-300, 150)
    CROP = (10, 130, 45, 245)
    sh(L(78, -0.15), 'terrain', dem='pickaxe', crop=CROP, target=TG, az=(-35, -10), el=(30, 24), dist=(7800, 6400), build=True,
       tr='TERRAIN · COPERNICUS DEM GLO-30', tr_color='#5CCFE6', head=dict(text='TARGET #1', tag='EXHIBIT A', at=Wd(78, 'first')))
    sh(L(79, -0.15), 'sat', img='pickaxe_2026', z=(1.15, 1.35), c0=(0.45, 0.46), grade='satdim', **SAT('pickaxe_2026'),
       center=dict(rows=[('KUH-E KOLANG GAZ LA', 96, '#FFFFFF', 600)], at=Wd(79, 'Kuh', off=-0.1), sub='KOLANG = PICKAXE'))
    sh(L(81, -0.15), 'sat', img='natanz_2026', z=(1.0, 1.3), c0=(0.45, 0.42), **SAT('natanz_2026'),
       labels=[dict(u=0.47, v=0.32, text='Natanz', sub='enrichment site', at=Wd(81, 'Natanz', off=-0.2), lead=(90, -60)),
               dict(u=0.40, v=0.52, text='Pickaxe Mountain', sub='≈2 km south', at=Wd(81, 'two', off=-0.1), lead=(-80, 90), side='l')])
    sh(L(82, -0.15), 'sat', img='pickaxe_2026', z=(1.6, 2.4), c0=(0.6, 0.15), c1=(0.62, 0.14), **SAT('pickaxe_2026'),
       boxes=[dict(u0=0.56, v0=0.08, u1=0.68, v1=0.22, label='NATANZ · ASSEMBLY HALL DESTROYED JULY 2020', at=Wd(82, 'explosion', off=-0.1))])
    sh(L(83, -0.15), 'sat', img='pickaxe_2018', z=(1.3, 1.36), c0=(0.45, 0.46), **SAT('pickaxe_2018'), year=dict(text='2018', at=0.1))
    sh(L(84, -0.15), 'sat', img='pickaxe_2019', z=(1.36, 1.4), c0=(0.45, 0.46), **SAT('pickaxe_2019'), year=dict(text='2019', at=0.0))
    sh(L(85, -0.15), 'sat', img='pickaxe_2021', z=(1.4, 1.44), c0=(0.45, 0.46), **SAT('pickaxe_2021'), year=dict(text='2021', at=0.0))
    sh(L(86, -0.15), 'sat', img='pickaxe_2025', z=(1.44, 1.55), c0=(0.45, 0.46), **SAT('pickaxe_2025'), year=dict(text='2025', at=0.0),
       labels=[dict(u=0.36, v=0.40, text='West pair', at=Wd(86, 'four', off=-0.1), lead=(-70, -70), side='l'),
               dict(u=0.535, v=0.46, text='East pair', at=Wd(86, 'four', off=0.2), lead=(70, -80))])
    sh(L(87, -0.15), 'profile', dem='pickaxe', row=0.63, crop=CROP,
       ann=[dict(kind='ridge', text='RIDGE', at=0.3),
            dict(kind='depth', m=100, text='≥100 M', sub='ISIS ESTIMATE', at=Wd(87, 'hundred', off=-0.3), color='#E5432F'),
            dict(kind='hall', m=110, x0=-700, x1=500, text='HALLS · LAYOUT UNKNOWN', at=Wd(87, 'halls', off=-0.2)),
            dict(kind='depth', m=0.1, text='', at=99)])
    sh(L(88, -0.15), 'bars', head='HOW DEEP · METRES OF ROCK OVERHEAD', max=110, full=1150, y0=330, gap=170,
       rows=[dict(name='GBU-57 · public depth figure', v=60, color='#5CCFE6', txt='≈60 M', at=0.1, note='US Air Force · "up to 200 ft"'),
             dict(name='Fordow · bombed June 2025', v=85, color='#F2A43A', txt='80–90 M', at=0.8, note='as reported'),
             dict(name='Pickaxe Mountain', v=105, color='#E5432F', txt='≥100 M', at=1.5, solid=0.75, note='ISIS estimate')])
    sh(L(89, -0.15), 'terrain', dem='fordow', target=(0, -100), az=(-20, 5), el=(26, 22), dist=(4200, 3600), exag=3.4,
       tr='ILLUSTRATION OF PENTAGON ACCOUNT', tr_color='#F2A43A', head=dict(text='DOWN THE VENTS', tag='JUNE 2025 · FORDOW'),
       tunnels=[dict(pts=[(-900, -200, 85), (600, -200, 85)], at=0.1, dur=0.8)],
       shafts=[dict(x=-250, y=-200, depth=85, at=Wd(89, 'ventilation', off=-0.3)), dict(x=250, y=-200, depth=85, at=Wd(89, 'ventilation', off=-0.1))],
       bombs=[dict(x=-250, y=-200, depth=80, at=Wd(89, 'one', off=-0.1) + i * 0.45, dur=0.5) for i in range(4)])
    sh(L(90, -0.15), 'terrain', dem='pickaxe', crop=CROP, target=TG, az=(15, 30), el=(26, 28), dist=(6200, 5400),
       tr='ILLUSTRATIVE · LAYOUT UNKNOWN', tr_color='#F2A43A',
       tunnels=[dict(pts=[(-1250, 300, 60), (-700, 200, 100), (-200, 150, 110), (250, 250, 70)], at=0.0, dur=1.2)],
       shafts=[dict(x=0, y=150, depth=110, at=Wd(90, 'probable', off=-0.2))],
       labels=[dict(x=0, y=150, depth=0, up=120, text='Probable shaft', sub='ISIS analysis', at=Wd(90, 'probable'), lead=(60, -60))])
    sh(L(91, -0.15), 'sat', img='pickaxe_2026', z=(2.0, 2.6), c0=(0.5, 0.46), c1=(0.53, 0.47), **SAT('pickaxe_2026'),
       boxes=[dict(u0=0.515, v0=0.385, u1=0.565, v1=0.445, label='BLOCKED · EARTH', at=Wd(91, 'two', off=-0.1)),
              dict(u0=0.52, v0=0.49, u1=0.57, v1=0.55, label='BLOCKED · EARTH', at=Wd(91, 'packed', off=-0.1))])
    sh(L(92, -0.15), 'stat', value='0', count=False, color='#E5432F', size=230, label='IAEA INSPECTOR VISITS INSIDE', sub='PICKAXE MOUNTAIN', at=0.05, label_at=0.3,
       bg='pickaxe_2026')
    sh(L(94, -0.15), 'text', rows=[('THE URANIUM', 110, '#5CCFE6', 600)], at=0.05)
    sh(L(95, -0.15), 'text', rows=[('THE UN NUCLEAR WATCHDOG', 76, '#FFFFFF'), ('LAST VERIFIED COUNT · BEFORE THE WAR', 34, '#9AA3AD', 400)], at=0.05)
    sh(Wd(95, 'four', off=-0.45), 'stat', value=440, prefix='≈', suffix=' KG', label='URANIUM ENRICHED TO 60%', sub='IAEA · LAST VERIFIED COUNT · FEB 2026', at=0.1, label_at=Wd(95, 'enriched', off=-0.3), count_dur=1.4)
    sh(L(96, -0.15), 'grid', head='IF ENRICHED FURTHER · ROUGH ESTIMATE', icon='bomb', cols=5, size=110, gap=60,
       groups=[(10, '#F2A43A', Wd(96, 'enough', off=-0.2), '≈10 WEAPONS')], label_y=[H_ - 220], stagger=0.07)
    sh(L(97, -0.15), 'text', rows=[('WHEREABOUTS:', 70, '#FFFFFF'), ('UNVERIFIED', 120, '#E5432F', 600)], at=0.05)
    sh(L(98, -0.15), 'sat', img='isfahan', z=(1.05, 1.3), c0=(0.45, 0.6), **SAT('isfahan'),
       labels=[dict(u=0.48, v=0.86, text='Isfahan nuclear site', at=0.2, lead=(90, -40))],
       boxes=[dict(u0=0.18, v0=0.3, u1=0.6, v1=0.78, label='TUNNELS · LIKELY LOCATION, PER IAEA CHIEF', at=Wd(98, 'tunnels', off=-0.2))])
    sh(L(99, -0.15), 'sat', img='pickaxe_2026', z=(1.3, 1.5), c0=(0.45, 0.46), **SAT('pickaxe_2026'),
       labels=[dict(u=0.45, v=0.48, text='Pickaxe Mountain', sub='per Israeli officials, via CNN', at=Wd(99, 'Pickaxe', off=-0.3), lead=(80, -90))])
    sh(L(100, -0.15), 'text', rows=[('"BASELESS"', 120, '#FFFFFF', 600)], sub="IRAN'S RESPONSE", at=0.05)

    # =========================================================== FILE 04 · THE NIGHT
    sh(CH('c4'), 'chapter', num='FILE 04 / 05', title='THE NIGHT', sub='IF THE ORDER COMES')
    sh(L(101, -0.15), 'recon', sky='night', seed=13, lights=True, **RECON)
    sh(L(102, -0.15), 'text', bg='black', rows=[('ALMOST NOTHING.', 100, '#FFFFFF', 600)], sub='UNTIL IT IS OVER', at=0.1)
    sh(L(103, -0.15), 'map', v0=(46, 30, 34), v1=(47, 30, 30), bl=NE, tr='ILLUSTRATIVE · FLIGHT TRACKER VIEW', hl=('IRN', 'IRQ'), hl_at=99,
       traffic=dict(n=190, box=(30, 18, 64, 42), seed=6, size=6, fade_box=(38, 23.5, 62, 38.5), fade_at=Wd(103, 'empty', off=-0.2)))
    sh(L(104, -0.15), 'map', v0=(53.5, 32.5, 30), v1=(53.5, 32.5, 27), hl2=('IRN',), hl_at=0.1, bl=NE, tr='ILLUSTRATIVE',
       title=dict(text='Airspace closed', sub='a likely first sign', at=0.3, size=60))
    sh(L(105, -0.15), 'b2', sky='night', planes=[dict(x0=W_ * 0.3, y0=H_ * 0.32, x1=W_ * 0.5, y1=H_ * 0.3, sz=75)], **RECON)
    sh(L(106, -0.15), 'map', v0=(56, 28, 22), v1=(55, 29, 19), hl=('IRN',), hl_at=0, bl=NE, tr='ILLUSTRATIVE',
       arcs=[dict(a=(60.5, 23.2), b=(53.0, 30.5), at=0.3, n=10, stagger=0.12, dur=2.2, curve=0.12, color='#F2A43A', seed=3),
             dict(a=(53.5, 25.8), b=(51.0, 33.0), at=1.0, n=10, stagger=0.12, dur=2.2, curve=-0.1, color='#F2A43A', seed=4)],
       pins=[dict(ll=(60.5, 23.2), text='Submarines · destroyers', at=0.2)])
    sh(L(107, -0.15), 'b2', sky='night', planes=[dict(x0=W_ * 0.15, y0=H_ * 0.22, x1=W_ * 0.4, y1=H_ * 0.2, sz=55),
                                                 dict(x0=W_ * 0.27, y0=H_ * 0.3, x1=W_ * 0.52, y1=H_ * 0.28, sz=55)], horizon=True, **RECON)
    sh(L(108, -0.15), 'bomb', name='GBU-57', name_sub='MASSIVE ORDNANCE PENETRATOR', spec_y=560,
       specs=[dict(k='CARRIED BY', v='B-2 · TWO EACH', at=Wd(108, 'two', off=-0.2)),
              dict(k='WEIGHT', v='30,000 LB', at=Wd(109, 'Thirty', off=-0.2)),
              dict(k='GUIDANCE', v='GPS', at=Wd(109, 'GPS', off=-0.3)),
              dict(k='LENGTH', v='20.5 FT', at=Wd(109, 'GPS', off=0.3))])
    sh(L(110, -0.15), 'bomb', xray_at=0.3, L=(1180, 1260), spec_y=600,
       specs=[dict(k='EXPLOSIVE FILL', v='≈5,300 LB', at=0.6, color='#F2A43A'), dict(k='THE REST', v='HARDENED STEEL', at=Wd(111, 'hardened', off=-0.2))],
       bottom=dict(text='BUILT TO GO OFF INSIDE', at=Wd(111, 'before', off=-0.2)))
    sh(L(112, -0.15), 'layers', layers=[('EARTH', '#4A3826', 90), ('ROCK', '#3A332D', 150), ('GRANITE', '#55504A', 230), ('VOID · TUNNEL', '#0B0E12', 70), ('ROCK', '#3A332D', 120)],
       drop_at=0.3, drop_dur=1.6, stop_y=660, head='PENETRATION · SCHEMATIC', note='NO SURFACE FIREBALL · THE BLAST HAPPENS UNDERGROUND')
    sh(L(114, -0.15), 'sat', img='pickaxe_2026', grade='cool', z=(1.3, 1.55), c0=(0.47, 0.46), tl='THE NEXT MORNING', bl='REAL IMAGE · COPERNICUS SENTINEL-2 · 12 NOV 2026')
    sh(L(115, -0.15), 'sat', img='pickaxe_2026', grade='cool', z=(1.8, 2.2), c0=(0.49, 0.46), tl='THE NEXT MORNING', tr='ILLUSTRATIVE · NOT REAL DAMAGE', tr_color='#F2A43A',
       bl='BASE IMAGE · COPERNICUS SENTINEL-2 · 12 NOV 2026',
       craters=[dict(u=0.50 + dx, v=0.47 + dy, at=0.4 + i * 0.25, r=7) for i, (dx, dy) in enumerate([(0, 0), (0.008, 0.006), (-0.006, 0.008), (0.004, -0.007), (-0.009, -0.004), (0.011, -0.002)])])
    sh(L(116, -0.15), 'sat', img='pickaxe_2026', grade='cool', z=(2.4, 2.7), c0=(0.53, 0.47), tl='THE NEXT MORNING', tr='ILLUSTRATIVE', tr_color='#F2A43A',
       bl='BASE IMAGE · COPERNICUS SENTINEL-2 · 12 NOV 2026',
       boxes=[dict(u0=0.515, v0=0.385, u1=0.565, v1=0.445, label='COLLAPSED?', at=0.2), dict(u0=0.52, v0=0.49, u1=0.57, v1=0.55, label='COLLAPSED?', at=0.5)])
    sh(L(117, -0.15), 'sat', img='fordow_big', z=(1.1, 1.3), c0=(0.65, 0.48), **SAT('fordow_big'),
       labels=[dict(u=0.63, v=0.52, text='Fordow', sub='8 days after the strike', at=0.3, lead=(80, -80))])
    sh(L(118, -0.15), 'sat', img='fordow_big', z=(1.5, 1.7), c0=(0.68, 0.45), tr='CRATERS ILLUSTRATIVE', tr_color='#F2A43A', bl='BASE IMAGE · COPERNICUS SENTINEL-2 · 30 JUN 2025',
       craters=[dict(u=0.69 + dx, v=0.43 + dy, at=0.2 + i * 0.2, r=8) for i, (dx, dy) in enumerate([(0, 0), (0.012, 0.004), (-0.01, 0.01), (0.03, 0.02), (0.042, 0.024), (0.02, 0.03)])])
    sh(L(119, -0.15), 'map', v0=(51, 29, 34), v1=(52, 29, 38), hl=('IRN',), hl_at=0, bl=NE,
       rings=[dict(ll=(52.0, 32.0), r_deg=8, at=0.4, color='#E5432F'), dict(ll=(52.0, 32.0), r_deg=14, at=1.0, color='#E5432F')])

    # =========================================================== FILE 05 · THE ANSWER
    sh(CH('c5'), 'chapter', num='FILE 05 / 05', title='THE ANSWER', sub="WHAT IRAN DOES NEXT")
    sh(L(120, -0.15), 'map', v0=(52, 28.5, 14), v1=(51.6, 27.5, 11), hl=('IRN',), hl_at=0, hl2=('QAT',), bl=NE, date='23 JUN 2025', tr='ROUTES ILLUSTRATIVE',
       arcs=[dict(a=(53.5, 30.0), b=AL_UDEID, at=Wd(120, 'fourteen', off=-0.1), n=14, stagger=0.1, dur=1.8, curve=-0.18, color='#E5432F', intercepted=13, seed=8)],
       pins=[dict(ll=AL_UDEID, text='Al Udeid', sub='Qatar', at=Wd(120, 'Al', off=-0.1), side='l')])
    sh(Wd(120, 'largest', off=-0.15), 'sat', img='al_udeid', z=(1.1, 1.3), c0=(0.5, 0.5), **SAT('al_udeid'),
       labels=[dict(u=0.5, v=0.45, text='Al Udeid Air Base', sub='largest US base in the Middle East', at=0.1, lead=(90, -80))])
    sh(L(121, -0.15), 'text', rows=[('ADVANCE WARNING', 96, '#FFFFFF', 600)], sub='IRAN TOLD QATAR BEFORE IT FIRED · AS REPORTED', at=0.05)
    sh(L(122, -0.15), 'stat', value='13 / 14', count=False, color='#5CCFE6', label='MISSILES INTERCEPTED', sub='NO ONE KILLED', at=0.05)
    sh(L(123, -0.15), 'text', rows=[('CEASEFIRE', 120, '#F2A43A', 600)], sub='24 JUNE 2025', at=0.05)
    sh(L(124, -0.15), 'recon', sky='night', seed=21, tl='2026', **RECON,
       streaks=[dict(x=W_ * (0.2 + 0.12 * i), at=0.1 + 0.25 * i, dx=(-1) ** i * 120) for i in range(6)])
    sh(L(125, -0.15), 'map', v0=(45, 29, 30), v1=(45, 29.5, 27), hl=('IRN',), hl_at=0, bl=NE, tr='ROUTES ILLUSTRATIVE',
       arcs=[dict(a=(48.5, 33.5), b=(34.9, 31.6), at=0.1, n=8, stagger=0.12, dur=1.8, curve=-0.18, color='#E5432F', seed=2),
             dict(a=(52.0, 28.5), b=(50.5, 25.8), at=Wd(125, 'Gulf', off=-0.6), n=6, stagger=0.1, dur=1.2, curve=-0.2, color='#F2A43A', seed=5),
             dict(a=(54.5, 27.5), b=(54.4, 24.4), at=Wd(125, 'Gulf', off=-0.4), n=5, stagger=0.1, dur=1.2, curve=0.2, color='#F2A43A', seed=6)],
       pins=[dict(ll=(34.9, 31.6), text='Israel', at=0.4, side='l')])
    sh(L(126, -0.15), 'map', v0=(42.5, 28.5, 18), v1=(42.5, 28.5, 16), bl=NE, date='2026',
       pins=[dict(ll=KUWAIT, text='Kuwait', at=Wd(126, 'Kuwait', off=-0.1), color='#E5432F'),
             dict(ll=JORDAN_B, text='Jordan', at=Wd(126, 'Jordan', off=-0.1), color='#E5432F', side='l'),
             dict(ll=PSAB, text='Saudi Arabia', at=Wd(126, 'Saudi', off=-0.1), color='#E5432F')])
    sh(L(127, -0.15), 'sat', img='eox_hormuz', z=(1.05, 1.25), c0=(0.5, 0.45), grade='cool', **EOX,
       labels=[dict(u=0.52, v=0.30, text='Strait of Hormuz', sub='≈ one fifth of the world\'s oil', at=0.3, dot=False, size=40)])
    sh(L(128, -0.15), 'bars', head='SHIPPING THROUGH THE STRAIT OF HORMUZ · INDEXED', max=100, full=1150, y0=420, gap=190,
       rows=[dict(name='Before the war', v=100, color='#9AA3AD', txt='100', at=0.1),
             dict(name='November 2026', v=35, color='#E5432F', txt='≈35', at=Wd(128, 'two', off=-0.3), note='≈65% below pre-war level · as reported')])
    sh(L(129, -0.15), 'map', v0=(50, 32, 60), v1=(50, 32, 70), hl=('IRN',), hl_at=0, bl=NE, date='7 NOV 2026',
       rings=[dict(ll=(53.5, 32.5), r_deg=22, at=0.2, color='#F2A43A')],
       title=dict(text='2,000 km limit lifted', sub="Iran's self-imposed missile range cap", at=Wd(129, 'limit', off=-0.2), size=54))
    sh(L(130, -0.15), 'grid', head='HIGHLY ENRICHED URANIUM · LOCATION UNVERIFIED', icon='can', cols=9, size=96, gap=40,
       groups=[(18, '#5CCFE6', 0.1, '')], stagger=0.05)
    sh(L(131, -0.15), 'text', bg='black', rows=[('THE GAMBLE', 120, '#FFFFFF', 600)], at=0.05)
    sh(L(132, -0.15), 'terrain', dem='pickaxe', crop=CROP, target=TG, az=(40, 20), el=(28, 24), dist=(6400, 5600),
       tr='ILLUSTRATIVE', tr_color='#F2A43A',
       tunnels=[dict(pts=[(-1250, 300, 60), (-700, 200, 100), (-200, 150, 110), (250, 250, 70)], at=0.0, dur=0.6)],
       shafts=[dict(x=0, y=150, depth=110, at=0.0)],
       bombs=[dict(x=0, y=150, depth=100, at=0.6 + i * 0.5, dur=0.5) for i in range(4)],
       bottom=dict(text='SET BACK FOR YEARS?', at=Wd(132, 'years', off=-0.4)))
    sh(L(133, -0.15), 'recon', sky='dusk', seed=4, **RECON,
       title=dict(text='Or nothing left to lose?', at=Wd(133, 'nothing', off=-0.2), size=56))

    # =========================================================== THE CHECKLIST
    sh(CH('outro'), 'chapter', num='AS OF 14 DEC 2026', title='THE CHECKLIST')
    sh(L(134, -0.15), 'sat', img='natanz_2026', grade='satdim', z=(1.2, 1.3), c0=(0.45, 0.45), **SAT('natanz_2026'),
       center=dict(rows=[('IS THE US ABOUT', 92, '#FFFFFF', 600), ('TO STRIKE IRAN?', 92, '#FFFFFF', 600)], at=0.1))
    sh(L(135, -0.15), 'checklist', y0=290, gap=110,
       rows=[dict(text='Carriers gathered', status='YES · 3', color='#F2A43A', at=L(136, -0.1), st_at=L(137, -0.05)),
             dict(text='A target named out loud', status='YES', color='#F2A43A', at=L(138, -0.1), st_at=L(139, -0.05)),
             dict(text='Tankers crossing the Atlantic', status='NOT PUBLICLY', color='#9AA3AD', at=L(140, -0.1), st_at=L(141, -0.05)),
             dict(text='Bombers moving forward', status='NOT PUBLICLY', color='#9AA3AD', at=L(142, -0.1), st_at=L(143, -0.05)),
             dict(text='Diplomats leaving', status='NO', color='#5CCFE6', at=L(144, -0.1), st_at=L(145, -0.05)),
             dict(text='"Not my call"', status='YES', color='#E5432F', at=L(146, -0.1), st_at=Wd(146, 'call', off=0.1))])
    sh(L(147, -0.15), 'quote', head_l='JUNE 2025', head_r='REMEMBER',
       quote='"...within the next two weeks."', hl='two weeks', src='THE STRIKES CAME TWO DAYS LATER', type_at=0.2, type_end=1.4, size=60, h=260)
    sh(L(148, -0.15), 'map', v0=(-30, 42, 110), v1=(-24, 43, 100), bl=NE, tr='ILLUSTRATIVE',
       swarm=dict(n=24, srcs=[(-76, 39), (-72, 42), (-80, 34)], dsts=[(-6, 37), (7, 49), (0.5, 52)], at=0.0, stagger=0.06, dur=2.4))
    sh(Wd(149, 'tankers', off=-0.15), 'map', v0=(-20, 45, 40), v1=(-18, 45, 36), bl=NE,
       swarm=dict(n=12, srcs=[(-40, 42)], dsts=[(0, 48)], at=0.0, stagger=0.08, dur=1.4))
    sh(Wd(149, 'bombers', off=-0.15), 'b2', sky='dusk', planes=[dict(x0=W_ * 0.35, y0=H_ * 0.4, x1=W_ * 0.5, y1=H_ * 0.38, sz=85)], **RECON)
    sh(Wd(149, 'empty', off=-0.15), 'map', v0=(47, 30, 30), v1=(47, 30, 27), bl=NE, tr='ILLUSTRATIVE',
       traffic=dict(n=190, box=(30, 18, 64, 42), seed=6, size=6, fade_box=(38, 23.5, 62, 38.5), fade_at=0.3))
    sh(Wd(149, 'know', off=-0.25), 'sat', img='pickaxe_2026', z=(1.1, 1.2), c0=(0.45, 0.46), **SAT('pickaxe_2026'))
    sh(L(150, -0.15), 'outro', img='pickaxe_2026', end_at=E(151, 0.5) , sub_at=Wd(151, 'subscribe', off=-0.1))

W_, H_ = 1920, 1080

def _conv(v, st):
    if isinstance(v, Abs): return float(v) - st
    if isinstance(v, dict): return {k: _conv(x, st) for k, x in v.items()}
    if isinstance(v, list): return [_conv(x, st) for x in v]
    if isinstance(v, tuple): return tuple(_conv(x, st) for x in v)
    return v

def build():
    build_list()
    shots = sorted(SHOTS, key=lambda s: s['start'])
    out = []
    for i, s in enumerate(shots):
        st = s['start']
        en = shots[i + 1]['start'] if i + 1 < len(shots) else T.TOTAL
        s2 = {k: (_conv(v, st) if k not in ('start',) else v) for k, v in s.items()}
        s2['start'], s2['end'] = st, en
        out.append(s2)
    return out

if __name__ == '__main__':
    sh_ = build()
    import collections
    print(len(sh_), 'shots; total', round(T.TOTAL, 1))
    durs = [s['end'] - s['start'] for s in sh_]
    print('avg', round(sum(durs) / len(durs), 2), 'max', round(max(durs), 2), 'min', round(min(durs), 2))
    for s in sh_:
        d = s['end'] - s['start']
        if d > 7.5 or d < 0.6: print(f"  {s['start']:7.2f} {d:5.2f} {s['type']}")
    print(collections.Counter(s['type'] for s in sh_))
