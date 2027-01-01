"""Props. Every function: f(canvas, ...) centred on (0,0); units = whatever scale the canvas has (cm when held in a hand)."""
from rig import *
GREEN={1:'8fbf8a',5:'c9b06a',10:'e0b25a',20:'7fb9a2',50:'d98a8a',100:'7fd0c4'}
def bill(c,val=1,w=15,bend=0.,a=0,glow=0,ink=1.1):
    """dollar bill, w wide, h=.44w. bend -1..1 curls it. Only numerals are printed on it."""
    h=w*.44; c.save(); c.rotate(a)
    if glow: c.drawOval(sk.Rect.MakeLTRB(-w*.8,-h*1.2,w*.8,h*1.2),fill('fff1a8',.5*glow,blur=w*.16))
    f=lambda u,v:(u*w/2,v*h/2+math.sin((u+1)*math.pi/2)*bend*h*.55)
    U=np.linspace(-1,1,11); P=poly([f(u,-1) for u in U]+[f(u,1) for u in U[::-1]]); col=GREEN.get(val,'8fbf8a')
    c.drawPath(P,stroke(INK,ink*2)); c.drawPath(P,fill(mix(col,'ffffff',.35)))
    I2=poly([f(u*.92,-.8) for u in U]+[f(u*.92,.8) for u in U[::-1]]); c.drawPath(I2,stroke(mix(col,INK,.4),w*.018))
    x,y=f(0,0); c.drawOval(sk.Rect.MakeLTRB(x-h*.36,y-h*.36,x+h*.36,y+h*.36),fill(mix(col,INK,.18))); c.drawOval(sk.Rect.MakeLTRB(x-h*.36,y-h*.36,x+h*.36,y+h*.36),stroke(mix(col,INK,.5),w*.014))
    c.drawCircle(x,y-h*.07,h*.13,fill(mix(col,'ffffff',.55))); c.drawPath(spline([(x-h*.22,y+h*.3),(x-h*.14,y+h*.1),(x,y+h*.06),(x+h*.14,y+h*.1),(x+h*.22,y+h*.3)],True),fill(mix(col,'ffffff',.55)))
    font=sk.Font(sk.FontMgr.RefDefault().matchFamilyStyle('DejaVu Sans',sk.FontStyle.Bold()),h*(.40 if val<100 else .32)); 
    for u,v in((-.70,-.38),(.70,.52)):
        x,y=f(u,v); t=str(val); c.drawString(t,x-font.measureText(t)/2,y+h*.12,font,fill(mix(col,INK,.62)))
    c.save(); c.clipPath(P,True); c.drawPath(poly([f(-1,.35),f(1,.75),f(1,1.2),f(-1,1.2)]),fill((.74,.66,.89,1),blend=sk.BlendMode.kMultiply)); c.restore(); c.restore()
def held_bill(val=1,w=17,a=-90,**k):
    def f(c,act,h,ang): c.save(); c.rotate(math.degrees(ang)+90 if False else 0); c.translate(0,-3); bill(c,val,w,bend=.15*math.sin(act.q['t']*3),a=a+90+(8 if h=='L' else -8),**k); c.restore()
    return f
def fan(vals=(1,1,5),w=17):
    def f(c,act,h,ang):
        n=len(vals)
        for i,v in enumerate(vals): c.save(); c.rotate((i-(n-1)/2)*22); c.translate(0,-9); c.rotate(90); bill(c,v,w); c.restore()
    return f
def stack(c,val=100,w=15,n=6,band=True):
    h=w*.44
    for i in range(n):
        c.save(); c.translate((i*37%5-2)*w*.01,-i*w*.045); c.drawRoundRect(sk.Rect.MakeXYWH(-w/2,-h/2,w,h),w*.02,w*.02,stroke(INK,1.6)); c.drawRoundRect(sk.Rect.MakeXYWH(-w/2,-h/2,w,h),w*.02,w*.02,fill('eaf5e6' if i%2 else 'cfe6cf')); c.restore()
    c.save(); c.translate(0,-n*w*.045); bill(c,val,w); 
    if band: c.drawRect(sk.Rect.MakeXYWH(-w*.09,-h/2,w*.18,h),fill('fbf1dc')); c.drawRect(sk.Rect.MakeXYWH(-w*.09,-h/2,w*.18,h),stroke(INK,1))
    c.restore()
