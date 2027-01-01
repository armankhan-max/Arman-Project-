import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import V,at,rd,plain,WET
def n18(s): cnum(s,'elm_low',lambda t:18,1.0,1.16,red='ff3b4e',blink=lambda t:1 if (t*2)%1>.5 else 0); rd(s); [s.sfx(.05+.5*i,'beep_low',3) for i in range(3)]; s.shake(.05,9,.2)
def short(s):   # your own feet, too few steps
    D=s.dur; g=Gait(); povfeet(s,'elm',(-.6,2.7),g,lambda t:18,ang=90,tint_=WET,zoom=lambda t:1+.26*smooth(t/D)); s.sfx(0,'heartbeat',5); s.sfx(.8,'heartbeat',5); s.sfx(D*.55,'beep_low',3)
carry('B',V,over=dict(B07b=n18,B08=plain('B','B08'),B09=short))
