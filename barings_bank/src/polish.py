"""Post-pass on build/shots.json: frame portrait prints and add lower-left place captions
to archival photos (first use per chapter, shots without another overlay)."""
import json
from core import WK
PORTRAITS = {'nap_horse', 'george1', 'nap_print', 'jeff_loc', 'webster1'}
CAP = json.load(open(f'{WK}/build/autocap.json'))
D = json.load(open(f'{WK}/build/shots.json')); S = D['shots']
used = set()
for s in S:
    if s.get('chap'): used = set()
    if s['k'] == 'img' and s['src'] in PORTRAITS: s['frame'] = True
    if s['k'] == 'img' and s['src'] in ('boe_st1', 'boe_st2') and not s.get('crop'): s['crop'] = [0.04, 0.12, 0.45, 0.76]  # one half of the stereo card
    if s['k'] != 'img' or s.get('ov') or s.get('frame') or s['src'] not in CAP: continue
    if s['t1'] - s['t0'] < 3.4: continue
    c = CAP[s['src']]
    if c in used: continue
    used.add(c); s['ov'] = [{'t': 'caption', 'cap': c}]
json.dump(D, open(f'{WK}/build/shots.json', 'w'), indent=0)
