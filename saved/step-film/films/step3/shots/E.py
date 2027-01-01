import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import V,at,rd,noprints,WET
def n0(s): cnum(s,'elm_low',lambda t:0,1.0,1.2,red='ff3b4e',blink=lambda t:1 if (t*2.5)%1>.5 else 0); rd(s,.2); [s.sfx(.05+i*.40,'beep_low',4) for i in range(3)]; s.shake(.05,8,.2)
carry('E',V,over=dict(E05b=n0))
