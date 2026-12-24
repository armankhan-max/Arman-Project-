from zero import *
@shot('O01','o01')
def _(s):
    pl(s,'lot_high'); s.cam(0,.5,.44,1.05); s.cam(0,.50,.56,1.42,dur=s.dur); s.prop(snow(170)); s.fade(0,1.6,1,0); s.sfx(0,'wind',-14)
@shot('O02',"o01:snowing-0.15")
def _(s): pl(s,'lot_near'); s.push(1.08,1.2,.56,.5); s.prop(snow(150,seed=3,big=1.3))
def match_shot(s,m,m1,blow):
    a=drv(s,emo='gentle',look=(-.35,-.4)); a.do(0,R=(-10,-6,26,'pinch',0),dur=.01); a.hold(0,'R',lambda c,ac,h,an:match(c,ac,h,an,lit=1-clamp((ac.q['t']-s.t0-blow)/.12))); a.do(blow-.5,emo='closed',dur=.2); a.do(blow-.18,mopen=.28,mw=.5,smile=0,lean=5,dur=.12,look=(-.35,-.5)); a.do(blow+.35,emo='sad',dur=.5,lean=0); fr(s,a,m,m1); s.prop(snow(60,20,70)); s.prop(frost(.55)); breath(a,k=.8)
    s.light(fn=lambda t:dict(tint=(1.,.90,.78) if t<blow else (.80,.80,.96),shade=(.5,.42,.66) if t<blow else (.40,.38,.68))); s.sfx(blow-.15,'blow',-6); return a
@shot('O03',"o01:parked-0.25")
def _(s): match_shot(s,1.55,1.2,s.T('o01:match')+.15); s.sfx(.1,'match',-8)
@shot('O04',"o01:Because-0.1")
def _(s):
    a=drv(s,'d_nite',emo='sad',look='down'); a.do(0,R=(-10,-6,26,'pinch',0),dur=.01); a.hold(0,'R',lambda c,ac,h,an:match(c,ac,h,an,lit=0)); a.do('o01:candle+0.2',look=(-.7,-.1)); fr(s,a,1.05,.95); s.prop(frost(.45)); breath(a)
@shot('O05','o02-0.25')
def _(s): # this morning
    pl(s,'porch_mid',grade=dict(tint=(1.12,1.0,.80),bright=.05)); s.light(tint=(1,.97,.88),shade=(.6,.5,.62)); a=act(s,'walt','deck',yaw=20,emo='proud',pose='hips'); fr(s,a,2.1,1.9,dy=-.02); a.do('o02:house',look='cam',emo='happy'); s.sfx(0,'whoosh',-10)
@shot('O06',"o02:had#2-0.15")
def _(s): pl(s,'work_hall_cu'); a=act(s,'waltv','m',yaw=-25,emo='warm',pose='work'); a.hold(0,'R',wrench); a.do('o02:job',look='cam',pose='holdR',emo='happy'); a.nod('o02:job+0.1'); fr(s,a,1.7,1.55)
@shot('O07',"o02:nine-0.2")
def _(s):
    pl(s,'kitchen_noon'); a=act(s,'walt',(-.1,2.2,0),yaw=15,emo='smug',pose='holdboth'); a.hold(0,'R',lambda c,*k:(c.translate(8,-4),bill9(c))); fr(s,a,1.7,1.5); a.do('o02:plan',emo='proud',look='cam')
@shot('O08','o03-0.12')
def _(s):
    pl(s,'house_wide'); x,y=1080,820; a=act(s,'walt',px=(934,890),ppm=250,sit=.40,yaw=12,emo='sleepclosed',pose='lap',hpitch=14); zzz(a); fr(s,a,1.9,1.6); s.sfx(.3,'snore',-8)
@shot('O09','o04-0.2')
def _(s):
    a=drv(s,emo='tired',look=(0,-.7)); a.do('o04:dashboard',look='down',lean=7); fr(s,a,1.5,1.3); s.prop(snow(60,20,70)); s.prop(frost(.55)); breath(a)