class Falling:
    """bills obeying gravity + air drag + flutter, landing on a floor line. spawn: list of (t0,x,y,vx,vy,val). units px of the layer"""
    def __init__(s,spawns,floor,g=1500,w=70,seed=1,spread=40):
        r=random.Random(seed); s.b=[(t,x,y,vx,vy,v,r.uniform(0,6.28),r.uniform(2.2,4.2),floor+r.uniform(-spread,spread),r.uniform(-25,25)) for t,x,y,vx,vy,v in spawns]; s.g=g; s.w=w
    def draw(s,c,t):
        for (t0,x,y,vx,vy,v,ph,w,fl,ra) in sorted(s.b,key=lambda b:b[8]):
            u=t-t0
            if u<0: continue
            term=s.g*.17; k=s.g/term # linear drag: velocity → term
            py=lambda u:y+term*u+(vy-term)*(1-math.exp(-k*u))/k
            # landing time by bisection
            a,b=0,8
            for _ in range(22):
                m=(a+b)/2
                if py(m)<fl: a=m
                else: b=m
            tl=a; uu=min(u,tl); air=clamp((tl-u)/.25); X=x+vx*(1-math.exp(-2.2*uu))/2.2+math.sin(uu*w+ph)*s.w*.45*min(1,uu*2); Y=py(uu)
            rot=math.degrees(math.sin(uu*w+ph)*.6)*air+ra; sq=lerp(.45,abs(math.cos(uu*w*1.3+ph))*.75+.25,air)
            c.save(); c.translate(X,Y); c.rotate(rot); c.scale(1,sq); bill(c,v,s.w,bend=.5*math.sin(uu*w+ph)*air,ink=max(1.1,s.w*.018)); c.restore()
def rr(c,x,y,w,h,r,col,ol=1.4,out=INK):
    R=sk.Rect.MakeXYWH(x,y,w,h); 
    if ol: c.drawRoundRect(R,r,r,stroke(out,ol*2))
    c.drawRoundRect(R,r,r,fill(col))
def phone(c,act=None,h=None,ang=0,screen='9fd8ff',back_=False):
    rr(c,-5,-15,10,19,2,'2f2f4a'); 
    if back_: c.drawCircle(-2,-12,1.4,fill('6d7aa8'))
    else: rr(c,-4,-13.5,8,16,1,screen,0)
def cup(c,act=None,h=None,ang=0,col='f4ead8',marsh=2,steam=True):
    p=poly([(-5,-11),(5,-11),(4,3),(-4,3)]); c.drawPath(p,stroke(INK,2.8)); c.drawPath(p,fill(col)); c.drawPath(poly([(-4.6,-6),(4.6,-6),(4.2,-1),(-4.2,-1)]),fill('c9744a'))
    c.drawOval(sk.Rect.MakeLTRB(-5,-13,5,-9),fill('6b3a2a')); c.drawOval(sk.Rect.MakeLTRB(-5,-13,5,-9),stroke(INK,1.3))
    for i in range(marsh): rr(c,-3.6+i*2.2,-13.4-(i%2)*1.2,2.6,2.4,.8,'ffffff',.6)
    if steam and act is not None:
        t=act.q['t']
        for k in(-2,2): c.drawPath(spline([(k+math.sin(t*2+j*.9+k)*1.4,-15-j*3.4) for j in range(5)],False),stroke('ffffff',1.3,.45))
def cookie(c,act=None,h=None,ang=0,bite=0):
    p=sk.Path(); p.addCircle(0,-3,5.5); c.drawPath(p,stroke(INK,2.6)); c.drawPath(p,fill('d59a55'))
    for x,y in((-2,-5),(2,-4),(0,-1),(-3,-1.5),(3,-.5)): c.drawCircle(x,y,1,fill('5a2f22'))
def screwdriver(c,act=None,h=None,ang=0):
    c.save(); c.rotate(35); rr(c,-1.8,-4,3.6,10,1.6,'e8443a'); rr(c,-.7,6,1.4,10,.3,'cfd6e6',.8); c.restore()
def spoon(c,act=None,h=None,ang=0):
    c.save(); c.rotate(-40); rr(c,-.9,-14,1.8,16,.8,'dfe4ee',1); c.drawOval(sk.Rect.MakeLTRB(-3,-20,3,-12),stroke(INK,2.4)); c.drawOval(sk.Rect.MakeLTRB(-3,-20,3,-12),fill('dfe4ee')); c.restore()
