from zero import *
@shot('B01','b01-0.6')
def _(s): pl(s,'work_brk'); s.cam(0,.5,.5,1.05); s.cam(0,.5,.56,1.35,dur=s.dur); a=act(s,'waltv',(39.2,2.2,0),yaw=30,emo='curious'); a.walk(.1,1.9,(39.75,1.65,0),turn=8); s.sfx(0,'door',-12); s.sfx(.2,'steps',-14)
@shot('B02',"b01:It-0.2")
def _(s): pl(s,'work_cake'); s.push(1.15,1.4,.5,.55); s.sfx(.2,'party_horn',-12)
@shot('B03',"b01:And-0.15")
def _(s): pl(s,'work_brk_l'); a=act(s,'waltv','m',yaw=10,emo='suspicious',pose='rest',look='down'); a.do('b01:funny',emo='curious',look='cam',pose='scratch'); a.do("b01:not",emo='worried',pose='rest'); fr(s,a,1.45,1.25)
@shot('B04','b02-0.35')
def _(s): pl(s,'work_brk_r'); b=act(s,'boss','m',yaw=-22,emo='frozen',pose='mid'); b.do('b02:Buddy',pose='wide'); b.do('b02:closing-0.2',emo='nervous',pose='clasp',look=(-.7,0)); b.do('b02:Today',emo='ashamed',look='down'); fr(s,b,1.5,1.3)
@shot('B05','b03-0.35')
def _(s): pl(s,'work_brk_l'); a=act(s,'waltv','m',yaw=22,emo='worried',pose='rest',look=(.6,0)); a.do('b03:pension',emo='hurt',lean=5); fr(s,a,1.3,1.15)
@shot('B06','b04-0.4')
def _(s): pl(s,'work_brk'); a=act(s,'waltv','l',yaw=40,emo='blank',look='boss'); b=act(s,'boss','m',yaw=-35,emo='frozen',pose='holdboth',look='waltv'); b.hold(0,'R',lambda c,*k:(c.translate(8,-7),cakes(c,s=.75))); b.do('b04-0.1',R=(-2,-8,36,'grip',0),L=(-2,-8,36,'grip',0),dur=.4); fr(s,[a,b],1.9,1.7); a.do('b04.end-0.1',emo='dry',look='cam')
@shot('B07','b05-0.3')
def _(s): pl(s,'work_hall'); a=act(s,'waltv','m',yaw=0,emo='tired',pose='rest'); s.cam(0,.5,.5,1.3); s.cam(0,.5,.46,1.05,dur=s.dur); s.light(amount=1); s.prop(dark(lambda t:.55*clamp((t-.9)/.12)),'back'); s.prop(dark(lambda t:.32*clamp((t-.9)/.12)),'top'); s.sfx(.85,'switch',-2)
@shot('B08',"b05:They-0.15")
def _(s): pl(s,'work_brk_l'); a=act(s,'waltv','m',yaw=5,emo='blank',pose='holdboth',look='down'); a.hold(0,'R',lambda c,*k:(c.translate(8,-6),clock(c,None,None,0,False,.95))); a.do("b05:doesn't",hroll=9); a.do("b05:work",emo='dry',look='cam'); fr(s,a,1.45,1.3)
@shot('B09','b06-0.12')
def _(s):
    pl(s,'lot_wide',grade=dict(bright=.06,tint=(1.1,1.03,.85))); a=act(s,'walt',(-4.6,-1.2,0),yaw=75,emo='determined',pose='holdboth',look='down'); a.hold(0,'R',lambda c,ac,h,an:(c.translate(8,-6),clock(c,ac,h,an,ac.q['t']-s.t0>1.7,.9))); a.walk(0,3.2,(-1.6,-1.2,0)); a.do(1.7,emo='proud',look='cam'); s.cam(0,.30,.6,1.75); s.cam(0,.42,.6,1.75,dur=s.dur,ease='lin'); s.sfx(1.6,'ding',-10); s.sfx(1.8,'tick',-10)
@shot('B10','b07-0.45')
def _(s): pl(s,'work_bank'); c=act(s,'clerk','c',sit=.45,yaw=-22,emo='neutral',pose='work',look='down'); a=act(s,'walt',(77.6,1.2,0),yaw=70,emo='nervous',pose='holdlow'); a.walk(0,1.5,(78.55,1.2,0),turn=60); s.push(1.05,1.18); s.sfx(0,'steps',-14)
@shot('B11',"b07:four-0.3")
def _(s): pl(s,'work_bank_w'); a=act(s,'walt','m',yaw=25,emo='nervous',pose='clasp',look=(.6,0)); fr(s,a,1.35,1.2)
@shot('B12',"b07:They-0.15")
def _(s):
    pl(s,'work_bank_c'); c=act(s,'clerk','c',sit=.45,yaw=-12,emo='warm',pose='clasp',look=(-.5,0)); c.do("b07:stopped",emo='bored',look='down'); fr(s,c,1.35,1.2)
