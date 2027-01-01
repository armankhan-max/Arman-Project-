import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _pp import *
YS=(-.80,1.18,0); NS=(.66,1.18,0)
SC='fff0dc'
def tum4(s,at=YS,**k): d=dict(emo='smug',sit=.47,order=1,gl=1,yaw=24); d.update(k); return s.actor('tum',at,**d)
def nad4(s,at=NS,**k): d=dict(sit=.47,order=2,yaw=-36); d.update(k); return nad(s,at,**d)
def cup4(s=1.35,lv=lambda t:.9): return teah(s,lv,'8a4a24')
def film(a,amp=1.):
    """Nadia holds her phone up and films"""
    a.hold(-1,'L',phb(1.45)); a.do(-1,dur=.01,L=(-8,-2,34,'grip',0),R=(-4,-16,30,'flat',0),lean=5)
@shot('F01','f01-0.20')
def _(s):   # friday night. everybody knows
    s.plate('cofe_wide'); D=s.dur; W0=s.T; y=tum4(s,yaw=48,emo='happy'); n=nad4(s,yaw=-40,emo='happy'); y.hold(-1,'R',cup4()); y.do(-1,dur=.01,R=(-2,-14,30,'grip',0)); n.do(-1,dur=.01,pose='mid'); Q=[(21,-2.3,-.2,40),(34,-1.75,-.1,-40),(26,1.55,-.7,-30),(38,2.15,-.9,-50),(11,2.5,.35,-60)]; A=[npc(s,i,(x,yy,0),yaw=yw,emo='neutral',order=8-j) for j,(i,x,yy,yw) in enumerate(Q)]; [a.do(.25+.16*j,dur=.2,hyaw=(30 if a.rig and Q[j][1]<0 else -20),emo='wow',look=((.6 if Q[j][1]<0 else -.6),0)) for j,a in enumerate(A)]; [A[j].do(.8+.1*j,dur=.25,pose='hidemouth') for j in(0,2,4)]; k=W0('f01:secret')-.3; y.do(k,dur=.25,emo='curious',hyaw=10); s.sfx(0,'cafeteria_ambience',-15); s.sfx(.3,'crowd_murmur',-7); s.sfx(0,'shop_bell',-12); x=s.project(-.1,.9,1.05); s.cam(0,.5,.5,1.); s.cam(0,x[0],x[1],1.35,dur=D)
@shot('F02','f01:secret-0.14')
def _(s):   # the clip is on every phone in town
    s.plate('cofe_wide',blur=14); D=s.dur; W0=s.T; K=[.25,.62,.98,1.3]
    def scr(j):
        def f(c,t):
            c.drawRect(sk.Rect.MakeWH(400,800),fill('000000')) if 0 else c.drawRect(sk.Rect.MakeLTRB(-200,-380,200,380),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,-380),(0,380)],[hexc(('ff9a6a','7fb8ff','c79bff')[j]).toColor(),hexc(('e0557a','4a62d8','6a3fb0')[j]).toColor()])))
            cl=any(0<=t-k<.13 for k in K); im=face_('tumz','closed' if cl else 'determined'); c.drawImageRect(im,sk.Rect.MakeXYWH(-190,-230,380,369),sk.SamplingOptions(sk.CubicResampler.Mitchell()))
            for i,k in enumerate(K):
                u=(t-k)/.6
                if 0<u<1: c.save(); c.translate(90*(-1)**i,-60-150*u); coinic(c,0,0,44*(1-.3*u)); c.restore()
            v=int(lerp(120,4200000,smooth(t/D)**2)); c.drawRoundRect(sk.Rect.MakeXYWH(-180,-345,360,84),42,42,fill('1a1140',.45)); eyei(c,-140,-303,26,1.,'ffffff','2a1f6a',.12,0); txt(c,f'{v:,}',-98,-284,50,'ffffff',0.); c.save(); c.translate(150,200); c.scale(3+.5*math.sin(t*9),3+.5*math.sin(t*9)); PR.heart(c,13,'ff4a6a'); c.restore()
        return f
    def g(c,t):
        for j,(x,a,dl,z) in enumerate(((430,-9,.35,.92),(1490,9,.55,.92),(960,-2,0,1.14))):
            u=back(clamp((t-dl)/.35),1.3)
            if u>0: c.save(); c.translate(x,580+(1-u)*1100+6*math.sin(t*2+j)); c.rotate(a); c.scale(z,z); phoneface(c,scr((1,2,0)[j]),t); c.restore(); bighand(c,CL,x+(150 if j!=0 else -150),1010+(1-u)*1100,18,(232 if j!=0 else -52),'grip',side='R' if j!=0 else 'L',sleeve=('e0707a','6f9a5a','4fa3b8')[j])
    s.prop(g,'screen'); [s.sfx(k,'coin_ding',-4) for k in K]; [s.sfx(k,'message_send',-10) for k in(.35,.55)]; s.sfx(0,'whoosh_soft',-5); s.cam(0,.5,.5,1.2)
