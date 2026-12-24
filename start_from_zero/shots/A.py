from zero import *
@shot('A01','a01-0.6')
def _(s): # rewind
    pl(s,'work_hall'); a=act(s,'waltv','m',yaw=10,emo='warm',pose='rest'); s.cam(0,.5,.5,1.5); s.cam(0,.5,.48,1.06,dur=2.4,ease='out'); a.do('a01:Walt-0.1',pose='wave',emo='happy'); a.do('a01:For-0.1',pose='rest',look=(.7,.1)); s.sfx(0,'rewind',-8)
    s.prop(lambda c,t:[c.drawRect(sk.Rect.MakeXYWH(0,((i*173+t*2600)%1200)-60,1920,6+i%3*7),fill('ffffff',.32*(1-clamp(t/.7)))) for i in range(9)])
@shot('A02',"a01:thirty-0.2")
def _(s): pl(s,'work_hall_cu'); a=act(s,'waltv','m',yaw=30,emo='determined',pose='work'); a.hold(0,'R',wrench); a.wob(0,s.dur,'wind',.4,2.5); mod(a,lambda q,t:q['handR'].__setitem__(1,q['handR'][1]+4*math.sin(t*9))); a.do('a01:light',emo='warm',look='cam'); fr(s,a,1.45,1.3); s.sfx(.2,'ratchet',-10)
@shot('A03','a02-0.15')
def _(s): pl(s,'work_hall'); a=act(s,'waltv','m',yaw=0,emo='neutral',pose='hips',look=(-.8,-.2)); a.do(1.2,look=(.8,-.2)); s.cam(0,.5,.46,1.12); s.cam(0,.5,.46,1.22,dur=s.dur)
@shot('A04',"a02:You-0.1")
def _(s):
    pl(s,'work_hall_cu'); a=act(s,'waltv','m',yaw=-15,emo='curious',pose='pointup',look=(0,.9)); fr(s,a,1.5,1.35,dy=-.07); T=s.T('a02:bright')
    def f(c,t):
        x,y=a.point('head',t); p=a.root(t)[2]; y-=p*.52; on=1 if T<t<T+.28 or T+.36<t<T+.44 else 0; c.save(); c.translate(x,y); k=p*.012; c.scale(k,k); 
        if on: c.drawCircle(0,-6,30,fill('ffe27a',.5,blur=9))
        b=spline([(-4,4),(-8,-4),(-8,-12),(0,-18),(8,-12),(8,-4),(4,4)]); ol(c,b,'ffe27a' if on else 'dfe6f2'); rr(c,-4,4,8,6,1,'9aa0ae',.9); c.restore()
    s.prop(f,'front'); a.do(T+.5,emo='dry',pose='rest',look='cam'); s.sfx(T,'bulb_on',-8); s.sfx(T+.45,'bulb_pop',-5)
@shot('A05','a03-0.3')
def _(s):
    pl(s,'shop_cu_bench'); a=act(s,'waltw','pop',yaw=-20,emo='warm',pose='holdboth'); a.hold(0,'R',lambda c,*k:(c.translate(8,-6),toaster(c))); a.do('a03:Toasters',look='down'); fr(s,a,1.5); T=s.T('a03:Toasters'); a.do(T+.5,emo='happy',look='cam'); s.sfx(T+.45,'toaster',-6)
    def f(c,t):
        x,y,k=live(a,'handR',t) if 0 else (*a.point('handR',t),a.root(t)[2]/100)
        u=t-T-.45
        if 0<u<1.2: yy=y-k*(22+130*u-120*u*u); c.save(); c.translate(x+8*k,yy); c.rotate(200*u); q=bx(-5*k,-5*k,10*k,10*k,2*k); c.drawPath(q,stroke(INK,3*k)); c.drawPath(q,fill('d9a05a')); c.restore()
    s.prop(f,'back')
