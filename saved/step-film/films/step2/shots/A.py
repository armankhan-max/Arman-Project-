import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *

import json as _j
_L={l['id']:l for l in _j.load(open(f'{W}/vo/lines.json'))} if isinstance(_j.load(open(f'{W}/vo/lines.json')),list) else {l['id']:l for l in _j.load(open(f'{W}/vo/lines.json'))['lines']}
at=lambda k:_L[k]['at']
def V(T):
    """steps left, by the clock of this part"""
    v=240-(T>at('a06')+.02)-(T>at('a06')+.5)-(T>at('a06')+1.0)
    if at('f02')+3.4<T<at('g01')-.1: v+=1+min(99,int(max(0,T-at('f04'))*16))
    if T>at('j02')+.02: v=236
    if T>at('j06')+.02: v=235
    if T>at('j06')+1.0: v=234
    if T>at('j06')+1.7: v=233
    return v

@shot('A01','a01')
def _(s):   # the lockers, where part one left off
    s.plate('oak_lkm'); D=s.dur; t_=tessa(s,(10.0,1.35,0),yaw=-16,emo='smug',look=(-.5,-.1),order=4); t_.do(-1,dur=.01,rot=-5,fLf=10,fLp=14,R=(12,20,26,'pinch',0)); t_.hold(-1,'R',lambda c,a_=None,h=None,ang=0:(c.scale(.9,.9),carkey(c,n=3,t=a_.q['t'] if a_ is not None else 0))); t_.wob(0,D,'hroll',3,1.1); y=you(s,(8.75,.0,0),yaw=122,emo='worried',look=(.5,0),order=9,pack=1); ydo(y,lambda t:240); s.sfx(.1,'clink',2); s.sfx(.7,'clink',0); s.sfx(0,'crowd_murmur',-9); cm(s,0,9.7,1.0,1.0,1.30); cm(s,.02,9.85,1.1,1.05,1.62,dur=D); s.dolly(0,-.3,0,0); s.dolly(0,.15,0,.2,dur=D)
def keys(s):
    reuse(f'{W}/old/A.py')['A01b'](s); s.plate('oak_lkm',blur=8)
def budget(s): reuse(f'{W}/old/A.py')['A02'](s); s.plate('oak_lkm',blur=8)
def gone(s):   # three dollars, half a second
    W0=s.T; g=W0('a08:gone')-.05; cnum(s,'oak_lkm',lambda t:240-sum(t>=g+.16*i for i in range(3)),z0=.96,z1=1.16); [(s.sfx(g+.16*i,'coin_ding',3),s.sfx(g+.16*i,'beep',2),s.shake(g+.16*i,9,.14)) for i in range(3)]
carry('A',V,over=dict(A01b=keys,A02=budget,A08=gone),skip=('A01',))
