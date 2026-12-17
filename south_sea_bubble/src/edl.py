"""Timeline + shot list for 'The Dark Story of the South Sea Bubble'."""
import json, os, sys, random
sys.path.insert(0, os.path.dirname(__file__))
from core import WK
A = f'{WK}/assets'
L = json.load(open(f'{WK}/build/lines.json'))
CRED = json.load(open(f'{A}/img/credits.json'))

GAP = float(os.environ.get('GAP', 0.95))
CHAP = 3.8
CH_TITLES = {
    'ch1': ('CHAPTER I', 'A Nation Drowning in Debt'), 'ch2': ('CHAPTER II', 'The Company of Dreams'),
    'ch3': ('CHAPTER III', 'The Asiento'), 'ch4': ('CHAPTER IV', 'Paris Goes Mad'),
    'ch5': ('CHAPTER V', 'The Greatest Deal in History'), 'ch6': ('CHAPTER VI', 'Everybody Is Buying'),
    'ch7': ('CHAPTER VII', 'A Bubble for Everything'), 'ch8': ('CHAPTER VIII', 'The Turn'),
    'ch9': ('CHAPTER IX', 'Ruin'), 'ch10': ('CHAPTER X', 'The Green Book'),
    'ch11': ('CHAPTER XI', 'Judgement'), 'ch12': ('CHAPTER XII', 'What the Bubble Left Behind'),
}
CH_BG = {'ch1': ('tower_hollar', 'sepia'), 'ch2': ('rex_hollar', 'sepia'), 'ch3': ('vdv1', 'sepia'), 'ch4': ('l_lawstreet', 'sepia'),
         'ch5': ('commons_walpole', 'sepia'), 'ch6': ('l_jonathans', 'sepia'), 'ch7': ('hog_emblem', 'sepia'), 'ch8': ('storm3', 'sepia'),
         'ch9': ('rake8', 'sepia'), 'ch10': ('commons_cttee', 'sepia'), 'ch11': ('l_tower', 'sepia'), 'ch12': ('ssh_dividend', 'warm')}

# ---------------------------------------------------------------- timeline
t = 1.0
starts = []
prev = None
chapters = []
for i, l in enumerate(L):
    if l['sec'] != prev and l['sec'] in CH_TITLES:
        t += 0.3
        chapters.append((l['sec'], t, t + CHAP)); t += CHAP + 0.25
    if l['sec'] == 'title' and prev != 'title':
        t += 0.4
    starts.append(t)
    g = GAP
    if l['text'].endswith('?') or len(l['text']) < 30: g += 0.15
    t += l['dur'] + g
    if l['sec'] == 'title': t += 1.8
    prev = l['sec']
TOTAL = t + 6.5   # outro tail

def ls(i): return starts[i]

def find(sub):
    m = [i for i, l in enumerate(L) if sub in l['text']]
    assert len(m) >= 1, sub
    return m[0]

# ---------------------------------------------------------------- helpers
def exists(name):
    for d in ('img', 'mk'):
        for e in ('.jpg', '.mp4', '.png'):
            p = f'{A}/{d}/{name}{e}'
            if os.path.exists(p) and os.path.getsize(p) > 20000: return True
    return False

def credit(name):
    c = CRED.get(name)
    if not c: return None
    if c['src'] == 'Library of Congress': return 'Library of Congress'
    if c['src'].startswith('The Metropolitan'): return 'The Metropolitan Museum of Art'
    lic = (c.get('license') or '').strip()
    if lic.startswith(('cc0', 'pdm')): return None
    who = (c.get('creator') or 'Wikimedia Commons').strip()[:40]
    return f'{who} / Wikimedia Commons, CC {lic.upper()}'

MVS = ['in', 'l2r', 'out', 'r2l', 'inl', 'up', 'inr', 'down']
_mv = [0]
def nextmv():
    _mv[0] += 1; return MVS[_mv[0] % len(MVS)]

CROPS = {'mansion': [0.03, 0.08, 0.46, 0.84], 'l_walpole': [0.2, 0.15, 0.6, 0.62], 'l_newton4': [0.22, 0.12, 0.56, 0.6],
         'newton_met': [0.3, 0.22, 0.4, 0.42], 'anne_guinea': [0.12, 0.12, 0.76, 0.76], 'anne_half': [0.14, 0.14, 0.72, 0.72],
         'george_2g': [0.14, 0.14, 0.72, 0.72], 'wm_2g': [0.1, 0.08, 0.8, 0.84], 'portobello': [0.2, 0.2, 0.6, 0.6],
         'rex_wyon': [0.12, 0.12, 0.76, 0.76], 'l_bank1832': [0.0, 0.3, 1.0, 0.36], 'l_harley2': [0.1, 0.05, 0.8, 0.8],
         'stockjobber': [0.08, 0.05, 0.84, 0.48], 'kip1720': [0.3, 0.0, 0.45, 1.0], 'l_george1': [0.1, 0.1, 0.8, 0.72],
         'l_philip': [0.05, 0.05, 0.9, 0.8]}
PORTRAITS = {'l_harley', 'l_harley2', 'l_walpole', 'l_walpole2', 'l_george1', 'l_newton', 'l_newton2', 'l_newton3', 'l_newton4',
             'l_philip', 'l_philip2', 'swift', 'l_law', 'l_hogarth', 'stockjobber', 'l_funeral', 'l_mirrour', 'l_missi', 'l_eklips',
             'l_bank1832', 'anne_guinea', 'anne_half', 'george_2g', 'wm_2g', 'jamesii_2g', 'portobello', 'rex_wyon', 'l_colossus',
             'boys_candle', 'candle_woman', 'l_devil', 'l_lawstreet2', 'stpauls_girtin', 'l_actionist', 'gin', 'beer', 'guild_hall', 'backh2'}

def I(src, g='sepia', mv=None, **kw):
    d = {'k': 'img', 'src': src, 'g': g, 'mv': mv or nextmv()}
    if src in CROPS: d['crop'] = CROPS[src]
    d.update(kw); return d
def C_(src, g='warm', mv=None, **kw): return I(src, g, mv, **kw)
def F(src, g='sepia', **kw):
    d = {'k': 'img', 'src': src, 'g': g, 'frame': True}
    if src in CROPS: d['crop'] = CROPS[src]
    d.update(kw); return d
def V(src, g='none', off=0.0, **kw):
    d = {'k': 'vid', 'src': src, 'g': g, 'off': off}; d.update(kw); return d
def CHART(vals, labs, fmt, title='', bars=False, rng=None, mark=None, col='#E0533F'):
    d = {'k': 'chart', 'vals': vals, 'labs': labs, 'fmt': fmt, 'title': title, 'bars': bars, 'mark': mark, 'col': col}
    if rng: d['range'] = rng
    return d
def NUM(num, cap='', gold=True, count=None, **kw): return {'t': 'number', 'num': num, 'cap': cap, 'gold': gold, 'count': count, **kw}
def DATE(d1, d2=''): return {'t': 'date', 'd1': d1, 'd2': d2}
def LAB(label, pt=(960, 600), at=None): return {'t': 'label', 'label': label, 'pt': pt, 'pos': at or (pt[0] + 260, pt[1] - 190)}
def CAP(c): return {'t': 'caption', 'cap': c}
def Q(q, by='', ital=False): return {'t': 'quote', 'q': q, 'by': by, 'ital': ital}
def ov(shot, *o):
    s = dict(shot); s['ov'] = list(o); return s