@shot('A06',"a03:Tractors-0.1")
def _(s): pl(s,'shop_bench'); a=act(s,'waltw','pop',yaw=20,emo='determined',pose='work'); a.hold(0,'R',wrench); fr(s,a,1.6,1.45); s.sfx(.1,'engine_start',-12)
@shot('A07',"a03:church-0.25")
def _(s):
    pl(s,'park_mid'); a=act(s,'waltw',px=(1010,1080),ppm=330,yaw=-20,emo='proud',pose='hips'); s.cam(0,.42,.5,1.15); s.cam(0,.42,.5,1.25,dur=s.dur); s.sfx(.1,'organ',-8); s.prop(notes_(700,520,1.4,5),'front')
@shot('A08',"a03:People-0.2")
def _(s):
    pl(s,'porch_wide'); s.cam(0,.5,.55,1.1); s.cam(0,.5,.62,1.45,dur=s.dur)
@shot('A09',"a03:babies-0.4")
def _(s):
    pl(s,'porch_mid'); a=act(s,'walts','deck',yaw=0,emo='shock',pose='mid',look='down'); a.do(.7,emo='gentle',pose='chest2',crouch=.12,lean=10); fr(s,a,2.3,2.0,dy=.05); P2(s,1290,1120,7.5,lambda c,t:(rr(c,-20,-2,40,16,3,'b9854f',1.6),radio(c,None,None,0,.8,col='c9562f'),rr(c,-16,4,32,7,3,'a8d4e0',1.1)),'mid'); s.sfx(.1,'gasp',-8)
@shot('A10','a04-0.3')
def _(s): a=drv(s,'f_day',n='walt',emo='dry',look='down'); a.do('a04:tape-0.2',R=(14,-16,34,'point',0),look=(-.6,-.6)); fr(s,a,1.5,1.35)
@shot('A11',"a04:Three-0.2")
def _(s):
    pl(s,'wag_deck'); q=s.meta['slot']; T=s.T('a04:swallowed'); x=(q[0][0]+q[1][0])/2; y=(q[0][1]+q[2][1])/2; w=q[1][0]-q[0][0]; k=w/22
    def f(c,t):
        u=smooth((t-T+.5)/.6); c.save(); c.clipRect(sk.Rect.MakeLTRB(-400,y,PW+400,PH+400)); c.translate(x,y+190*(1-u)-30*u); c.scale(k,k*lerp(1,.5,u)); cassette(c,None,spin=lambda t:0); c.restore()
        if t>T+.15: # slot chewing
            j=6*math.sin(t*40)*(t<T+1.); pts=[(x-w*.35+i*w*.12,y+(8+22*(i%2))*min(1,(t-T-.1)*2)+j) for i in range(7)]; c.drawPath(spline(pts,False),stroke(INK,11)); c.drawPath(spline(pts,False),stroke('5a3a2a',7))
    s.prop(f,'front'); s.cam(0,.5,.5,1.15); s.cam(0,.5,.46,1.35,dur=s.dur); s.sfx(T-.1,'tape_eat',-3); s.shake(T+.1,10,.8)
@shot('A12','a05-0.35')
def _(s): a=drv(s,'d_day',n='walt',emo='dry',look=(-.5,-.6)); a.do('a05:get',look=(.5,.3),emo='nervous'); fr(s,a,1.15); 
@shot('A13','a06-0.25')
def _(s): a=drv(s,'f_day',n='walt',emo='sad',look=(-.6,-.5)); a.do("a06:Rose's",look=(-1,-.2)); fr(s,a,1.45,1.3)
@shot('A14',"a06:And-0.2")
def _(s): pl(s,'wag_deck'); s.cam(0,.5,.46,1.5); s.cam(0,.5,.42,1.9,dur=s.dur); s.grade(sat=.8)
@shot('A15','a07-0.4')
def _(s): # wedding
    pl(s,'park_mid'); w=act(s,'waltyoung',px=(1000,1180),ppm=380,yaw=28,emo='happy',pose='rest',look='rosebride'); r=act(s,'rosebride',px=(1240,1180),ppm=380,yaw=-28,emo='happy',pose='chest',look='waltyoung'); s.cam(0,.48,.6,1.35); s.cam(0,.48,.6,1.55,dur=s.dur); s.grade(sepia=.28); r.laugh(1,2.4)
    R=random.Random(2); C=[(R.uniform(500,1700),R.uniform(-500,900),R.uniform(0,6),R.choice(['ffffff','ffd1dc','fff0b0'])) for _ in range(60)]; s.prop(lambda c,t:[c.drawOval(sk.Rect.MakeXYWH(x+20*math.sin(t*2+p),(y+150*t)%1300,14,9),fill(k)) for x,y,p,k in C],'front'); s.sfx(0,'church_bell',-12)