@shot('F03','f02-0.16')
def _(s):   # nadia films you
    s.plate('cofe_mid',blur=.5); D=s.dur; W0=s.T; y=tum4(s,yaw=54,emo='happy'); y.hold(-1,'R',cup4()); y.do(-1,dur=.01,R=(-2,-14,30,'grip',0),L=(0,-22,26,'flat',0)); n=nad4(s,yaw=-52,emo='curious'); film(n); k=W0('f02:nadia')-.2; n.do(-1,dur=.01,L=(0,-18,30,'grip',0)); n.do(k,dur=.35,L=(-8,0,34,'grip',0),emo='happy',lean=8); y.do(k+.5,dur=.3,pose='chin',emo='smug',hyaw=-44,look=(-.6,.3),hroll=-6); y.hold(k+.45,'R',None) if 0 else None; s.sfx(k+.4,'pop',-5); s.sfx(0,'cafeteria_ambience',-17); x=s.project(-.07,1.18,1.12); s.cam(0,x[0],x[1]+20,1.1); s.cam(0,x[0],x[1]+10,1.3,dur=D)
@shot('F04','f02:trying-0.14')
def _(s):   # trying to look mysterious
    s.plate('cofe_cu',blur=2); D=s.dur; W0=s.T; y=tum4(s,yaw=4,emo='smug'); y.hold(-1,'R',cup4(1.6)); y.do(-1,dur=.01,R=(8,-24,30,'grip',0),L=(-8,-10,20,'flat',0),hyaw=34,look=(.9,.3),hroll=7,lid=.35); y.do(.35,dur=.7,hyaw=-12,look=(-.5,.1),hroll=-8,lid=.45); y.do(1.1,dur=.18,browa=5,browh=5); frec(s); s.prop(lambda c,t:PR.sparkle(c,*(lambda p:(p[1]+14,p[2]))(y.bone('head',t,(14,4,26))),54*pop(t,1.1,.2,2.)*(1-smooth((t-1.35)/.2)),1,'ffffff') if t>1.1 else None,'front'); s.sfx(1.1,'magic_shimmer',-6); hcam(s,y,1.15,1.35,dy=(25,5))
@shot('F05','f02:sipping-0.12')
def _(s):   # sluuurp
    s.plate('cofe_cu',blur=3); D=s.dur; W0=s.T; y=tum4(s,yaw=2,emo='smug'); y.hold(-1,'R',cup4(1.6,lambda t:lerp(.85,.58,smooth((t-s.t0-.35)/max(.3,D-.5))))); y.do(-1,dur=.01,R=(-6,-20,28,'grip',0),L=(-10,-18,20,'flat',0),look=(-.5,.1),lid=.4); M=lambda t:y.bone('head',t,(-8,-48,27)); y.touch(.02,'R',M,.28,'grip'); y.do(.3,dur=.15,mw=.4,emo='smug',hpitch=4); e=D-.75; y.do(e,dur=.12,lid=0,emo='shock',look=(0,0),mopen=0,eye=1.2); y.do(e+.35,dur=.2,emo='smug',lid=.45,look=(-.5,.1)); frec(s); s.sfx(.32,'slurp',1); s.sfx(e,'crack1',-12); hcam(s,y,1.35,1.5,dy=(25,20)); s.prop(lambda c,t:(lambda a,b:[c.drawPath(poly([a,b],False),stroke(k,w)) for k,w in((INK,26),('ff5a4a',14))])(y.bone('head',t,(-3.4,-20,28))[1:3],y.bone('head',t,(-1,-2.5,28))[1:3]) if t>.2 else None,'front')