def MAP(view, pts, hi=(), title='', route=True, bend=0.22):
    return {'k': 'map', 'view': view, 'pts': pts, 'hi': list(hi), 'title': title, 'route': route, 'bend': bend}
def PANEL(src, title, items, g='sepia'):
    d = {'k': 'panel', 'src': src, 'title': title, 'items': items, 'g': g}
    if src in CROPS: d['crop'] = CROPS[src]
    return d
def PAIR(*items): return {'k': 'pair', 'items': [(s, g, CROPS.get(s), lab) for (s, g, lab) in items]}
def DOC(head, body, hl='', hlt=1.0): return {'k': 'doc', 'head': head, 'body': body, 'hl': hl, 'hlt': hlt}

# places
LDN = (-0.09, 51.51); PAR = (2.35, 48.86); AMS = (4.9, 52.37); MAD = (-3.7, 40.42); UTR = (5.12, 52.09); HAN = (9.73, 52.37)
EDI = (-3.19, 55.95); VEN = (12.33, 45.44); BRU = (4.35, 50.85); HAG = (4.3, 52.08); CART = (-75.5, 10.4); PORTO = (-79.65, 9.55)
VERA = (-96.13, 19.17); HAV = (-82.37, 23.13); BA = (-58.38, -34.6); JAM = (-76.8, 18.0); BARB = (-59.6, 13.1); GC = (-1.24, 5.1)
POT = (-65.75, -19.58); ORI = (-62.0, 8.6); TDF = (-68.3, -54.8); GRL = (-45.0, 68.0); NOLA = (-90.07, 29.95); NORF = (1.0, 52.7)
KENT = (0.9, 51.2); SEV = (-5.98, 37.39); CAD = (-6.29, 36.53)
def p(xy, label='', side='r'): return (xy[0], xy[1], label, side)
EUROPE = (-14, 35, 22, 58)
NWEU = (-8, 46, 14, 57)
ATL = (-100, -40, 20, 62)
SAM = (-100, -58, -25, 22)
CARIB = (-100, 5, -55, 30)

# ---------------------------------------------------------------- pools (fallback visuals per chapter)
LONDON18 = [I('ldn_hollar'), I('tower_hollar'), I('rex_hollar'), C_('joli'), C_('wbridge2'), I('l_panorama'), I('kip1720'), I('ldn_rowl', 'warm'),
            I('westhall'), I('l_deptford'), C_('stpauls_girtin', 'warm')]
POOL = {
 'cold': [I('l_jonathans'), I('hog_scheme'), I('l_ssb'), I('l_street'), I('rex_hollar'), I('emblem2'), V('4264', 'warm'), I('l_quinq'),
          C_('ssh_dividend'), I('storm2'), I('l_inventeur'), I('rake4')],
 'ch1': [I('tower_hollar'), I('ldn_hollar'), I('hollar_dutch'), I('backh'), C_('joli'), I('westhall'), C_('wbridge2'), I('l_panorama'),
         I('vdv2'), C_('boe_engr', 'sepia'), I('hog_lottery'), I('brest', 'warm'), I('commons_old'), I('kip1720')],
 'ch2': [I('rex_hollar2'), C_('ssh_rowl2'), I('hollar_ei'), I('vdv1'), I('port3'), I('l_philip_fleet'), I('backh'), C_('brest'),
         I('ldn_hollar'), I('rex_engr'), I('vdv3'), I('l_deptford'), F('l_gold')],
 'ch3': [I('vdv1'), I('vdv2'), I('port1'), I('port2'), I('backh'), I('storm4'), I('hollar_ei'), I('vernet_toulon'), I('l_philip_fleet'),
         I('vdv3'), I('port3'), I('hollar_dutch'), I('storm1', 'warm')],
 'ch4': [I('l_lawstreet'), I('l_quinq'), I('l_street'), I('l_kei'), F('l_lawstreet2'), I('l_inventeur'), F('l_missi'), I('auction'),
         I('midnight'), F('l_actionist'), I('rake3')],
 'ch5': [I('commons_walpole'), I('l_commons'), I('westhall'), C_('wbridge2'), I('rex_hollar'), C_('ssh_dividend'), I('commons_old'),
         I('auction'), I('l_bambridge', 'warm'), C_('joli'), I('ldn_parl', 'sepia')],
 'ch6': [I('l_jonathans'), I('l_ssb'), I('sw_fair'), I('mayor'), I('rex_hollar2'), I('l_street'), I('hog_scheme'), I('beer'), I('midnight'),
         C_('ssh_rowl2'), I('auction'), I('rake3'), I('l_quinq')],
 'ch7': [I('hog_emblem'), I('l_inventeur'), I('l_eklips'), I('l_kei'), F('stockjobber'), I('hog_lottery'), I('auction'), I('l_quinq'),
         I('l_jonathans'), I('sw_fair'), I('l_mirrour')],
 'ch8': [I('storm1', 'warm'), I('storm2'), I('storm3'), I('storm4'), I('wreck'), I('vernet_burn'), I('piranesi'), I('l_street'),
         I('l_lawstreet'), I('bankrupt_exam', 'warm'), I('rake4')],
 'ch9': [I('rake8'), I('rake4'), I('l_rake'), I('l_poet'), I('gin'), I('tyburn'), I('idle_sea'), I('harlot1'), I('hog_scheme'), I('piranesi'),
         I('bankrupt_exam', 'warm'), I('l_funeral'), I('wreck')],
 'ch10': [I('commons_cttee'), I('l_bambridge', 'warm'), I('piranesi'), I('boys_candle'), I('candle_woman'), I('commons_walpole'), I('westhall'),
          I('hollar_dutch'), I('l_commons'), I('midnight')],
 'ch11': [I('l_tower'), I('tower_hollar'), I('commons_walpole'), I('westhall'), I('l_commons'), I('rake4'), I('tyburn'), C_('wbridge2'),
          I('l_colossus'), I('l_devil'), C_('tower_engr', 'sepia')],
 'ch12': [C_('ssh_dividend'), C_('ssh_rowl2'), I('whale2'), C_('whale'), I('rex_engr'), C_('rex_color'), V('4265'), V('4170'), V('4495'),
          C_('ldn_bank'), I('boe_bw', 'bw'), V('4264'), I('l_ssb'), C_('thames_color')],
 'outro': [I('l_ssb')],
}

# ---------------------------------------------------------------- explicit shots for key lines
S = {}
def at(sub, *shots): S[find(sub)] = list(shots)

