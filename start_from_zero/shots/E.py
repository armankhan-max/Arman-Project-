from zero import *
@shot('E01','e01-0.7')
def _(s): pl(s,'work_tyl'); t=act(s,'tyler','t',sit=.0,yaw=28,emo='grin',pose='wide'); w=act(s,'walt','w',sit=-.08,yaw=-28,emo='nervous',pose='lap',look='tyler'); s.push(1.06,1.16); s.sfx(0,'pop_music',-14)
@shot('E02',"e01:Where-0.12")
def _(s): pl(s,'work_tyl_t'); t=act(s,'tyler','t',sit=.0,yaw=22,emo='smug',pose='chin'); fr(s,t,1.4,1.25)
@shot('E03','e02-0.35')
def _(s): pl(s,'work_tyl_w'); w=act(s,'walt','w',sit=.0,yaw=-20,emo='curious',pose='lap'); w.do('e02-0.05',emo='dry',look='cam'); fr(s,w,1.35,1.2); s.sfx('e02.end+0.05','cricket',-8)
@shot('E04','e03-0.25')
def _(s): pl(s,'work_tyl_t'); t=act(s,'tyler','t',sit=.0,yaw=-10,emo='grin',pose='wave',look='cam'); t.do('e03:manager',pose='pointout',emo='smug'); t.do('e03:something',pose='shrug',emo='curious'); fr(s,t,1.5,1.35)
@shot('E05',"e03:He#3-0.12")
def _(s): pl(s,'work_tyl'); t=act(s,'tyler','t',sit=.0,yaw=28,emo='smug',pose='crossed'); w=act(s,'walt','w',sit=-.05,yaw=-20,emo='nervous',pose='lap'); T=s.T('e03:beanbag'); w.do(.3,at=(121.0,2.35,.27),dur=T-.1,ease='smooth',R=(18,10,14,'open',0),L=(18,10,14,'open',0)); w.do(T,emo='scared'); s.cam(0,.68,.6,1.5); s.cam(0,.68,.62,1.7,dur=s.dur); s.sfx(.5,'bean',-6)
@shot('E06','e04-0.25')
def _(s): pl(s,'work_tyl_t'); t=act(s,'tyler','t',sit=.0,yaw=15,emo='gentle',pose='chest',hroll=-7); fr(s,t,1.25,1.1)
@shot('E07','e05-0.3')
def _(s):
    s.color_bg('3a2f6a','5a3f78'); a=act(s,'walt',px=(1152,1330),ppm=520,yaw=0,emo='worried',pose='clasp'); T=[s.T("e05-0.1"),s.T("e05:You're#2-0.1"),s.T("e05:You're#3-0.1")]
    for i,(n,x,sg) in enumerate((('boss',330,1),('clerk',1960,-1),('tyler',330,1))):
        q=act(s,n,px=(x,1400),ppm=560,yaw=sg*48,emo=['dry','suspicious','frozen'][i],pose=['crossed','holdlow','pointout'][i],speaker='-',alpha=0); q.do(T[i],alpha=1,dur=.12); q.do(T[i+1] if i<2 else s.T("e05:somewhere")+.7,alpha=0,dur=.12); q.wob(T[i],T[i]+1.6,'hpitch',5,3); a.do(T[i],look=n,yaw=-sg*30,lean=-sg*4,dur=.2); s.sfx(T[i],'whoosh',-12)
    s.push(1.0,1.1)
@shot('E08',"e05:One-0.2")
def _(s): pl(s,'work_lib_cu'); a=act(s,'walt',px=(1330,1560),ppm=640,yaw=-28,emo='curious',pose='rest',look=(-.7,-.35)); P2(s,560,1010,24,lambda c,t:laptop(c,on=1)); a.do("e05:turn",emo='blank'); a.do("e05:dear-0.1",emo='dry',look='cam'); s.cam(0,.5,.5,1.06); s.cam(0,.5,.5,1.14,dur=s.dur); s.sfx("e05:turn+0.2",'error',-8)
@shot('E09','e06-0.3')
def _(s): # 41 letters
    s.color_bg('2a2458','4a3a80'); a=act(s,'walt',px=(1152,1250),ppm=500,yaw=0,emo='worried',pose='rest',look=(0,.8),order=5); R=random.Random(9); L=[(i*.075,R.uniform(120,2180),R.uniform(-30,30),1290-(i//9)*46-R.uniform(0,26)) for i in range(41)]
    def ltr(c,x,y,r): c.save(); c.translate(x,y); c.rotate(r); c.scale(7,7); rr(c,-13,-8.5,26,17,1,'fdf6e6',1.1); c.drawPath(poly([(-13,-8.5),(0,2),(13,-8.5)],False),stroke(INK,1)); [c.drawLine(4,sg*4+1,12,-sg*4+1,stroke('d9352e',2.4)) for sg in(-1,1)]; c.restore()
    def f(back_):
        def g(c,t):
            for i,(t0,x,r,y) in enumerate(L):
                if (i%2==0)!=back_: continue
                u=clamp((t-t0)/.5); 
                if t>t0: ltr(c,x,lerp(-160,y,u*u),r*(3-2*u))
        return g
    s.prop(f(True),'back'); s.prop(f(False),'front'); a.do(1.6,emo='sad',look='down'); a.do(2.4,emo='tired',look='cam'); s.cam(0,.5,.55,1.25); s.cam(0,.5,.52,1.05,dur=s.dur); s.sfx(0,'paper',-6); s.sfx(1.2,'paper',-8); s.sfx(2.2,'paper',-10)
@shot('E10',"e06:And-0.1")
def _(s):
    pl(s,'wag_f_nite',blur=5,fg=False,grade=dict(sat=.6,tint=(.62,.6,.95))); a=act(s,'shade',px=(1152,1560),ppm=640,emo='smug',yaw=0,look='cam',pose='crossed'); a.root=(lambda t:(1152,1640,520*(1+.13*sum(back(clamp((t-x)/.35)) for x in(.7,1.6,2.5,3.4))),.1)); s.cam(0,.5,.52,1.35); mirror(s); [s.sfx(x,'grow',-8+i) for i,x in enumerate((.7,1.6,2.5,3.4))]
@shot('E11','e07-0.25')
def _(s): from_c(s,'smug',yaw=8,m=1.05,m1=.95,look='cam',hroll=6)
def from_c(s,emo,yaw,m,m1,**k): pl(s,'wag_f_nite',blur=5,fg=False,grade=dict(sat=.6,tint=(.62,.6,.95))); a=act(s,'shade',px=(1152,1560),ppm=640,emo=emo,yaw=yaw,**k); a.look.h=1.06; fr(s,a,m,m1,dy=-.02); mirror(s); return a
