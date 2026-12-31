import sys; sys.path.insert(0,'/root/cartoon/films/glass1b/shots')
from _pp import *
@shot('E01',95.42)
def _(s):   # rewind
    s.plate('oak_long'); vmshadow(s); st=s.T('e01'); k=2.5
    y,ch=pushscene(s,k); 
    # time map: freeze, then everything runs backwards into her fingertip
    s.sfx(0,'record_scratch',4); s.sfx(.12,'whoosh_fast',2); s.retime=lambda t:(3.45 if t<.12 else 3.45-1.25*smooth((t-.12)/(st-.02)))
    s.prop(lambda c,t:[c.drawRect(sk.Rect.MakeXYWH(0,(i*180+int(s.now*24)*97)%1080,1920,26),fill('ffffff',.22)) for i in range(5)],'screen'); dream(s); s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(1920,1080),fill('ffffff',smooth((s.now-st+.10)/.2))),'screen')
    ap(s,-9,.6,0,1.2,1.3)
@shot('E02','e01+0.10')
def _(s):   # past her shoulder: one unbroken move to Sienna, then the fountain
    s.plate('oak_rev'); W0=s.T; lk=W0('e01:Look')-.1; ph=W0('e02:phone')-.2; tw=W0('e03:Two'); re=W0('e03:recording')
    c=s.actor('chloe',(1.05,-.72,0),yaw=-176,emo='smug',look=(0,0),order=9); c.wob(0,3.5,'sway',1.5,.5); c.do(lk+.1,dur=1.5,at=(1.25,-1.75,0))
    n=s.actor('sienna',(-1.6,-.50,0),yaw=6,emo='smug',look='cam',order=4); n.do(-1,dur=.01,R=(6,-14,24,'grip',0),L=(4,-20,14,'relax',0)); n.hold(0,'R',phonep(1.15,True,lambda:s.now>ph+.35 and (s.now*2)%1<.62)); n.do(ph,dur=.35,R=(3,16,34,'grip',0),emo='grin',lean=4); n.do(ph+.6,dur=.3,L=(-6,8,32,'point',0)); n.do(ph+1.0,emo='smug',dur=.2)
    a=s.actor('g1',(-2.9,1.15,0),yaw=-14,emo='wow',look='cam',order=2); b=s.actor('g2',(-3.5,.55,0),yaw=12,emo='grin',look='cam',order=1)
    for i,g in enumerate((a,b)): g.hold(0,'R',phonep(1.1,True,lambda i=i:(s.now*2+.3*i)%1<.62)); g.do(-1,dur=.01,R=(9,-4,42,'grip',0),L=(-6,2,32,'relax',0) if i==0 else (-6,-12,22,'relax',0)); g.wob(0,s.dur,'bob',.5,1.3)
    a.do(tw+.1,emo='smug',look='g2',dur=.2); a.do(tw+.5,look='cam',emo='grin',dur=.2); b.do(re,dur=.25,lean=7,emo='wow'); a.do(re+.2,dur=.25,lean=8); b.do(re+.5,emo='grin',dur=.2)
    s.sfx(ph+.35,'pop',0); s.sfx(ph+.4,'phone_buzz',-8); s.sfx(tw,'crowd_murmur',-10); s.sfx(0,'thump',4)
    ap(s,0,.6,-.30,1.38,1.0); ap(s,lk,-1.6,-.46,1.42,1.9,dur=1.9); ap(s,ph-.1,-1.6,-.46,1.44,2.25,dur=2.2); ap(s,tw-.25,-3.1,.85,1.40,2.9,dur=1.05); ap(s,tw+1.0,-3.1,.85,1.42,3.2,dur=2.2)
@shot('E04','e04-0.15')
def _(s):   # through the phone
    s.plate('oak_side',blur=0); vmshadow(s); W0=s.T; sn=W0('e04:snap')
    y=kneel(s,.32,1.18,40,'sad'); y.do(-5,dur=.01,seat=.36,lean=16,hpitch=2,look=(-.2,-.5)); y.touch(-5,'R',(.60,1.0,.03),.01,'fist'); y.touch(-5,'L',(.89,1.40,.62),.01,'flat',-70); y.do(sn-.2,look='cam',emo='angry',dur=.2); y.tremble(0,s.dur,.55)
    c=s.actor('chloe',(-.42,1.05,0),yaw=60,emo='smug',pose='hips',look='tum',order=1)
    def ph(c_,t):
        o=sk.Path(); o.addRect(sk.Rect.MakeWH(1920,1080)); w=sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(330,95,1260,890),34,34); o.addRRect(w); o.setFillType(sk.PathFillType.kEvenOdd); c_.save(); c_.translate(3*math.sin(t*2.1),3*math.cos(t*1.7)); c_.save(); c_.clipPath(o,sk.ClipOp.kIntersect,True); im=load(f'{W}/plates/oak_rev.png' if os.path.exists(f'{W}/plates/oak_rev.png') else f'{W}/build/b/oak_rev.png'); c_.drawImageRect(im,sk.Rect.MakeXYWH(-90,-60,2100,1200),sk.SamplingOptions(sk.FilterMode.kLinear),sk.Paint(ImageFilter=sk.ImageFilters.Blur(16,16))); c_.drawRect(sk.Rect.MakeWH(1920,1080),fill(INK,.18)); c_.restore()
        body=sk.Path(); body.addRRect(sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(262,48,1396,984),86,86)); body.addRRect(w); body.setFillType(sk.PathFillType.kEvenOdd); c_.drawPath(body,stroke(INK,12)); c_.drawPath(body,fill('2f2a4a')); c_.drawPath(body,stroke('ffffff',2.5,.18)); c_.drawRRect(sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(290,480,14,120),7,7),fill(INK))
        # record button and level bars, no words
        c_.drawCircle(1505,540,50,stroke('ffffff',9)); c_.drawCircle(1505,540,34 if (t*2)%1<.6 else 30,fill('ff3048')); 
        if (t*2)%1<.62: c_.drawCircle(395,160,17,fill('ff3048'))
        for i in range(9): h=10+30*abs(math.sin(t*9+i*1.3)); c_.drawRRect(sk.RRect.MakeRectXY(sk.Rect.MakeXYWH(428+i*16,160-h/2,9,h),4,4),fill('ffffff',.9))
        for x,y_,sx,sy in((560,250,1,1),(1360,250,-1,1),(560,850,1,-1),(1360,850,-1,-1)): c_.drawPath(poly([(x,y_+60*sy),(x,y_),(x+60*sx,y_)],False),stroke('ffffff',7,.85))
        c_.restore()
        # her fingers around the phone
        for i,yy in enumerate((330,450,570,690)): q=limb([(120,yy+46),(235,yy+20),(312+6*math.sin(t*3+i),yy+8)],[50,46,40]); c_.drawPath(q,stroke(INK,13)); c_.drawPath(q,fill('fdfcff')); c_.drawPath(limb([(135,yy+72),(240,yy+44),(306,yy+32)],[16,14,10]),fill('cdc6f4'))
        th=limb([(1840,1120),(1720,900),(1590,705+10*math.sin(t*4))],[78,66,50]); c_.drawPath(th,stroke(INK,13)); c_.drawPath(th,fill('fdfcff')); c_.drawPath(limb([(1880,1120),(1765,915),(1625,735)],[24,20,12]),fill('cdc6f4'))
    s.prop(ph,'screen'); s.sfx(.05,'pop',-4); s.sfx(sn,'heartbeat',2); ap(s,0,.15,1.1,.80,1.45); ap(s,.1,.30,1.12,.86,2.0,dur=2.0)