# cold open
at('In the autumn of 1720', ov(I('rex_hollar', 'sepia', 'in'), DATE('1720', 'The City of London')), I('ldn_hollar', mv='l2r'))
at('It was called Exchange Alley', ov(I('l_jonathans', mv='in'), LAB('Exchange Alley', (900, 560))))
at('For months, it had been packed', I('l_street', mv='inl'), I('hog_scheme', mv='r2l'))
at('Shares in the South Sea Company', ov(C_('ssh_dividend', mv='in'), Q('The South Sea Company')))
at('a single share had cost around 128', ov(I('l_ssb', mv='in'), NUM('£128', 'Price of one South Sea share, January 1720', count=('£', 128, ''))))
at('changing hands for more than one thousand', ov(I('l_quinq', mv='out'), NUM('£1,050', 'The same share, late June 1720', count=('£', 1050, ''))))
at('Fortunes were made in an afternoon', F('wm_2g', 'warm'))
at('Footmen became richer', I('sw_fair', mv='inr'))
at('in a few short weeks, it all fell apart', I('storm3', mv='in'))
at('collapsed to below 200', CHART([128, 330, 550, 1050, 900, 190], ['JAN', 'MAR', 'MAY', 'JUN', 'AUG', 'SEP'], '£{:,.0f}', 'SOUTH SEA STOCK, 1720', rng=(0, 1150), mark=(3, 'PEAK')))
at('Banks failed', I('bankrupt_exam', 'warm', 'in'))
at('Families were ruined', I('rake8', mv='in'))
at('exposed as having taken bribes', I('commons_walpole', mv='inl'))
at('Even Isaac Newton', ov(F('l_newton2'), CAP('Sir Isaac Newton')))
at('barely traded anything at all', I('hollar_ei', mv='l2r'))
at('much darker, and much stranger', I('storm1', 'warm', 'in'))
at('how a nation drowning in debt', I('tower_hollar', mv='l2r'))
at('became a machine for madness', I('hog_emblem', mv='in'))
at('nearly brought down the British state', I('l_ssb', mv='out'))
at('The dark story of the South Sea Bubble', {'k': 'title', 'src': 'l_ssb', 'g': 'sepia', 'h1': 'THE DARK STORY OF THE', 'h2': 'SOUTH SEA BUBBLE', 'h2s': 146,
                                              'h3': 'The bubble that nearly broke Britain, 1711 – 1721'})

# ch1
at('How do you pay for a war?', ov(I('storm4', mv='in'), Q('How do you pay for a war?')))
at('In 1688, England went through', ov(I('westhall', mv='l2r'), DATE('1688', 'The Glorious Revolution')))
at('The Catholic King James the Second', PAIR(('jamesii_2g', 'warm', 'JAMES II'), ('wm_2g', 'warm', 'WILLIAM III')))
at('A long and ruinous war with France', MAP(EUROPE, [p(LDN, 'England'), p(PAR, 'France')], hi=('France',), title='WAR WITH FRANCE', route=False))
at('Wars in the age of sail', I('vernet_burn', mv='in'))
at('Fleets had to be built', I('l_deptford', mv='l2r'))
at('had simply borrowed whatever it could', I('auction', mv='inr'))
at('In 1694, a group of London merchants', ov(I('ldn_hollar', mv='in'), DATE('1694')))
at('one million, two hundred thousand', ov(F('george_2g', 'warm'), NUM('£1.2M', 'Lent to the Crown in 1694', count=('£', 1.2, 'M'))))
at('That company was the Bank of England', ov(C_('boe_engr', 'sepia', 'in'), CAP('The Bank of England')))
at('what we now call the national debt', ov(I('l_panorama', mv='l2r'), Q('The National Debt')))
at('Historians would later call it the Financial Revolution', I('rex_hollar2', mv='in'))
at('Merchants, widows, lawyers', I('mayor', mv='inl'))
at('London, slowly, began to replace Amsterdam', MAP(NWEU, [p(AMS, 'Amsterdam'), p(LDN, 'London', 'l')], title='THE MONEY CAPITAL OF EUROPE', bend=0.25))
at('In 1701, the War of the Spanish Succession', ov(I('vernet_toulon', mv='l2r'), DATE('1701', 'War of the Spanish Succession')))
at('Britain and its allies fought France and Spain', MAP(EUROPE, [p(LDN, 'Britain'), p(PAR, 'France'), p(MAD, 'Spain', 'l')], hi=('France', 'Spain'), title='THE SPANISH SUCCESSION', route=False))
at('By 1710, the government owed', ov(I('hog_lottery', mv='in'), DATE('1710', 'A mountain of debt')))
at('There were unpaid bills', PANEL('hog_lottery', 'A Mess of Debts', ['Unpaid army bills', 'Navy notes', 'Lottery tickets', 'Annuities']))
at('trading at a deep discount', I('auction', mv='in'))
at('In 1710, Queen Anne brought', ov(F('anne_half', 'warm'), CAP('Queen Anne')))
at('Its leading figure was a clever', ov(F('l_harley'), CAP('Robert Harley')))
at('Harley was made Chancellor', PANEL('l_harley2', 'Robert Harley', ['Chancellor of the Exchequer, 1710', 'Leader of the Tories', 'Later Earl of Oxford']))
at('The Bank of England was closely linked', PAIR(('boe_engr', 'sepia', 'THE BANK — WHIGS'), ('l_harley', 'sepia', 'HARLEY — TORIES')))
at('make the Tories, and their friends, rich', F('george_2g', 'warm'))
at('carry a beautiful, exotic name', I('vdv1', mv='l2r'))
at('built, from the very beginning, on a fantasy', I('storm2', mv='in'))

# ch2
at('In the spring of 1711', ov(I('westhall', mv='in'), DATE('1711', 'Harley\'s plan')))
at('A new company would be created', I('rex_hollar2', mv='l2r'))
at('Its official name was', DOC('Charter, 1711', ['The Governor and Company of the merchants of Great Britain, trading to the South Seas and other parts of America, and for encouraging the fishery.'], 'trading to the South Seas', 0.8))
at('Everyone simply called it', ov(C_('ssh_rowl2', mv='in'), Q('The South Sea Company')))
at('around nine million pounds', ov(I('hog_lottery', mv='inr'), NUM('£9M', 'Of government debt swapped for shares', count=('£', 9, 'M'))))
at('at six percent a year', ov(F('anne_half', 'warm'), NUM('6%', 'Interest paid by the Treasury')))
at('Around half a million pounds', ov(C_('ssh_dividend', mv='inl'), NUM('£500,000', 'Every year, guaranteed by the state', count=('£', 500000, ''))))
at('Hundreds of scattered debts', I('rex_engr', 'sepia', 'in'))
at('The magic ingredient', I('l_gold', mv='in'))
at('from the Orinoco River', MAP(SAM, [p(ORI, 'Orinoco'), p(TDF, 'Tierra del Fuego')], hi=('Venezuela', 'Colombia', 'Brazil', 'Peru', 'Bolivia', 'Chile', 'Argentina', 'Ecuador', 'Paraguay', 'Uruguay', 'Guyana', 'Suriname'), title='THE SOUTH SEA MONOPOLY', bend=0.08))
at('Silver and gold', PAIR(('anne_half', 'warm', 'GOLD'), ('george_2g', 'warm', 'GUINEAS')))
at('Spanish galleons had carried', I('l_philip_fleet', mv='l2r'))
at('The mines of Potosi', MAP(SAM, [p(POT, 'Potosí'), p(PORTO, 'Portobelo', 'l')], title='THE SILVER OF POTOSÍ', bend=0.15))
at('Pirates and privateers', I('port1', mv='in'))
at('legally and peacefully, through trade', I('vdv2', mv='l2r'))
at('South America belonged to Spain', ov(F('l_philip'), CAP('Philip V of Spain')))
at('still at war', I('vernet_burn', mv='inr'))
at('something that did not yet exist', I('storm3', mv='in'))
at('His name was John Blunt', ov(I('rex_hollar', mv='in'), Q('John Blunt', 'SCRIVENER, PROMOTER, DIRECTOR')))
at('Blunt was the son of a shoemaker', MAP(NWEU, [p(KENT, 'Kent'), p(LDN, 'London', 'l')], title='FROM KENT TO THE CITY', bend=0.3))
at('utterly fearless with other people', I('midnight', mv='inl'))
at('Sword Blade Company', PANEL('rex_hollar2', 'The Sword Blade Company', ['Founded to make swords', 'Quietly became a bank', 'Banker to the South Sea Company']))
at('Harley himself became the first Governor', ov(F('l_harley2'), CAP('Robert Harley, first Governor')))
at('Very few of them had any real experience', I('hollar_ei', mv='l2r'))
at('never going to be in the South Seas', I('port2', mv='in'))
at('in the trading of its own shares', ov(I('l_jonathans', mv='out'), LAB('Exchange Alley', (960, 560))))

