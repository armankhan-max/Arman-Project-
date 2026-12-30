import sys; sys.path.insert(0,'/root/cartoon/films/glass4/shots')
from _pp import *
@shot('F01','f01-0.12')
def _(s):   # gone
    s.plate('corner_long'); s.cx0=4; W0=s.T; D=s.dur; q=W0('f01:corner')+.1; y=ty(s,(3.9,2.35,0),yaw=172,pack=0,emo='sad',look=(0,0)); Z=[s.actor(n,(X,Y,0),yaw=180,emo='smug',speaker='X') for n,X,Y in(('kira',-5.0,1.9),('j1',-4.4,1.35),('j4',-4.2,2.5))]; 
    for i,a in enumerate(Z): a.walk(-1.2,q-.15+.12*i,(-7.6,a.pos.at(-2)[1],0)); a.walk(q-.12+.12*i,q+1.3+.12*i,(-7.8,5.2,0))
    y.do(q+.55,dur=.45,yaw=20,emo='dry',look=(0,0)); y.do(q+.75,dur=.3,lean=0,hpitch=0); s.sfx(0,'footsteps_walk',-12); s.sfx(.2,'wind_soft',-4); s.sfx(q+.55,'whoosh_soft',-6); ap(s,0,.6,2.1,1.3,1.55); ap(s,.1,.9,2.1,1.3,1.75,dur=q); ap(s,q+.4,3.7,2.3,1.42,1.42,dur=.8)
@shot('F02','f02-0.12')
def _(s):   # the hands
    s.plate('corner_wall',blur=9,fg=False); D=s.dur; W0=s.T
    def f(c,t):
        for g in(-1,1): j=5.5*math.sin(t*66+g)+3*math.sin(t*41+g*2); c.save(); c.translate(960,620+j); c.scale(g,1); c.translate(-440+.8*j,0); bighand(c,CL,0,170,32,-78+1.6*math.sin(t*58+g),'open' if t<D-.3 else 'claw',side='R'); c.restore()
        for g in(-1,1): [c.drawPath(spline([(960+g*(720+26*i),420+i*8),(960+g*(740+26*i),470+i*8),(960+g*(714+26*i),520+i*8),(960+g*(736+26*i),570+i*8)],False),stroke('ffffff',9,.6*abs(math.sin(t*20+i)))) for i in range(2)]
    s.prop(f,'screen'); s.sfx(0,'heartbeat',2); s.sfx(1.0,'heartbeat',2); s.sfx(.1,'seat_creak',-10); s.cam(0,.5,.5,1.02); s.cam(.02,.5,.5,1.16,dur=D)
@shot('F03','f03-0.12')
def _(s):   # what holding back looks like: a brick
    W0=s.T; D=s.dur; h=W0('f03:hard')-.02; y=cu(s,'corner_wall','tum',x=1120,y=1560,ppm=900,blur=6,z0=1.36,z1=1.62,cy=.45,yaw=10,emo='determined',gl=1,pack=0,look=(-.3,-.6)); y.do(-1,dur=.01,R=(5,-9,27,'grip',0),L=(4,-40,6,'fist',0)); y.wob(0,h,'sway',.8,11); B=bpx(y,'wrR',(0,7,3))
    def br(c,t):
        x,yy,p=B(t); 
        if t<h: j=3*math.sin(t*70)*smooth(t/h); c.save(); c.translate(x+j,yy-p*.02); c.scale(p/100,p/100); R(c,-17,-8,34,15,1.4,'d9603a',1.8); R(c,-15,-6.4,30,3,.8,'f0885c',0); crackd(c,smooth((t-h+.6)/.6)*.8,4,16,6,1.0); c.restore()
        else: chips(c,x,yy,t-h,3.4,34,('d9603a','a84e36','f0b48c')); dust(c,x,yy,t-h,170,16,'f0b08c')
    s.prop(br,'mid'); y.do(h-.05,dur=.08,R=(5,-9,27,'fist',0)); y.do(h+.10,dur=.3,emo='shock',look=(-.3,-.7)); y.do(h+.7,dur=.35,emo='closed'); y.do(h+.75,dur=.3,R=(6,-30,18,'open',0)); y.do(h+1.1,dur=.3,emo='tired'); drips(s,[bpx(y,'wrR',(-3,-4,4)),bpx(y,'wrR',(3,-4,4))],h+.5,D,.10,r=.0045,col='d9603a'); s.sfx(h-.5,'seat_creak',0); s.sfx(h,'crack2',6); s.sfx(h,'crinkle4',0); s.sfx(h+.7,'breath',2); s.shake(h,9,.25)
@shot('F04','f04-0.12')
def _(s):   # the bag
    s.plate('corner_gut'); s.cx0=2.4; W0=s.T; D=s.dur; q=W0('f04:text')-.10; y=ty(s,(2.62,1.25,0),yaw=16,pack=0,emo='dry',look=(.2,-.8),sit=.36,sitting=1,seat=.36,fwd=-27,lean=16,fpit=-50); bg=lambda t:(2.98,.98,0); y.touch(-1,'L',(3.05,1.02,.46),.01,'grip'); y.touch(-1,'R',lambda t:(2.96+.11*math.sin(t*13),.86,.24+.06*math.sin(t*6.5)),.01,'flat'); y.wob(0,q,'lean',3,2.1)
    def b(c,t): x,yy,p=pk(s,*bg(t)); c.save(); c.translate(x,yy); c.rotate(2.2*math.sin(t*13)*(t<q)); c.scale(p/100*1.05,p/100*1.05); groundbag(c,1,1-.86*smooth(t/q)); c.restore()
    s.prop(b,'mid'); src=lambda t:pk(s,3.02,.85,.3); splashes(s,[(.15+.24*i,src,1.1,6,[0,180][i%2]-20,40) for i in range(6)],col='7a5240'); y.touch(q-.02,'R',lambda t:y.bone('chest',t,(-4,-10,30)),.32,'grip'); y.hold(q+.12,'R',phonep(1.05,True)); y.do(q+.1,dur=.3,look=(-.1,-.3),emo='gentle',lean=6); [s.sfx(.05+.24*i,'sigh_cloth',-4) for i in range(6)]; [s.sfx(q+.35+.13*i,'phone_typing',-8) for i in range(3)]; ap(s,0,2.85,1.1,.52,2.1); ap(s,.03,2.8,1.1,.60,2.3,dur=q); ap(s,q,2.66,1.1,.86,2.6,dur=.5)