@shot('F06','f03-0.10')
def _(s):   # until someone in the comments writes
    s.plate('cofe_ncu',blur=2); D=s.dur; W0=s.T; n=nad4(s,yaw=-8,emo='happy'); n.hold(-1,'L',phb(1.6)); n.do(-1,dur=.01,L=(-8,-12,32,'grip',0),R=(-2,-20,26,'flat',0),look=(.3,-.45)); k=W0('f03:someone'); n.do(k,dur=.2,emo='curious',lean=8); n.do(D-.4,dur=.2,emo='shock',mopen=.1,lean=2); p=n.bone('chest',0,(0,0,30))[1:]
    def f(c,t):
        for i in range(5):
            a=.05+i*.34; u=(t-a)/2.3; z=pop(t,a,.25,1.8)
            if 0<u<1: cmt(c,(330 if i%2 else 1240)+30*math.sin(i*2+t),900-700*u,400,104,f'c{(7,12,31,22,17)[i]}',z,[lambda c,t:[(c.save(),c.translate(-60+q*60,0),c.scale(2.1,2.1),PR.heart(c,12,'ff4a6a'),c.restore()) for q in range(3)],lambda c,t:bars(c,-120,-22,(230,150),15),lambda c,t:txt(c,'???',0,24,70,'6a6fa8')][i%3],'ffffff','happy',('ffc7d8','bfe6ff','ffe2a8')[i%3],t,.95*(1-smooth((u-.8)/.2)))
    s.prop(f,'screen'); [s.sfx(.05+i*.34,'pop',-8) for i in range(5)]; hcam(s,n,1.1,1.3,dy=(30,5))
def phonebig(s,plate,fn,bl=13):
    """one comment fills the phone screen"""
    s.plate(plate,blur=bl,fg=False); s.prop(lambda c,t:(c.drawRoundRect(sk.Rect.MakeLTRB(250,-260,1670,1340),130,130,stroke(INK,26)),c.drawRoundRect(sk.Rect.MakeLTRB(250,-260,1670,1340),130,130,fill('2b2f63')),c.save(),c.clipRRect(sk.RRect.MakeRectXY(sk.Rect.MakeLTRB(300,-210,1620,1290),90,90),True),c.drawRect(sk.Rect.MakeWH(1920,1400),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,0),(0,1080)],[hexc('5a4ab8').toColor(),hexc('2a2166').toColor()]))),[cmt(c,380,y,760-90*(i%2),120,f'c{(5,25,9,14)[i]}',1.,lambda c,t:bars(c,-190,-22,(330,210),15,'c9cdf0'),'8a7fe0','happy',('ffc7d8','bfe6ff')[i%2],t,.55) for i,y in enumerate((60,210,880,1030))],fn(c,t),c.restore()),'screen'); s.cam(0,.5,.5,1.2)
