import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import V
def free(s):   # your own sneakers on the concrete, and nobody counts
    D=s.dur; n=max(3,round(D/.5)); g=Gait(.46); g.walk(-.15,D+.3,n,'R'); povfeet(s,'dawn',(-6.6,2.42),g,lambda t:-1,ang=90,zoom=lambda t:1+.05*t/D); [s.sfx(k,'thump',-3) for k in g.land if 0<k<D]; s.sfx(0,'wind_soft',2); s.sfx(.1,'birds_day',-4)
def last(s):   # one more step gone for her, then the film closes
    D=s.dur; s.tnum=lambda t:100 if t<.47 else 99; s.fade(D-.55,D-.04,0,1,'000000')
carry('J',V,over=dict(J05=free),post=dict(J10b=last))
