import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
def sunglow(s,a=.3,x=.15,y=.05): s.prop(lambda c,t:shine(c,PW*x,PH*y,PW*.75,a,(255,222,150)),'front')
DO=(.02,-.34,.61); ME=(0,-1.35,.61)
@shot('F01','f01-0.20')
def _(s):   # the next sunday, at eight in the morning
    s.plate('porc_wide'); D=s.dur; sunglow(s,.34,.95,.05); W0=s.T; k=W0('f01:eight')-.1
    def ck(c,t): v=back(clamp((t-k)/.25),1.6); c.save(); c.translate(1560,300); c.scale(v*1.25,v*1.25); c.drawCircle(0,0,100,stroke(INK,16)); c.drawCircle(0,0,100,fill('fffaf0')); [c.drawLine(math.sin(q)*76,-math.cos(q)*76,math.sin(q)*90,-math.cos(q)*90,stroke('8a90c0',8)) for q in np.arange(0,6.28,math.tau/12)]; c.drawLine(0,0,math.sin(math.tau*8/12)*48,-math.cos(math.tau*8/12)*48,stroke(INK,14)); c.drawLine(0,0,0,-72,stroke(INK,9)); c.drawCircle(0,0,10,fill('ff6b5a')); c.restore()
    s.prop(ck,'screen',k); s.sfx(0,'birds_day',-2); s.sfx(k,'church_bell' if 0 else 'elevator_ding',-12); s.cam(0,.47,.46,1.0); s.cam(0,.5,.58,1.35,dur=D)
@shot('F02','f01:someone-0.14')
def _(s):   # someone knocks on your parents' front door
    s.plate('porc_doors'); D=s.dur; W0=s.T; k=W0('f01:knocks')-.05; KS=[k,k+.24,k+.48]; x0,y0=s.project(.12,-.12,1.78)
    def arm(c,t):
        u=smooth((t-.02)/.25)*(1-smooth((t-k-.85)/.3)); n=max([math.exp(-((t-q)/.055)**2) for q in KS]); z=s.ppm(0,-.2,1.6)/100; x,y=x0+(1-u)*520+26*(1-n)*u,y0+(1-u)*420+16*(1-n)*u; g=limb([(x+150*z,y+130*z),(x+62*z,y+62*z),(x+12*z,y+10*z)],[24*z,21*z,15*z]); c.drawPath(g,stroke(INK,4.4*z)); c.drawPath(g,fill('8fa8d8')); cf=limb([(x+19*z,y+16*z),(x+9*z,y+7*z)],[17*z,16*z]); c.drawPath(cf,stroke(INK,4*z)); c.drawPath(cf,fill('7a94c8')); c.drawCircle(x,y,12*z,stroke(INK,4*z)); c.drawCircle(x,y,12*z,fill('fffdf6')); [c.drawPath(spline([(x-10*z,y-7*z+6*i*z),(x-4*z,y-6*z+6*i*z)],False),stroke(INK,1.8*z)) for i in range(3)]
        for i in range(3):
            if 0<t-KS[i]<.22: [c.drawLine(x-(15+w*30*(t-KS[i])*3)*z*math.cos(a),y+(15+w*30*(t-KS[i])*3)*z*math.sin(a),x-(22+w*30*(t-KS[i])*3)*z*math.cos(a),y+(22+w*30*(t-KS[i])*3)*z*math.sin(a),stroke('ffffff',3*z,1-(t-KS[i])/.22)) for a,w in((-.7,1),(0,1),(.7,1))]
    s.prop(arm,'front'); [(s.sfx(q,'thump',3),s.shake(q,5,.12)) for q in KS]; s.sfx(0,'birds_day',-7); s.cam(0,x0+40,y0+30,1.35); s.cam(0,x0+30,y0+20,1.6,dur=D)
@shot('F03','f02-0.12')
def _(s):   # your dad opens it
    s.plate('porc_dooro'); D=s.dur; d=s.actor('dadm',DO,yaw=4,emo='tired',order=1,speaker='DAD'); d.do(-1,dur=.01,pose='rest',lid=.5,hroll=4); d.do(.35,dur=.2,emo='wow',lid=0,hroll=0,eye=1.1,mopen=.1); d.do(.75,dur=.25,emo='happy',smile=1); s.sfx(0,'door_creak',-3); s.sfx(0,'birds_day',-7); x=s.project(.05,-.3,1.68); s.cam(0,x[0]-50,x[1]+30,1.15); s.cam(0,x[0]-20,x[1]+20,1.35,dur=D)
def you(s,plate='porc_rev',blur=0,emo='happy',**k): s.plate(plate,blur=blur); y=s.actor('tumh',ME,yaw=0,emo=emo,order=2,speaker='TUM',**k); y.blinks=[]; cups2(s,y); return y
@shot('F04','f03-0.12')
def _(s):   # and there you are, in your old oversized hoodie
    y=you(s); D=s.dur; W0=s.T; k=W0('f03:wearing')-.1; y.do(k,dur=.4,hpitch=8,look=(0,-.6),hroll=5); y.do(k+1.1,dur=.35,hpitch=0,look=(0,0),hroll=-3); y.blink(.45,'RL',.07,.05,.09); sunglow(s,.35,.15,.1); s.sfx(0,'birds_day',-6); x=s.project(0,-1.35,1.50); s.cam(0,x[0],x[1],1.0); s.cam(0,x[0],x[1]+20,1.3,dur=D)