@shot('F07','f04-0.10')
def _(s):   # wait
    D=s.dur; W0=s.T; k=W0('f04:zoom')-.12; g=W0('f04:glasses')-.25
    def f(c,t):
        z=pop(t,.03,.3,2.)*(1+.02*math.sin(t*6)); q=smooth((t-k)/.3)
        def ic(c,t):
            a=1-q; (c.save(),c.scale(.9,.9),txt(c,'!!!',0,34,98,'ff4a5a',.5,1,a),c.restore()) if a>.02 else None
            if q>.02: u=smooth((t-g)/.3); c.save(); c.translate(36,0); c.scale(.72+.18*u,.72+.18*u); glassi(c,1.,u); c.restore(); c.save(); c.translate(lerp(-150,-8,u),lerp(30,6,u)); c.scale(.62*q,.62*q); magi(c,1.,0,None); c.restore()
        c.save(); c.translate(960,540); c.scale(z,z); cmt(c,-560,0,1120,290,'c21',1.,ic,'ffffff','shock','ffe2a8',t); c.restore()
    phonebig(s,'cofe_ncu',f); s.sfx(.03,'message_send',1); s.sfx(k,'whoosh_soft',-4); s.sfx(g,'pop',-4)
LENS=(9.3,7.4,27)
def reflect(s,y,K,big=1.):
    """her own phone, mirrored in both lenses; it lights up at each blink"""
    def f(c,t):
        for g in(-1,1):
            p=y.bone('head',t,(g*LENS[0],LENS[1],LENS[2])); m=abs(y.bone('head',t,(10,0,26))[1]-y.bone('head',t,(0,0,26))[1])/10; l=max([0]+[math.exp(-4.5*(t-k)) for k in K if t>=k]); c.save(); c.translate(p[1]+(.9-.4*g)*m,p[2]); c.rotate(-8); w,h=3.5*m,5.8*m; c.drawCircle(0,0,8*m,sk.Paint(BlendMode=sk.BlendMode.kPlus,Shader=sk.GradientShader.MakeRadial((0,0),8*m,[sk.Color(150,240,255,int(200*l)),sk.Color(150,240,255,0)],[0,1]))) if l>.02 else None; r=sk.Rect.MakeXYWH(-w/2,-h/2,w,h); c.drawRoundRect(r,.7*m,.7*m,stroke(INK,.7*m,.75)); c.drawRoundRect(r,.7*m,.7*m,fill(mix('3a3f78','eaffff',l),.85)); (txt(c,'+$1',0,.9*m,2.*m,'1f9f5f',.5,1,min(1,l*1.5)) if l>.12 else None); c.restore()
    s.prop(f,'front')
@shot('F08','f04.end+0.06')
def _(s):   # zoom in on her glasses
    s.plate('cofe_cu',blur=4); D=s.dur; W0=s.T; y=tum4(s,yaw=2,emo='curious'); y.blinks=[]; y.do(-1,dur=.01,look=(0,0),eye=1.1); k=.10; K=[k+.55]; y.blink(K[0]-.06,'RL',.05,.05,.06); reflect(s,y,K); p=y.bone('head',0,(0,0,26))[1:]; q=y.bone('head',0,(10,1,26))[1:]; s.cam(0,p[0],p[1]+30,1.5); s.cam(k,q[0]-60,q[1],3.0,dur=.45); frec(s); s.sfx(k,'whoosh_fast',-3); s.sfx(K[0],'coin_ding',-2); s.sfx(K[0],'flash',-9)
@shot('F09','f05:screen-0.14')
def _(s):   # lighting up every single time
    s.plate('cofe_cu',blur=5); D=s.dur; W0=s.T; y=tum4(s,yaw=2,emo='curious'); y.blinks=[]; K=[W0('f05:lighting')+.02,W0('f05:every')+.05,W0('f05:single')+.05,W0('f05:time')+.05,W0('f05:blinks')+.05]; y.do(-1,dur=.01,look=(0,0),eye=1.1); [y.blink(x-.06,'RL',.05,.05,.07) for x in K]; reflect(s,y,K); q=y.bone('head',0,(4,1,26))[1:]; s.cam(0,q[0],q[1],2.7); s.cam(0,q[0]+30,q[1],3.5,dur=D); [(s.sfx(x,'coin_ding',-2+.6*i),s.sfx(x,'flash',-10)) for i,x in enumerate(K)]; frec(s)
