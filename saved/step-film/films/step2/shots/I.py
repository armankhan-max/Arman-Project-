import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import V,at

def corner(s):   # smaller and smaller against the lockers while everybody passes
    s.plate('oak_lkm',grade=dict(sat=.40,sepia=.18)); D=s.dur; W0=s.T; y=you(s,(9.7,1.45,0),yaw=-4,emo='sad',look=(0,-.5),order=2); y.do(-1,dur=.01,pose='clasp'); y.do(.1,dur=D*.8,crouch=.42,lean=14,sh=9,hpitch=12); mq(y); y.do(W0('i04:crazy')-.1,dur=.2,look=(0,-.9),emo='closed')
    for i,(X,sd,g,t0,Y) in enumerate(((7.0,34,1,-.5,.5),(12.5,21,-1,.1,.25),(6.6,52,1,.9,.4),(12.9,63,-1,1.3,.6))): a=s.actor(f'r{i}',(X,Y,0),cast=crowd_look(sd),yaw=78*g,emo='happy',speaker='NOBODY',order=9+i); a.walk(t0,t0+2.,(X+5.8*g,Y,0))
    s.sfx(0,'footsteps_walk',1); s.sfx(0,'crowd_murmur',-5); s.prop(lambda c,t:c.drawRect(SCREEN,sk.Paint(Shader=sk.GradientShader.MakeRadial((960,540),1150,[fill('120a30',0).getColor(),fill('120a30',.75*smooth(t/D)).getColor()],[.30,1]))),'screen'); cm(s,0,9.7,1.1,.85,1.75); cm(s,.02,9.7,1.1,.85,1.25,dur=D); s.dolly(0,0,0,.25); s.dolly(0,0,0,-.2,dur=D)
carry('I',V,over=dict(I04=corner),post=dict(I02=lambda s:dropf(s,'bub')))
