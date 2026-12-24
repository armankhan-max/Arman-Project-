"""image textures of 'Zero at sixty'"""
import skia, random, math
from tex_a import C,P,grad,blur,surf,save
K=skia.Paint
def pth(pts,close=True,cur=False):
    p=skia.Path(); p.moveTo(*pts[0])
    if cur:
        for a,b in zip(pts[1::2],pts[2::2]): p.quadTo(*a,*b)
    else: [p.lineTo(*q) for q in pts[1:]]
    if close: p.close()
    return p
def ln(c,p,col,w): c.drawPath(p,P(col,1,Style=K.kStroke_Style,StrokeWidth=w,StrokeCap=K.kRound_Cap,StrokeJoin=K.kRound_Join))
FT='/tmp/claude-0/s/074992182571/scratchpad/w/film/build/LuckiestGuy.ttf'
def tf(): return skia.Typeface.MakeFromFile(FT) if hasattr(skia.Typeface,'MakeFromFile') else skia.FontMgr.RefDefault().makeFromFile(FT)
def text(c,s,x,y,sz,col,rot=0): f=skia.Font(tf(),sz); c.save(); c.translate(x,y); c.rotate(rot); c.drawString(s,-f.measureText(s)/2,sz*.35,f,P(col)); c.restore()
def cloud(c,x,y,s,a=1.):
    for i,(dx,dy,r) in enumerate(((-70,8,34),(-30,-12,46),(24,-20,54),(72,6,36),(0,14,44))): c.drawCircle(x+dx*s,y+dy*s,r*s,P('#ffffff',a))
def palm(c,X,Y,s,k):
    c.save(); c.translate(X,Y); c.scale(s*k,s); t=skia.Path(); t.moveTo(0,0); t.quadTo(18,-150,70,-270); ln(c,t,'#8a5530',26); ln(c,t,'#b9784a',14)
    for i in range(8):
        u=-math.pi*1.02+i*math.pi*.31; a,b=math.cos(u),math.sin(u); p=skia.Path(); p.moveTo(70,-270); p.quadTo(70+a*110,-270+b*110-46,70+a*185,-270+b*90+58); p.quadTo(70+a*80,-270+b*60+14,70,-270); c.drawPath(p,P('#2f8f58' if i%2 else '#46b070'))
        q=skia.Path(); q.moveTo(70,-270); q.quadTo(70+a*105,-270+b*105-30,70+a*180,-270+b*88+54); ln(c,q,'#1f6a48',4)
    for x in (54,78): c.drawCircle(x,-258,13,P('#7a4424'))
    c.restore()