# ch3
at('In 1713, the war finally ended', ov(I('l_philip_fleet', mv='in'), DATE('1713', 'The Treaty of Utrecht')), MAP(NWEU, [p(UTR, 'Utrecht')], title='THE PEACE OF UTRECHT', route=False))
at('a contract known as the Asiento', ov(I('vdv1', mv='in'), Q('The Asiento')))
at('supply the Spanish colonies', MAP(ATL, [p(GC, 'West Africa'), p(CART, 'Spanish America', 'l')], title='THE ASIENTO', bend=0.18))
at('four thousand eight hundred', ov(I('storm4', 'sepia', 'in'), NUM('4,800', 'People a year, for thirty years', count=('', 4800, ''))))
at('One British ship a year', ov(I('backh', mv='l2r'), NUM('500 TONS', 'One trading ship a year', size=160)))
at('handed the Asiento to the South Sea Company', C_('ssh_rowl2', mv='in'))
at('This is the part of the story', I('storm1', 'warm', 'in'))
at('the main trade of the South Sea Company was in human beings', ov(I('vdv3', mv='inl'), Q('The main trade was in human beings.')))
at('on the coast of West Africa', MAP(ATL, [p(LDN, 'London'), p(GC, 'Gold Coast'), p(JAM, 'Jamaica', 'l')], hi=('Ghana',), title='THE TRIANGLE', bend=0.2))
at('crowded, filthy holds', I('storm2', mv='in'))
at('Many died on the voyage', I('wreck', mv='in'))
at('sold in ports like Cartagena', MAP(CARIB, [p(VERA, 'Veracruz'), p(HAV, 'Havana'), p(PORTO, 'Portobelo', 'l'), p(CART, 'Cartagena')], title='SPANISH AMERICA', route=False))
at('from Jamaica and Barbados', MAP(CARIB, [p(JAM, 'Jamaica'), p(BARB, 'Barbados'), p(CART, 'Spanish Main', 'l')], title='THE SHIPPING ROUTES', bend=0.2))
at('Behind every number in those ledgers', DOC('Company ledger, c. 1718', ['Ship from Jamaica to Cartagena.', 'Cargo: so many "pieces".', 'Every entry, a human life.'], 'a human life', 1.6))
at('tens of thousands of people', ov(I('storm3', mv='out'), Q('Tens of thousands of lives.')))
at("The company's directors in London rarely saw", C_('ssh_dividend', mv='in'))
at('ledgers as cargo, prices and losses', I('auction', mv='l2r'))
at('Disease, delays', PANEL('port3', 'Why It Failed', ['Disease', 'Delays', 'Spanish officials', 'Smuggling', 'War']))
at('The first annual trading ship', ov(I('vdv2', mv='l2r'), DATE('1717', 'The first annual ship')))
at('the great trade fair at Portobelo', MAP(CARIB, [p(JAM, 'Jamaica'), p(PORTO, 'Portobelo', 'l')], title='THE FAIR AT PORTOBELO', bend=0.2))
at('Spanish officials delayed the sales', I('port3', mv='inr'))
at('British smugglers', I('port1', mv='l2r'))
at('In 1718, Britain and Spain went to war again', ov(I('vernet_burn', mv='in'), DATE('1718', 'War with Spain again')))
at("Spanish authorities seized", I('vernet_toulon', mv='l2r'))
at('Trade collapsed', I('wreck', mv='in'))
at('King George the First himself', ov(F('l_george1'), CAP('King George I, Governor from 1718')))
at('arrived from Hanover', MAP(NWEU, [p(HAN, 'Hanover'), p(LDN, 'London', 'l')], title='FROM HANOVER', bend=0.25))
at('He spoke little English', F('george_2g', 'warm'))
at('more like an arm of the state', I('rex_hollar', mv='in'))
at('What mattered was whether people believed', ov(I('l_jonathans', mv='inl'), Q('Belief was the product.')))
at('a Scottish gambler', MAP(NWEU, [p(EDI, 'Edinburgh', 'l'), p(PAR, 'Paris')], title='A SCOT IN PARIS', bend=0.3))

# ch4
at('His name was John Law', ov(F('l_law'), CAP('John Law')))
at('born in Edinburgh in 1671', ov(I('l_panorama', mv='l2r'), DATE('1671', 'Born in Edinburgh')))
at('a gambler and a dandy', I('rake3', mv='in'))
at('killed a man in a duel', ov(I('rake4', mv='inr'), DATE('1694', 'A duel, a death sentence, an escape')))
at('wandering across Europe', MAP(EUROPE, [p(LDN, 'London'), p(AMS, 'Amsterdam'), p(PAR, 'Paris'), p(VEN, 'Venice'), p(HAG, 'The Hague', 'l')], title='THE GAMBLER\'S EUROPE', bend=0.15))
at('Trade was wealth', ov(I('hollar_dutch', mv='l2r'), Q('Trade was wealth.')))
at('the best kind of money was paper', DOC('John Law\'s theory', ['Gold and silver are not wealth in themselves.', 'Money should be paper, backed by land, trade and the credit of the nation.'], 'paper', 1.0))
at('King Louis the Fourteenth had died', ov(I('l_kei', mv='in'), DATE('1715', 'Death of Louis XIV')))
at('In 1716, Law was allowed', ov(I('l_lawstreet', mv='in'), DATE('1716', 'Law\'s bank opens in Paris')))
at('territory of Louisiana', MAP(ATL, [p(PAR, 'Paris'), p(NOLA, 'Louisiana', 'l')], title='THE MISSISSIPPI COMPANY', bend=0.2))
at('It became known as the Mississippi Company', ov(F('l_missi'), CAP('The Mississippi Company')))
at('Law merged it with other trading companies', PANEL('l_quinq', 'The System', ['Trading monopolies', 'The royal tax farms', 'The Royal Bank', 'The national debt of France']))
at('And the public went mad', I('l_street', mv='in'))
at('from around five hundred livres', CHART([500, 3000, 5500, 10000], ['MAY 1719', 'AUG', 'OCT', 'DEC 1719'], '{:,.0f}', 'MISSISSIPPI SHARES, LIVRES', rng=(0, 11000), mark=(3, '10,000')))
at('Rue Quincampoix', ov(I('l_quinq', mv='in'), LAB('Rue Quincampoix, Paris', (900, 560))))
at('People rented out windows', F('l_lawstreet2'))
at('A hunchback was said', I('l_kei', mv='inr'))
at('Servants made fortunes', I('l_eklips', mv='in'))
at('Millionaire.', ov(I('l_inventeur', mv='in'), Q('"Millionaire"', 'PARIS, 1719')))
at('Law himself became the most powerful', ov(F('l_law'), CAP('Controller General of Finances')))
at('Dukes and princesses waited', I('midnight', mv='l2r'))
at('In London, the directors of the South Sea Company watched', C_('ssh_rowl2', mv='in'))
at('If France could wipe out', PAIR(('l_quinq', 'sepia', 'PARIS'), ('l_jonathans', 'sepia', 'LONDON')))
at('money would flow out of London', MAP(NWEU, [p(LDN, 'London', 'l'), p(PAR, 'Paris')], title='THE RACE', bend=0.25))
at('John Blunt and his colleagues', I('rex_hollar2', mv='inl'))

