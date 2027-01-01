import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import V,at

def onestep(s):   # she looks down: one more on the counter
    D=s.dur; W0=s.T; q=W0('f02:step')+.05; g=Gait(); povfeet(s,'gym',(0,1.3),g,lambda t:237+(t>=q),ang=0,flashk=[q],zoom=lambda t:1.0+.14*smooth(t/D)); s.sfx(q,'coin_ding',4); s.sfx(q,'magic_shimmer',-2); s.sfx(q,'beep',2); s.prop(lambda c,t:PR.burst(c,1090,640,t-q,r=420,n=16,col='5dff9a'),'screen')
def nospot(s): s.props=[]
carry('F',V,over=dict(F02c=onestep),skip=('F02d',),post=dict(F03b=nospot))
