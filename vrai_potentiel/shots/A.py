from lueur import *
@shot('A01','a01-0.5')
def _(s):
    pl(s,'street_wide'); a=act(s,'you','walk1',yaw=60,emo='bored',pose='pockets',speaker='-'); a.walk(0,6.5,'walk3',swing=.2); b=ppl(s,['walk4','pop'],61,yaw=-50); s.fade(0,.5,1,0); cp(s,(0,.36,.55,1.55),(s.dur,.5,.52,1.45)); s.sfx(0,'steps',-12); s.sfx(0,'birds',-10)
@shot('A02',"a01:notes-0.3")
def _(s): a=C(s,'class_cu','you','bored','chin',1.5,1.4,yaw=-8,speaker='-'); a.do("a01:taille",emo='dry',look='cam')
@shot('A03',"a01:vrai-0.2")
def _(s):
    pl(s,'rink_mid'); P_=ppl(s,['nora','c4','chase'],70,yaw=lambda i:(-40,-60,50)[i],emo='happy'); a=act(s,'you','you',yaw=0,emo='dry',pose='pockets',speaker='-'); P_[2].walk(.2,s.dur-.1,(.5,.35,0)); a.do(.9,lean=-7,emo='shock'); a.do(1.6,lean=0,emo='dry',look='cam'); cz(s,.47,.5,1.3,1.4)
@shot('A04','a03-0.25')
def _(s):
    pl(s,'kitchen_noon'); p=act(s,'papi','stove',yaw=-25,emo='warm',pose='work',look='down',speaker='-'); a=act(s,'you','seat_l',sit=.45,yaw=35,emo='neutral',pose='lap',speaker='-',look='papi'); cz(s,.5,.5,1.05,1.2); p.do('a03:Papi',emo='happy',look='you',pose='wave'); s.sfx(.1,'sizzle',-12)
@shot('A05',"a03:Il-0.2")
def _(s): a=C(s,'kitchen_cu_r','papi','suspicious','holdlow',1.6,1.45,yaw=-20,look='down',speaker='-'); a.do(.9,look=(.9,-.6),yaw=20); a.do(1.8,look=(-.9,-.6),yaw=-25); a.do('a03:elles-0.1',emo='curious',pose='chin',yaw=0,look='up'); s.sfx(.3,'paper',-10); s.sfx(1.4,'drag',-14)
@shot('A06',"a03:nez-0.35")
def _(s): a=C(s,'kitchen_cu_r','papi','curious','chin',.95,.85,yaw=0,look='up',speaker='-'); T=s.T('a03:nez'); s.prop(lambda c,t:(PR.sparkle(c,*[v+o for v,o in zip(a.point('head',t),(110,-30))],46*back(clamp((t-T)/.2))*clamp(1-(t-T-.4)/.4),1,'ffffff') if t>T else None),'front'); s.sfx(T,'ding',-8)
@shot('A07','a04-0.1')
def _(s): p,a=D(s,'kitchen_noon','papi','you','suspicious','dry','shrug','lap',m=2.0,blur=7); p.do('a04:lunettes',pose='hips',yaw=10); a.do(.8,look='cam')
@shot('A08','a05-0.1')
def _(s): a=C(s,'kitchen_cu_l','you','dry','lap',1.3,1.2,yaw=16,look=(.6,.1)); a.do('a05:portes',R=(8,6,30,'point',0),emo='smug')
@shot('A09','a06-0.15')
def _(s): p=C(s,'kitchen_cu_r','papi','curious','chin',1.25,1.1,yaw=-12); p.do(.0,R=(-2,14,24,'pinch',0)); p.do('a06:malin-0.15',emo='smug',pose='pointup',look='cam'); s.sfx(.2,'boing',-12)
@shot('A10','a07-0.3')
def _(s):
    pl(s,'bedroom_wide'); p=act(s,'papi','stand',yaw=-35,emo='gentle',pose='reach',speaker='-'); k=act(s,'leo5','seat_bed',sit=.55,yaw=20,emo='shy',pose='lap',speaker='-',look='papi'); cz(s,.46,.5,1.1,1.3); s.grade(sepia=.22)