@shot('O10',"o04:Ninety-0.25")
def _(s): pl(s,'wag_dash'); s.cam(0,.4,.5,1.1); q=np.mean(s.meta['odo'],0); s.cam(0,q[0],q[1],3.1,dur=2.4,ease='smooth'); odo(s,lambda t:99999)
@shot('O11',"o04:five-0.5")
def _(s): pl(s,'wag_odo'); odo(s,lambda t:99999.0); s.push(1.15,1.4,.5,.6)
@shot('O12',"o04:So-0.05")
def _(s): a=drv(s,'d_nite',emo='curious',look=(-.4,-.8)); a.do("o04:out+0.1",emo='suspicious',lean=8); fr(s,a,1.0,.85); s.prop(frost(.4)); breath(a)
@shot('O13','o05-0.75')
def _(s): pl(s,'wag_odo'); k=lambda t:99999+smooth((t-.35)/1.7); odo(s,lambda t:k(t) if t<2.04 else 100000); s.cam(0,.5,.6,1.5); s.cam(.2,.5,.6,1.9,dur=2.2); s.sfx(.45,'clunk',-4); s.sfx(1.9,'ding',-8)
@shot('O14','o06-0.35')
def _(s): a=drv(s,emo='dry',look=(0,-.7)); a.do('o06:makes',look='cam',emo='smug',hroll=-5); fr(s,a,1.35,1.2); s.prop(frost(.5)); s.prop(snow(60,20,70)); breath(a)
@shot('O15','o07-0.3')
def _(s): pl(s,'lot_wide'); s.cam(0,.47,.5,1.5); s.cam(0,.5,.45,1.05,dur=s.dur); s.prop(snow(190)); s.sfx(0,'boom',-12)
@shot('O16',"o07:No-0.15")
def _(s): # money, house, job vanish
    s.color_bg('2a2458','5a3f78'); a=act(s,'waltc',px=(1152,1250),ppm=600,emo='worried',pose='mid',look=(-.8,.1)); t1,t2,t3=[s.T(f'o07:{w}') for w in('money','house','job')]
    def item(x,y,sc,fn,t0): 
        def f(c,t):
            if t>t0+.22: 
                u=(t-t0-.22)/.35
                if u<1: PR.burst(c,x,y,u,r=150,n=9) if 0 else [c.drawCircle(x+math.cos(i*.7)*170*u,y+math.sin(i*.7)*170*u,20*(1-u),fill('ffd95a')) for i in range(9)]
                return
            c.save(); c.translate(x,y+8*math.sin(t*3+x)); c.scale(sc,sc); fn(c,t); c.restore()
        s.prop(f,'mid'); s.sfx(t0+.2,'pop',-5)
    item(560,520,17,lambda c,t:PR.stack(c,100,20,6),t1)
    def hs(c,t): p=poly([(-14,12),(-14,-4),(14,-4),(14,12)]); ol(c,p,'e9dcb8'); shd(c,p,3,1); r=poly([(-18,-3),(0,-19),(18,-3)]); ol(c,r,'c8432f'); rr(c,-4,1,8,11,.6,'7a4a5a',.8); rr(c,7,0,5,5,.4,'ffd87a',.7)
    item(1152,330,13,hs,t2); item(1740,520,17,lambda c,t:wrench(c),t3)
    a.do(t2-.1,look=(0,.9),dur=.2); a.do(t3-.1,look=(.8,.1),dur=.2); a.do(t3+.35,emo='sad',pose='shrug',look='cam'); s.cam(0,.5,.5,1.12); s.cam(0,.5,.5,1.2,dur=s.dur)
@shot('O17',"o07:Just-0.12")
def _(s):
    pl(s,'lot_near'); s.light(amount=.9); a=act(s,'waltc',s.mark('l'),yaw=35,emo='worried',pose='knees',crouch=.45,lean=18); a.do("o07:and-0.1",crouch=0,lean=0,pose='showR',R=(22,-4,18,'open',-30),emo='smug',look=(.8,.1),dur=.6); a.tremble(.2,1.2,.8); s.cam(0,.42,.5,1.1); s.cam(0,.46,.5,1.18,dur=s.dur); s.prop(snow(120,seed=6)); s.sfx(.25,'creak',-6)
@shot('O18','o08-0.25')
def _(s):
    s.color_bg('5a3f78','2a2458'); L=['tyler','clerk','boss','shade']; 
    for i,n in enumerate(L): a=act(s,n,px=(430+i*480,1300+(i%2)*40),ppm=560,speaker='-',yaw=(1-i*.66)*28,emo=['dry','bored','suspicious','smug'][i],pose=['crossed','hips','crossed','hips'][i]); a.shake('o08:late',2,16)
    s.push(1.1,1.2)
@shot('O19',"o08:is-0.35")
def _(s): pl(s,'wag_hat_nite'); s.cam(0,.5,.5,1.1); s.cam(0,.46,.5,1.35,dur=s.dur); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(PW,PH),fill('ffd98a',.05+.05*math.sin(t*1.4)))); s.sfx(.2,'sparkle',-16)
