from zero import *
NG=dict(tint=(.62,.64,1.0),bright=-.03,sat=.9)
def lying(s,n,x,y,ppm,q0,q1,h,col,emo='closed'):
    a=act(s,n,px=(x,y),ppm=ppm,yaw=0,emo=emo,pose='chest2',rot=-88,scale=1.0,speaker='-'); s.prop(quilt(q0,q1,y+int(.07*ppm),h,col),'mid'); return a
@shot('L01','l01-0.7')
def _(s): pl(s,'suds_wide',grade=NG); s.cam(0,.5,.5,1.05); s.cam(0,.5,.5,1.15,dur=s.dur); s.sfx(0,'night',-14); s.sfx(.3,'switch',-6); s.prop(dark(.18),'mid')
@shot('L02',"l01:Danny's-0.15")
def _(s): pl(s,'suds_cot'); a=lying(s,'dan',1365,775,540,800,1290,205,'8a4a5a'); zzz(a); s.cam(0,.44,.56,1.5); s.cam(0,.44,.56,1.65,dur=s.dur); s.sfx(.2,'snore',-10)
@shot('L03',"l01:Penny's-0.15")
def _(s):
    pl(s,'suds_low',grade=NG,blur=4); C=['f4c24a','8fd0c0','e88aa0','bfe0f4','f2a26a']
    def pile(c,t):
        for i,cx in enumerate(C): y=1130-i*66; p=spline([(620-(i%2)*30,y-40),(1152,y-58),(1720+(i%3)*24,y-38),(1740,y+18),(1152,y+30),(600,y+18)],True,.12); ol(c,p,cx,8); shd(c,p,0,-14); c.drawLine(700,y+2,1650,y+2,stroke(INK,4,.35))
    s.prop(pile,'back'); a=lying(s,'penny',1660,790,800,1225,1620,190,'e8b23a'); zzz(a); s.cam(0,.5,.6,1.35); s.cam(0,.5,.58,1.5,dur=s.dur)
@shot('L04',"l01:And-0.15")
def _(s): pl(s,'lot_wide'); a=act(s,'waltc',(-4.3,-1.1,0),yaw=70,emo='gentle',pose='holdR'); a.hold(0,'R',PR.screwdriver); a.walk(0,3.2,(-1.6,-1.0,0),turn=50); s.prop(snow(90)); s.cam(0,.4,.55,1.3); s.cam(0,.46,.55,1.5,dur=s.dur); s.sfx(0,'snowsteps',-8); s.sfx(max(1,s.dur-.6),'car_door',-6)
@shot('L05','l02-0.4')
def _(s): a=drv(s,'d_nite',emo='gentle',pose='holdR',look='down'); a.hold(0,'R',PR.screwdriver); fr(s,a,1.4,1.2); s.prop(frost(.25)); breath(a)
@shot('L06','l03-0.3')
def _(s):
    pl(s,'wag_deck'); T=[.1,.45,.8,1.15]; T2=s.T("l03:spring-0.3"); XY=[(300,470),(2010,470),(300,880),(2010,880)]
    def f(c,t):
        for i,(x,y) in enumerate(XY):
            u=max(0,t-T[i]-.35); c.save(); c.translate(x+(120 if i%2 else -120)*u,y-420*u+1100*u*u); c.rotate(720*max(0,t-T[i])); c.scale(4.2,4.2); c.drawCircle(0,0,8,fill(INK)); c.drawCircle(0,0,6,fill('c8d0e0')); c.drawLine(-4,0,4,0,stroke(INK,2)); c.restore()
        u=t-T2
        if u>0: y=lerp(620,-300,u*1.1)+500*u*u; c.save(); c.translate(1152+260*u,y); c.rotate(400*u); q=[(math.sin(k*1.57)*34,(k-12)*(13+5*math.sin(t*30))) for k in range(25)]; c.drawPath(poly(q,False),stroke(INK,20)); c.drawPath(poly(q,False),stroke('dfe6f4',10)); c.restore()
    s.prop(f); s.cam(0,.5,.5,1.05); s.cam(0,.5,.5,1.18,dur=s.dur); [s.sfx(x,'ratchet',-10) for x in T]; s.sfx(T2,'boing',-8)
@shot('L07',"l03:And-0.15")
def _(s): pl(s,'wag_hat_nite',blur=9); P2(s,1152,690,17,lambda c,t:cassette(c,loose=1)); s.cam(0,.5,.52,1.08); s.cam(0,.5,.52,1.2,dur=s.dur); s.sfx(.2,'tape_eat',-16)
@shot('L08',"l03:You-0.15")
def _(s):
    pl(s,'wag_hat_nite',blur=9); u=lambda t:smooth(clamp(t/max(.5,s.dur-.6))); P2(s,1152,690,19,lambda c,t:(cassette(c,spin=t*3,loose=1-u(t)))); 
    def pen(c,t): c.save(); c.translate(1152-120,690); c.rotate(20+6*math.sin(t*9)); c.scale(17,17); c.translate(0,9); pencil(c); c.restore(); ol(c,limb([(1050,860),(1190,1010),(1500,1360)],[70,96,140]),SKIN,7); [ol(c,limb([(1010+i*38,850+i*16+6*math.sin(t*9)),(1060+i*40,930+i*18)],[40,44]),SKIN,7) for i in range(3)]
    s.prop(pen,'front'); s.cam(0,.5,.55,1.15); s.cam(0,.5,.55,1.3,dur=s.dur); s.sfx(.1,'ratchet',-14); s.sfx(.9,'ratchet',-14)
