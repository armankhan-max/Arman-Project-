import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import sock,mplate
@shot('B01','b01-0.12')
def _(s):   # out of the bedroom, down the hallway, as she sees it
    D=s.dur; g=Gait(.42); g.walk(-.25,D+.3,5,'L'); ks=[k for k in g.land if 0<k<D]; povfeet(s,'hall',(.9,-2.85),g,steps(268,ks),ang=-90,sock=1,flashk=ks,walls=((-.44,'f2d3ae'),(.45,'f7dcb8'))); feesnd(s,ks,0)
@shot('B02','b01:for-0.14')
def _(s):   # the tap, the glass; the number keeps falling behind it
    s.plate('kit_mom',blur=2); s.light(tint=(1.03,1.0,.97)); D=s.dur; W0=s.T; w=W0('b01:water'); k=W0('b01:Twelve')-.06; lv=lambda T:clamp((T-s.t0)/(w-.0)) if T-s.t0<k else 1-.55*clamp((T-s.t0-k-.25)/.6)
    y=sock(you(s,(.12,1.85,0),yaw=-155,emo='neutral',look=(0,-.5),order=5)); y.do(-1,dur=.01,R=(-4,-13,30,'grip',0),bndn=264); y.hold(-1,'R',glasswater(lv)); y.do(w-.05,dur=.35,yaw=22,emo='warm',look=(-.2,-.3)); y.do(k-.02,dur=.12,emo='shock',look='down'); y.do(k+.5,dur=.3,emo='dry',R=(-8,16,28,'grip',0),hpitch=-6); y.do(k+.55,dur=.2,look=(.2,-.3)); beep(s,y,k,2,low=1)
    s.sfx(0,'sink_run' if 0 else 'drip1',-2); s.sfx(k+.55,'gulp',3); cm(s,0,.15,1.85,1.02,1.70); cm(s,.02,.30,1.85,.95,1.36,dur=D); s.dolly(0,-.25,.1,.25); s.dolly(0,.05,0,0,dur=D)
@shot('B03','b01:Twelve-0.02')
def _(s):   # twelve
    W0=s.T; D=s.dur; n=5; ks=[.05+.09*i for i in range(n)]; cnum(s,'kit_mom',lambda t:max(262,267-sum(t>=k for k in ks)),z0=.98,z1=1.08,rot=2); [s.sfx(k,'coin_ding',0) for k in ks]; s.sfx(ks[-1],'beep',2); s.shake(ks[-1],8,.25)
@shot('B04','b02-0.12')
def _(s):   # back the way she came
    s.plate('bathm_hall'); D=s.dur; y=sock(you(s,(-3.4,-2.78,0),yaw=20,emo='worried',look=(.1,-.5),order=5)); per=.40; n=6; y.walk(-.25,-.25+per*n,(-3.4+.52*n,-2.74,0),swing=.6); ks=[k for k in(-.02+per*i for i in range(n)) if .02<k<D]; v=steps(262,ks); ydo(y,v); [flashb(y,k,.15) for k in ks]; feesnd(s,ks,0); minus(s,lambda t:(lambda b:(b[1],b[2]))(y.bone('head',t,(0,34,0))),ks,layer='front',size=96)
    a,b=s.project(-3.3,-2.78,1.0),s.project(-1.5,-2.75,1.05); s.cam(0,a[0]+60,a[1]+40,1.75); s.cam(0,b[0]+40,b[1]+30,1.30,dur=D,ease='lin'); s.dolly(0,0,0,.35); s.dolly(0,0,0,-.25,dur=D,ease='lin')
@shot('B05','b02:grab-0.14')
def _(s):   # the charger on her desk, her own hand
    mplate(s,'wall',blur=2); D=s.dur; W0=s.T; k=W0('b02:charger')+.10; cx,cy=790,925
    def ob(c,t): 
        if t<k: c.translate(cx,cy-10); c.scale(4.2,4.2); c.rotate(70); charger(c)
    s.prop(ob,'mid')
    def hd(c,t):
        u=smooth(t/(k-.02)); v=smooth((t-k-.06)/.5); x=lerp(cx-620,cx-20,u)-260*v; yy=lerp(cy+560,cy+10,u)+330*v
        if t>=k: c.save(); c.translate(x+18,yy-10); c.scale(4.2,4.2); c.rotate(40); charger(c); c.restore()
        bighand(c,s.getlight(t),x-40,yy+30,11.5,-38,shapemix('open','pinch',smooth((t-k+.14)/.16)),'R')
    s.prop(hd,'front'); s.sfx(k,'pop',0); s.sfx(k,'sigh_cloth',-8); s.cam(0,cx+40,cy-120,1.45); s.cam(0,cx-10,cy-60,1.85,dur=D); s.dolly(0,-.1,.12,0); s.dolly(0,.05,0,.15,dur=D); bob(s,1.9,.8,t1=k-.2)