def mural():
    W,H=4096,1100; s,c=surf(W,H); grad(c,W,H,['#58b8e6','#bfe9ea','#f7ecc8','#f7ecc8'],[0,.52,.64,1]); r=random.Random(3)
    for x,y,k in((520,190,1.5),(1500,130,1.1),(2500,220,1.7),(3500,150,1.3)): cloud(c,x,y,k,.85)
    c.drawCircle(3180,230,120,P('#fff2b8',.6)); c.drawCircle(3180,230,92,P('#ffd95e'))
    c.drawRect(skia.Rect.MakeXYWH(0,640,W,190),P('#2f9fc4')); c.drawRect(skia.Rect.MakeXYWH(0,720,W,110),P('#46b8cc'))
    for j in range(5):
        for i in range(34):
            x=i*128+j*50+r.uniform(-20,20); p=skia.Path(); p.moveTo(x,664+j*34); p.quadTo(x+22,650+j*34,x+48,664+j*34); ln(c,p,'#dff6f4',6)
    p=skia.Path(); p.moveTo(0,H); p.lineTo(0,820)
    for i in range(33): p.quadTo(i*128+64,800+22*math.sin(i*1.7),i*128+128,822+10*math.sin(i*2.1))
    p.lineTo(W,H); c.drawPath(p,P('#f3d796')); 
    for i in range(900): c.drawCircle(r.uniform(0,W),r.uniform(850,H),r.uniform(1,4),P('#c9a45e',.5))
    # little boat
    c.drawPath(pth([(1080,640),(1230,640),(1200,680),(1106,680)]),P('#d9583a')); c.drawPath(pth([(1150,630),(1150,500),(1240,625)]),P('#fff8e6')); c.drawPath(pth([(1140,630),(1140,530),(1085,625)]),P('#ffe0a0'))
    palm(c,330,1010,2.0,1); palm(c,680,1000,1.35,-1); palm(c,3760,1020,2.1,-1); palm(c,2860,985,1.2,1)
    # parasol + towel
    c.save(); c.translate(1560,930); ln(c,pth([(0,90),(-14,-170)],False),'#7a4a2c',14); 
    for i in range(6):
        a0=math.pi+i*math.pi/6; q=skia.Path(); q.moveTo(-14,-170); q.arcTo(skia.Rect.MakeLTRB(-184,-260,156,-10),math.degrees(a0),30,False); q.close(); c.drawPath(q,P('#e8553c' if i%2 else '#fff6e2'))
    c.restore(); c.drawPath(pth([(1650,1010),(1960,1010),(2010,1060),(1630,1060)]),P('#3f8ad0')); c.drawPath(pth([(1720,1010),(1780,1010),(1772,1060),(1700,1060)]),P('#fff6e2'))
    # one very confident seagull
    c.save(); c.translate(2230,770); c.scale(1.55,1.55); O=[('#2a1458',12),(None,0)]
    for col,w in O:
        f=(lambda q,cc:ln(c,q,col,w) if col else c.drawPath(q,P(cc)))
        for x in(-14,22): ln(c,pth([(x,60),(x,104),(x+20,104)],False),'#2a1458' if col else '#f0942a',14 if col else 7)
        b=skia.Path(); b.moveTo(-150,20); b.quadTo(-60,-30,20,-36); b.quadTo(56,-60,58,-96); b.quadTo(66,-146,108,-140); b.quadTo(150,-132,146,-92); b.quadTo(138,20,60,52); b.quadTo(-20,84,-80,46); b.close(); f(b,'#ffffff')
        k=skia.Path(); k.moveTo(144,-108); k.lineTo(214,-94); k.lineTo(142,-78); k.close(); f(k,'#f0942a')
        g=skia.Path(); g.moveTo(-150,20); g.quadTo(-40,-24,44,-16); g.quadTo(20,44,-60,34); g.close(); f(g,'#9fb0cc')
    c.drawCircle(114,-104,8,P('#2a1458')); ln(c,pth([(88,-126),(132,-118)],False),'#2a1458',8); c.restore()
    # wooden sign
    c.save(); c.translate(2640,800); ln(c,pth([(0,60),(0,220)],False),'#8a5530',26)
    for w,cc in((14,'#5a3420'),(0,'#d9a05a')): c.drawRoundRect(skia.Rect.MakeLTRB(-210-w,-90-w,210+w,70+w),16,16,P(cc))
    text(c,'EXTRA RINSE',0,-8,72,'#b8342e',-2); c.restore()
    for i in range(1400): c.drawCircle(r.uniform(0,W),r.uniform(0,H),r.uniform(2,16),P('#fff8e0',.05)) # old paint
    for i in range(26):
        x,y=r.uniform(0,W),r.uniform(0,H); q=[(x,y)]; [q.append((q[-1][0]+r.uniform(-26,26),q[-1][1]+r.uniform(8,40))) for _ in range(6)]; ln(c,pth(q,False),'#6a5a50',1.6)
    save(s,'mural')
def forest():
    s,c=surf(2400,1000); grad(c,2400,1000,['#141a4a','#2c3578','#5a62a8']); r=random.Random(8)
    for i in range(160): c.drawCircle(r.uniform(0,2400),r.uniform(0,420),r.uniform(1,2.6),P('#dfe6ff',r.uniform(.3,.9)))
    for L,(col,y0,h) in enumerate((('#39448c',690,300),('#2a3474',760,400),('#1c2458',850,520))):
        x=-60
        while x<2460:
            w=r.uniform(60,110)*(1+L*.3); H=h*r.uniform(.6,1)
            for k in range(4): c.drawPath(pth([(x-w*(1-.2*k)/1.6,y0-H*.2*k),(x+w*(1-.2*k)/1.6,y0-H*.2*k),(x,y0-H*(.36+.2*k))]),P(col))
            x+=w*r.uniform(.6,1.1)
        c.drawRect(skia.Rect.MakeXYWH(-10,y0-6,2420,400),P(col))
    c.drawRect(skia.Rect.MakeXYWH(0,860,2400,200),P('#7f8cd0')); save(s,'forest_night')