@shot('A16',"a07:funny-0.45")
def _(s): pl(s,'kitchen_cu_r'); r=act(s,'rose',px=(1152,1560),ppm=640,yaw=-22,emo='happy',pose='chin'); r.do(.2,emo='grin'); fr(s,r,1.25); s.grade(sepia=.18)
@shot('A17',"a07:gorgeous-0.35")
def _(s): pl(s,'park_mid'); r=act(s,'rose',px=(1300,1180),ppm=420,yaw=30,emo='smug',pose='hips'); r.do(.15,yaw=-20,wind=1.2,dur=.6); fr(s,r,1.7,1.5); s.grade(sepia=.18); s.sfx(.2,'sparkle',-12)
@shot('A18',"a07:right-0.35")
def _(s): pl(s,'kitchen_table'); w=act(s,'waltw',px=(860,1240),ppm=430,yaw=30,emo='dry',pose='crossed',look='rose'); r=act(s,'rose',px=(1400,1240),ppm=430,yaw=-30,emo='smug',pose='pointup',look='waltw'); fr(s,[w,r],1.9,1.75); s.grade(sepia=.18); w.nod(.8,2)
@shot('A19','a08-0.15')
def _(s): pl(s,'kitchen_cu_l'); r=act(s,'rose',px=(1152,1560),ppm=640,yaw=12,emo='proud',pose='chest',look='cam'); fr(s,r,1.2); r.do('a08:modest',emo='smug',lid=.9,hroll=-6); s.grade(sepia=.18)
@shot('A20','a09-0.5')
def _(s): pl(s,'hosp_wide'); s.cam(0,.5,.5,1.05); s.cam(0,.5,.52,1.2,dur=s.dur); w=act(s,'walt',px=(1420,1150),ppm=330,sit=.45,yaw=-55,emo='sad',pose='reach',R=(-4,-14,36,'relax',0)); s.sfx(.2,'monitor',-16)
@shot('A21',"a09:You-0.2")
def _(s): pl(s,'work_bank'); c=act(s,'clerk','c',sit=.45,yaw=-20,emo='neutral',pose='work',speaker='-'); w=act(s,'walt','ws',sit=.45,yaw=150,emo='determined',pose='work',order=99); s.cam(0,.5,.5,1.25); s.cam(0,.5,.5,1.35,dur=s.dur); s.sfx(.4,'pen',-10)
@shot('A22',"a09:moon-0.5")
def _(s):
    s.color_bg('141a4c','5a66b4'); a=act(s,'walt',px=(980,1330),ppm=470,yaw=38,emo='gentle',pose='rest',look=(.5,.9)); s.cam(0,.5,.5,1.08); s.cam(0,.5,.47,1.16,dur=s.dur); a.do(.5,pose='upR',R=(26,30,10,'open',0)); R=random.Random(1); ST_=[(R.uniform(0,PW),R.uniform(0,900),R.uniform(1.5,5)) for _ in range(90)]
    s.prop(lambda c,t:([c.drawCircle(x,y,r*(1+.3*math.sin(t*3+x)),fill('ffffff',.8)) for x,y,r in ST_],c.drawCircle(1620,430,330,fill('fff6d0',.22,blur=60)),c.drawCircle(1620,430,215,fill('fff6d0')),c.drawCircle(1560,370,40,fill('e8dcb0')),c.drawCircle(1690,490,28,fill('e8dcb0')),c.drawCircle(1600,540,18,fill('e8dcb0'))),'back')