@shot('B06','b02:Another-0.14')
def _(s):   # another ten; the thought arrives
    y=scu(s,'tum','morn_side',x=1150,y=1960,ppm=980,blur=8,z0=1.18,z1=1.34,cy=.48,yaw=12,emo='warm',look=(.5,-.1)); s.light(tint=(1.02,.99,.97)); W0=s.T; k=W0('b02:ten'); fgon(s); y.do(-1,dur=.01,R=(25,2,30,'pinch',0)); y.hold(-1,'R',charger); y.do(k-.05,dur=.14,emo='shock',look=(-.1,-.8),mopen=0); y.do(k+.45,dur=.3,emo='worried'); [s.sfx(k-.1+.07*i,'coin_ding',-1) for i in range(5)]; s.sfx(k+.25,'beep_low',0)
@shot('B07','b03:balance-0.34')
def _(s):   # the number in her head runs to zero
    W0=s.T; D=s.dur; z=W0('b03:zero')+.10; a=.15; f=lambda t:252*(1-clamp((t-a)/(z-a))**1.25) if t<z else 0; v=lambda t:int(round(f(t))); cnum(s,'morn_side',v,z0=.96,z1=1.24,blink=lambda t:t>z,rot=-2); [s.sfx(a+i*(z-a)/16,'beep',-8+i*.3) for i in range(16)]; s.sfx(z,'beep_low',6); s.sfx(z+.2,'beep_low',5); s.sfx(z,'sad_hit',-4); s.shake(z,18,.4); s.prop(lambda c,t:c.drawRect(SCREEN,fill('ff2040',.20*(int(t*6)%2))) if t>z else None,'screen')
def lockk(k,topen=99):
    def f(c,t,P,O):
        for fy,h,sg,x,z,pi in O:
            if h!='R' and h!='L': continue
            u=back(clamp((t-k+.13)/.13),1.1) if t<topen else 1-back(clamp((t-topen)/.22))
            if t<k-.13: continue
            for g in(-1,1):
                A=[(x+g*lerp(.24,.085,u),fy+v) for v in(-.06,.13)]; B=[(x+g*lerp(.20,.020,u),fy+v) for v in(-.06,.13)]; zt=lerp(.02,.10,u); q=[pj(P,(*A[0],.0))[:2],pj(P,(*A[1],.0))[:2],pj(P,(*A[1],zt))[:2],pj(P,(*B[1],zt+.03))[:2],pj(P,(*B[0],zt+.03))[:2],pj(P,(*A[0],zt))[:2]]; p=spline(q,True,.06); c.drawPath(p,stroke(INK,10)); c.drawPath(p,sk.Paint(AntiAlias=True,Shader=sk.GradientShader.MakeLinear([q[0],q[3]],[skc(v) for v in('7f8ab4','eef3ff','a3aecb')],[0,.5,1]))); m=pj(P,((A[0][0]+B[0][0])/2,fy+.035,zt+.02)); c.drawCircle(m[0],m[1],13,stroke(INK,6)); c.drawCircle(m[0],m[1],13,fill(mix(RED,'ffffff',.3*(.5+.5*math.sin(t*9)))))
    return f
@shot('B08','b04-0.10')
def _(s):   # out on the street, in her eyes: two steps and the magnets bite
    D=s.dur; W0=s.T; k=W0('b04:snaps')+.05; g=Gait(.44); g.walk(-.2,k-.02,3,'L'); ks=g.land[:-1]; v=lambda t:max(0,2-sum(t>=x for x in ks))
    def mag(c,t,P):
        if t>k: return
        q=random.Random(int(t*24))
        for i in range(9): x=q.uniform(-.2,.2); a=pj(P,(x,g.body(t)+.35+q.uniform(-.2,.3),0)); b_=(a[0]+q.uniform(-50,50),a[1]-q.uniform(60,160)); c.drawPath(spline([a[:2],((a[0]+b_[0])/2+q.uniform(-26,26),(a[1]+b_[1])/2),b_],False),stroke('9fe8ff',6,.8*smooth((t-.25)/.4)))
    povfeet(s,'town',(-2.5,2.3),g,v,ang=90,flashk=ks+[k],lockk=lockk(k),extra=mag,zoom=lambda t:1+.16*smooth((t-k)/.12)); feesnd(s,ks,0); s.sfx(.3,'metalcreak',-4); s.sfx(k,'clang',7); s.sfx(k,'thump',9); s.sfx(k+.02,'metalsnap',6); s.shake(k,44,.6); flash(s,k,.6,.09); s.prop(lambda c,t:[dust(c,960+dx,880,t-k,210,9,'f4f1fb',i) for i,dx in enumerate((-330,0,330))] if t>k else None,'screen')