@shot('F05','f05-0.16')
def _(s):   # the message: late, five, and pearls
    s.plate('corner_gut',blur=9,fg=False); W0=s.T; D=s.dur; L_=CL; p=W0('f05:running')-.05; q=W0('f05:extra')-.05; m=W0('f05:me')+.10
    s.prop(lambda c,t:c.drawRect(sk.Rect.MakeWH(PW,PH),fill('fff0d8',.25)),'back')
    def f(c,t):
        i=smooth((t+.10)/.3); c.save(); c.translate(960,590+(1-i)*500); c.rotate(-4+2*math.sin(t*1.4)); bighand(c,L_,30,560,17,-94,'open',side='R',sleeve='a9b0c4'); R(c,-250,-500,500,960,64,'2b2440',10); R(c,-222,-468,444,896,40,'cfe6ff',2); sc=sk.Path(); sc.addRoundRect(sk.Rect.MakeXYWH(-222,-468,444,896),40,40); c.save(); c.clipPath(sc,sk.ClipOp.kIntersect,True); [c.drawCircle(-222+90*(j%6),-440+110*(j//6)+(40 if j%2 else 0),20,fill('ffffff',.35)) for j in range(54)]; R(c,-222,-468,444,120,0,'4f9fe0',0); c.save(); c.translate(-140,-398); mayaface(c,t,46); c.restore(); [c.drawCircle(-40+j*34,-398,9,fill('ffffff',.55+.45*math.sin(t*7-j))) for j in range(3)]
        e=pop(t,p)
        if e>0:
            c.save(); c.translate(30,-190); c.scale(e,e); bb=sk.Path(); bb.addRoundRect(sk.Rect.MakeXYWH(-160,-120,320,240),52,52); tl=poly([(120,70),(190,140),(60,110)]); c.drawPath(tl,stroke(INK,9)); c.drawPath(bb,stroke(INK,9)); c.drawPath(tl,fill('7fdc9a')); c.drawPath(bb,fill('7fdc9a')); c.save(); c.translate(-62,6); c.rotate(5*math.sin(t*26)*math.exp(-2*(t-p))); stopw(6.4,lambda u:150*smooth((t-p-.2)/.8),0)(c); c.restore()
            [ (lambda e2:(c.save(),c.translate(66+[-26,26,0,-26,26][j],[-46,-46,-4,38,38][j]),c.scale(e2,e2),c.drawCircle(0,0,17,stroke(INK,8)),c.drawCircle(0,0,17,fill('ffffff')),c.restore()))(pop(t,W0('f05:five')-.1+.07*j,.2)) for j in range(5)]; c.restore()
        e=pop(t,q)
        if e>0:
            c.save(); c.translate(20,140); c.scale(e,e); bb=sk.Path(); bb.addRoundRect(sk.Rect.MakeXYWH(-170,-150,340,320),56,56); tl=poly([(130,120),(200,196),(70,160)]); c.drawPath(tl,stroke(INK,9)); c.drawPath(bb,stroke(INK,9)); c.drawPath(tl,fill('7fdc9a')); c.drawPath(bb,fill('7fdc9a')); c.save(); c.translate(-58,122); c.rotate(6*math.sin((t-q)*8)*math.exp(-1.2*(t-q))); boba(c,t,8.4); c.restore()
            for j in range(9): u=clamp((t-q-.25-.07*j)/.3); 
            for j in range(9):
                u=clamp((t-q-.25-.07*j)/.3)
                if u>0: X,Y=[(48,-60),(90,-68),(126,-44),(60,-18),(104,-8),(134,10),(54,34),(92,46),(126,62)][j]; Y-=120*(1-u)**2; c.drawCircle(X,Y,17,stroke(INK,6)); c.drawCircle(X,Y,17,fill('5a3428')); c.drawCircle(X-5,Y-6,4.6,fill('ffffff',.85))
            c.restore()
        c.restore()
        for j,yy in enumerate((40,118,196,272)): g_=limb([(300,yy+10),(262,yy),(204,yy+8)],[33,33,29]); c.drawPath(g_,stroke(INK,17)); c.drawPath(g_,fill('ffffff')); c.drawPath(spline([(292,yy+30),(262,yy+24),(214,yy+28)],False),stroke('d9dcf6',9))
        tb=6*abs(math.sin(t*13)) if t<q+.6 else 0; g_=limb([(-300,330),(-268,230),(-206,150+tb)],[44,40,33]); c.drawPath(g_,stroke(INK,17)); c.drawPath(g_,fill('ffffff')); c.restore()
    s.prop(f,'screen'); s.sfx(p,'message_send',-2); s.sfx(q,'message_send',0); [s.sfx(q+.25+.07*i,'pop',-12) for i in range(9)]; s.sfx(0,'phone_typing',-6); s.sfx(0,'whoosh_soft',-6); s.cam(0,.5,.45,1.08); s.cam(.05,.5,.45,1.2,dur=D)