@shot('A11',"a07:nuit-0.35")
def _(s): pl(s,'street_n_wide'); cp(s,(0,.5,.4,1.7),(s.dur,.5,.45,1.4)); s.prop(rain(1.,120),'screen'); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),fill('ff3030' if int(t*3.2)%2 else '3060ff',.13)),'screen'); s.sfx(.1,'wind',-6); s.sfx(.2,'dread',-10); s.grade(sat=.75)
@shot('A12',"a07:Tes-0.15")
def _(s): pl(s,'wait_wide'); k=act(s,'leo5','seat3',cast=mk('leo5',outfit='pj',top='7cb8ea',pants='7cb8ea'),sit=.45,yaw=0,emo='scared',pose='lap',look='down',speaker='-'); shiver(k,.8); cz(s,.44,.56,1.1,1.75,.46,.60); s.grade(sat=.7,tint=(.85,.92,1.1)); s.sfx(.2,'clock',-8)
@shot('A13',"a07:lui-0.35")
def _(s):
    pl(s,'wait_wide'); k=act(s,'leo5','seat3',cast=mk('leo5',outfit='pj',top='7cb8ea',pants='7cb8ea'),sit=.45,yaw=25,emo='hurt',pose='lap',speaker='-',look='papij'); p=act(s,'papij','corridor',yaw=-40,emo='worried',speaker='-'); p.walk(0,2.6,'stand_mid',turn=-45); shiver(k,.7); cz(s,.5,.52,1.2,1.35); s.grade(sat=.8,tint=(.9,.95,1.06)); s.sfx(0,'steps',-6)
@shot('A14',"a07:tremblais-0.3")
def _(s): k=C(s,'wait_cu','leo5','hurt','chest2',1.15,1.05,cast=mk('leo5',outfit='pj',top='7cb8ea',pants='7cb8ea'),yaw=0,speaker='-',y=1400,look='down'); shiver(k,1.2); s.grade(sat=.8,tint=(.9,.95,1.06)); s.sfx(.1,'sniff',-8)
@shot('A15',"a07:pose-0.35")
def _(s):
    p,k=D(s,'wait_cu','papi','leo5','gentle','hurt','reach','lap',m=1.8,m1=1.55,xa=800,xb=1290,y=1560,yb=1420,y1=35,y2=-10,k1=dict(speaker='-',lean=14,hpitch=8),k2=dict(speaker='-')); k.do(.9,emo='wow',look='down'); p.do(.8,pose='pushR',lean=8); s.sfx(.3,'cloth',-3); s.sfx(1.2,'hug',-8); aura(s,k,K((.5,0),(1.8,.35)),r=1.); s.grade(tint=(1.03,.99,.92))
@shot('A16','a08-0.25')
def _(s): pl(s,'wait_wide'); k=act(s,'leo5','stand_mid',yaw=0,emo='shy',pose='rest',speaker='-',look='down',cast=mk('leo5',leg=26,torso=46,sw=20,ww=21)); p=act(s,'papi',(1.05,2.5,0),yaw=-35,emo='gentle',speaker='-',L=(24,-22,8,'open',0),look='leo5'); k.do('a08:pieds',look='cam',emo='gentle'); cz(s,.53,.6,1.9,2.1); s.sfx(.3,'cloth',-10)
@shot('A17',"a08:Tu-0.2")
def _(s):
    pl(s,'bedroom_wide',blur=10); s.prop(wash(.10),'back')
    A=[act(s,n,px=(1152,1130),ppm=440,yaw=0,emo=e,speaker='-',cast=c) for n,e,c in(('leo5','gentle',LOOKS['leo5']),('kidm','warm',mk('leo5',h=.8,leg=40,torso=39,sw=16.5,ww=16)),('you','neutral',LOOKS['you']))]
    for i,a in enumerate(A): a.tr['alpha'].v0=1 if i==0 else 0; a.do((i+1)*s.dur/3.4,alpha=0,dur=.25) if i<2 else None; a.do(i*s.dur/3.4,alpha=1,dur=.25) if i else None
    s.prop(motes(50,k=.8),'screen'); s.cam(0,.5,.52,1.2); s.cam(0,.5,.5,1.32,dur=s.dur); s.sfx(s.dur/3.4,'grow',-10); s.sfx(2*s.dur/3.4,'grow',-8)
@shot('A18','a09-0.3')
def _(s):
    pl(s,'class_front'); a=act(s,'you','r3_2_seat',sit=.45,yaw=0,emo='bored',pose='chin',speaker='-'); ppl(s,['r1_1_seat','r1_2_seat','r1_4_seat','r2_1_seat','r2_3_seat','r2_4_seat','r3_4_seat'],81,yaw=lambda i:(i%3-1)*8); cp(s,(0,.5,.5,1.05),(s.dur,.45,.5,1.6)); s.sfx(.1,'chatter',-14)