@shot('B09','b04:straight-0.06')
def _(s):   # her body keeps going, the sneakers do not
    s.plate('town_side'); D=s.dur; y=you(s,(-2.3,2.2,0),yaw=78,emo='shock',look=(.6,.2),order=6,pack=1); y.do(-1,dur=.01,bndn=0,bndl=0,fRf=10,fLf=-9,L=(14,30,18,'open',0),R=(16,26,22,'open',0),wind=-2); y.do(0,dur=.22,ease='out',rot=36,lean=16); y.do(.26,dur=.30,rot=-26,lean=-14,wind=2); y.do(.60,dur=.26,rot=16,lean=8); y.do(.90,dur=.22,rot=-6,lean=-4); y.do(1.14,dur=.2,rot=0,lean=0,emo='scared',look='down')
    for i in range(5): y.do(.02+.17*i,dur=.16,ease='lin',R=((10,32,10) if i%2 else (18,-6,26))+('open',0),L=((16,-4,28) if i%2 else (12,34,8))+('open',0))
    y.do(1.10,dur=.2,pose='rest'); lockon(s,y,'R',-9); lockon(s,y,'L',-9); walkers(s,((-5.4,3.0,1,34),(.6,3.0,-1,45)),D,sp=1.2); [setattr(a,'order',2) for a in s.actors[1:]]; s.sfx(0,'whoosh_fast',2); s.sfx(.05,'boing',4); s.shake(0,16,.3); leaves(s,6,5); cm(s,0,-2.2,2.2,.85,1.9); cm(s,.02,-2.3,2.2,.78,2.25,dur=D,ease='lin'); s.dolly(0,.3,-.2,0); s.dolly(0,-.15,-.1,.1,dur=D)
@shot('B10','b05-0.12')
def _(s):   # she pulls. not an inch.
    D=s.dur; W0=s.T; m=W0('b05:move')-.1; g=Gait(); lf=lambda h,t:.02*abs(math.sin(t*16))*(h=='R')*smooth((t-.1)/.1)*(t<m+.5)
    def hd(c,t,P):
        x,yy,w=pj(P,(.105+.004*math.sin(t*40),.05,.30)); [bighand(c,Light((-.5,-.8),shade=(.8,.74,.9)),x+sg*92+5*math.sin(t*38),yy+60-26*abs(math.sin(t*8)),17,-92+sg*14,'grip','R' if sg>0 else 'L') for sg in(-1,1)]
    povfeet(s,'town',(-1.3,2.3),g,lambda t:0,ang=90,lockk=lockk(-9),lift=lf,hands=hd,pitch=78,zoom=lambda t:1.10+.10*t/D); s.sfx(0,'metalsqueeze',1); s.sfx(m,'metalcreak',-2); s.sfx(.2,'heartbeat',2)
@shot('B11','b05:until-0.10')
def _(s):   # people stream round her; one hand comes with a bill
    s.plate('town_side'); D=s.dur; W0=s.T; y=you(s,(-2.3,2.2,0),yaw=34,emo='sad',look=(.8,.1),order=6,pack=1); y.do(-1,dur=.01,bndn=0,bndl=0,pose='clasp'); lockon(s,y,'R',-9); lockon(s,y,'L',-9); walkers(s,((-5.2,2.9,1,52),(-4.3,3.05,1,21),(.9,2.95,-1,63)),D,sp=1.3); [setattr(a,'order',2) for a in s.actors[1:]]; k=W0('b05:someone')-.05; f=s.actor('fgw',(.2,1.0,0),cast=crowd_look(34),yaw=-78,emo='neutral',speaker='NOBODY',order=20); f.walk(-.4,D+.6,(-4.2,1.0,0)); n=s.actor('noah',(.2,2.15,0),yaw=-78,emo='warm',look='tum',speaker='NOAH',order=7); n.walk(-.6,k+.45,(-1.45,2.15,0),turn=-64); n.do(k+.30,dur=.25,R=(8,-8,34,'pinch',0)); n.hold(k+.20,'R',PR.held_bill(20,17)); y.do(k+.3,dur=.15,emo='wow'); s.sfx(0,'footsteps_walk',-2); s.sfx(k+.3,'crinkle1',2); cm(s,0,-2.0,2.2,.85,1.55); cm(s,.02,-1.95,2.2,.84,1.95,dur=D); s.dolly(0,-.45,0,0); s.dolly(0,.25,0,0,dur=D)
