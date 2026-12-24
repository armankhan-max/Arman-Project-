from lueur import *
@shot('B01','b01-0.5')
def _(s):
    pl(s,'street_wide'); a=act(s,'you','walk1',yaw=80,emo='bored',pose='pockets',speaker='-'); T=s.T('b01:arretes'); a.walk(0,T,'walk2',turn=20); a.do(T,emo='wow',pose='rest',look='cam'); ppl(s,['walk4'],91,yaw=-70); cp(s,(0,.38,.54,1.35),(s.dur,.46,.52,1.6)); s.prop(wash(K((0,.7),(.8,0))),'screen'); s.sfx(.2,'birds',-10); s.sfx(0,'steps',-10)
@shot('B02',"b01:arretes-0.05")
def _(s): a=C(s,'street_wide','you','wow',m=1.15,m1=1.0,blur=9,yaw=5,speaker='-',look=(.3,.7)); eyes(s,a,K((0,0),(.4,1))); s.sfx(0,'gasp',-4); s.prop(wash(.10),'screen')
@shot('B03','b02-0.15')
def _(s):
    pl(s,'street_wide'); a=act(s,'you','you',yaw=175,emo='wow',speaker='-',layer=1); A=ppl(s,['walk2','walk3','walk4','pop'],101,yaw=lambda i:(70,-60,-40,20)[i]); G=['starnora','chef','boulang','infirmier']; [pot(s,q,G[i],pose=['up','highR','cheer','wide'][i],emo='happy',k=K((.15*i,0),(.15*i+.7,1)),scale=2.5,seed=i,motes=.6) for i,q in enumerate(A)]; A[0].walk(0,s.dur+2,'walk3'); A[1].walk(0,s.dur+2,'walk1'); cp(s,(0,.40,.56,1.75),(s.dur,.5,.44,1.04)); s.sfx(0,'boom',-4); s.sfx(.2,'rise',-8); s.prop(motes(50),'screen')
@shot('B04','b03-0.25')
def _(s): a=C(s,'shop_cu_bench','boulang','angry','holdR',1.6,1.5,yaw=-15,hold=bread,speaker='-',look=(-.6,.1)); a.do('b03:humeur',emo='disgust',look='cam'); s.sfx(.2,'doorbell',-8)
@shot('B05',"b03:Championne-0.25")
def _(s):
    a=C(s,'shop_cu_bench','boulang','angry','crossed',2.0,1.85,yaw=0,speaker='-',dy=-.05); pot(s,a,'boulang',pose='run',emo='yell',k=K((0,0),(.25,1)),scale=1.7,dx=.05,dy=.3,hold=glove,anim=lambda q,t:(q['handR'].__setitem__(2,10+30*max(0,math.sin(t*9))),q['handL'].__setitem__(2,10+30*max(0,-math.sin(t*9))),q['handR'].__setitem__(1,4),q['handL'].__setitem__(1,4),q.__setitem__('twist',14*math.sin(t*9)))); s.sfx(.3,'kick',-6); s.sfx(.75,'kick',-6); s.sfx(1.2,'ding',-6); s.shake(.35,8,.3)
@shot('B06',"b03:Le-0.2")
def _(s):
    pl(s,'street_wide'); a=act(s,'facteur','walk2',yaw=80,emo='neutral',pose='holdR',speaker='-'); a.hold(0,'R',dossier); a.walk(0,s.T('b03:cogne'),'pop',turn=150); T=s.T('b03:cogne')+.05; a.do(T,lean=-12,emo='shock',dur=.1); a.do(T+.35,lean=0,emo='ashamed',yaw=10,pose='scratch'); cz(s,.54,.54,1.7,1.9); s.sfx(T-.05,'clunk',-1); s.shake(T,12,.3); s.sfx(0,'steps',-10)
@shot('B07',"b03:Danseur-0.25")
def _(s): a=C(s,'street_wide','facteur','ashamed','scratch',2.0,1.85,blur=9,yaw=8,speaker='-',dy=-.05); pot(s,a,'facteur',pose='up',emo='closed',k=K((0,0),(.25,1)),scale=1.6,dx=-.1,dy=.35,yaw=lambda t:t*150,anim=lambda q,t:(q.__setitem__('footL',(4,34,14)),q.__setitem__('fpitchR',-40),q.__setitem__('hroll',8*math.sin(t*2)))); s.sfx(.1,'sparkle',-6)
@shot('B08','b04-0.3')
def _(s):
    pl(s,'street_wide'); a=act(s,'sdf',(1.6,1.75,.0),sit=.16,yaw=12,emo='tired',pose='lap',look='down',speaker='-'); b=ppl(s,['walk1','walk4'],121,yaw=0); b[0].walk(0,s.dur+1,'walk3'); b[1].walk(.3,s.dur+1.4,'walk2'); cz(s,.60,.6,1.7,1.95); s.grade(sat=.82); s.sfx(0,'steps',-6)
