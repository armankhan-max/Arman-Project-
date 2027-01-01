import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import V,at,rd,noprints,WET
def n4(s): cnum(s,'elm_porch',lambda t:4,1.0,1.14,red='ff3b4e',blink=lambda t:1 if (t*2.1)%1>.5 else 0); rd(s); [s.sfx(.05+.48*i,'beep_low',3) for i in range(3)]
def n3(s): cnum(s,'elm_porch',lambda t:4 if t<.1 else 3,1.1,1.26,red='ff3b4e'); rd(s,.1); s.sfx(.10,'beep_low',4); s.sfx(.6,'heartbeat',4); s.shake(.1,8,.2)
def n0(s):
    k=s.T('i07:ZERO')-.04; cnum(s,'kitchen_floor',lambda t:1 if t<k else 0,1.0,1.26,red='ff3b4e'); s.sfx(k,'beep_low',6); s.sfx(k,'dong_low',3); s.shake(k,12,.3); s.sfx(max(0,k-.9),'heartbeat',5); s.prop(lambda c,t:c.drawRect(SCREEN,fill('ff3b4e',.45*max(0,1-abs(t-k)/.3))),'screen')
carry('I',V,over=dict(I01c=n4,I02=n3,I07=n0))