@shot('B13','b08-0.3')
def _(s): pl(s,'work_bank_c'); c=act(s,'clerk','c',sit=.45,yaw=-15,emo='neutral',pose='work',look=(-.5,0)); c.do("b08:sorry-0.3",emo='gentle',pose='chest',hroll=-6); fr(s,c,1.25,1.1)
@shot('B14','b09-0.25')
def _(s): pl(s,'work_bank_w'); a=act(s,'walt','m',yaw=5,emo='blank',pose='rest',look='down'); a.do("b09:say",look='cam',emo='sad'); fr(s,a,1.2,1.0)
@shot('B15','b10-0.5')
def _(s):
    pl(s,'kitchen_noon'); a=act(s,'walt',(-.2,2.35,0),yaw=20,emo='tired',pose='rest'); fr(s,a,2.4,2.2); T=s.T('b10:phone'); a.do(T-.1,emo='curious',look=(.8,0)); s.sfx(T-.2,'ring',-8)
@shot('B16','b11-0.4')
def _(s): pl(s,'kitchen_noon_l'); a=act(s,'walt','seat_l',yaw=20,sit=.0,emo='curious',pose='call'); a.hold(0,'R',PR.phone); a.do("b11:trouble-0.1",emo='shock'); a.do("b11:Please",emo='worried',lean=6); fr(s,a,1.35,1.1)
@shot('B17','b12-0.2')
def _(s): pl(s,'kitchen_noon_l'); a=act(s,'walt','seat_l',yaw=28,sit=.0,emo='scared',pose='call'); a.hold(0,'R',PR.phone); fr(s,a,1.05,.95)
@shot('B18','b13-0.3')
def _(s): # the caller smiles in the dark
    pl(s,'work_scam'); a=act(s,'scam','m',sit=.0,yaw=-10,emo='suspicious',pose='call'); a.hold(0,'R',lambda c,*k:handset(c)); a.do("b13:mistake",emo='smug',look='cam',lean=6); fr(s,a,1.6,1.35); s.sfx(.1,'sting',-8)
@shot('B19',"b13:You-0.15")
def _(s): pl(s,'work_scam_cu'); a=act(s,'scam','m',sit=.0,yaw=12,emo='grin',pose='call'); a.hold(0,'R',lambda c,*k:handset(c)); fr(s,a,1.05,.95)
@shot('B20','b14-0.3')
def _(s): pl(s,'kitchen_noon_l'); a=act(s,'walt','seat_l',yaw=20,sit=.0,emo='worried',pose='call'); a.hold(0,'R',PR.phone); a.do("b14:lawyer",emo='scared'); a.do("b14:bail",look='down'); a.do("b14:nine",emo='hurt',look=(.3,.2)); fr(s,a,1.3,1.0)
@shot('B21',"b14:crying-0.6")
def _(s):
    pl(s,'work_scam'); a=act(s,'scam','m',sit=.0,yaw=10,emo='bored',pose='call',look=(.6,-.4)); a.hold(0,'R',lambda c,*k:handset(c)); mod(a,lambda q,t:(q.__setitem__('mopen',.25+.25*abs(math.sin(t*7))),q.__setitem__('browa',0))); fr(s,a,1.45,1.35); s.sfx(.1,'sniff',-8)
@shot('B22',"b14:taught-0.4")
def _(s): # bike memory
    pl(s,'park_mid'); s.grade(sepia=.4)
    k=act(s,'theo',px=(900,1130),ppm=360,yaw=70,emo='happy',pose='brace',scale=.66,sit=.30); w=act(s,'waltyoung',px=(730,1150),ppm=360,yaw=62,emo='laugh',pose='reach',look='theo',order=0); 
    for a in(k,w): x0=a.px; a.root=(lambda x0:lambda t:(x0[0]+260*t,x0[1],360,.1))(x0)
    def bike(c,t):
        x=900+260*t; y=1130; r=62
        for dx in(-95,95): c.drawCircle(x+dx,y-r,r,stroke(INK,20)); c.drawCircle(x+dx,y-r,r,stroke('4a4866',9)); [c.drawLine(x+dx,y-r,x+dx+r*math.cos(t*5+i*1.26),y-r+r*math.sin(t*5+i*1.26),stroke('dfe6f2',3)) for i in range(5)]
        fp=[(x-95,y-r),(x-30,y-r-70),(x+70,y-r-80),(x-10,y-r),(x-95,y-r)]
        for w_,k_ in((22,INK),(11,'e2452f')): c.drawPath(poly(fp,False),stroke(k_,w_)); c.drawLine(x+95,y-r,x+66,y-r-125,stroke(k_,w_)); c.drawLine(x-10,y-r,x-34,y-r-95,stroke(k_,w_))
        c.drawLine(x+66,y-r-125,x+40,y-r-135,stroke(INK,16)); c.drawLine(x-56,y-r-97,x-12,y-r-97,stroke(INK,20))
    s.prop(bike,'back'); s.cam(0,.42,.62,1.5); s.cam(0,.62,.62,1.5,dur=s.dur,ease='lin'); s.sfx(.1,'bike_bell',-10)
