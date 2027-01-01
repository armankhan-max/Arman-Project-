import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import V
def free(s):   # your own sneakers on the concrete, and nobody counts
    D=s.dur; n=max(3,round(D/.5)); g=Gait(.46); g.walk(-.15,D+.3,n,'R'); povfeet(s,'dawn',(-6.6,2.42),g,lambda t:-1,ang=90,zoom=lambda t:1+.05*t/D); [s.sfx(k,'thump',-3) for k in g.land if 0<k<D]; s.sfx(0,'wind_soft',2); s.sfx(.1,'birds_day',-4)
carry('J',V,over=dict(J05=free))
