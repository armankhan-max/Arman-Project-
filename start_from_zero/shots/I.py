from zero import *
def beachcall(s,w,win=None,emo='grin',**k):
    pl(s,'suds_mural'); a=act(s,'walts',px=(900,1520),ppm=560,yaw=10,emo=emo,pose=k.pop('pose','upR'),look='cam',**k); 
    def h(c,t): c.save(); x,y=a.point('head',t); c.translate(x,y); c.scale(5.8,5.8); [ol(c,ov(sg*8-7,-22,sg*8+7,-12),'2a2440',1) for sg in(-1,1)]; c.drawLine(-3,-17,3,-17,stroke(INK,2.4)); c.restore()
    s.prop(h,'front'); return a
def kidwin(emo='curious',n='penny'): 
    def f(q): pl(q,'house_mid'); a=act(q,n,px=(1152,1180 if n=='penny' else 1420),ppm=620 if n=='penny' else 520,yaw=0,emo=emo,pose='rest',look='cam',scale=1.25 if n=='penny' else 1.); fr(q,a,1.25,1.2)
    return f
@shot('I01','i01-0.6')
def _(s): a=beachcall(s,0,pose='wave'); s.prop(callwin(kidwin('happy'),1530,300,560,340,2.,.7),'screen'); a.do("i01:beach",emo='smug',pose='hips'); s.cam(0,.44,.52,1.08); s.cam(0,.44,.52,1.18,dur=s.dur); s.sfx(.6,'pop',-8); s.sfx(.1,'gull',-14)
@shot('I02','i02-0.4')
def _(s): pl(s,'house_mid'); p=act(s,'penny',px=(1152,1180),ppm=700,yaw=0,emo='curious',pose='chin',look='cam'); p.do("i02:say-0.2",look=(.5,.5),emo='suspicious',R=(20,20,20,'point',0)); fr(s,p,1.15,1.0)
@shot('I03','i03-0.3')
def _(s): a=beachcall(s,0,emo='frozen',pose='rest'); a.do(.4,yaw=150,dur=.6); a.do("i03:Right-0.1",yaw=20,emo='nervous',dur=.5); s.cam(0,.5,.52,1.1); s.cam(0,.54,.54,1.3,dur=s.dur)
@shot('I04',"i03:Right+0.25")
def _(s): pl(s,'suds_mural'); s.cam(0,.6,.55,1.3); s.cam(0,.72,.66,2.6,dur=1.6); s.sfx(.2,'ding',-8)
@shot('I05','i04-0.45')
def _(s): pl(s,'house_mid'); d=act(s,'dan',px=(1152,1560),ppm=640,yaw=-8,emo='worried',pose='rest',look='cam'); d.do("i04:Where-0.1",emo='determined',lean=6); fr(s,d,1.3,1.05)
@shot('I06','i05-0.7')
def _(s): a=beachcall(s,0,emo='frozen',pose='rest'); a.do(.5,emo='sad',look='down'); s.cam(0,.4,.48,1.2); s.cam(0,.4,.46,1.35,dur=s.dur)
@shot('I07','i06-0.3')
def _(s): pl(s,'suds_cu'); a=act(s,'walts','m',yaw=0,emo='ashamed',pose='holdR',look='down'); a.hold(0,'R',PR.phone); a.do("i06:know-0.2",emo='worried',look='cam'); fr(s,a,1.4,1.25); s.sfx(.05,'phone_down',-8)
@shot('I08',"i06:He#1-0.12")
def _(s): pl(s,'house_wide'); d=act(s,'dan',px=(1080,1190),ppm=400,yaw=60,emo='determined',pose='rest',look='down'); d.walk(.2,1.2,(-.1,2.2,0),turn=-30) if 0 else None; d.do("i06:mother",yaw=-60,pose='pockets',emo='worried'); d.do("i06:looking-0.2",yaw=30,pose='showR',emo='determined'); d.hold("i06:keys-0.3",'R',key); p=act(s,'penny',px=(1400,1230),ppm=420,yaw=-40,emo='worried',look='dan',speaker='-',pose='holdlow'); fr(s,d,1.9,1.6,dx=.05); s.sfx("i06:keys-0.2",'key_drop',-8)
