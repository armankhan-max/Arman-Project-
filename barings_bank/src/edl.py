"""Timeline + shot list for 'The Rise and Fall of Barings Bank'."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from core import WK
A = f'{WK}/assets'
L = json.load(open(f'{WK}/build/lines.json'))
CRED = json.load(open(f'{A}/img/credits.json'))

GAP = 0.55
CHAP = 3.8
CH_TITLES = {
    'ch1': ('CHAPTER I', "A Wool Merchant's Sons"), 'ch2': ('CHAPTER II', 'The Sixth Great Power'),
    'ch3': ('CHAPTER III', 'Bankers to the World'), 'ch4': ('CHAPTER IV', 'The Argentine Gamble'),
    'ch5': ('CHAPTER V', 'The Rescue of 1890'), 'ch6': ('CHAPTER VI', 'Rebuilding a Dynasty'),
    'ch7': ('CHAPTER VII', 'The Boy from Watford'), 'ch8': ('CHAPTER VIII', 'Account 88888'),
    'ch9': ('CHAPTER IX', 'The Earthquake'), 'ch10': ('CHAPTER X', 'The Weekend Barings Died'),
    'ch11': ('CHAPTER XI', 'Sold for One Pound'), 'ch12': ('CHAPTER XII', 'What Remains'),
}
CH_BG = {'ch1': 'exeter_cath', 'ch2': 'nap_horse', 'ch3': 'ldn_bank', 'ch4': 'ba_street', 'ch5': 'boe_engr',
         'ch6': 'ldn_stpauls', 'ch7': 'nyse1', 'ch8': 'nyse3', 'ch9': 'kobe1', 'ch10': 'boe_bw2',
         'ch11': 'ldn_tower', 'ch12': 'rex_color'}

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
    t += l['dur'] + GAP
    if l['sec'] == 'title': t += 1.6
    prev = l['sec']
TOTAL = t + 6.5   # outro tail
OUTRO_LINE = [i for i, l in enumerate(L) if l['sec'] == 'outro'][0]

def ls(i): return starts[i]
def le(i): return starts[i] + L[i]['dur'] + GAP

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
    lic = (c.get('license') or '').strip()
    if c['src'] == 'Library of Congress': return 'Library of Congress'
    if lic.startswith(('cc0', 'pdm')): return None
    who = (c.get('creator') or 'Wikimedia Commons').strip()[:40]
    return f'{who} / Wikimedia Commons, CC {lic.upper()}'

MVS = ['in', 'l2r', 'out', 'r2l', 'inl', 'up', 'inr', 'down']
_mv = [0]
def nextmv():
    _mv[0] += 1; return MVS[_mv[0] % len(MVS)]

def I(src, g='sepia', mv=None, **kw):
    d = {'k': 'img', 'src': src, 'g': g, 'mv': mv or nextmv()}
    d.update(kw); return d
def C_(src, g='warm', mv=None, **kw):  # colour photochrom / modern photo
    return I(src, g, mv, **kw)
def F(src, g='sepia', **kw):  # framed print
    d = {'k': 'img', 'src': src, 'g': g, 'frame': True}; d.update(kw); return d
SUB = {'9607': '4170', '28687': '4383', '30966': 'sg2', '30998': 'sg3', '28633': 'sg1', '39426': 'sg4', '28000': '4008', '7374': '4008',
       '47803': '2846', '9704': '18312', '48854': '18312', '17536': '2846', '47017': '18263', '22587': 'kobe3', '47214': '39839', '47792': '41161',
       '47016': '4170', '26759': '4170', '30963': '41161', '20175': 'sg2', '11289': 'sg3', '28019': '4008', '3754': 'kobe2', '14044': '41192',
       '22168': '18263', '2862': '18263', '2861': '18263', '34154': '10396', '24632': '10396', '4680': 'ship_sail', '918': '39839', '45923': '39854',
       '17396': '41161', '47802': '2846', '23146': '4008', '41203': '41187', '4015': 'ldn_boat', '17877': 'ship_sail', '28901': '10396', '28893': '10396'}
def V(src, g='none', off=0.0, **kw):
    if not exists(src) and src in SUB:
        s2 = SUB[src]
        if not s2.isdigit():
            return I(s2, 'sepia' if g == 'sepia' else 'warm', kw.get('mv'))
        src = s2
    d = {'k': 'vid', 'src': src, 'g': g, 'off': off}; d.update(kw); return d
def CHART(vals, labs, fmt, title='', bars=False, rng=None, mark=None, col='#E0533F'):
    d = {'k': 'chart', 'vals': vals, 'labs': labs, 'fmt': fmt, 'title': title, 'bars': bars, 'mark': mark, 'col': col}
    if rng: d['range'] = rng
    return d
def NUM(num, cap='', gold=True, count=None, **kw): return {'t': 'number', 'num': num, 'cap': cap, 'gold': gold, 'count': count, **kw}
def DATE(d1, d2=''): return {'t': 'date', 'd1': d1, 'd2': d2}
def LAB(label, pt=(960, 600), at=None): return {'t': 'label', 'label': label, 'pt': pt, 'pos': at or (pt[0] + 260, pt[1] - 190)}
def CAP(c): return {'t': 'caption', 'cap': c}
def Q(q, by=''): return {'t': 'quote', 'q': q, 'by': by}
def ov(shot, *o):
    s = dict(shot); s['ov'] = list(o); return s
def MAP(view, pts, hi=(), title='', route=True, bend=0.22):
    return {'k': 'map', 'view': view, 'pts': pts, 'hi': list(hi), 'title': title, 'route': route, 'bend': bend}
def PANEL(src, title, items, g='warm'): return {'k': 'panel', 'src': src, 'title': title, 'items': items, 'g': g}
def PAIR(*items): return {'k': 'pair', 'items': [(s, g, None, lab) for (s, g, lab) in items]}
def DOC(head, body, hl='', hlt=1.0): return {'k': 'doc', 'head': head, 'body': body, 'hl': hl, 'hlt': hlt}

# places
LDN = (-0.09, 51.51); EXE = (-3.53, 50.72); BRE = (8.8, 53.08); AMS = (4.9, 52.37); LIS = (-9.14, 38.72)
CAD = (-6.29, 36.53); PAR = (2.35, 48.86); NOLA = (-90.07, 29.95); WAS = (-77.04, 38.9); BOS = (-71.06, 42.36)
BA = (-58.38, -34.6); SG = (103.82, 1.35); TOK = (139.69, 35.69); OSA = (135.5, 34.69); KOBE = (135.19, 34.69)
KL = (101.69, 3.14); KK = (116.07, 5.98); FRA = (8.68, 50.11); JAK = (106.85, -6.21); WAT = (-0.40, 51.66)
GAL = (-9.05, 53.27); SPB = (30.3, 59.94); CAL = (88.36, 22.57); CAN = (113.26, 23.13); MAI = (-69.4, 45.2)
def p(xy, label='', side='r'): return (xy[0], xy[1], label, side)
EUROPE = (-14, 35, 22, 58)
ATL = (-100, 10, 15, 60)

# ---------------------------------------------------------------- pools (fallback visuals per chapter)
POOL = {
 'cold': [V('4495'), C_('ldn_bank'), V('4265'), I('boe_bw'), V('18305'), C_('ldn_street'), V('9607'), I('nyse1', 'bw')],
 'ch1': [C_('exeter_cath'), C_('exq3'), I('wharf_engr'), C_('ldn_boat', 'warm'), I('rex_old'), C_('exeter_west'), I('tower_engr'), C_('thames_wc'),
         C_('ldn_bridge'), V('34154', 'sepia'), I('eih_engr'), V('24632', 'warm')],
 'ch2': [I('eih_engr'), C_('eih3'), I('george1'), I('nap_print'), I('nap_horse'), C_('ldn_bridge'), I('rex_engr'), V('4680', 'sepia'), C_('lou_map'),
         I('jeff_loc'), I('eic_court'), V('2862', 'warm'), I('nap_retreat'), C_('neworleans')],
 'ch3': [I('wharf_engr'), C_('rex_color'), C_('ldn_bank'), I('webster1'), C_('dub_street'), C_('dub_quay'), I('boe_engr'), I('rex_bw'), C_('ldn_street2'),
         I('bankers_cartoon'), C_('thames_color'), C_('ldn_corner'), V('22168', 'warm'), C_('dub_bank'), I('ship_dock', 'bw')],
 'ch4': [C_('ba_avenue'), C_('ba_street'), C_('ba_plaza2'), I('ba_city'), C_('ba_park'), C_('ba_square'), I('ba_engr'), C_('ba_lake'), C_('ba_palm'),
         I('ba_port', 'bw'), V('18305', 'sepia'), C_('ba_plaza'), C_('ba_lake2')],
 'ch5': [I('boe_engr'), I('boe_bw'), I('boe_bw2'), I('boe_bw3'), I('boe_bw4'), C_('rex_post'), I('boe_st1'), I('rex_bw2'), C_('ldn_bank'), V('2861', 'warm'),
         I('bankers_cartoon2'), C_('rex_post2'), V('28901', 'warm')],
 'ch6': [C_('ldn_stpauls'), C_('ldn_parl2'), C_('ldn_city1'), V('4265'), V('4495'), C_('tokyo_tower'), I('nyse2', 'bw'), V('47016'), V('9607'), C_('ldn_trafalgar'),
         V('4170'), C_('thames_post'), V('4457'), V('28687'), V('4383')],
 'ch7': [V('4263'), C_('watford1'), V('39839'), V('918'), C_('sg1'), V('30966'), V('30998'), I('nyse3', 'bw'), V('28633'), C_('sg3'), I('nyse4', 'bw'), V('41161')],
 'ch8': [I('nyse1', 'bw'), I('nyse3', 'bw'), V('47016'), V('9607'), V('39854'), V('45923'), V('39839'), V('18305'), V('47792'), V('30963'), I('nyse5', 'bw'),
         V('18263'), V('2846'), V('10396')],
 'ch9': [C_('kobe1'), C_('kobe4'), V('22587'), V('3754'), V('26759'), V('47016'), C_('tokyo_tower'), V('28687'), V('4309'), V('9704'), I('nyse6', 'bw'), V('48854')],
 'ch10': [V('28000'), V('4008'), V('7374'), I('boe_bw2'), V('4265'), V('4495'), V('41161'), V('9704'), V('14044'), V('41192'), V('2846'), I('boe_bw3'), V('47949')],
 'ch11': [V('47803'), V('17396'), V('47802'), V('23146'), V('41187'), V('41193'), C_('ldn_tower'), V('4457'), V('10396'), V('45923'), V('41188'), V('4170')],
 'ch12': [V('4265'), C_('rex_color'), V('4457'), I('tower_engr'), C_('galway1'), V('4499'), C_('ldn_city2'), V('24632'), V('34154'), C_('thames_wc'), V('4079'),
          C_('ldn_bank')],
 'outro': [C_('ldn_bank')],
}

# ---------------------------------------------------------------- explicit shots for key lines
S = {}
def at(sub, *shots): S[find(sub)] = list(shots)

# cold open
at('On the morning of Monday', ov(I('boe_bw2', 'bw', 'in'), DATE('27 February', '1995')), V('4495'))
at('For 233 years', ov(C_('ldn_bank', mv='in'), NUM('233', 'Years Barings stood in the City of London', count=('', 233, ''))))
at('United States to double', MAP(ATL, [p(LDN, 'London'), p(NOLA, 'New Orleans', 'l')], title='THE LOUISIANA PURCHASE', bend=0.25))
at('Napoleonic France back', I('nap_horse', 'sepia', 'inr'))
at('sixth great power', ov(I('eih_engr', 'sepia', 'in'), Q('"There are six great powers in Europe… and Baring Brothers."', 'DUC DE RICHELIEU, 1818')))
at('Over a single weekend', V('9704', 'cool'))
at('Not because of a war', I('nap_retreat', 'sepia'), V('47016'))
at('brought down by one man', V('30966'), ov(V('39839', 'warm'), LAB('Singapore desk', (980, 560))))
at('hidden his losses inside', ov(I('nyse3', 'bw', 'in'), NUM('88888', 'The error account that hid everything', gold=True)), V('47792'))
at('hole of 827 million', ov(V('18305', 'warm'), NUM('£827M', 'Hidden losses that destroyed Barings', count=('£', 827, 'M'))))
at('entire capital of the bank', V('26759'))
at('price was exactly one pound', ov(V('22168', 'warm'), NUM('£1', 'Price paid for Barings, March 1995')))
at("wool merchant's family from Exeter", C_('exeter_cath', mv='in'), C_('ldn_bank'))
at('nearly died once', I('boe_engr', 'sepia', 'in'))
at('nobody was there to save it', V('9704', 'cool'))
at('The rise and fall of Barings Bank', {'k': 'title', 'src': 'ldn_bank', 'h1': 'THE RISE AND FALL OF', 'h2': 'BARINGS', 'h3': "Britain's oldest merchant bank, 1762 – 1995"})

# ch1
at('but in Bremen', MAP(EUROPE, [p(BRE, 'Bremen'), p(EXE, 'Exeter', 'l')], title='BREMEN TO EXETER'))
at('In 1717, a young man', ov(C_('exeter_cath', mv='inl'), DATE('1717', 'Johann Baring arrives in Exeter')), F('rex_old'))
at('great wool towns', C_('exeter_cath4', mv='up'))
at('Serge cloth woven', MAP(EUROPE, [p(EXE, 'Exeter'), p(AMS, 'Holland'), p(LIS, 'Portugal', 'l'), p(CAD, 'Spain')], title='THE WOOL TRADE', route=True), C_('exq3'))
at('anglicised his name', C_('exq3'), PANEL('exeter_west', 'John Baring of Exeter', ['Born Johann Baring, Bremen', 'Naturalised Englishman', 'Married Elizabeth Vowler', 'Cloth merchant of the West Country']))
at('Her dowry gave him capital', V('22168', 'sepia'))
at('His German connections', MAP(EUROPE, [p(EXE, 'Exeter'), p(BRE, 'Bremen'), p(AMS, 'Amsterdam', 'l')], route=True))
at('When he died in 1748', ov(I('rex_old', 'sepia', 'in'), DATE('1748', 'Elizabeth Baring takes over')))
at('Two of those sons would found', PAIR(('exeter_cath', 'warm', 'JOHN — EXETER'), ('ldn_bridge', 'warm', 'FRANCIS — LONDON')))
at('Francis, was sent to London', MAP(EUROPE, [p(EXE, 'Exeter', 'l'), p(LDN, 'London')], title='EXETER TO LONDON', bend=0.3))
at('He was partially deaf', V('24632', 'sepia'))
at('He read everything', V('34154', 'sepia'), V('24632', 'warm'))
at('In 1762, at the age of 22', ov(C_('thames_wc', mv='in'), DATE('1762', 'John & Francis Baring and Co. founded')), C_('ldn_bridge'))
at('They called it John and Francis', ov(I('rex_engr', 'sepia'), LAB('City of London', (900, 620))))
at('cloth, timber, dyes and grain', PANEL('wharf_engr', 'A Commission Merchant', ['Cloth', 'Timber', 'Dyes', 'Grain', 'Ship finance'], g='sepia'))
at('Every cargo that crossed', V('4680', 'sepia'))
at('Trust, in other words, was the product', ov(C_('ldn_bank', mv='in'), Q('Trust was the product.')))
at('And Francis Baring set out to manufacture it', F('francis_grp'), I('rex_engr', 'sepia', 'in'))

# ch2
at('By the 1770s, Barings', MAP(ATL, [p(LDN, 'London'), p(BOS, 'American colonies', 'l')], title='ACROSS THE ATLANTIC'))
at('director of the East India Company in 1779', ov(I('eih_engr', 'sepia', 'l2r'), DATE('1779', 'Director, East India Company')), C_('eih3'))
at('He was consulted by prime ministers', C_('ldn_parl', mv='in'))
at('William Pitt the Younger', F('pitt_paint', 'warm'), C_('ldn_parl2'))
at('In 1793, King George', ov(I('george1', 'sepia', 'in'), DATE('1793', 'Sir Francis Baring, Baronet')))
at('Alexander Baring was sent to America', MAP(ATL, [p(LDN, 'London'), p(MAI, 'Maine', 'l')], title='ALEXANDER BARING IN AMERICA'))
at('He bought enormous tracts of land in Maine', V('4680', 'warm'))
at('In 1803, that connection', ov(I('nap_print', 'sepia', 'in'), DATE('1803')))
at('Napoleon Bonaparte needed money', F('nap_hat'))
at('wanted to buy the port of New Orleans', C_('neworleans', mv='in'))
at('entire territory of Louisiana', C_('lou_map', mv='in'))
at('More than 800,000 square miles', ov(C_('lou_map', mv='out'), NUM('828,000', 'Square miles in the Louisiana Purchase', count=('', 828000, ''))))
at('The price was 15 million dollars', ov(V('2862', 'warm'), NUM('$15M', 'Price of the Louisiana Purchase', count=('$', 15, 'M'))))
at('did not have 15 million dollars', I('jeff_loc', 'sepia', 'in'))
at('together with Hope and Company', MAP(EUROPE, [p(LDN, 'Barings, London', 'l'), p(AMS, 'Hope & Co., Amsterdam'), p(PAR, 'Paris')], title='FINANCING THE PURCHASE'))
at('They bought American government bonds', DOC('Louisiana Purchase Finance, 1803', ['United States six per cent stock was issued to Barings and Hope and Company of Amsterdam, who paid the French treasury in instalments.', 'The bankers sold the bonds on to investors in London and across Europe, earning a commission on the transaction.'], 'paid the French treasury'))
at('Within weeks of the treaty being signed', ov(I('nap_retreat', 'sepia'), DATE('May 1803', 'Britain declares war on France')))
at('The United States doubled in size overnight', MAP((-125, 22, -65, 52), [p(NOLA, 'New Orleans'), p(WAS, 'Washington')], hi=('United States of America',), title='A NATION DOUBLED', route=False))
at('arranged in a counting house', ov(C_('ldn_bank', mv='in'), LAB('Barings, City of London', (980, 560))))
at('When the Napoleonic Wars ended in 1815', ov(I('nap_horse', 'sepia', 'in'), DATE('1815', 'Napoleon defeated')))
at('So in 1817 and 1818', PANEL('rex_engr', 'The French Indemnity Loans', ['1817 – 1818', 'Barings and Hope & Co.', 'Paid reparations to the allies', 'Occupying armies go home'], g='sepia'))
at('Duc de Richelieu', I('rex_engr', 'sepia', 'in'))
at('There are six great powers', ov(I('eih_engr', 'sepia', 'in'), Q('"There are six great powers in Europe."')))
at('England, France, Prussia', ov(C_('ldn_bank', mv='out'), Q('England, France, Prussia, Austria, Russia… and Baring Brothers.', 'DUC DE RICHELIEU')))
at('He died in 1810', ov(I('rex_old', 'sepia', 'in'), DATE('1810', 'Death of Sir Francis Baring')))

# ch3
at('letters of credit were accepted', MAP((-90, -10, 120, 62), [p(LDN, 'London'), p(BOS, 'Boston', 'l'), p(CAL, 'Calcutta'), p(CAN, 'Canton'), p(SPB, 'St Petersburg')], title="A BANK TO THE WORLD", bend=0.15))
at('cotton from the American South', I('wharf_engr', 'sepia', 'l2r'), V('22168', 'warm'))
at('In 1835, he was made Lord Ashburton', ov(F('ashburton_cc0'), DATE('1835', 'Lord Ashburton')), ov(C_('ldn_parl', mv='in'), DATE('1835', 'Lord Ashburton')))
at('In 1842, he was sent to Washington', MAP((-80, 40, -60, 50), [p(WAS, 'Washington'), p(MAI, 'Maine–New Brunswick border', 'l')], title='THE WEBSTER–ASHBURTON TREATY, 1842'))
at('The agreement he signed', PAIR(('webster1', 'sepia', 'DANIEL WEBSTER'), ('ashburton_cc0', 'sepia', 'LORD ASHBURTON')))
at('Joshua Bates, was not even British', I('ship_dock', 'bw', 'in'))
at('He was an American from Massachusetts', MAP(ATL, [p(BOS, 'Massachusetts', 'l'), p(LDN, 'London')]))
at('He kept a private diary', V('34154', 'sepia'))
at('Barings had a reputation', PANEL('ldn_bank', 'The Barings Way', ['Cautious', 'Discreet', 'Turned business away', 'Everything it accepted carried its name']))
at('Edward Charles Baring, known as Ned', ov(C_('ldn_picc', mv='in'), DATE('1873', 'Ned Baring, senior partner')))
at('In 1885 he was made a peer', ov(C_('ldn_parl', mv='in'), DATE('1885', 'Lord Revelstoke')))
at('A town house in Mayfair', PANEL('ldn_picc', 'Lord Revelstoke', ['A town house in Mayfair', 'A country estate in Devon', 'Paintings and fine furniture']))
at('In 1886, Barings handled', ov(C_('dub_quay', mv='in'), DATE('1886', 'The Guinness flotation')))
at('Dublin brewery of Arthur Guinness', MAP(EUROPE, [p(GAL, ''), p((-6.27, 53.35), 'Dublin', 'l'), p(LDN, 'London')], title='GUINNESS GOES PUBLIC', route=False))
at('crowds gathered outside', ov(I('boe_st2', 'bw', 'in', crop=(0.04, 0.12, 0.45, 0.76)), LAB('Bishopsgate', (900, 640))))
at('subscribed many times over', V('22168', 'warm'))

# ch4
at('Argentina.', ov(C_('ba_plaza2', mv='in'), CAP('Buenos Aires, Argentina')))
at('In the 1880s, Argentina', MAP((-75, -45, -45, -20), [p(BA, 'Buenos Aires')], hi=('Argentina',), title='ARGENTINA', route=False))
at('first foreign loan back in 1824', ov(I('ba_engr', 'sepia', 'l2r'), DATE('1824', 'First Argentine loan')))
at('leading issuer of Argentine securities', PANEL('ba_street', 'Argentine Paper', ['Government bonds', 'Railway shares', 'Provincial loans', 'Mortgage bonds']))
at('Then, in 1888, Barings agreed', ov(C_('ba_avenue', mv='in'), DATE('1888', 'Buenos Aires water & drainage loan')))
at('Barings was left holding the bonds', V('18305', 'sepia'))
at('And then, in July 1890', ov(C_('ba_plaza', mv='in'), DATE('July 1890', 'The Revolution of the Park')))
at('Its liabilities were more than 20 million', ov(I('boe_engr', 'sepia', 'in'), NUM('£21M', 'Barings liabilities, November 1890', count=('£', 21, 'M'))))

# ch5
at('In November 1890, Lord Revelstoke', ov(I('boe_engr', 'sepia', 'l2r'), DATE('November 1890')))
at('William Lidderdale', ov(I('boe_engr', 'sepia', 'r2l'), LAB('Governor William Lidderdale', (900, 560))))
at('Hundreds of firms held its bills', V('34154', 'sepia'))
at('borrowing millions from the Bank of France', MAP(EUROPE, [p(PAR, 'Bank of France'), p(LDN, 'Bank of England', 'l'), p(SPB, 'Russia')], title='GOLD FOR LONDON', bend=0.18), V('2861', 'warm'))
at('on Saturday, the 15th of November', ov(I('boe_bw3', 'bw', 'in'), DATE('15 November', '1890')))
at('The Bank of England put in the first million', ov(I('boe_bw', 'bw', 'in'), NUM('£1M', 'Bank of England contribution', count=('£', 1, 'M'))))
at('the guarantee fund stood at around 10 million', ov(C_('rex_post'), NUM('£10M', 'Raised in a single day', count=('£', 10, 'M'))))
at('more than 17 million', ov(I('boe_st1', 'bw', 'in', crop=(0.04, 0.12, 0.45, 0.76)), NUM('£17M', 'The Barings guarantee fund', count=('£', 17, 'M'))))
at('There was no panic.', C_('rex_color', mv='out'))
at('A new company, Baring Brothers and Company Limited', DOC('Baring Brothers & Co. Limited', ['A new limited company was formed in 1890 with fresh capital to carry on the business of the old partnership.', 'The old firm was wound up, and its debts were repaid to the guarantors over the following years.'], 'with fresh capital', 1.2))
at('Lord Revelstoke was ruined', V('24632', 'sepia'))
at('His paintings, his furniture', V('24632', 'sepia'))
at('every penny guaranteed', V('2861', 'warm'))
at('Barings was too important to fail', ov(I('boe_bw2', 'bw', 'in'), Q('Too important to fail.')))

# ch6
at('John Baring, the son of the ruined', C_('ldn_street2', mv='in'))
at('It counted the British royal family', C_('ldn_parl2', mv='in'))
at('Through two world wars', PANEL('ldn_stpauls', 'Surviving by Being Careful', ['Two world wars', 'The Great Depression', 'The end of the Empire']))
at('In 1969, the family placed', ov(C_('ldn_trafalgar', mv='in'), DATE('1969', 'The Baring Foundation')))
at('In 1986, the Big Bang', ov(V('4495'), DATE('1986', 'The Big Bang')))
at('In 1984, Barings had hired', ov(V('47016'), DATE('1984', 'Baring Securities')))
at('Japan was in the middle', MAP((95, -10, 150, 45), [p(LDN, ''), p(TOK, 'Tokyo', 'l')], title='THE JAPANESE BOOM', route=False), C_('tokyo_tower', mv='in'))
at('Then, in 1990, the Japanese bubble burst', ov(V('26759'), DATE('1990', 'The Japanese bubble bursts')))
at('The Nikkei index lost almost 40 percent', CHART([38916, 37000, 33000, 31000, 28000, 26000, 24000, 23849], ['DEC 1989', '', '', '', '', '', '', 'DEC 1990'], '{:,.0f}', 'NIKKEI 225', rng=(20000, 40000)))
at('In 1993, the chairman of Barings, Peter Baring', DOC('Board of Banking Supervision report, 1995', ['In September 1993 the chairman of Barings told the Bank of England that it was "not actually terribly difficult to make money in the securities business."'], 'not actually terribly difficult', 1.5))

# ch7
at('Nicholas Leeson was born in 1967', ov(V('4263'), DATE('1967', 'Watford, England')), MAP(EUROPE, [p(WAT, 'Watford', 'l'), p(LDN, 'London')], route=False))
at('At 18, he got a job as a clerk at Coutts', ov(C_('ldn_street2', mv='in'), DATE('1985', 'Clerk at Coutts')))
at('Later, he moved to the American bank Morgan Stanley', V('918'))
at('In 1989, he joined Barings', ov(V('4265'), DATE('1989', 'Joins Barings')))
at('Jakarta, Indonesia', MAP((90, -12, 125, 12), [p(SG, 'Singapore'), p(JAK, 'Jakarta', 'l')], title='JAKARTA', route=False))
at('worth around 100 million pounds', ov(V('45923'), NUM('£100M', 'Unprocessed share certificates in Jakarta', count=('£', 100, 'M'))))
at('The following year, Barings sent Leeson to Singapore', MAP((-20, -15, 125, 62), [p(LDN, 'London'), p(SG, 'Singapore', 'l')], title='LONDON TO SINGAPORE', bend=0.12))
at('Singapore International Monetary Exchange', ov(V('30998'), LAB('SIMEX', (980, 540))))
at('Futures are contracts', PANEL('nyse1', 'What Is a Future?', ['A contract to buy or sell', 'At a fixed price', 'On a future date'], g='bw'))
at('tied to the Nikkei 225', ov(C_('tokyo_tower', mv='in'), LAB('Nikkei 225', (960, 420))))
at('The same Nikkei contracts traded in both', MAP((100, -5, 145, 42), [p(SG, 'Singapore SIMEX', 'l'), p(OSA, 'Osaka')], title='ARBITRAGE', bend=0.2))
at('Leeson arrived in Singapore in the spring', ov(V('28633'), DATE('Spring 1992', 'Singapore')))
at('He was 25 years old.', ov(V('39839'), NUM('25', 'Leeson’s age on arrival in Singapore')))
at('He was the head trader', PAIR(('nyse3', 'bw', 'FRONT OFFICE — TRADING'), ('nyse5', 'bw', 'BACK OFFICE — SETTLEMENT')))
at('In any bank, those two jobs', PANEL('nyse4', 'Separation of Duties', ['The trader makes the bets', 'The back office checks them', 'Never the same person'], g='bw'))

# ch8
at('In July 1992, one of them', ov(I('nyse1', 'bw', 'in'), DATE('July 1992')))
at('The loss was around 20,000 pounds', ov(V('18305', 'warm'), NUM('£20,000', 'The first hidden mistake', count=('£', 20000, ''))))
at('The account number was 88888', ov(V('47792'), NUM('88888', 'Error account', gold=True)))
at('He told the computer system', V('39839'), V('10396'))
at('At the end of 1992, the hidden losses', ov(V('26759'), NUM('£2M', 'Hidden losses, end of 1992', count=('£', 2, 'M'))))
at('By the end of 1993, they were more than 20 million', ov(V('26759'), NUM('£23M', 'Hidden losses, end of 1993', count=('£', 23, 'M'))))
at('He was described inside the bank as a star', ov(V('4265'), Q('"A star."')))
at('Futures exchanges require traders', PANEL('nyse6', 'Margin', ['A deposit against open positions', 'Grows as positions grow', 'Paid by Barings London'], g='bw'))
at('Week after week, Barings head office', MAP((-20, -15, 125, 62), [p(LDN, 'Barings London'), p(SG, 'Singapore', 'l')], title='MONEY TO SINGAPORE', bend=0.12))
at('In August 1994, an internal audit', DOC('Internal Audit — Baring Futures (Singapore), 1994', ['There is a significant general risk that the controls could be overridden by the general manager.', 'Recommendation: the general manager should cease to be responsible for the back office.'], 'cease to be responsible for the back office', 1.5))
at('By the end of 1994, the hidden losses', CHART([2, 23, 208], ['END 1992', 'END 1993', 'END 1994'], '£{:.0f}M', 'HIDDEN LOSSES IN ACCOUNT 88888', bars=True, rng=(0, 240)))

# ch9
at('The strategy he used is known as a straddle', PANEL('nyse3', 'The Straddle', ['Sell call and put options', 'Collect the premiums', 'Win if the market stays calm', 'Lose if it moves sharply'], g='bw'))
at('If the Nikkei stayed close to 19,000', ov(C_('tokyo_tower', mv='in'), NUM('19,000', 'The Nikkei level Leeson needed', count=('', 19000, ''))))
at('It was like selling insurance', V('9704', 'cool'))
at('Then, at 5:46 in the morning', ov(C_('kobe_harbor', 'sepia', 'in'), DATE('17 January 1995', '5:46 a.m.')))
at('The Great Hanshin earthquake had a magnitude', ov(C_('kobe1', mv='in'), NUM('6.9', 'Magnitude, Great Hanshin earthquake')))
at('Entire neighbourhoods collapsed', C_('kobe4', mv='in'))
at('Elevated highways toppled', C_('kobe1', mv='r2l'))
at('Fires burned across the city', V('22587'))
at('More than 6,000 people were killed', ov(C_('kobe5' if exists('kobe5') else 'kobe4', mv='in'), NUM('6,434', 'People killed in Kobe', count=('', 6434, ''))))
at('Within a week, the Nikkei had dropped', CHART([19300, 19241, 19100, 18840, 18200, 17785], ['13 JAN', '', '17 JAN', '', '', '23 JAN'], '{:,.0f}', 'NIKKEI 225, JANUARY 1995', rng=(17000, 19800), mark=(2, 'KOBE EARTHQUAKE')))
at('He started buying Nikkei futures', V('47016'))
at('By February, Barings held tens of thousands', ov(I('nyse1', 'bw'), NUM('$7BN', 'Approximate size of the Nikkei bet', gold=True)))
at('In January, SIMEX itself sent letters', DOC('SIMEX to Baring Futures (Singapore), January 1995', ['The Exchange notes the size of the margin payments on account 88888 and requests confirmation of the funding arrangements for these positions.'], 'account 88888', 1.2))
at('In early February, Barings', ov(V('45923'), NUM('£50M', 'Gap found by the auditors', count=('£', 50, 'M'))))

# ch10
at('On Thursday, the 23rd of February', ov(V('30966'), DATE('23 February 1995', 'Leeson disappears')))
at('he boarded a flight to Kuala Lumpur', MAP((95, -3, 125, 12), [p(SG, 'Singapore', 'l'), p(KL, 'Kuala Lumpur'), p(KK, 'Kota Kinabalu')], title='THE ESCAPE', bend=0.2))
at('He left behind a short note', V('34154', 'sepia'))
at('he turned 28 years old', ov(V('28000'), NUM('28', 'Leeson’s birthday, 25 February 1995')))
at('Account 88888 held losses', ov(V('47792'), NUM('88888', 'Losses growing by the hour')))
at('On Friday night, the chairman', ov(I('boe_bw2', 'bw', 'in'), DATE('24 February 1995', 'Bank of England')))
at('It was 1890 all over again', PAIR(('boe_engr', 'sepia', '1890 — RESCUED'), ('boe_bw3', 'bw', '1995 — ?')))
at('In 1890, Barings had been holding bonds', PAIR(('ba_city', 'sepia', '1890 — BONDS'), ('nyse1', 'bw', '1995 — OPEN BETS')))
at('The Sultan of Brunei', MAP((100, -3, 125, 12), [p((114.94, 4.94), 'Brunei')], route=False, title='A LAST HOPE'))
at('On the 26th of February, 1995, the Bank of England announced', ov(I('boe_bw3', 'bw', 'in'), DATE('26 February 1995', 'Barings placed into administration')))
at('Television crews gathered', V('14044'))
at('the story led every bulletin', V('41192'), V('41193'))
at('The final losses from Leeson', ov(V('18305', 'warm'), NUM('£827M', 'Final losses — about $1.3 billion', count=('£', 827, 'M'))))
at('It was twice the bank', CHART([2, 23, 208, 827], ['1992', '1993', '1994', 'FEB 1995'], '£{:.0f}M', 'THE HOLE IN ACCOUNT 88888', bars=True, rng=(0, 900)))
at('destroyed a 233-year-old institution', ov(C_('ldn_bank', mv='out'), NUM('1762 – 1995', 'Barings Bank', size=150)))

# ch11
at('The Dutch bank ING', MAP(EUROPE, [p(AMS, 'ING, Amsterdam'), p(LDN, 'Barings, London', 'l')], title='THE BUYER'))
at('It paid exactly one pound', ov(V('22168', 'warm'), NUM('£1', 'Price paid by ING')))
at('around 660 million pounds', ov(V('18305', 'warm'), NUM('£660M', 'New capital injected by ING', count=('£', 660, 'M'))))
at('On the 2nd of March, 1995, he landed at Frankfurt', ov(V('7374'), DATE('2 March 1995', 'Frankfurt Airport')), MAP(EUROPE, [p(FRA, 'Frankfurt'), p(LDN, 'London', 'l')], route=False, title='ARRESTED'))
at('German police were waiting', V('17396'))
at('In November 1995, he was sent back to Singapore', MAP((-20, -15, 125, 62), [p(FRA, 'Frankfurt'), p(SG, 'Singapore', 'l')], title='EXTRADITED', bend=0.12))
at('On the 2nd of December, 1995', ov(V('47803'), NUM('6½ YEARS', 'Sentence, 2 December 1995', size=170)))
at('He was released in July 1999', ov(V('28019'), DATE('July 1999', 'Released')))
at("The Bank of England's own investigation", DOC('Report of the Board of Banking Supervision, July 1995', ['The losses were incurred by reason of unauthorised and concealed trading activities within Barings Futures Singapore.', 'The losses were not detected as a consequence of a serious failure of controls and managerial confusion within Barings.'], 'serious failure of controls', 1.4))
at('In 1999, the actor Ewan McGregor', ov(V('41188'), DATE('1999', 'Rogue Trader')))

# ch12
at('The asset management arm was sold in 2005', ov(V('4265'), DATE('2005', 'Sold to MassMutual')))
at('And in 2016, MassMutual merged', ov(V('4495'), DATE('2016', 'The Barings name returns')))
at('Today, Barings is a global investment firm', V('47016'))
at('Nick Leeson eventually moved to Ireland', MAP(EUROPE, [p(GAL, 'Galway', 'l')], hi=('Ireland',), route=False, title='IRELAND'))
at('chief executive of a football club', C_('galway1', mv='in'))
at('For 233 years, somebody had', ov(C_('ldn_bank', mv='in'), NUM('233', 'Years', count=('', 233, ''))))
at('And then, for three years in Singapore', V('30963'))
at('But account 88888 is still remembered', ov(V('47792'), NUM('88888')))
at('As a warning', ov(I('boe_bw', 'bw', 'in'), Q('A warning.')))
at('If you enjoyed this story', {'k': 'outro', 'src': 'ldn_bank'})

# ---------------------------------------------------------------- build
def ok(sh):
    if sh['k'] in ('img', 'vid', 'panel', 'map', 'doc', 'chart', 'title', 'outro') and 'src' not in sh: return True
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
        if s['k'] == 'img': s['mv'] = nextmv()
        if s['src'] != avoid: return s
    return s

shots = []
last_src = None
for sec, a, b in chapters:
    num, title = CH_TITLES[sec]
    bg = CH_BG[sec]
    shots.append({'k': 'img', 'src': bg, 'g': 'sepia' if bg in ('boe_engr', 'nap_horse', 'boe_bw2') else 'warm', 'mv': 'in', 't0': a, 't1': b,
                  'ov': [{'t': 'chapter', 'title': title, 'num': num}], 'chap': True})
chap_iv = [(a, b) for _, a, b in chapters]

for i, l in enumerate(L):
    t0 = ls(i)
    t1 = ls(i + 1) if i + 1 < len(L) else TOTAL
    # chapter card sits between: end this line's shots at the card start
    for a, b in chap_iv:
        if t0 < a < t1: t1 = a
    if i + 1 < len(L) and L[i + 1]['sec'] in CH_TITLES and L[i]['sec'] != L[i + 1]['sec']:
        pass
    if i == 0: t0 = 0.0
    if l['sec'] == 'title':
        t1 = ls(i + 1)
        for a, b in chap_iv:
            if t0 < a < t1: t1 = a
    # starts after a chapter card: begin at card end
    for a, b in chap_iv:
        if a <= t0 < b + 0.6 and t0 >= b - 0.01: pass
    spec = [s for s in S.get(i, []) if ok(s)]
    dur = t1 - t0
    if not spec:
        n = 1 if dur < 7.2 else (2 if dur < 13 else 3)
        spec = []
        for _ in range(n):
            s = pool_next(l['sec'], last_src); spec.append(s); last_src = s.get('src')
    elif len(spec) == 1 and dur > 9.5 and spec[0]['k'] in ('img', 'vid') and not spec[0].get('ov'):
        spec = spec + [pool_next(l['sec'], spec[0].get('src'))]
    # distribute
    n = len(spec)
    if n > 1:
        cut = [t0 + dur * k / n for k in range(n + 1)]
        # first explicit shot (with overlay) gets a bit more time
        if spec[0].get('ov') or spec[0]['k'] in ('map', 'doc', 'panel', 'pair'):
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
        last_src = s.get('src', last_src)

shots.sort(key=lambda s: s['t0'])
# close tiny gaps / overlaps
for a, b in zip(shots, shots[1:]):
    a['t1'] = b['t0']
shots[-1]['t1'] = TOTAL
PORTRAITS = {'nap_horse', 'george1', 'nap_print', 'jeff_loc', 'webster1'}
for _s in shots:
    if _s.get('k') == 'img' and _s.get('src') in PORTRAITS:
        _s['frame'] = True
json.dump({'shots': shots, 'starts': starts, 'total': TOTAL, 'chapters': chapters}, open(f'{WK}/build/shots.json', 'w'), indent=0)
if __name__ == '__main__':
    import collections
    d = [s['t1'] - s['t0'] for s in shots]
    print('shots', len(shots), 'total', round(TOTAL / 60, 2), 'min', 'avg', round(sum(d) / len(d), 2), 'max', round(max(d), 2))
    long = [(round(s['t1'] - s['t0'], 1), s['line'] if 'line' in s else 'chap', s.get('k'), s.get('src')) for s in shots if s['t1'] - s['t0'] > 9]
    print('long', long[:30])
    print('missing explicit', [ (i, [x.get('src') for x in v if not ok(x)]) for i, v in S.items() if any(not ok(x) for x in v)])
    print(collections.Counter(s['k'] for s in shots))
