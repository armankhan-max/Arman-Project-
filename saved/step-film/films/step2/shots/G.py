import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import V,at

def line_(s):   # her own toes on the line
    D=s.dur; g=Gait(); povfeet(s,'gym',(-.38,1.9),g,lambda t:237,ang=90,zoom=lambda t:1.0+.10*t/D); s.sfx(0,'heartbeat',3); s.sfx(.9,'heartbeat',3)
def raw(s):   # three years of holding it in
    y=yc(s,'gym_bl',x=PW/2,yaw=-6,emo='hurt',look=(0,-.2),z0=1.22,z1=1.52,cy=.49); W0=s.T; h=W0('g09:holding')-.1; y.do(-1,dur=.01,R=(13,-10,24,'fist',0),L=(13,-10,24,'fist',0)); y.tremble(0,s.dur+.1,1.3); y.do(h,dur=.3,emo='angry',look=(0,0),sh=7); s.prop(tearp(y,1,.5,sp=7),'front'); s.sfx(.2,'heartbeat',5); s.sfx(1.0,'heartbeat',5); s.sfx(h,'breath',3)
def toilet(s):   # counting every one of them down the corridor
    D=s.dur; g=Gait(.44); g.walk(-.1,D+.2,5,'R'); ks=[k for k in g.land if 0<k<D]; povfeet(s,'oak',(-2.4,.3),g,steps(61,ks),ang=90,flashk=ks); feesnd(s,ks,1)
def river(s):   # and round they go, for nothing
    reuse(f'{W}/old/C.py')['C05'](s)
def lilym(s):
    l=lilybed(s,(.35,),z=(1.5,1.9)); s.sfx(0,'clock_ticks',-3)
carry('G',V,over=dict(G02=line_,G09b=raw,G10b=toilet,G12c=river,G13b=lilym),post=dict(G04b=lambda s:dropf(s,'f'),G13=lambda s:setattr(s,'props',[])))