# ch5
at('In January 1720, the South Sea Company made', ov(I('commons_walpole', mv='in'), DATE('January 1720', 'An astonishing offer')))
at('Around thirty one million', ov(I('l_commons', mv='inr'), NUM('£31M', 'Of the national debt', count=('£', 31, 'M'))))
at('The holders of government annuities', I('hog_lottery', mv='l2r'))
at('The Bank of England heard about the plan', ov(C_('boe_engr', 'sepia', 'in'), CAP('The Bank of England')))
at('A bidding war broke out', PAIR(('ssh_rowl2', 'warm', 'SOUTH SEA'), ('boe_engr', 'sepia', 'BANK OF ENGLAND')))
at('seven and a half million', ov(I('westhall', mv='in'), NUM('£7.5M', 'The winning bid', count=('£', 7.5, 'M'))))
at('The Bank was beaten', C_('boe_bw', 'bw', 'out'))
at('it looked like a miracle', I('hog_emblem', mv='in'))
at('But there was a trick', ov(I('auction', mv='in'), Q('There was a trick.')))
at('The terms of the exchange were never fixed', DOC('The South Sea scheme', ['The number of new shares given for each £100 of debt was left to the company to decide.', 'The higher the price, the fewer shares it had to give away.'], 'left to the company', 1.2))
at('the higher the share price', CHART([100, 150, 200, 300, 400], ['£100', '£200', '£300', '£400', '£500'], '{:.0f}', 'SHARES LEFT OVER TO SELL', bars=True, rng=(0, 450)))
at('It was a machine that fed on itself', ov(I('hog_emblem', mv='out'), Q('A machine that fed on itself.')))
at('They found them by handing out shares', I('midnight', mv='in'))
at('Fictitious shares', ov(I('l_actionist', 'sepia', 'in'), Q('"Fictitious stock"')))
at('John Aislabie, the Chancellor', PANEL('commons_walpole', 'Fictitious Stock', ['John Aislabie — Chancellor', 'James Craggs the elder', 'James Craggs the younger', 'Charles Stanhope', 'Earl of Sunderland']))
at('Duchess of Kendal', F('george_2g', 'warm'))
at('hundreds of thousands of pounds', ov(I('auction', mv='inl'), NUM('£100,000s', 'In gifts of stock', size=170)))
at('On the seventh of April, 1720', ov(I('westhall', mv='l2r'), DATE('7 April 1720', 'The South Sea Act')))
at('The company now had the legal right', DOC('The South Sea Act, 1720', ['An Act for enabling the South Sea Company to increase their present capital stock and fund, by redeeming such publick debts as are therein mentioned.'], 'redeeming such publick debts', 1.0))
at('climbed from around 128 pounds', CHART([128, 175, 330, 320], ['JAN', 'FEB', 'MAR', 'APR'], '£{:,.0f}', 'SOUTH SEA STOCK, 1720', rng=(0, 1150)))
at('And it had barely started', I('l_jonathans', mv='in'))

# ch6
at('It began to sell new shares', I('rex_hollar2', mv='in'))
at('These were called money subscriptions', ov(C_('ssh_rowl2', mv='in'), Q('Money subscriptions')))
at('The first came on the fourteenth of April', ov(I('rex_hollar', mv='l2r'), NUM('£300', '1st subscription, 14 April', count=('£', 300, ''))))
at('a second subscription was offered', ov(I('l_street', mv='in'), NUM('£400', '2nd subscription, 29 April', count=('£', 400, ''))))
at('You could pay a small first instalment', PANEL('ssh_dividend', 'Buy Now, Pay Later', ['A small first instalment', 'The rest over months', 'Or even years'], g='warm'))
at('It began to lend money to the public', I('auction', mv='inr'))
at('accepted its own shares as security', ov(I('hog_emblem', mv='in'), Q('A loop of money.')))
at('The centre of it all was Exchange Alley', ov(I('l_jonathans', mv='in'), LAB("Jonathan's Coffee House", (900, 520))))
at("Jonathan's and Garraway's", PAIR(('l_jonathans', 'sepia', "JONATHAN'S"), ('midnight', 'sepia', "GARRAWAY'S")))
at('The crowds became so thick', I('l_street', mv='l2r'))
at('Pickpockets worked the crowds', I('sw_fair', mv='in'))
at('Sellers of ribbons', I('beer', mv='inl'))
at('Country squires sold their land', I('mayor', mv='in'))
at('Clergymen invested', I('rake1', mv='inr'))
at('Widows and spinsters', I('harlot1', mv='in'))
at('Footmen, coachmen and maids', I('sw_fair', mv='l2r'))
at('Alexander Pope wrote', I('l_poet', mv='in'))
at('John Gay was given shares', ov(I('l_poet', mv='out'), CAP('John Gay, playwright')))
at('He refused.', I('rake3', mv='in'))
at('In May, the price rose past five hundred', ov(I('l_quinq', mv='in'), NUM('£500', 'May 1720', count=('£', 500, ''))))
at('third money subscription', ov(I('rex_hollar2', mv='l2r'), DATE('17 June 1720', 'The third subscription')))
at('one thousand pounds a share', ov(F('anne_half', 'warm'), NUM('£1,000', 'Per share', count=('£', 1000, ''))))
at('one thousand and fifty pounds', CHART([128, 330, 550, 1050], ['JAN', 'MAR', 'MAY', 'JUN'], '£{:,.0f}', 'SOUTH SEA STOCK, 1720', rng=(0, 1150), mark=(3, 'PEAK')))
at('Sir Isaac Newton.', ov(F('l_newton2'), CAP('Sir Isaac Newton')))
at('the most famous scientist in the world', F('l_newton3'))
at('Master of the Royal Mint', ov(F('george_2g', 'warm'), CAP('Master of the Royal Mint')))
at('he sold them for a handsome profit', I('l_jonathans', mv='inr'))
at('Newton could not bear it', F('l_newton4'))
at('He bought back in', I('l_street', mv='in'))
at('around twenty thousand pounds', ov(F('l_newton'), NUM('£20,000', 'Newton\'s reported loss', count=('£', 20000, ''))))
at('I can calculate the motions', ov(I('l_newton2', mv='in'), Q('"I can calculate the motions of the heavenly bodies, but not the madness of people."', 'ATTRIBUTED TO ISAAC NEWTON', True)))
at('Thomas Guy had made a fortune', I('rex_hollar', mv='in'))
at('as the price soared, he sold', I('l_jonathans', mv='l2r'))
at('well over two hundred thousand', ov(F('wm_2g', 'warm'), NUM('£200,000+', "Thomas Guy's profit", size=170)))
at('across the river in Southwark', ov(C_('wbridge2', mv='l2r'), LAB('Southwark', (1100, 640))))
at("It is called Guy's Hospital", ov(C_('thames_wc', mv='in'), CAP("Guy's Hospital, Southwark")))

