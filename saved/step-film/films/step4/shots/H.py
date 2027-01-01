import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import V,rd
def n100(s): cnum(s,'dawn_end',lambda t:100,1.0,1.18,red='ff3b4e',blink=lambda t:1 if (t*2.4)%1>.5 else 0); rd(s); [s.sfx(.05+i*.42,'beep_low',4) for i in range(3)]; s.shake(.05,7,.2)
def tilt(s):   # from the plain sneakers up to the wet hood
    s.plate('dawn_end',blur=8,fg=False); sunny(s); D=s.dur; W0=s.T; a=s.actor('tesn',px=(1120,1290),ppm=800,cast=TESN,speaker='TESSA',yaw=-14,emo='worried',look=(-.2,-.3),wet=.45,order=4); mq(a); a.do(-1,dur=.01,pose='rest',sh=4); a.tremble(0,D,.35); a.do(1.6,dur=.3,look=(0,0)); b0=a.bone('anR',.0) if 0 else None; s.cam(0,.49,.90,1.75); s.cam(.3,.49,.20,1.6,dur=D-.5,ease='smooth'); s.sfx(.2,'breath',-4)
carry('H',V,over=dict(H02=tilt,H05=n100),skip=('H02b',))
