from lueur import *
@shot('O01',0.0)
def _(s):
    pl(s,'cafe_counter'); a=act(s,'odette','dot',yaw=-12,emo='tired',pose='holdR',speaker='-'); a.hold(0,'R',fries); a.do('o01:Odette-0.2',emo='gentle',look='crs'); b=act(s,'crs','you',cast=crowd_look(5),yaw=160,emo='neutral',layer=1,speaker='-'); b.do(.6,R=(-2,-8,34,'open',0)); cz(s,.47,.46,1.12,1.42); s.fade(0,.9,1,0); s.sfx(.2,'sizzle',-10); s.sfx(1.2,'chatter',-16)
@shot('O02',"o01:trente-0.35")
def _(s): a=C(s,'cafe_cu_dot','odette','tired','wipe',1.5,1.25,yaw=8,speaker='-'); a.do('o01:cantine-0.2',pose='holdlow',emo='sad',look='down'); s.sfx(.1,'sniff',-14)
@shot('O03','o02-0.15')
def _(s):
    a=C(s,'cafe_cu_dot','odette','tired','holdlow',1.3,1.45,yaw=0,look='down',nf=1,speaker='-'); fr(s,a,1.25,1.7,dy=-.1); pot(s,a,'chef',pose='highR',emo='determined',k=flick(K((0,0),('o02:derriere' and s.T('o02:derriere'),.15),(s.dur,.9)),.5),scale=1.75,dx=.45,dy=.35,hold=baton); s.sfx(.2,'rise',-10)
@shot('O04','o03-0.2')
def _(s):
    pl(s,'cafe_counter'); a=act(s,'odette','dot',yaw=-8,emo='tired',pose='holdlow',look='down',speaker='-'); pot(s,a,'chef',pose='highR',emo='determined',k=K((0,.5),(.6,1)),scale=2.0,dx=.35,dy=.1,hold=baton,anim=CONQ); cp(s,(0,.47,.42,1.25),(s.dur,.5,.36,1.06)); s.sfx(.1,'grow',-8); s.prop(motes(40,k=.7),'screen')
@shot('O05',"o03:C'est#1-0.1" if 0 else 'o03:Odette-0.4')
def _(s): a=C(s,'cafe_cu_dot','odette','tired','holdlow',1.7,1.5,yaw=-6,look='down',dy=-.1,speaker='-'); pot(s,a,'chef',pose='wide',emo='proud',k=1,scale=1.75,dx=-.55,dy=.35,hold=baton,anim=CONQ); a.do(1.2,look='cam',emo='gentle')
@shot('O06','o04-0.2')
def _(s):
    pl(s,'street_wide'); A=ppl(s,['walk1','walk2','walk3'],11,yaw=20); [flame(s,a,flick(.9,.2,i),r=.17,dy=-.62) for i,a in enumerate(A)]; A[0].walk(0,s.dur+1.5,'walk2'); A[2].walk(0,s.dur+1.5,'walk4'); cz(s,.5,.5,1.05,1.2); s.sfx(.2,'sparkle',-10)
@shot('O07',"o04:boulangere-0.3")
def _(s): a=C(s,'street_wide','boulang','angry','hips',1.9,1.75,blur=9,yaw=10,dy=-.06,speaker='-'); pot(s,a,'boulang',pose='cheer',emo='yell',k=K((0,0),(.25,1)),scale=1.5,dx=-.5,dy=.3,hold=glove)
@shot('O08',"o04:facteur-0.35")
def _(s): a=C(s,'street_wide','facteur','nervous','holdR',1.9,1.75,blur=9,yaw=-10,dy=-.06,hold=dossier,speaker='-'); pot(s,a,'facteur',pose='up',emo='closed',k=K((0,0),(.25,1)),scale=1.5,dx=.5,dy=.3)
@shot('O09',"o04:fille-0.25")
def _(s):
    pl(s,'class_front'); a=act(s,'nora','r3_4_seat',sit=.45,yaw=0,emo='shy',pose='lap',look='down',speaker='-'); ppl(s,['r1_1_seat','r1_4_seat','r2_2_seat'],31); pot(s,a,'starnora',pose='highR',emo='closed',k=K((0,0),(.5,1)),scale=2.2,dx=-.2,dy=.6,hold=mic); cp(s,(0,.62,.5,1.9),(s.dur,.58,.42,1.4))