def snowstreet():
    s,c=surf(2400,1000); grad(c,2400,1000,['#a9c6ea','#dfeaf6','#eef2fb']); r=random.Random(4); x=0
    while x<2400:
        w=r.uniform(170,300); h=r.uniform(330,620); col=r.choice(['#c98a6a','#b86f5c','#d8b48a','#8fa3bd','#a89ab8']); c.drawRect(skia.Rect.MakeXYWH(x,800-h,w,h),P(col)); c.drawRect(skia.Rect.MakeXYWH(x-6,786-h,w+12,22),P('#ffffff'))
        for a in range(int(w//60)):
            for b in range(int(h//100)): c.drawRect(skia.Rect.MakeXYWH(x+16+a*58,820-h+b*98,34,52),P(r.choice(['#ffe2a0','#7f9cc0','#8fb0d0'])))
        c.drawRect(skia.Rect.MakeXYWH(x+10,700,w-20,30),P(r.choice(['#d9583a','#3f8a84','#e0a83a']))); x+=w
    c.drawRect(skia.Rect.MakeXYWH(0,798,2400,220),P('#eef3fd')); save(s,'snowstreet')
    s,c=surf(2400,1000); grad(c,2400,1000,['#10143c','#2a3070','#4a4a92']); r=random.Random(4); x=0
    while x<2400:
        w=r.uniform(170,300); h=r.uniform(330,620); c.drawRect(skia.Rect.MakeXYWH(x,800-h,w,h),P(r.choice(['#232a60','#2c2f6c','#1f2554']))); c.drawRect(skia.Rect.MakeXYWH(x-6,786-h,w+12,20),P('#8f9ad8'))
        for a in range(int(w//60)):
            for b in range(int(h//100)):
                if r.random()<.45: c.drawRect(skia.Rect.MakeXYWH(x+16+a*58,820-h+b*98,34,52),P('#ffc868'))
        x+=w
    c.drawRect(skia.Rect.MakeXYWH(0,798,2400,220),P('#8f9ae0')); save(s,'snownight')
def paris():
    s,c=surf(1400,1000); grad(c,1400,1000,['#f28a6a','#ffd08a','#ffe9c0']); c.drawCircle(1040,330,110,P('#fff3c4'))
    for i in range(16): c.drawRect(skia.Rect.MakeXYWH(i*90,700-(i*37%90),84,300),P(['#8a6a9a','#a07aa8','#75608f'][i%3]))
    t=[(610,120),(640,120),(668,420),(720,640),(800,900),(712,900),(690,800),(560,800),(538,900),(450,900),(530,640),(582,420)]; c.drawPath(pth(t),P('#4a3a78'))
    a=skia.Path(); a.addArc(skia.Rect.MakeLTRB(556,760,694,960),180,180); c.drawPath(a,P('#ffd9a0')); 
    for y,w in((420,110),(640,216)): c.drawRect(skia.Rect.MakeXYWH(625-w/2,y,w,20),P('#3a2c60'))
    c.drawRect(skia.Rect.MakeXYWH(0,900,1400,100),P('#5f8a5a')); save(s,'paris')
def sea():
    s,c=surf(3000,1200); grad(c,3000,1200,['#3f9fe0','#8fd0ee','#ffe9cc'],[0,.6,1])
    for x,y,k in((420,420,1.6),(1200,300,1.2),(2100,470,2.0),(2700,260,1.1)): cloud(c,x,y,k,.95)
    save(s,'sky_beach'); s,c=surf(3000,1200); grad(c,3000,1200,['#4a4aa0','#e07a7a','#ffc27a','#ffe7ae'],[0,.5,.8,1]); 
    for x,y,k in((420,520,1.6),(1200,400,1.2),(2100,600,2.0)):
        for i in range(5): c.drawOval(skia.Rect.MakeXYWH(x+i*70-200,y+10*math.sin(i*2),240,34),P('#ffb48a',.7))
    save(s,'sky_beach_eve')
def bulbs():
    s,c=surf(600,600); grad(c,600,600,['#ffcf5a','#ffb23a']); c.drawCircle(300,250,130,P('#fff7d8')); c.drawRect(skia.Rect.MakeXYWH(245,360,110,90),P('#8f98b8')); [ln(c,pth([(300+math.cos(a)*170,250+math.sin(a)*170),(300+math.cos(a)*220,250+math.sin(a)*220)],False),'#fff7d8',16) for a in [i*math.pi/5+math.pi*.9 for i in range(8)]]; save(s,'bulb')
if __name__=='__main__': mural(); forest(); snowstreet(); paris(); sea(); bulbs(); print('tex ok')