@shot('A23',"a09:And-0.15")
def _(s): # empty doorway of the hospital, hat in hands
    pl(s,'wait_wide'); a=act(s,'walt',px=(1150,1150),ppm=360,yaw=6,emo='sad',pose='holdlow',look='down'); a.hold(0,'R',lambda c,*k:(c.translate(8,-2),hat(c))); s.cam(0,.5,.52,1.15); s.cam(0,.5,.52,1.5,dur=s.dur); s.grade(sat=.75)
@shot('A24',"a09:just-0.2")
def _(s): pl(s,'hosp_cu_you',blur=4); a=act(s,'walt',px=(1152,1460),ppm=620,yaw=0,emo='cry',pose='holdlow',look='down',tear=.5); a.hold(0,'R',lambda c,*k:(c.translate(8,-3),hat(c))); fr(s,a,1.45,1.25,dy=.04); s.grade(sat=.8)
@shot('A25','a10-0.4')
def _(s): pl(s,'wag_hat_day'); s.push(1.06,1.22,.45,.5)
@shot('A26',"a10:And-0.15")
def _(s):
    a=drv(s,'f_day',n='walt',emo='gentle',look=(-1,-.3)); a.do('a10:drive',R=(-6,-20,30,'relax',0),yaw=-35,lean=6); a.do('a10:buckle',R=(-22,-16,26,'grip',0),dur=.35); fr(s,a,1.7,1.5,dx=.12); s.sfx('a10:buckle+0.25','buckle',-2)
@shot('A27','a11-0.3')
def _(s): a=drv(s,'d_day',n='walt',emo='smug',look=(-1,-.1)); a.do('a11.end',look='cam',emo='gentle'); a.nod('a11:first'); fr(s,a,1.15)
@shot('A28','a12-0.45')
def _(s):
    pl(s,'kitchen_noon_l'); a=act(s,'walt',px=(1152,1560),ppm=640,yaw=22,emo='warm',pose='call'); a.hold(0,'R',PR.phone); fr(s,a,1.3,1.2); a.do('a12:you',mopen=.3); a.do("a12:is",mopen=0); blab(a,'a12:You','a12:is',.4); s.sfx(0,'ring',-14)
@shot('A29',"a12:and-0.1")
def _(s): pl(s,'house_cu'); a=act(s,'dan',px=(1152,1560),ppm=640,yaw=-22,emo='frozen',pose='call'); a.hold(0,'R',PR.phone); fr(s,a,1.3,1.2); a.do("a12:fine+0.3",emo='sad',look='down'); blab(a,"a12:fine","a12:fine+0.4",.5)
@shot('A30',"a12:He#3-0.1")
def _(s): pl(s,'kitchen_noon_l'); a=act(s,'walt',px=(1152,1560),ppm=640,yaw=22,emo='neutral',pose='call'); a.hold(0,'R',PR.phone); fr(s,a,1.2,1.1); a.do('a12:fine#2-0.1',emo='frozen'); a.do('a12:fine#2+0.5',emo='sad',look='down'); blab(a,'a12:fine#2','a12:fine#2+0.4',.5)
@shot('A31','a13-0.25')
def _(s): # split screen, both silent
    pl(s,'house_mid'); a=act(s,'dan',px=(1730,1420),ppm=470,yaw=-30,emo='sad',pose='call',look='down'); a.hold(0,'R',PR.phone); s.cam(0,.5,.5,1.12)
    def two(q): pl(q,'kitchen_cu_l'); b=act(q,'walt',px=(1150,1420),ppm=470,yaw=30,emo='sad',pose='call',look='down'); b.hold(0,'R',PR.phone); q.cam(0,.5,.5,1.12)
    ui=photo_ui(two)
    def f(c,t): p=poly([(-20,-20),(1010,-20),(910,1100),(-20,1100)]); c.save(); c.clipPath(p,True); c.translate(480,540); ui(c,1060,1080,t); c.restore(); c.drawLine(1010,-20,910,1100,stroke(INK,26)); c.drawLine(1010,-20,910,1100,stroke('fff6e2',12))
    s.prop(f,'screen')
