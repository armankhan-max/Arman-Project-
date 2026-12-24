from lueur import *
def PG(s,emo='gentle',m=1.4,m1=None,pose='rest',**k):
    pl(s,'phare_mid',blur=3); p=act(s,'papij',px=(1152,1500),ppm=600,yaw=k.pop('yaw',0),emo=emo,pose=pose,speaker=k.pop('speaker','NARR'),look=k.pop('look','cam'),**k); aura(s,p,.9,r=1.5); s.light(tint=(1.1,1.,.84)); s.prop(motes(60,sz=1.2),'screen'); fr(s,p,m*.9,(m1 or m*.88)*.9); return p
@shot('L01','l01-0.5')
def _(s): p=PG(s,'gentle',1.6,1.3); s.prop(wash(K((0,1),(1.2,0))),'screen'); s.sfx(.5,'waves',-10); p.do("l01:Il",emo='sad',look='cam')
@shot('L02',"l01:lumiere-0.6")
def _(s): a=C(s,'bedroom_cu','clerkx','tired','knees',1.6,1.45,yaw=10,cast=crowd_look(333),look='down',speaker='-'); flame(s,a,flick(K((0,.9),(s.dur,.35)),1.),r=.13,dy=-.47); s.light(tint=(.75,.78,1.05)); s.prop(night(.35),'back'); s.sfx(.3,'wind',-14)
@shot('L03',"l01:Tu-0.2")
def _(s): p=PG(s,'gentle',1.15,1.0); p.do('l01:tres',lid=.35); p.nod('l01:parle',1,4)
@shot('L04','l02-0.3')
def _(s): a=C(s,'street_n_wide','crz','nervous','holdR',1.5,1.35,blur=9,yaw=8,cast=crowd_look(340),look='down',speaker='-',hold=PR.phone); a.do(0,sweat=0,dur=.01); a.do("l02:Appelle",pose='call',emo='gentle'); s.sfx("l02:Appelle",'dial',-10)
@shot('L05',"l02:Et-0.35")
def _(s): a=C(s,'bedroom_cu','clerkx','sad','call',1.5,1.3,yaw=-8,cast=crowd_look(333),speaker='-',hold=PR.phone); a.do(.7,emo='wow'); a.do(1.3,emo='happycry',tear=.8); v=K((.5,.3),(1.6,1.7)); flame(s,a,flick(v,.2),r=.14,dy=-.45); s.prop(night(K((.5,.3),(1.6,.05))),'back'); s.sfx(.7,'sparkle',-6); s.sfx(.1,'ring',-20)
@shot('L06','l03-0.35')
def _(s): p=PG(s,'gentle',1.3,1.0); p.do("l03:alors",emo='warm',pose='chest'); 
@shot('L07',"l03:Elle-0.3")
def _(s): # they all look past the camera: at the light behind whoever is watching
    pl(s,'phare_mid',blur=4); N=[('odette',430,1560,LOOKS['odette']),('mathis',800,1530,LOOKS['infirmier']),('you',1180,1500,LOOKS['leo10']),('nora',1540,1530,LOOKS['starnora']),('petitj',1880,1480,LOOKS['petitj'])]; A=[act(s,n,px=(x,y),ppm=560,cast=c,yaw=(1152-x)/45,emo='wow',speaker='-',look=(0,.25)) for n,x,y,c in N]; [a.do(1.0+.12*i,emo='happy') for i,a in enumerate(A)]; s.light(tint=(1.22,1.06,.78),dir=(0,-.6)); s.prop(wash(K((0,.02),(1.2,.20)),'ffc85a'),'screen'); s.prop(motes(80,k=K((0,.2),(1.2,1.)),sz=1.6),'screen'); cz(s,.5,.55,1.05,1.18); s.sfx(.1,'grow',-2); s.sfx(.3,'sparkle',-4)
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(BlendMode=sk.BlendMode.kScreen,Shader=sk.GradientShader.MakeRadial((960,1250),900,[sk.Color(255,205,100,int(190*smooth(t/1.4))),sk.Color(255,170,60,0)]))),'screen')
@shot('L08','l04-1.1')
def _(s):
    p=PG(s,'suspicious',1.6,1.45,speaker='PAPI',pose='chin'); p.do(0,look=(.8,-.6),yaw=18,dur=.01); p.do(.7,look=(-.8,-.6),yaw=-20); p.do('l04',look='cam',yaw=0,emo='curious',pose='shrug'); p.do('l04.end+0.4',pose='rest'); s.sfx('l04.end+0.5','ding',-6)
    T=s.T('l04.end')+.5; s.prop(lambda c,t:(PR.sparkle(c,*[v+o for v,o in zip(p.point('head',t),(95,-25))],50*back(clamp((t-T)/.2))*clamp(1-(t-T-.5)/.4),1,'ffffff') if t>T else None),'front'); p.do(T+.5,emo='dry'); p.do(T+1.4,emo='laugh'); p.laugh(T+1.4,T+3); s.fade(s.dur-2.,s.dur,0,1); s.sfx(.2,'waves',-12)