@shot('A19',"a09:Surtout-0.2")
def _(s): b=C(s,'class_board','bell','dry','crossed',1.9,1.7,yaw=-10,speaker='-'); b.do(.6,look='cam',lid=.6); s.sfx(.2,'creak',-10)
@shot('A20','a10-0.15')
def _(s): b=C(s,'class_board','bell','dry','rest',1.6,1.3,yaw=-14,look=(-.4,0)); b.do('a10:fond',R=(8,-4,36,'point',0)); b.do('a10:Vous',pose='pockets',emo='bored',look='cam')
@shot('A21','a11-0.3')
def _(s): a=C(s,'class_cu','you','hurt','lap',1.35,1.1,yaw=6,speaker='-',look=(.4,.1)); a.do('a11:C\'etait' if 0 else 1.6,emo='sad',look='down'); s.sfx(.3,'crowd_laugh',-18)
@shot('A22',"a11:Il#2-0.2")
def _(s): b=C(s,'class_board','bell','neutral','holdR',1.7,1.6,yaw=20,look=(.6,.3),speaker='-'); s.prop(night(.18),'back'); s.sfx(.2,'wind',-14)
@shot('A23','a12-0.3')
def _(s):
    pl(s,'kitchen_wide'); p=act(s,'papi','seat_r',sit=.45,yaw=-35,emo='happy',pose='clasp',look='you',speaker='-'); a=act(s,'you','seat_l',sit=.45,yaw=35,emo='warm',pose='lap',look='down',speaker='-'); P2(s,1152,850,4.2,lambda c,t:cake(c,t,1.),'front'); s.prop(night(.22),'top'); cz(s,.5,.5,1.1,1.35,.5,.53); p.laugh(.6,1.8); s.sfx(.1,'match',-10)
@shot('A24',"a12:fermes-0.35")
def _(s): a=C(s,'kitchen_cu_l','you','gentle','lap',1.2,1.05,yaw=10,look='down',speaker='-',dy=.06); a.do('a12:fermes',emo='closed'); P2(s,1210,1190,5.6,lambda c,t:tcake(c,t,1.),'front'); s.light(tint=(1.1,.95,.78)); s.prop(night(.3),'back')
@shot('A25','a13-0.15')
def _(s): a=C(s,'kitchen_cu_l','you','closed','clasp',.98,.88,yaw=6,dy=.04); s.light(tint=(1.12,.95,.76)); s.prop(night(.35),'back'); s.prop(motes(26,k=.6),'screen')
@shot('A26','a14-0.2')
def _(s):
    a=C(s,'kitchen_cu_l','you','closed','lap',1.35,1.3,yaw=8,dy=.05,speaker='-'); T=s.T('a14:souffles'); a.do(T-.15,emo='shock',mopen=.4,mw=.4,lid=1,lean=9); a.do(T+.7,emo='closed',mopen=0,lean=0); v=K((T+.25,1),(T+.6,0)); P2(s,1210,1190,5.6,lambda c,t:tcake(c,t,v),'front'); s.light(fn=lambda t:dict(tint=tuple(lerp(b,a_,v(t)) for a_,b in zip((1.1,.95,.78),(.42,.46,.8))))); s.prop(night(lambda t:.3+.4*(1-v(t))),'back'); s.sfx(T-.05,'blow',-2)
@shot('A27',"a14:quelque-0.3")
def _(s):
    a=C(s,'kitchen_cu_l','you','closed','lap',1.35,1.12,yaw=8,dy=.05,speaker='-'); P2(s,1210,1190,5.6,lambda c,t:tcake(c,t,0),'front'); s.light(tint=(.42,.46,.8)); s.prop(night(.7),'back'); T=s.T("a14:s'allume"); a.do(T-.1,emo='wow',look='cam'); eyes(s,a,K((T-.1,0),(T+.3,1))); s.prop(wash(K((T,0),(T+.25,.55),(T+.9,.12),(s.dur-.4,.12),(s.dur,1))),'screen'); s.sfx(T-.05,'bulb_on',-3); s.sfx(T,'rise',-6); aura(s,a,K((T,0),(T+.5,.35)),r=1.)