# ch7
at('When one company makes everyone rich', I('l_inventeur', mv='in'))
at('People called them bubbles', ov(I('hog_emblem', mv='in'), Q('"Bubbles"')))
at('Companies for insurance', PANEL('l_kei', 'The Real Schemes', ['Insurance', 'Fishing', 'Copper & lead mines', 'House building', 'Draining marshes']))
at('a wheel of perpetual motion', I('l_eklips', mv='inr'))
at('large jackasses from Spain', I('l_kei', mv='l2r'))
at('trading in human hair', I('auction', mv='in'))
at('making salt water fresh', I('storm2', mv='l2r'))
at('an undertaking of great advantage', ov(I('l_actionist', mv='in'), Q('"A company for carrying on an undertaking of great advantage, but nobody to know what it is."', 'AS LATER TOLD', True)))
at('two thousand pounds in deposits', ov(I('midnight', mv='inr'), NUM('£2,000', 'In a single morning — then he vanished', count=('£', 2000, ''))))
at('improved in the telling', I('l_inventeur', mv='out'))
at('People were not investing in businesses', I('l_quinq', mv='in'))
at('They were investing in the rising price', ov(I('l_street', mv='l2r'), Q('They bought the rising price itself.')))
at('Stock jobbers.', ov(F('stockjobber'), CAP('The Stock Jobber')))
at('Daniel Defoe had attacked them', I('l_jonathans', mv='in'))
at('a nation of stock jobbers', I('hog_lottery', mv='l2r'))
at('all of these bubbles were a threat', I('l_mirrour', mv='in'))
at('In June 1720, Parliament passed', ov(I('westhall', mv='in'), DATE('June 1720', 'A new law')))
at('It became known as the Bubble Act', ov(I('commons_walpole', mv='in'), Q('The Bubble Act')))
at('It banned any company', DOC('The Bubble Act, 1720', ['No company may act as a corporate body, raise transferable stock, or sell shares to the public, without a royal charter or an Act of Parliament.'], 'without a royal charter', 1.2))
at('a law to protect the South Sea Company from competition', C_('ssh_rowl2', mv='inl'))
at('On the twenty fourth of June', ov(C_('ssh_dividend', mv='in'), DATE('24 June 1720', 'The books close')))
at('The price stood at around one thousand', ov(I('rex_hollar', mv='l2r'), NUM('£1,000', 'Midsummer 1720', count=('£', 1000, ''))))
at('John Blunt was given a baronetcy', ov(I('mayor', mv='in'), Q('Sir John Blunt')))
at('The king left London for a visit to Hanover', MAP(NWEU, [p(LDN, 'London', 'l'), p(HAN, 'Hanover')], title='THE KING LEAVES', bend=0.25))
at('In the summer houses', C_('joli', mv='in'))
at('some of the sharpest traders had already begun', I('l_jonathans', mv='out'))

# ch8
at('The first cracks appeared in August', ov(I('storm4', mv='in'), DATE('August 1720', 'The first cracks')))
at('fourth money subscription', ov(I('rex_hollar2', mv='l2r'), DATE('24 August 1720', 'The fourth subscription')))
at('They decided to use the Bubble Act', I('westhall', mv='inr'))
at('It did the opposite', I('wreck', mv='in'))
at('The shares of those rival companies crashed', I('l_eklips', mv='inl'))
at('the thing that most of them owned was South Sea stock', C_('ssh_rowl2', mv='out'))
at('The selling began to feed on itself', ov(I('storm1', 'warm', 'in'), Q('The selling fed on itself.')))
at('fell below eight hundred', ov(I('l_street', mv='in'), NUM('£800', 'Early September', count=('£', 800, ''), gold=False)))
at('Then seven hundred', ov(I('storm2', mv='in'), NUM('£700', '', gold=False)))
at('Then six hundred', ov(I('storm3', mv='out'), NUM('£600', '', gold=False)))
at('promised huge dividends', ov(C_('ssh_dividend', mv='in'), LAB('South Sea House', (960, 560))))
at('Nobody believed them', I('l_jonathans', mv='in'))
at('the news from Paris was terrible', MAP(NWEU, [p(PAR, 'Paris')], hi=('France',), title='PARIS, 1720', route=False))
at("John Law's system had already begun", F('l_law'))
at('Crowds stormed his bank', I('l_lawstreet', mv='in'))
at('People were crushed to death', F('l_lawstreet2'))
at('Foreign investors who had poured money', MAP(EUROPE, [p(LDN, 'London', 'l'), p(AMS, 'Amsterdam'), p(PAR, 'Paris')], title='MONEY FLEES', bend=0.2))
at('forced to flee the country', ov(F('l_law'), DATE('December 1720', 'Law flees France')))
at('He died in Venice', MAP(EUROPE, [p(PAR, 'Paris', 'l'), p(VEN, 'Venice')], title='EXILE', bend=0.2))
at('The Sword Blade Bank had lent huge sums', I('rex_hollar', mv='inr'))
at('On the twenty fourth of September', ov(I('bankrupt_exam', 'warm', 'in'), DATE('24 September 1720', 'The Sword Blade Bank stops payment')))
at('Panic swept through the City', I('l_street', mv='in'))
at('Several goldsmith bankers failed', I('rake4', mv='l2r'))
at('trading below two hundred pounds', CHART([128, 330, 550, 1050, 900, 190], ['JAN', 'MAR', 'MAY', 'JUN', 'AUG', 'SEP'], '£{:,.0f}', 'SOUTH SEA STOCK, 1720', rng=(0, 1150), mark=(5, 'CRASH')))
at('more than eighty percent', ov(I('storm3', mv='in'), NUM('-80%', 'In three months', count=('-', 80, '%'), gold=False)))
at('The bubble had burst', I('wreck', mv='out'))

