import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import V,at,rd,noprints,WET
def n20(s): cnum(s,'elm_low',lambda t:min(20,int(max(0,t-.02)/.032)),1.0,1.16,red='5dff9a'); [s.sfx(.05+i*.09,'beep',-9+i*.6) for i in range(7)]; s.sfx(.68,'coin_ding',2)
def bill(s): s.props=[p for p in s.props if p[1].__name__!='cr']
carry('F',V,over=dict(F04b=n20),post=dict(F08=bill))