@shot('B09',"b04:Derriere-0.3")
def _(s):
    a=C(s,'street_wide','sdf','tired','lap',2.4,2.7,blur=9,yaw=-6,look='down',speaker='-',ppm=430,y=1420,dy=-.14); pot(s,a,'sdf',pose='wide',emo='proud',k=K((0,0),(1.,1)),scale=1.35,dx=0,dy=-.1,extra_back=city,motes=1.3); T=s.T('b04:architecte'); a.do(T-.2,emo='sad',look='cam'); s.sfx(.2,'grow',-4); s.sfx(1.2,'rise',-8)


@shot('B14','b09-0.3')
def _(s):
    pl(s,'class_front'); A=ppl(s,['r1_1_seat','r1_3_seat','r2_2_seat','r2_4_seat','r3_1_seat','r3_4_seat'],141,yaw=lambda i:(i%3-1)*10); [flame(s,a,flick(K((.12*i,0),(.12*i+.4,1)),.2,i),r=.2,dy=-.62) for i,a in enumerate(A)]; cp(s,(0,.5,.5,1.05),(s.dur,.5,.44,1.25)); s.sfx(.2,'sparkle',-8)
@shot('B15',"b09:Elle-0.25")
def _(s):
    a=C(s,'class_cu','fille','curious','rest',1.7,1.9,yaw=0,speaker='-',y=1400,look='up',dy=-.1); pot(s,a,'doc',pose='wide',emo='happy',k=K((0,0),(.8,1)),scale=1.8,dx=0,dy=.25); s.sfx(.1,'grow',-6)
@shot('B16',"b09:entre-0.3")
def _(s):
    pl(s,'phare_wide'); a=act(s,'leo5','l',yaw=70,emo='curious',speaker='-',scale=1.5); pot(s,None,'chef',px=(1700,1090),ppm=330,pose='up',emo='happy',k=.95,scale=1.6); a.walk(.2,s.dur+4,'r'); cz(s,.5,.56,1.1,1.25); s.prop(motes(60,k=.8),'screen')



@shot('B20','b11-0.3')
def _(s):
    pl(s,'cafe_counter'); o=act(s,'odette','dot',yaw=-14,emo='gentle',pose='holdR',look='you',speaker='-'); o.hold(0,'R',fries); a=act(s,'you','you',yaw=150,emo='curious',layer=1,speaker='-'); pot(s,o,'chef',pose='highR',emo='determined',k=.9,scale=1.9,dx=.4,dy=.1,hold=baton,anim=CONQ); a.do('b11:Odette',R=(4,-6,30,'open',0)); cp(s,(0,.46,.44,1.08),(s.dur,.46,.44,1.3)); s.sfx(.1,'chatter',-16)
@shot('B21',"b11:jamais-0.2")
def _(s): a=C(s,'cafe_wide','you','shy','clasp',1.3,1.2,blur=9,yaw=14,look=(.5,.1),speaker='-'); blab(a,0,s.dur-.3,.4)
@shot('B22','b12-0.2')
def _(s):
    a=C(s,'cafe_cu_dot','odette','curious','holdlow',1.5,1.25,yaw=-10,look=(-.4,-.1)); pot(s,a,'chef',pose='highR',emo='closed',k=1,scale=1.6,dx=.5,dy=.3,hold=baton,anim=CONQ); a.do("b12:petit",emo='gentle',pose='chest'); a.do("b12:tous",emo='warm',look=(.5,.6)); a.do("b12:Mais",emo='sad',look='down',pose='holdlow')
@shot('B23','b13-0.2')
def _(s):
    a=C(s,'cafe_cu_dot','odette','sad','holdlow',1.75,1.55,yaw=-4,look='down',speaker='-',dy=-.08); T=s.T('b13:baisser'); pot(s,a,'chef',pose='highR',emo='sad',k=flick(K((T-.4,1),(T,.7),(T+.9,.16)),.6),scale=K((T-.3,1.65),(T+1.,1.0)),dx=.45,dy=.3,hold=baton); s.prop(night(K((T-.3,0),(T+.9,.35))),'back'); s.sfx(T,'bulb_pop',-6); s.sfx(T+.2,'sting',-10)
@shot('B24','b14-0.3')
def _(s): a=C(s,'cafe_wide','you','worried',m=1.35,m1=1.1,blur=9,yaw=10,look=(.4,.1),speaker='-'); s.prop(night(.25),'back')
@shot('B25',"b14:ne-0.35")
def _(s):
    pl(s,'street_n_wide'); A=ppl(s,['walk1','walk2','walk3','walk4'],161,yaw=lambda i:(30,-30,20,-20)[i],emo='sad',pose='pockets'); T=s.T('b14:phrases'); [flame(s,a,flick(K((T-1.0+.35*i,1),(T-.7+.35*i,0)),.3,i),r=.19,dy=-.62) for i,a in enumerate(A)]; cz(s,.5,.5,1.15,1.3); [s.sfx(T-1.0+.35*i,'blow',-10) for i in range(4)]; s.fade(s.dur-.3,s.dur,0,.8)