# ch9
at('The human cost was staggering', I('rake8', mv='in'))
at('Many had bought at the very top', I('l_rake', mv='inr'))
at('Landed families lost estates', I('rake1', mv='in'))
at('Merchants went bankrupt', ov(I('bankrupt_exam', 'warm', 'l2r'), CAP('A bankrupt examined at the Guildhall')))
at('Servants lost everything', I('gin', mv='in'))
at('Lady Mary Wortley Montagu', I('midnight', mv='inl'))
at('The Duke of Chandos', I('rake3', mv='in'))
at('people fleeing abroad', I('idle_sea', mv='in'))
at('ruined investors taking their own lives', I('l_funeral', mv='in'))
at('John Gay, who had refused to sell', ov(I('l_poet', mv='in'), CAP('John Gay')))
at('The writer Jonathan Swift', ov(F('swift'), CAP('Jonathan Swift')))
at('He called it The Bubble', ov(I('gulliver', mv='in'), Q('The Bubble', 'JONATHAN SWIFT, 1720')))
at('a treacherous sea', I('storm4', mv='in'))
at('The young engraver William Hogarth', ov(F('l_hogarth'), CAP('William Hogarth')))
at('It was called The South Sea Scheme', ov(I('hog_scheme', mv='in'), CAP('The South Sea Scheme, Hogarth, 1721')))
at('a merry-go-round of greed', I('hog_scheme', mv='inr', focus=(0.45, 0.45)))
at('a monument recorded the destruction', I('hog_emblem', mv='up'))
at('In Amsterdam, publishers produced', MAP(NWEU, [p(AMS, 'Amsterdam'), p(LDN, 'London', 'l'), p(PAR, 'Paris')], title='THE GREAT MIRROR OF FOLLY', route=False))
at('It was called The Great Mirror of Folly', ov(F('l_mirrour'), CAP('Het Groote Tafereel der Dwaasheid, 1720')))
at('The anger in Britain turned', I('l_kei', mv='in'))
at('Who had invented the scheme?', ov(I('l_actionist', mv='in'), Q('Who invented the scheme?')))
at('Who had profited from it?', ov(I('l_eklips', mv='l2r'), Q('Who profited?')))
at("how much had the king's ministers known", ov(I('commons_walpole', mv='in'), Q('What did the ministers know?')))
at('The king hurried back from Hanover', MAP(NWEU, [p(HAN, 'Hanover'), p(LDN, 'London', 'l')], title='THE KING RETURNS', bend=0.25))
at('Parliament was called back', I('westhall', mv='l2r'))
at('When it met in December 1720', ov(I('l_commons', mv='in'), DATE('December 1720', 'Parliament returns')))
at('Lord Molesworth', I('commons_walpole', mv='inr'))
at('sewn into a sack', I('piranesi', mv='in'))
at('They should be sewn into sacks', ov(C_('wbridge2', mv='l2r'), Q('"Sewn into sacks, and thrown into the Thames."', 'AFTER LORD MOLESWORTH, 1720', True)))

# ch10
at('Committee of Secrecy', ov(I('commons_cttee', mv='in'), DATE('January 1721', 'The Committee of Secrecy')))
at("examine the company's books", I('l_bambridge', 'warm', 'inr'))
at('Pages had been torn out', DOC('The company\'s books', ['Pages torn out.', 'Entries altered.', 'Names left blank.'], 'torn out', 0.6))
at('Robert Knight, the company', ov(I('boys_candle', mv='in'), Q('Robert Knight', 'CHIEF CASHIER')))
at('He had kept a private record', I('candle_woman', mv='in'))
at('People called it the green book', ov(I('piranesi', mv='in'), Q('"The Green Book"')))
at('Robert Knight vanished', I('boys_candle', mv='out'))
at('On the night of the twenty first', MAP(NWEU, [p(LDN, 'London', 'l'), p(BRU, 'Austrian Netherlands')], title='21 JANUARY 1721', bend=0.25))
at('The news caused an uproar', I('l_commons', mv='inl'))
at('powerful people had helped him to escape', I('midnight', mv='in'))
at('A large reward was offered', ov(F('george_2g', 'warm'), NUM('£2,000', 'Reward for Knight\'s capture', count=('£', 2000, ''))))
at('arrested in the Austrian Netherlands', MAP(NWEU, [p(BRU, 'Austrian Netherlands (Belgium)')], hi=('Belgium',), title='ARRESTED', route=False))
at('refused to send him back', I('hollar_dutch', mv='l2r'))
at('more than twenty years in exile', I('l_kei', mv='in'))
at('pardoned, and quietly came home', C_('wbridge2', mv='in'))
at('The green book itself was never produced', ov(I('piranesi', mv='out'), Q('The green book was never found.')))
at('One by one, they were called in', I('commons_cttee', mv='inl'))
at('John Blunt, the man who had designed', ov(I('l_bambridge', 'warm', 'in'), Q('John Blunt talks.')))
at('He named the ministers', PANEL('commons_cttee', 'Named', ['John Aislabie', 'James Craggs, elder & younger', 'Charles Stanhope', 'Earl of Sunderland']))
at('In February 1721, the committee published', ov(I('commons_cttee', mv='out'), DATE('February 1721', 'The Report')))
at('The report described a system of bribery', DOC('Report of the Committee of Secrecy, 1721', ['Fictitious stock was disposed of to persons in the administration and members of both Houses, to procure the passing of the South Sea Act.', 'The price of stock was raised and supported by artifices of the directors.'], 'Fictitious stock', 1.0))
at('The directors had manipulated the price', I('auction', mv='l2r'))
at('It had been a fraud', ov(I('hog_scheme', mv='in'), Q('It had been a fraud.')))

# ch11
at('The punishment began at the top', I('l_tower', mv='in'))
at('John Aislabie, the Chancellor of the Exchequer, had been', ov(I('commons_walpole', mv='in'), CAP('John Aislabie, Chancellor of the Exchequer')))
at('most notorious, dangerous and infamous corruption', ov(I('l_commons', mv='inl'), Q('"The most notorious, dangerous and infamous corruption."', 'HOUSE OF COMMONS, 1721', True)))
at('sent to the Tower of London', ov(I('tower_hollar', mv='l2r'), LAB('The Tower of London', (900, 600))))
at('James Craggs the younger', I('westhall', mv='in'))
at('He died of smallpox', ov(I('l_funeral', mv='in'), DATE('February 1721')))
at('his father, James Craggs the elder', I('piranesi', mv='inr'))
at('The Earl of Stanhope', I('commons_old', mv='in'))
at('he collapsed, and died the following day', ov(C_('ldn_parl', 'sepia', 'l2r'), CAP('The House of Lords')))
at('The Earl of Sunderland', I('commons_walpole', mv='inr'))
at('escaped by just three votes', ov(I('l_commons', mv='in'), NUM('3', 'Votes that saved Charles Stanhope', size=220)))
at('Parliament passed an act to seize', I('westhall', mv='l2r'))
at('down to the last horse', I('rake1', mv='in'))
at('one hundred and eighty', ov(I('mayor', mv='in'), NUM('£180,000+', "John Blunt's fortune", size=170)))
at('He was allowed to keep five thousand', ov(F('anne_half', 'warm'), NUM('£5,000', 'What he was allowed to keep', count=('£', 5000, ''))))
at('around two million pounds', ov(I('auction', mv='inr'), NUM('£2M', 'Seized from the directors', count=('£', 2, 'M'))))
at('Robert Walpole', ov(F('l_walpole'), CAP('Sir Robert Walpole')))
at('Walpole had warned', F('l_walpole2'))
at('the Bank of England and the East India Company', PAIR(('boe_engr', 'sepia', 'BANK OF ENGLAND'), ('eih_engr', 'sepia', 'EAST INDIA COMPANY')))
at("Walpole's great talent was calm", ov(I('l_commons', mv='in'), Q('Calm.')))
at('He tried to restore confidence', C_('joli', mv='l2r'))
at('In the House of Commons, he worked tirelessly', I('commons_walpole', mv='in'))
at('The Skreen-Master General', ov(I('l_devil', mv='in'), Q('"The Skreen-Master General"')))
at('In April 1721, Walpole became', ov(F('l_walpole'), DATE('April 1721', 'First Lord of the Treasury')))
at('for the next twenty one years', ov(I('l_colossus', mv='up'), NUM('21', 'Years in power', count=('', 21, ''))))
at("Britain's first Prime Minister", ov(F('l_walpole2'), CAP("Britain's first Prime Minister")))

