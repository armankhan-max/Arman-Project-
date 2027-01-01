import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from stage import when as at

def V(T):
    """steps left, by the clock of this part"""
    def cd(t0,t1,a,b): return a if T<t0 else b if T>=t1 else int(a+(b-a)*(T-t0)/(t1-t0))
    if T>at('i07:ZERO')-.04: return 0
    if T>at('i05:one'): return 1
    if T>at('i05:two'): return 2
    if T>at('i02')-.05: return 3
    if T>at('i01')-.2: return 4
    if T>at('g07:Sixteen'): return 16
    if T>at('g07:Seventeen'): return 17
    if T>at('g07:Eighteen'): return 18
    if T>at('g03:step'): return 19
    if T>at('f04:Twenty')-.1: return 20
    if T>at('c05:ZERO'): return 0
    for k,v in (('ONE',1),('TWO',2),('THREE',3)):
        if T>at('c04:'+k)-.05: return v
    if T>at('c04:Five')-.05: return 5
    if T>at('c04:Ten')-.05: return 10
    if T>at('c03')-.1: return cd(at('c03'),at('c04:Ten'),14,11)
    for k,v in (('Fifteen',15),('Sixteen',16),('Seventeen',17)):
        if T>at('c02:'+k)-.05: return v
    if T>at('b01')-.2: return 18
    for k,v in (('a07:Twenty',25),('a07:Thirty#2',30),('a07:Thirty',35)):
        if T>at(k)-.05: return v
    return 42
WET=(.80,.86,1.04)
def rainpov(s,n=90): rain3(s,n,.5,0,2.7) if 'rain3' in globals() else None
def num42(s): cnum(s,'pharm_extm',lambda t:42,1.0,1.14,red='ff3b4e',blink=lambda t:1 if (t*2.2)%1>.5 else 0); rd(s); [s.sfx(.05+i*.45,'beep_low',2) for i in range(int(s.dur/.45))]
def rd(s,a=.16): s.prop(lambda c,t:c.drawRect(SCREEN,fill(RED,a*max(0,math.sin(t*9)))),'screen')
def noprints(s,*a): pass
def plain(sec,name):
    def f(s): g=reuse(f'{W}/old/{sec}.py')[name]; g.__globals__['prints']=lambda *a,**k:None; g(s)
    return f
def stretch(s):   # one stride, as long as it goes
    D=s.dur; W0=s.T; k=W0('a06:limit'); g=Gait(.95); g.walk(k-.9,k,1,'R'); povfeet(s,'elm',(-1.2,2.7),g,lambda t:42,ang=90,flashk=[k],tint_=WET,zoom=lambda t:1+.1*smooth(t/D)); feesnd(s,[k],3); s.sfx(k,'splash',2); s.sfx(.1,'metalcreak',-12)
RED='ff3b4e'
carry('A',V,over=dict(A02=num42,A06=plain('A','A06'),A06c=stretch))
