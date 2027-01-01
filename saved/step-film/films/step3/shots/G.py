import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import V,at,rd,noprints,WET
def n19(s): cnum(s,'elm_side',lambda t:20 if t<.22 else 19,1.0,1.14,red='5dff9a'); s.sfx(.22,'beep',2)
def nof(s): s.props=[p for p in s.props if p[1].__name__!='f']
carry('G',V,over=dict(G04=n19),post=dict(G05=nof))