@shot('O10',"o04:lumiere-0.25")
def _(s):
    pl(s,'street_n_wide'); A=ppl(s,['walk1','walk2','walk3','walk4'],21,yaw=lambda i:(20,-20,10,-15)[i]); L=['chef','starnora','infirmier','boulang']; [pot(s,a,L[i],pose=['highR','up','reach','cheer'][i],emo='happy',k=K((0,0),(.3+.3*i,.95)),scale=1.7,seed=i,motes=.5,ray=0) for i,a in enumerate(A)]; cz(s,.5,.48,1.3,1.04); s.sfx(.1,'grow',-10)
@shot('O11','o05-0.15')
def _(s): a=C(s,'street_n_wide','you','curious',m=1.35,m1=1.1,blur=9,yaw=-6,look=(.6,.5)); a.do('o05:Sauf-0.15',emo='wow',look='cam'); eyes(s,a,K((s.T('o05:Sauf'),0),(s.T('o05:Sauf')+.5,1))); aura(s,a,.0); s.sfx('o05:Sauf','heart',-6)
@shot('O12','o06-0.2')
def _(s): a=C(s,'street_wide','you','wow','up',1.7,1.55,blur=8,yaw=6); s.prop(motes(80,k=1,sz=1.4),'screen'); s.prop(wash(.12),'screen'); a.do(1.2,emo='happy'); s.sfx(.1,'sparkle',-8)
@shot('O13',"o06:Ensuite-0.2")
def _(s):
    a=C(s,'rink_cu_l','mathis','hurt',m=1.6,m1=1.35,yaw=6,speaker='-'); T=s.T('o06:briseras'); pot(s,a,'infirmier',pose='reach',emo='sad',k=flick(K((0,1),(T,1),(T+.5,0)),.8),scale=1.5,dx=.55,dy=.3); embers(s,a,T+.2); s.sfx(T,'bulb_pop',-6); s.grade(sat=.85)
@shot('O14',"o06:Et-0.25")
def _(s):
    pl(s,'hosp_wide'); a=act(s,'you','you_seat_front',sit=.50,yaw=-60,emo='cry',pose='clasp',speaker='-'); p=act(s,'papic',px=(560,905),ppm=330,yaw=40,emo='sleepclosed',pose='lap',sit=.0,speaker='-') if 0 else None; cz(s,.52,.5,1.05,1.5,.58,.52); s.sfx(.2,'monitor',-10); s.sfx('o06:supplieras','sniff',-9)
@shot('O15','o07-0.25')
def _(s):
    pl(s,'street_n_wide'); a=act(s,'you','you',yaw=180,emo='wow',speaker='-'); A=ppl(s,['walk1','walk3','walk4'],41,yaw=lambda i:(30,-25,-15)[i]); L=['chef','starnora','boulang']; [pot(s,q,L[i],pose=['wide','highR','cheer'][i],emo='happy',k=K((0,0),(.5+.4*i,1)),scale=2.6,seed=i,motes=.6,ray=1) for i,q in enumerate(A)]; cp(s,(0,.42,.55,1.7),(s.dur,.5,.46,1.04)); a.walk('o07:vrai',s.dur+1.5,'walk2'); s.sfx(.1,'boom',-6); s.prop(motes(50,k=.8),'screen')
@shot('O16','o08-0.25')
def _(s): a=C(s,'bath_front','you','worried',m=1.25,m1=1.05,yaw=0,speaker='-'); s.prop(night(.25),'back')
@shot('O17',"o08:Parce-0.2")
def _(s): # the light he will never see: it glows behind him, he turns, it is gone
    a=C(s,'phare_mid','you','sad',m=1.8,m1=1.6,yaw=10,look='down',speaker='-',blur=5); T=s.T('o08:verras'); aura(s,a,K((.3,0),(1.2,.75),(T+.3,.75),(T+.7,0)),r=1.15); a.do(T,yaw=150,dur=.5); a.do(T+1.3,yaw=-15,dur=.6,emo='sad'); s.sfx(T,'whoosh',-12); s.fade(s.dur-.5,s.dur,0,1)
