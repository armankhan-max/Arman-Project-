import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import V,at,rd,noprints,WET
def n0(s): cnum(s,'elm_low',lambda t:0,1.0,1.22,red='ff3b4e'); rd(s,.16); s.sfx(.05,'dong_low',2); s.sfx(.05,'beep_low',3)
def quiet(s): s.props=[p for p in s.props if p[1].__name__!='sc']
carry('D',V,over=dict(D04=n0),skip=('D04b',),post=dict(D07=quiet))
