from lueur import *
@shot('J01','j01-0.35')
def _(s): pl(s,'bleach_two_n'); n=act(s,'nora','nora_seat',yaw=0,emo='closed',pose='chest',speaker='-'); a=act(s,'you','you_seat',yaw=20,emo='wow',pose='knees',speaker='-',look='up'); sing(n,amp=.5); T=s.T('j01:arrete'); pot(s,n,'starnora',pose='highR',emo='closed',k=flick(K((0,1),(T,.9),(T+.25,0)),.8),scale=2.6,dy=.5,hold=mic); embers(s,n,T+.1,60,r=2.2); s.prop(wash(K((0,.9),(.5,.05),(T,.05),(T+.2,0))),'screen'); a.do(T+.3,emo='scared'); cz(s,.54,.46,1.1,1.25); s.sfx(T,'bulb_pop',2); s.sfx(T+.1,'wind',-6)
@shot('J02','j02-0.2')
def _(s): a=C(s,'bleach_cu_l_n','you','scared',m=1.3,m1=1.15,yaw=10,look=(.5,.5),speaker='-'); eyes(s,a,flick(K((0,1),(1.,0)),1.2)); a.do(1.,look=(-.7,.2)); a.do(1.6,look=(.7,.2)); s.grade(sat=.85)
@shot('J03',"j02:Toutes-0.3")
def _(s): pl(s,'street_n_wide'); B=ppl(s,['walk1','walk2','walk3','walk4'],301,yaw=lambda i:(50,-50,60,-60)[i],emo='neutral'); [flame(s,b,flick(K((.2+.2*i,1),(.45+.2*i,0)),.6,i),r=.2,dy=-.62) for i,b in enumerate(B)]; B[0].walk(0,s.dur+2,'walk2'); B[3].walk(0,s.dur+2,'walk3'); cz(s,.5,.5,1.2,1.08); s.grade(sat=.68); [s.sfx(.3+.2*i,'blow',-6) for i in range(4)]
@shot('J04','j03-0.15')
def _(s): a=C(s,'bleach_cu_l_n','you','scared','facepalm',1.35,1.05,yaw=0); a.do('j03:Non#2' if 0 else .6,pose='wipe',emo='scared'); a.do('j03:Pas',emo='cry',pose='rest',look='up'); a.shake(.3,3,12); s.hand=2.2
@shot('J05','j04-0.3')
def _(s): a=C(s,'bleach_cu_l_n','you','hurt',m=1.2,m1=1.1,yaw=12,look=(.4,0),speaker='-')
@shot('J06',"j04:Elle-0.45")
def _(s):
    n=C(s,'bleach_cu_r_n','nora','closed','lap',1.2,.95,yaw=-6,speaker='-'); n.do(0,smile=.3,browa=5,blush=.9); sing(n,amp=.4); breath(n)
    def f(c,t): x,y=n.point('head',t); p=n.root(t)[2]; c.drawOval(sk.Rect.MakeLTRB(x-.075*p,y+.035*p,x+.045*p,y+.115*p),fill('ff4a5a',.55,blur=9))
    s.prop(f,'mid')
@shot('J07','j05-0.3')
def _(s): a=C(s,'bleach_cu_l_n','you','hurt',m=1.25,m1=1.,yaw=12,look=(.4,0),speaker='-'); a.do('j05:plus',emo='gentle'); a.do("j05:Tu",emo='happycry',tear=.8); breath(a)
@shot('J08','j06-0.35')
def _(s): pl(s,'bleach_two_n'); n=act(s,'nora','nora_seat',yaw=-6,emo='closed',pose='lap',speaker='-'); a=act(s,'you','you_seat',yaw=14,emo='gentle',pose='knees',speaker='-',look='nora'); sing(n,amp=.4); cp(s,(0,.52,.52,1.7),(s.dur,.5,.46,1.03)); breath(n); breath(a,1.7,.8); n.do(4.,look='you')
@shot('J09',"j06:C'etait#2-0.4")
def _(s): a,n=D(s,'bleach_two_n','you','nora','closed','closed','rest','lap',m=1.45,m1=1.25,blur=5,xa=1000,xb=1310,see=0,y1=10,y2=-10,k1=dict(speaker='-',hroll=10),k2=dict(speaker='-',hroll=-13)); a.do(0,smile=.5,dur=.01); n.do(0,smile=.4,dur=.01); s.light(tint=(.8,.86,1.05)); s.fade(s.dur-.9,s.dur,0,1); s.sfx(.2,'heart',-10)