# ch12
at('The South Sea Company did not disappear', C_('ssh_dividend', mv='in'))
at('It went on managing a large part', C_('ssh_rowl2', mv='l2r'))
at('hunt whales in the Arctic', MAP(ATL, [p(LDN, 'London'), p(GRL, 'Greenland', 'l')], title='THE WHALING VENTURE', bend=0.2))
at('The whaling business lost money', I('whale2', mv='l2r'))
at('In 1739, Britain went to war', ov(I('vernet_burn', mv='in'), DATE('1739', "The War of Jenkins' Ear")))
at('He is said to have shown the ear', I('commons_old', mv='in'))
at('formally given up in 1750', ov(I('vdv3', mv='l2r'), DATE('1750', 'The Asiento ends')))
at('South Sea House, stood on Threadneedle Street', ov(C_('ssh_dividend', mv='in'), LAB('South Sea House, Threadneedle Street', (960, 560))))
at('Charles Lamb', ov(C_('ssh_rowl2', mv='inl'), CAP('Charles Lamb, clerk at South Sea House')))
at('He described it as a melancholy-looking', ov(C_('ssh_dividend', mv='out'), Q('"A melancholy-looking, handsome, brick and stone edifice."', 'CHARLES LAMB', True)))
at('A house of ghosts', I('piranesi', mv='in'))
at('glass towers of the modern City', V('4265'))
at('finally wound up', ov(I('rex_engr', 'sepia', 'in'), DATE('1850s', 'The company is wound up')))
at('stayed on the statute books', I('westhall', mv='l2r'))
at('repealed in 1825', ov(I('commons_old', mv='in'), DATE('1825', 'The Bubble Act repealed')))
at('Under Walpole, the government learned', F('l_walpole'))
at('fight and win its wars', I('vernet_toulon', mv='in'))
at('The dark side of the story', I('storm1', 'warm', 'in'))
at('The enslaved people it carried', I('vdv1', mv='l2r'))
at('Only in recent years', V('4264', 'warm'))
at('It has simply changed its name', V('4170'))
at('Railway mania in the 1840s', ov(I('l_street', mv='in'), DATE('1840s', 'Railway Mania')))
at('The Wall Street crash of 1929', ov(V('41192', 'bw'), DATE('1929', 'The Wall Street Crash')))
at('The internet bubble', ov(V('4008', 'cool'), DATE('Late 1990s', 'The Dot-Com Bubble')))
at('The financial crisis of 2008', ov(V('4495', 'cool'), DATE('2008', 'The Financial Crisis')))
at('A rising price', CHART([128, 330, 550, 1050, 900, 190], ['', '', '', '', '', ''], '£{:,.0f}', 'THE SAME SHAPE, EVERY TIME', rng=(0, 1150)))
at('the same lesson that Isaac Newton', F('l_newton4'))
at('It is easy to calculate the motion of the stars', ov(F('l_newton2'), Q('Easy to calculate the stars.')))
at('much harder to calculate the madness', ov(I('l_ssb', mv='in'), Q('Hard to calculate the madness of people.')))
at('If you enjoyed this story', {'k': 'outro', 'src': 'l_ssb', 'g': 'sepia'})

# ---------------------------------------------------------------- build
def ok(sh):
    if sh['k'] in ('img', 'vid', 'panel'):
        return exists(sh['src'])
    if sh['k'] == 'pair':
        return all(exists(s) for s, _, _, _ in sh['items'])
    return True

pidx = {}
def pool_next(sec, avoid):
    pl = [s for s in POOL.get(sec, POOL['cold']) if ok(s)]
    for _ in range(len(pl) + 1):
        k = pidx.get(sec, 0); pidx[sec] = k + 1
        s = dict(pl[k % len(pl)])
        if s['k'] == 'img' and not s.get('frame'): s['mv'] = nextmv()
        if s['src'] not in avoid: return s
    return s

shots = []
recent = []
for sec, a, b in chapters:
    num, title = CH_TITLES[sec]
    bg, g = CH_BG[sec]
    sh = {'k': 'img', 'src': bg, 'g': g, 'mv': 'in', 't0': a, 't1': b, 'ov': [{'t': 'chapter', 'title': title, 'num': num}], 'chap': True}
    if bg in CROPS: sh['crop'] = CROPS[bg]
    shots.append(sh)
chap_iv = [(a, b) for _, a, b in chapters]

for i, l in enumerate(L):
    t0 = ls(i)
    t1 = ls(i + 1) if i + 1 < len(L) else TOTAL
    for a, b in chap_iv:
        if t0 < a < t1: t1 = a
    if i == 0: t0 = 0.0
    spec = [s for s in S.get(i, []) if ok(s)]
    dur = t1 - t0
    if not spec:
        n = 1 if dur < 6.8 else (2 if dur < 12 else 3)
        for _ in range(n):
            s = pool_next(l['sec'], recent[-3:]); spec.append(s); recent.append(s.get('src'))
    elif len(spec) == 1 and dur > 8.5 and spec[0]['k'] in ('img', 'vid') and not spec[0].get('ov'):
        spec = spec + [pool_next(l['sec'], recent[-3:] + [spec[0].get('src')])]
    n = len(spec)
    if n > 1:
        cut = [t0 + dur * k / n for k in range(n + 1)]
        if spec[0].get('ov') or spec[0]['k'] in ('map', 'doc', 'panel', 'pair', 'chart'):
            cut[1] = t0 + dur * min(0.62, 1.25 / n)
            for k in range(2, n):
                cut[k] = cut[1] + (t1 - cut[1]) * (k - 1) / (n - 1)
    else:
        cut = [t0, t1]
    for k, s in enumerate(spec):
        s = dict(s); s['t0'] = round(cut[k], 3); s['t1'] = round(cut[k + 1], 3); s['line'] = i
        if s['k'] in ('img',) and s.get('src'):
            cr = credit(s['src'])
            if cr: s['credit'] = cr
        shots.append(s)
        recent.append(s.get('src'))

shots.sort(key=lambda s: s['t0'])
for a, b in zip(shots, shots[1:]):
    a['t1'] = b['t0']
shots[-1]['t1'] = TOTAL
for _s in shots:
    if _s.get('k') == 'img' and _s.get('src') in PORTRAITS and not _s.get('chap'):
        _s['frame'] = True
json.dump({'shots': shots, 'starts': starts, 'total': TOTAL, 'chapters': chapters}, open(f'{WK}/build/shots.json', 'w'), indent=0)
if __name__ == '__main__':
    import collections
    d = [s['t1'] - s['t0'] for s in shots]
    print('shots', len(shots), 'total', round(TOTAL / 60, 2), 'min', 'avg', round(sum(d) / len(d), 2), 'max', round(max(d), 2))
    long = [(round(s['t1'] - s['t0'], 1), s.get('line', 'chap'), s.get('k'), s.get('src')) for s in shots if s['t1'] - s['t0'] > 9]
    print('long', long[:30])
    print('missing explicit', [(i, [x.get('src') for x in v if not ok(x)]) for i, v in S.items() if any(not ok(x) for x in v)])
    print(collections.Counter(s['k'] for s in shots))
    c = collections.Counter(s.get('src') for s in shots if s['k'] == 'img')
    print('most used', c.most_common(15))