def bowl(c,w=24,soup='e2893a',steam_t=None):
    c.drawPath(spline([(-w/2,-2),(-w*.36,w*.28),(0,w*.36),(w*.36,w*.28),(w/2,-2)],True,.16),stroke(INK,2.8)); c.drawPath(spline([(-w/2,-2),(-w*.36,w*.28),(0,w*.36),(w*.36,w*.28),(w/2,-2)],True,.16),fill('6fa8dc'))
    r=sk.Rect.MakeLTRB(-w/2,-w*.16,w/2,w*.12); c.drawOval(r,stroke(INK,2.8)); c.drawOval(r,fill('8fc0ea')); r=sk.Rect.MakeLTRB(-w*.41,-w*.11,w*.41,w*.08); c.drawOval(r,fill(soup)); 
    if steam_t is not None:
        for k in(-w*.2,0,w*.2): c.drawPath(spline([(k+math.sin(steam_t*1.8+j*.8+k)*w*.05,-w*.2-j*w*.16) for j in range(6)],False),stroke('ffffff',w*.05,.32))
def letter(c,w=20,open_=1):
    """folded letter, grey squiggles instead of writing"""
    h=w*1.3; rr(c,-w/2,-h/2,w,h,.4,'fdfbf4',1.2)
    c.drawPath(poly([(-w*.36,-h*.36),(-w*.12,-h*.36)],False),stroke('d6524a',w*.05)); r=random.Random(4)
    for i in range(9): y=-h*.22+i*h*.068; c.drawPath(spline([(-w*.36+j*w*.06,y+r.uniform(-.3,.3)*w*.02) for j in range(int(r.uniform(7,12)))],False),stroke('8f93ad',w*.018,.8))
    p=[(w*.03,-h*.29),(w*.03,-h*.37),(w*.12,-h*.40)]; c.save(); c.translate(w*.24,-h*.36); heart(c,w*.09,'d6524a'); c.restore()
def heart(c,s=10,col='e8443a',ol=0):
    p=sk.Path(); p.moveTo(0,s*.9); p.cubicTo(-s*1.6,-s*.2,-s*.8,-s*1.2,0,-s*.4); p.cubicTo(s*.8,-s*1.2,s*1.6,-s*.2,0,s*.9); p.close()
    if ol: c.drawPath(p,stroke(INK,ol*2))
    c.drawPath(p,fill(col))
def backpack(c,w=34,col='5b6fd0',money=0):
    h=w*1.15; rr(c,-w/2,-h,w,h,w*.28,col,1.6); 
    if money:
        for i in range(9): c.save(); c.translate((i-4)*w*.09,-h*1.0-(i*5%3)*w*.05); c.rotate((i-4)*11+80); bill(c,100 if i%2 else 20,w*.5); c.restore()
        rr(c,-w/2,-h*.86,w,h*.86,w*.18,col,1.6)
    rr(c,-w*.36,-h*.45,w*.72,h*.36,w*.08,mix(col,'ffffff',.14),1.2); c.drawPath(poly([(-w*.36,-h*.36),(w*.36,-h*.36)],False),stroke(INK,1.1))
def shoebox(c,w=34,money=1,lid=0):
    if money:
        for i in range(8): c.save(); c.translate((i-3.5)*w*.1,-w*.48-(i%3)*w*.03); c.rotate((i-3.5)*9+88); bill(c,[100,1,5,20][i%4],w*.42); c.restore()
    rr(c,-w/2,-w*.44,w,w*.44,1,'e07a4a',1.6); rr(c,-w/2-1,-w*.50,w+2,w*.12,1,'c9603a',1.4)