@shot('B12','b05:feeds-0.06')
def _(s):   # into the slot
    reuse(f'{W}/old/B.py')['B05c'](s); y=s.actors[0]; s.plate('town_side',blur=12); e=s.T('b05:into')+.47; y.do(-1,dur=.01,bndn=0); [y.do(e+.02*i,dur=.001,bndn=i) for i in range(1,21)]
@shot('B13','b06-0.10')
def _(s):   # the phone with her account; she barely looks at it
    y=scu(s,'tum','town_side',x=1150,y=1990,ppm=1000,blur=10,z0=1.18,z1=1.32,cy=.48,yaw=18,emo='tired',look=(-.1,-.7),pack=1); W0=s.T; p=W0('b06:pain'); y.do(-1,dur=.01,R=(-4,-16,34,'grip',0)); y.hold(-1,'R',phb(1.45)); y.do(p-.1,dur=.3,emo='dry',look=(.1,-.2)); y.do(p+.45,dur=.35,look=(.9,-.5),hyaw=16,emo='worried'); s.sfx(.1,'phone_buzz',-6); s.dolly(0,.12,0,0); s.dolly(0,-.08,0,.05,dur=s.dur)
@shot('B14','b07-0.12')
def _(s):   # where she looks: ankles, ankles, ankles, all of them bare
    s.plate('town_side'); D=s.dur
    for i,(x,yy,di,sd) in enumerate(((-3.6,1.7,1,34),(-2.2,2.1,1,52),(1.9,1.9,-1,21),(3.0,1.6,-1,63),(.7,2.3,-1,14),(-4.8,2.2,1,45),(4.0,2.1,-1,8))): a=s.actor(f'k{i}',(x,yy,0),cast=crowd_look(sd),yaw=78*di,speaker='NOBODY',order=int(40-yy*10)); a.walk(-.4,D+.4,(x+di*1.25*(D+.8),yy,0))
    s.sfx(0,'footsteps_run',-4); s.sfx(0,'footsteps_walk',0); leaves(s,4,3); cm(s,0,-2.4,1.9,.30,3.0); cm(s,.02,.9,1.9,.30,3.0,dur=D,ease='lin'); s.dolly(0,-.5,-.55,0); s.dolly(0,.5,-.55,0,dur=D,ease='lin')
@shot('B15','b07:NOBODY-0.10')
def _(s):   # and one band, in the middle of all of them
    s.plate('town_side'); W0=s.T; D=s.dur; o=W0('b07:one')-.03; y=you(s,(-1.0,2.1,0),yaw=8,emo='worried',look=(.6,-.6),order=9,pack=1); y.do(-1,dur=.01,bndn=19); y.do(.45,dur=.3,look=(-.6,-.6)); y.do(o-.1,dur=.2,look='down'); beep(s,y,o,5,low=1,R=1.5); y.do(o+.3,dur=.2,emo='dry',look='cam')
    for i,(x,yy,di,sd) in enumerate(((-4.4,2.7,1,34),(-3.0,1.35,1,52),(1.9,1.25,-1,21),(2.9,2.75,-1,63),(.8,3.0,-1,14),(-5.6,3.0,1,45))): a=s.actor(f'k{i}',(x,yy,0),cast=crowd_look(sd),yaw=78*di,emo=('happy','warm')[i%2],speaker='NOBODY',order=int(40-yy*10) if yy<2 else 2); a.walk(-.3,D+.4,(x+di*1.3*(D+.7),yy,0))
    s.sfx(0,'footsteps_walk',0); s.shake(o,7,.2); cm(s,0,-1,2.1,.25,2.9); cm(s,.02,-1,2.1,.78,1.55,dur=o,ease='smooth'); cm(s,o,-1,2.1,.72,1.8,dur=.3,ease='out'); s.dolly(0,0,-.5,.2); s.dolly(0,0,0,0,dur=o)