@shot('B23','b15-0.3')
def _(s): pl(s,'kitchen_noon'); a=act(s,'walt',(-.2,2.35,0),yaw=-25,emo='determined',pose='holdR',look='down'); a.hold(0,'R',PR.phone); a.do("b15:sit",R=(-6,-10,30,'point',0)); fr(s,a,2.0,1.7); a.wob(.2,3,'sway',.8,1.4)
@shot('B24',"b15:sent-0.25")
def _(s): # money flies away
    s.color_bg('2a2458','5a3f78'); a=act(s,'walt',px=(560,1240),ppm=480,yaw=35,emo='worried',pose='holdR',look=(.9,.3)); a.hold(0,'R',PR.phone)
    R=random.Random(4); B=[(i*.075,R.uniform(-90,90),R.uniform(0,6)) for i in range(26)]
    def f(c,t):
        for t0,dy,ph in B:
            u=(t-t0)/1.5
            if 0<u<1: x=700+1750*u**1.3; y=690+dy-420*math.sin(u*1.7)+25*math.sin(t*7+ph); c.save(); c.translate(x,y); c.rotate(-14+20*math.sin(t*6+ph)); PR.bill(c,100,150,bend=.4*math.sin(t*8+ph),ink=2.4); c.restore()
    s.prop(f,'mid'); s.cam(0,.5,.5,1.1); s.cam(0,.54,.48,1.16,dur=s.dur); a.do('b15:all',emo='sad'); s.sfx(.05,'cash_fly',-5)
@shot('B25','b16-0.5')
def _(s): pl(s,'kitchen_noon_r'); a=act(s,'walt',px=(1152,1560),ppm=640,yaw=-15,emo='worried',pose='call'); a.hold(0,'R',PR.phone); a.do("b16:real",emo='gentle'); fr(s,a,1.35,1.2); s.sfx(.2,'dial',-10)
@shot('B26',"b16:library-0.7")
def _(s): pl(s,'work_lib'); k=act(s,'theo','seat',sit=.0,yaw=20,emo='happy',pose='call'); k.hold(0,'R',PR.phone); s.cam(0,.34,.56,1.5); s.cam(0,.32,.56,1.7,dur=s.dur)
@shot('B27',"b16:He's#2-0.1")
def _(s): pl(s,'kitchen_noon_r'); a=act(s,'walt',px=(1152,1560),ppm=640,yaw=-8,emo='blank',pose='call'); a.hold(0,'R',PR.phone); a.do(.6,emo='scared'); fr(s,a,1.1,.9); s.sfx(.4,'heart',-6)
@shot('B28','b17-0.12')
def _(s): pl(s,'work_lib_cu'); k=act(s,'theo','kid',sit=.0,yaw=-15,emo='warm',pose='call'); k.hold(0,'R',PR.phone); k.hold(0,'L',burrito); k.do(0,L=(-9,-2,24,'grip',0),dur=.3); mod(k,lambda q,t:q.__setitem__('mopen',.15+.14*math.sin(t*13))); fr(s,k,1.35,1.25); s.sfx(.3,'munch',-6)
@shot('B29','b18-0.5')
def _(s): pl(s,'kitchen_noon_r'); a=act(s,'walt',px=(1152,1560),ppm=640,yaw=-10,emo='ashamed',pose='facepalm'); a.sob(.4,2.6,.6); fr(s,a,1.35,1.25)
@shot('B30',"b18:In-0.15")
def _(s): # a sea of phones
    s.color_bg('241c52','4a3a80'); N=[(i,j) for j in range(3) for i in range(6)]
    def f(c,t):
        for k,(i,j) in enumerate(N):
            x=260+i*370+(j%2)*150; y=260+j*400; u=clamp((t-.05*k)/.3); 
            if u<=0: continue
            on=1 if t>.9+.09*k else 0; b=5*math.sin(t*60+k) if (t*1.3+k*.37)%2<.5 and not on else 0; c.save(); c.translate(x+b,y); c.scale(6.4*back(u),6.4*back(u)); c.rotate(-6+(k*37%13)); rr(c,-11,-19,22,38,4,'1d1a30',1.4); rr(c,-9,-16.5,18,32,2.4,'c8432f' if on else '6ab0e8',0); 
            if on: c.drawLine(-4,-4,4,4,stroke('ffffff',2.4)); c.drawLine(4,-4,-4,4,stroke('ffffff',2.4))
            else: c.drawCircle(0,-3,5,fill('ffffff')); c.drawPath(spline([(-4,8),(0,6.4),(4,8)],False),stroke('ffffff',1.8))
            c.restore()
    s.prop(f,'back'); s.push(1.1,1.22); s.sfx(.1,'ring',-14); s.sfx(1.2,'cash_fly',-12)