@shot('F10','f06-0.14')
def _(s):   # the internet splits in half
    D=s.dur; W0=s.T; k=W0('f06:splits')-.05; s.plate('cofe_wide',blur=18,fg=False); cr=[(960,-40),(905,150),(1010,300),(915,470),(1000,640),(900,800),(985,960),(940,1120)]
    dn=lambda t:smooth(t/.9); BL=[.5,1.15,1.6]; fc=lambda t:'closed' if any(0<=t-b<.12 for b in BL) else ('shock' if t>k else 'worried' if t>1.2 else 'determined')
    def half(c,t,g,u):
        """g=-1 left, 1 right"""
        c.save(); d=lerp(0,120,u); c.translate(g*d,0); c.rotate(g*2.5*u,960,1080); p=poly(cr+([(-400,1120),(-400,-40)] if g<0 else [(2320,1120),(2320,-40)])); (c.clipPath(p,True) if u>0 else None); a=smooth((t-k)/.35); c.drawRect(sk.Rect.MakeLTRB(-400,-60,2320,1140),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,0),(0,1080)],[hexc(mix(mix('2a2a78','8fd0ff',dn(t)),('ff8a7a' if g<0 else '7fb8ff'),a)).toColor(),hexc(mix(mix('e08a7a','ffe9c0',dn(t)),('c8304a' if g<0 else '3a5fd0'),a)).toColor()]))); suni(c,1500,lerp(1250,200,dn(t)),80,t) if a<.99 and g>0 and t<k+.1 else None
        im=face_('tumz',fc(t)); c.drawImageRect(im,sk.Rect.MakeXYWH(960-570,40,1140,1106),sk.SamplingOptions(sk.CubicResampler.Mitchell()))
        if a>.02:
            for i,(x,y_,z) in enumerate(((250,250,1.),(420,560,.8),(190,830,.9))): X=x if g<0 else 1920-x; w=pop(t,k+.25+.13*i,.25,2.); c.save(); c.translate(X,y_+10*math.sin(t*3+i)); c.scale(max(.01,w*z),max(.01,w*z)); (xi(c,70) if g<0 else (c.scale(1.6,1.6),capi(c,1.,t+i))); c.restore()
        c.restore(); c.save(); c.translate(g*d,0); c.rotate(g*2.5*u,960,1080); c.drawPath(poly(cr,False),stroke(INK,20*min(1,u*3)+.01)) if u>0 else None; c.drawPath(poly([(x-g*7,y) for x,y in cr],False),stroke('ffffff',7*min(1,u*3)+.01)) if u>0 else None; c.restore()
    def f(c,t): u=back(clamp((t-k)/.35),1.6)*.9+.1*smooth((t-k)/1.5) if t>k else 0; c.drawRect(sk.Rect.MakeWH(1920,1080),fill('1a1140')); half(c,t,-1,u); half(c,t,1,u); [cmt(c,(70 if i%2 else 1400)-(0 if t<k else (1 if i%2 else -1)*900*(t-k)),250+130*i+7*math.sin(t*(5+3*clamp((t-1)/1.))+i),450,118,f'c{(21,12,33,7,8,31)[i]}',pop(t,.35+.22*i,.25,2.),(ic_tui(i//2) if i%2==0 else ic_fake(i//2)),'ffffff',('happy','angry')[i%2],('bfe6ff','ffd0c8')[i%2],t) for i in range(6)]
    s.prop(f,'screen'); [s.sfx(.35+.22*i,'pop',-5) for i in range(6)]; s.sfx(k,'crack2',2); s.sfx(k+.02,'rip_paper',0); s.shake(k,16,.35); [s.sfx(k+.25+.13*i,'pop',-7) for i in range(3)]; s.sfx(0,'birds_day',-9); s.cam(0,.5,.5,1.2)
def crowdside(s,g,cols,ids,emo,pose,bgc):
    s.plate('home_live',blur=20); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(PW,PH),sk.Paint(Shader=sk.GradientShader.MakeRadial((PW/2,PH*.45),PW*.62,[hexc(cols[0]).toColor(),hexc(cols[1]).toColor()],[0,1]))),'back')
    A=[]
    for i,(n,x,y) in enumerate(ids): a=npc(s,n,(x,y,0),yaw=(14,-10,8,-14,6,-6)[i%6],emo=emo,order=10-int(y*4)); a.do(-1,dur=.01,pose=pose[i%len(pose)]); a.wob(0,s.dur+.2,'bob',2.2,2.6+.25*i,i); A.append(a)
    return A
IDS=[(21,-3.35,2.35),(33,-2.72,2.2),(8,-2.1,2.35),(26,-3.72,2.95),(38,-3.02,2.9),(11,-2.4,2.95),(29,-1.75,2.95)]
IDB=[(12,-3.35,2.35),(7,-2.72,2.2),(31,-2.1,2.35),(5,-3.72,2.95),(25,-3.02,2.9),(17,-2.4,2.95),(36,-1.75,2.95)]
@shot('F11','f07-0.12')
def _(s):   # half screaming it is fake
    D=s.dur; W0=s.T; A=crowdside(s,-1,('ff9a80','c02a48'),IDS,'angry',('crossed','pointout','fist' if 0 else 'hips','upR'),0); [(a.do(-1,dur=.01,mopen=.55,mw=.95),a.wob(.1+.05*i,D+.2,'mopen',.3,4+.5*i),a.wob(0,D+.2,'hroll',4,2+.3*i)) for i,a in enumerate(A)]; x=s.project(-2.72,2.3,1.2); s.cam(0,x[0],x[1]+10,1.15); s.cam(0,x[0],x[1],1.35,dur=D); k=W0('f07:screaming')-.1
    def f(c,t):
        for i,(X,Y) in enumerate(((120,150),(1290,120),(700,80),(70,350),(1400,330))): z=pop(t,.15+.17*i,.25,2.); cmt(c,X,Y+6*math.sin(t*5+i),460,140,f'c{(21,33,8,26,38)[i]}',z,ic_fake(i),'ffffff','angry',('ffd0c8','ffe2a8')[i%2],t)
    s.prop(f,'screen'); [s.sfx(.15+.17*i,'pop',-5) for i in range(5)]; s.sfx(0,'crowd_murmur',0); s.sfx(k,'record_scratch',-12); s.shake(k,8,.8)
@shot('F12','f08-0.10')
def _(s):   # half begging for college tuition
    D=s.dur; W0=s.T; A=crowdside(s,1,('9fd0ff','3454c8'),IDB,'worried',('clasp',),1); [a.do(-1,dur=.01,wob=.7,gloss=1.,browa=9,eye=1.18,look=(0,.2)) for a in A]; [a.do(.3+.07*i,dur=.25,crouch=10 if 0 else 0,lean=8) for i,a in enumerate(A)]; x=s.project(-2.72,2.3,1.2); s.cam(0,x[0],x[1]+10,1.15); s.cam(0,x[0],x[1],1.35,dur=D)
    def caps(c,t):
        for i,a in enumerate(A): b=a.bone('head',t,(0,19,2)); m=s.ppm(IDB[i][1],IDB[i][2],1.3)/100; c.save(); c.translate(b[1],b[2]); c.scale(m*.42,m*.42); capi(c,1.,t+i); c.restore()
    s.prop(caps,'top') if 0 else None
    def f(c,t):
        for i,(X,Y) in enumerate(((110,150),(1300,120),(710,80),(60,350),(1410,330))): z=pop(t,.15+.2*i,.25,2.); cmt(c,X,Y+6*math.sin(t*3+i),460,140,f'c{(12,7,31,5,25)[i]}',z,ic_tui(i),'ffffff','sad',('bfe6ff','c9f0cf')[i%2],t)
    s.prop(f,'screen'); [s.sfx(.15+.2*i,'pop',-6) for i in range(5)]; s.sfx(0,'crowd_murmur',-6); s.sfx(.5,'coo',-8)