def wallet(c,act=None,h=None,ang=0): rr(c,-8,-7,16,10,1.6,'7a4a2c',1.4); c.drawPath(poly([(-7,-5),(7,-5)],False),stroke('b98050',.8))
def jacket_blanket(c,w=80,h=46,heavy=0.,t=0):
    """the mustard jacket spread like a blanket over someone; heavy 0..1 sags the pocket"""
    b=math.sin(t*1.6)*.8
    p=spline([(-w*.5,-h*.38-b),(-w*.2,-h*.52-b),(w*.2,-h*.52-b),(w*.5,-h*.38-b),(w*.56,h*.3),(w*.3,h*.46),(0,h*.42),(-w*.3,h*.47),(-w*.56,h*.3)],True)
    for sg in(-1,1):
        s_=limb([(sg*w*.44,-h*.25),(sg*w*.66,h*.02),(sg*w*.62,h*.34)],[h*.17,h*.15,h*.13]); c.drawPath(s_,stroke(INK,3.4)); c.drawPath(s_,fill('c97524')); cu=limb([(sg*w*.62,h*.34),(sg*w*.615,h*.39)],[h*.14,h*.14]); c.drawPath(cu,stroke(INK,3)); c.drawPath(cu,fill('fbf1dc'))
    c.drawPath(p,stroke(INK,3.4)); c.drawPath(p,fill('d9822b')); c.save(); c.clipPath(p,True)
    for i in range(-14,15): c.drawPath(poly([(i*w*.04,-h),(i*w*.045,h)],False),stroke(mix('d9822b',INK,.16),.7,.55))
    c.drawPath(poly([(0,-h*.5),(0,h*.5)],False),stroke(INK,1.4))
    for i in range(4): c.drawCircle(-2.6,-h*.26+i*h*.18,1.3,fill('7a4320'))
    c.drawPath(poly([(w*.1,h),(w*.62,-h),(w,-h),(w,h)]),fill((.74,.66,.89,1),blend=sk.BlendMode.kMultiply)); c.restore()
    col=limb([(-w*.26,-h*.5-b),(0,-h*.40-b),(w*.26,-h*.5-b)],[h*.1,h*.11,h*.1]); c.drawPath(col,stroke(INK,3)); c.drawPath(col,fill('fbf1dc'))
    k=1+.5*heavy; x,y=-w*.24,h*.10; pk=spline([(x-w*.11*k,y-h*.13),(x+w*.11*k,y-h*.13),(x+w*.12*k,y+h*.15+h*.12*heavy),(x,y+h*(.17+.16*heavy)),(x-w*.12*k,y+h*.15+h*.12*heavy)],True,.10); c.drawPath(pk,stroke(INK,2.8)); c.drawPath(pk,fill(mix('d9822b','ffffff',.12)))
    fl=poly([(x-w*.12*k,y-h*.15),(x+w*.12*k,y-h*.15),(x+w*.10*k,y-h*.02),(x-w*.10*k,y-h*.02)]); c.drawPath(fl,stroke(INK,2.2)); c.drawPath(fl,fill('c97524'))
def button(c,r=3): c.drawCircle(0,0,r,stroke(INK,2)); c.drawCircle(0,0,r,fill('7a4320')); [c.drawCircle(x*r*.3,y*r*.3,r*.13,fill(INK)) for x in(-1,1) for y in(-1,1)]
def sparkle(c,x,y,r,a=1,col='fff3b0'):
    p=sk.Path(); p.moveTo(x,y-r); p.quadTo(x,y,x+r,y); p.quadTo(x,y,x,y+r); p.quadTo(x,y,x-r,y); p.quadTo(x,y,x,y-r); c.drawPath(p,fill(col,a))
def burst(c,x,y,t,r=60,n=8,col='ffd95a'):
    """little crinkle pop lines; t = seconds since the event"""
    if t<0 or t>.45: return
    k=t/.45
    for i in range(n): a=i/n*6.283+.3; r0=r*(.45+.55*back(k,.5)); r1=r0+r*.35*(1-k); c.drawPath(poly([(x+math.cos(a)*r0,y+math.sin(a)*r0),(x+math.cos(a)*r1,y+math.sin(a)*r1)],False),stroke(col,r*.075*(1-k*.6),1-k*k))
def scooter(c,s=1,wheel=0):
    c.save(); c.scale(s,s)
    for x in(-45,45):
        c.drawCircle(x,-12,12,stroke(INK,3)); c.drawCircle(x,-12,12,fill('3a3552')); c.drawCircle(x,-12,6,fill('d7dcea'))
        for k in range(3): a=wheel+k*2.09; c.drawPath(poly([(x,-12),(x+math.cos(a)*9,-12+math.sin(a)*9)],False),stroke(INK,1))
    b=spline([(-62,-30),(-52,-48),(-20,-46),(-12,-22),(18,-22),(30,-60),(40,-62),(48,-26),(30,-12),(-30,-10)],True); c.drawPath(b,stroke(INK,3.6)); c.drawPath(b,fill('e8443a')); rr(c,-58,-56,42,9,4,'5a3420',1.6)
    c.drawPath(poly([(34,-62),(28,-92)],False),stroke(INK,6)); c.drawPath(poly([(34,-62),(28,-92)],False),stroke('d7dcea',3)); rr(c,16,-96,20,6,3,'3a3552',1.4); c.drawCircle(40,-76,6,stroke(INK,2.6)); c.drawCircle(40,-76,6,fill('fff3b0')); c.restore()
def icecream(c,act=None,h=None,ang=0,scoops=2):
    p=poly([(-3.6,-6),(3.6,-6),(0,6)]); c.drawPath(p,stroke(INK,2.6)); c.drawPath(p,fill('e0a35a'))
    for i,col in enumerate(('ff9db5','fff1c9','8a5a3c')[:scoops]): c.drawCircle(0,-9-i*6,4.8-i*.4,stroke(INK,2.4)); c.drawCircle(0,-9-i*6,4.8-i*.4,fill(col))