@shot('B31',"b18:Those-0.15")
def _(s): pl(s,'work_scam'); a=act(s,'scam','m',sit=.0,yaw=15,emo='smug',pose='call'); a.hold(0,'R',lambda c,*k:handset(c,col='3f8f8a')); blab(a,.2,2.4,.4); s.cam(0,.5,.5,1.35); s.cam(0,.5,.46,1.08,dur=s.dur)
@shot('B32',"b18:anyone-0.2")
def _(s): pl(s,'kitchen_noon'); a=act(s,'dot',px=(820,1230),ppm=440,yaw=25,emo='worried',pose='call',speaker='-'); a.hold(0,'R',PR.phone); b=act(s,'alva',px=(1480,1230),ppm=440,yaw=-25,emo='worried',pose='call',speaker='-'); b.hold(0,'R',PR.phone); fr(s,[a,b],2.0,1.8)
@shot('B33','b19-0.5')
def _(s): pl(s,'porch_mid',grade=dict(tint=(1.08,.9,.86))); a=act(s,'walt','deck',yaw=150,emo='sad',pose='work'); a.do("b19:drop-0.3",yaw=20,look='down',pose='holdR'); a.hold("b19:drop-0.2",'R',key); fr(s,a,2.1,1.9); s.sfx('b19:lock','lock',-4)
@shot('B34',"b19:drop-0.15" if 0 else "b19:key-0.35")
def _(s):
    pl(s,'porch_door'); x,y=s.meta['slot']; T=s.T('b19:slot')
    def f(c,t):
        u=smooth((t-T+.1)/.45); 
        c.save(); c.clipRect(sk.Rect.MakeLTRB(0,0,PW,PH)); 
        if u<1: c.save(); c.clipRect(sk.Rect.MakeLTRB(0,y-0,PW,PH) if 0 else sk.Rect.MakeLTRB(0,0,PW,y+14)) ; c.translate(x,y-150+190*u); c.scale(13,13); c.rotate(0); key(c); c.restore()
        # hand above
        if t<T+.9: k=lerp(0,700,smooth((t-T)/.6)); [ol(c,limb([(x+130+i*14,y-330-k+i*46),(x+40+i*22,y-262-k+i*40)],[34,28]),SKIN,7) for i in(2,1,0)]; h=limb([(x+470,y-640-k),(x+210,y-360-k)],[120,104]); ol(c,h,SKIN,7); shd(c,h,16,10); ol(c,limb([(x+140,y-370-k),(x+20,y-250-k)],[38,26]),SKIN,7)
        c.restore()
    s.prop(f,'front'); s.cam(0,.5,.5,1.12); s.cam(0,.5,.52,1.5,dur=s.dur); s.sfx(T+.4,'key_drop',-1)
@shot('B35',"b19:Thirty-0.2")
def _(s): pl(s,'lot_wide'); a=act(s,'waltc',(-3.6,-1.0,0),yaw=75,emo='sad',pose='holdlow',look='down'); a.hold(0,'R',lambda c,*k:(c.translate(8,0),rr(c,-15,-12,30,20,1.5,'b9854f',1.6),rr(c,-2.5,-12,5,20,.2,'d8b884',0))); a.walk(.1,4.5,(-1.7,-1.0,0)); s.cam(0,.4,.56,1.4); s.cam(0,.45,.56,1.55,dur=s.dur); s.prop(snow(120)); s.sfx(.2,'snowsteps',-8); s.sfx(3.8,'car_door',-6)
@shot('B36',"b19:With-0.1")
def _(s): pl(s,'wag_f_nite'); s.cam(0,.5,.42,1.5); s.cam(0,.44,.45,1.2,dur=s.dur)
@shot('B37','b20-0.25')
def _(s): a=drv(s,emo='sad',look=(-1,-.1),yaw=-20); a.do('b20:room',look='down',emo='cry',tear=.4); fr(s,a,1.5,1.2); s.prop(frost(.3)); s.prop(snow(60,20,70))