@shot('E05','e05-0.12')
def _(s):   # the shadow on the wall
    s.plate('oak_mid'); vmshadow(s); W0=s.T; m=W0('e05:monster')-.35; D=s.dur
    dk=lambda t:.50*smooth(t/.6); 
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(PW,PH),fill('1a1050',dk(t))),'back')
    def sh(c,t):
        x,y,p=pk(s,.10,1.95,0); g=.55+1.05*smooth((t-m+.1)/1.1); w=smooth((t-m)/.7); br=1+.02*math.sin(t*5); c.translate(x,y+10); c.scale(p/100*g*br,p/100*g*br)
        n=lambda a,b:tuple(lerp(np.array(a,float),np.array(b,float),w)); 
        # crouching girl → hulking monster with horns and claws
        A=[(-42,0),(-46,-40),(-30,-70),(-26,-84),(-30,-96),(-30,-110),(-16,-126),(0,-130),(16,-126),(30,-110),(30,-96),(26,-84),(30,-70),(46,-40),(42,0)]
        B=[(-62,0),(-74,-60),(-104,-112),(-84,-138),(-40,-142),(-46,-190),(-22,-168),(0,-172),(22,-168),(46,-190),(40,-142),(84,-138),(104,-112),(74,-60),(62,0)]
        bd=spline([n(a,b) for a,b in zip(A,B)],True,.15); P_=[bd]
        for sg in(-1,1):
            q=limb([n((sg*28,-66),(sg*92,-122)),n((sg*40,-36),(sg*138,-92)),n((sg*44,-6),(sg*120,-150-14*math.sin(t*4+sg)))],[lerp(8,20,w),lerp(7,15,w),lerp(6,13,w)]); P_.append(q); hx,hy=n((sg*44,-6),(sg*120,-150-14*math.sin(t*4+sg)))
            for i in range(4): a=-1.57+sg*(-.75+i*.5); P_.append(poly([(hx+math.cos(a-.5)*9*w,hy+math.sin(a-.5)*9*w),(hx+math.cos(a)*36*w,hy+math.sin(a)*36*w),(hx+math.cos(a+.5)*9*w,hy+math.sin(a+.5)*9*w)]))
        pa=sk.Paint(Color=skc('160a48',.86),AntiAlias=True,MaskFilter=sk.MaskFilter.MakeBlur(sk.kNormal_BlurStyle,1.2)); c.saveLayer(); [c.drawPath(q,sk.Paint(Color=skc('160a48',1),AntiAlias=True)) for q in P_]; pa2=sk.Paint(BlendMode=sk.BlendMode.kClear,AntiAlias=True)
        if w>.3:
            for sg in(-1,1): e=poly([(sg*8,-146),(sg*24,-155),(sg*22,-143)]); c.drawPath(e,sk.Paint(Color=skc('ff4a5a',clamp((w-.3)*2.5)),AntiAlias=True))
            c.drawPath(poly([(-20,-132),(-13,-124),(-7,-132),(0,-124),(7,-132),(13,-124),(20,-132),(12,-116),(-12,-116)]),sk.Paint(Color=skc('ff4a5a',clamp((w-.5)*2.5)),AntiAlias=True))
        c.restore()
    s.prop(sh,'back')
    y=kneel(s,.02,.55,58,'sad'); y.do(-5,dur=.01,seat=.34,lean=22,hpitch=10,look='down',R=(4,-26,22,'fist',0),L=(8,-24,22,'fist',0)); y.do(m+.3,look='cam',hpitch=-4,emo='scared',dur=.25); y.tremble(m,D,.4); s.shake(m+.5,14,.8); s.sfx(m,'whoosh_soft',5); s.sfx(m+.3,'thump',6); s.sfx(m+.3,'heartbeat',5)
    ap(s,0,.10,.7,.75,1.75); ap(s,.1,.10,.9,1.15,1.15,dur=1.7)