@shot('L09',"l03:way-0.4")
def _(s): a=drv(s,'d_nite',emo='gentle',pose='work',look='down'); a.do(.5,emo='warm'); fr(s,a,1.25,1.15); s.prop(frost(.2))
@shot('L10','l04-0.5')
def _(s):
    pl(s,'wag_deck'); T=s.T("l04:press"); S_=s.meta['slot']; cx=(S_[0][0]+S_[1][0])/2; cy=(S_[0][1]+S_[2][1])/2
    def f(c,t):
        u=smooth((t-.1)/.6)
        if u<1: c.save(); c.clipRect(sk.Rect.MakeLTRB(0,0,PW,cy+74)); c.translate(cx,cy+lerp(420,0,0)+0); k=lerp(26,17,u); c.scale(k*1.6,k*lerp(1.2,.35,u)); cassette(c); c.restore()
        if t>T: c.drawCircle(1930,410,22,fill(INK)); c.drawCircle(1930,410,15,fill('ff5a4a')); c.drawCircle(1930,410,70,fill('ff5a4a',.35,blur=26))
    s.prop(f); s.cam(0,.5,.46,1.15); s.cam(0,.5,.47,1.4,dur=s.dur); s.sfx(.6,'clunk',-4); s.sfx(T,'click',0); s.sfx(T+.3,'tape_hiss',-10)
def rosy(s,plate='kitchen_noon',**k):
    pl(s,plate); a=act(s,'rose',k.pop('at',(-.1,2.35,0)),speaker='ROSE',**k); s.grade(sepia=.18,tint=(1.06,1.,.92)); return a
def recorder(c,x,y,sc,t): c.save(); c.translate(x,y); c.scale(sc,sc); rr(c,-20,-13,40,26,3,'e2652a',1.6); rr(c,-14,-9,28,13,2,'fbeed2',1); [(c.drawCircle(dx,-2.5,4.4,fill(INK)),c.drawCircle(dx,-2.5,3,fill('ffffff')),c.drawLine(dx,-2.5,dx+3*math.cos(t*4),-2.5+3*math.sin(t*4),stroke(INK,1.2))) for dx in(-7,7)]; [rr(c,-14+i*7,6,5.4,4,.8,'ffffff',.8) for i in range(4)]; c.drawCircle(16,-9,1.8,fill('ff3a2a')); c.drawCircle(16,-9,5,fill('ff3a2a',.35+.2*math.sin(t*6),blur=2)); c.restore()
@shot('L11','l05-0.35')
def _(s): a=rosy(s,yaw=5,emo='curious',pose='rest',look='down'); P2(s,1090,880,5.2,lambda c,t:recorder(c,0,0,1,t),'front'); a.do("l05:light",emo='suspicious',lean=8); a.do("l05:Walt",emo='happy',look='cam',lean=0,pose='hips'); fr(s,a,2.0,1.7); s.sfx(0,'tape_hiss',-14)
@shot('L12',"l05:hearing-0.3")
def _(s): a=drv(s,'d_nite',emo='shock',pose='chest2',look='down'); a.do(.8,emo='hurt'); a.do("l05:ten-0.2",emo='happycry'); fr(s,a,1.25,1.0); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(PW,PH),fill('ffb95a',.10)),'mid')
@shot('L13','l06-0.3')
def _(s): pl(s,'kitchen_noon_l'); a=act(s,'rose',px=(1152,1540),ppm=600,yaw=8,emo='gentle',pose='chest',look='cam',speaker='ROSE'); s.grade(sepia=.18,tint=(1.06,1.,.92)); a.do("l06:lost",emo='sad'); a.do("l06:stubborn",emo='smug',pose='hips'); fr(s,a,1.45,1.25)
@shot('L14',"l06:So-0.2")
def _(s): pl(s,'kitchen_noon_l'); a=act(s,'rose',px=(1152,1540),ppm=600,yaw=0,emo='gentle',pose='mid',look='cam',speaker='ROSE'); s.grade(sepia=.18,tint=(1.06,1.,.92)); a.do("l06:some",emo='happy'); fr(s,a,1.15,1.05)
@shot('L15','l07-0.5')
def _(s): a=drv(s,'d_nite',emo='cry',pose='chest2',look=(-.6,.2),tear=.7); fr(s,a,1.15,1.0)
def pair(s,plate='f_nite',we='happycry',re='gentle',m=2.0,m1=1.8,al=.95,wy=-30,ry=26,**k):
    a=drv(s,plate,k.get('wn','waltc'),emo=we,yaw=wy,look='rose',pose=k.get('wp','lap')); r=act(s,'rose',(-.36,.72,0),scale=1.0,sit=.5,emo=re,yaw=ry,look='walt',pose=k.get('rp','lap'),alpha=al,speaker=k.get('spk','NARR')); glow(r,1.2); return a,r
@shot('L16','l08-0.7')
def _(s): a,r=pair(s,al=0,we='cry'); r.do(.1,alpha=.95,dur=.9); a.do(.7,emo='shock'); a.do("l08.end",emo='happycry'); s.cam(0,.5,.46,1.15); s.cam(0,.5,.44,1.35,dur=s.dur); s.sfx(.1,'sparkle',-4)
@shot('L17','l09-0.3')
def _(s): a,r=pair(s,re='smug',ry=6); r.do(0,look='cam',dur=.01); r.do("l09:Who-0.15",emo='happy',hroll=-6); s.cam(0,.33,.44,1.7); s.cam(0,.33,.43,2.0,dur=s.dur)
