import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
import timing2 as T
CHAP = {'intro': '', 'title': '', 'c1': 'FILE 01 · THE CLAIM', 'c2': 'FILE 02 · THE PROGRAM', 'c3': 'FILE 03 · TWELVE DAYS', 'c4': 'FILE 04 · THE MISSING URANIUM',
        'c5': 'FILE 05 · EPIC FURY', 'c6': 'FILE 06 · THE STRAIT', 'c7': 'FILE 07 · PICKAXE MOUNTAIN', 'c8': "FILE 08 · TEHRAN'S ANSWER", 'c9': 'FILE 09 · THE PLAYERS',
        'c10': 'FILE 10 · IS IT DESTROYED?', 'c11': 'FILE 11 · WHAT COMES NEXT', 'outro': 'END OF FILE'}
from dsl import NS
def build():
    shots = []
    for i, l in enumerate(T.L):
        for anc, occ, expr in l['dirs']:
            sh = eval(expr, {}, NS)
            st = T.starts[i] - 0.12 if anc is None else T.word_time(i, anc, occ) - 0.1
            if i == 0 and anc is None: st = 0.0
            sh['start'] = st; sh['line'] = i; sh['chapter'] = CHAP.get(l['sec'], '')
            shots.append(sh)
    shots.sort(key=lambda s: s['start'])
    for a, b in zip(shots[:-1], shots[1:]): a['end'] = b['start']
    shots[-1]['end'] = T.TOTAL
    for s in shots: s['start'] = round(s['start'] * 30) / 30; 
    for a, b in zip(shots[:-1], shots[1:]): a['end'] = b['start']
    return shots
if __name__ == '__main__':
    sh = build(); import collections
    d = [s['end'] - s['start'] for s in sh]
    print(len(sh), 'shots', 'total', T.TOTAL / 60, 'min; avg', sum(d) / len(d))
    for s, dd in zip(sh, d):
        if dd > 12 or dd < 1.2: print(f"{'LONG' if dd>12 else 'SHORT'} {dd:5.1f} line {s['line']} {s['type']} {T.L[s['line']]['text'][:60]}")
    print(collections.Counter(s['type'] for s in sh))
