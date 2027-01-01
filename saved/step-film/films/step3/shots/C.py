import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import V,at,rd,noprints,WET
def n15(s): a=s.t0 if hasattr(s,'t0') else s.start; k=.13; cnum(s,'elm_run',lambda t:16 if t<k else 15,1.0,1.2,red='ff3b4e'); rd(s,.2); s.sfx(k,'beep_low',4); s.sfx(k,'thump',2); s.shake(k,12,.25); s.sfx(.55,'heartbeat',5)
def penny(s): s.props=[p for p in s.props if p[1].__name__!='f']
carry('C',V,over=dict(C02c=n15),post=dict(C03b=penny))
