"""paint the image textures used by lib_a sets (no text)"""
import os
import skia, random, math, numpy as np
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/build/la'
def C(h,a=1.): h=h.lstrip('#'); return skia.Color(*[int(h[i:i+2],16) for i in (0,2,4)], int(255*a))
def P(c,a=1.,**k): return skia.Paint(Color=C(c,a),AntiAlias=True,**k)
def grad(cv,w,h,cols,pos=None,y0=0,y1=None):
    cv.drawRect(skia.Rect.MakeWH(w,h),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,y0),(0,y1 or h)],[C(c) for c in cols],pos)))
def blur(s): return skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,s)
def surf(w,h): s=skia.Surface(w,h); return s,s.getCanvas()
def save(s,n): s.makeImageSnapshot().save(f'{W}/{n}.png',skia.kPNG)
def city(name,sky,layers,wins,lit,stars=0,moon=None,seed=3,glow=None):
    w,h=1400,1000; s,c=surf(w,h); r=random.Random(seed); grad(c,w,h,sky)
    for i in range(stars): c.drawCircle(r.random()*w,r.random()*h*.5,r.uniform(.8,2.2),P('#ffffff',r.uniform(.3,.9)))
    if moon: c.drawCircle(*moon,90,P('#fff3d0',.35,MaskFilter=blur(50))); c.drawCircle(*moon,42,P('#fff6de'))
    for li,(col,base,hmin,hmax,wmin,wmax) in enumerate(layers):
        x=-40
        while x<w:
            bw=r.uniform(wmin,wmax); bh=r.uniform(hmin,hmax); top=base-bh
            c.drawRect(skia.Rect.MakeXYWH(x,top,bw,h),P(col))
            if r.random()<.5: c.drawRect(skia.Rect.MakeXYWH(x+bw*.3,top-24,bw*.3,26),P(col))
            if r.random()<.3: c.drawLine(x+bw*.5,top-70,x+bw*.5,top,P(col,1,StrokeWidth=4)); 
            if li>0 or lit>.2:
                cw=16+6*li; ch=22+8*li; y=top+18
                while y<h:
                    xx=x+12
                    while xx<x+bw-cw:
                        if r.random()<lit: 
                            k=r.choice(wins); c.drawRect(skia.Rect.MakeXYWH(xx,y,cw*.6,ch*.6),P(k,r.uniform(.6,1)))
                        xx+=cw
                    y+=ch
            x+=bw+r.uniform(-6,14)
        if glow: c.drawRect(skia.Rect.MakeWH(w,h),P(glow,.07))
    img=s.makeImageSnapshot(); s2,c2=surf(w,h); c2.drawImage(img,0,0,skia.SamplingOptions(),skia.Paint(ImageFilter=skia.ImageFilters.Blur(2.2,2.2)))
    save(s2,name)
warm=['#ffd27a','#ffb84f','#ffe3a8','#9fd8ff','#ffcf6a']
city('city_night',['#0b1238','#1c2a66','#41488f','#7a5a92'],[('#26346f',900,250,480,90,180),('#1a2456',960,180,420,110,220),('#10173b',1010,120,330,150,280)],warm,.42,90,(1080,210))
city('city_dusk',['#2b2f78','#6a4a9a','#d8708a','#ffb070','#ffd08a'],[('#6a4c8c',900,200,420,90,180),('#49386f',960,150,360,110,220),('#2c2450',1010,100,260,150,280)],warm,.3,20)
city('city_day',['#6fc0ee','#a7dcf5','#e2f2ee'],[('#a9c6d6',900,200,420,90,180),('#8fa9bd',960,150,360,110,220),('#7488a0',1010,100,260,150,280)],['#dff1fa','#5f7690'],.5)
def morning():
    w,h=1400,1000; s,c=surf(w,h); grad(c,w,h,['#8fd0f2','#d8eef0','#fff0c8']); c.drawCircle(1050,330,260,P('#fff6c8',.8,MaskFilter=blur(90)))
    r=random.Random(4)
    for i in range(9): 
        x=r.random()*w; y=r.uniform(100,350)
        for k in range(5): c.drawOval(skia.Rect.MakeXYWH(x+k*40-80,y-r.random()*40,130,50),P('#ffffff',.8))
    for x,col in ((-60,'#d98a6a'),(300,'#e8c48a'),(680,'#b9705a'),(1050,'#e2b0a0')):
        c.drawRect(skia.Rect.MakeXYWH(x,560,370,600),P(col)); p=skia.Path(); p.moveTo(x-20,565); p.lineTo(x+185,430); p.lineTo(x+390,565); p.close(); c.drawPath(p,P('#7a4a4a'))
        for i in range(3):
            for j in range(3): c.drawRect(skia.Rect.MakeXYWH(x+45+i*105,620+j*130,60,80),P('#fff6e0')); c.drawRect(skia.Rect.MakeXYWH(x+51+i*105,626+j*130,48,68),P('#6f9ab8'))
    for i in range(40): c.drawCircle(r.random()*w,h-r.random()*150,r.uniform(40,90),P(r.choice(['#5d9a4a','#79b255','#4a8446'])))
    img=s.makeImageSnapshot(); s2,c2=surf(w,h); c2.drawImage(img,0,0,skia.SamplingOptions(),skia.Paint(ImageFilter=skia.ImageFilters.Blur(5,5))); save(s2,'morning')
morning()
def landscape(n,sky,hills,sun,seed):
    w,h=700,500; s,c=surf(w,h); grad(c,w,h,sky); c.drawCircle(*sun[0],sun[1],P(sun[2])); r=random.Random(seed)
    for i,col in enumerate(hills):
        p=skia.Path(); b=h*(.45+.13*i); p.moveTo(0,h); a=[r.uniform(0,6) for _ in range(3)]
        for x in range(0,w+20,20): p.lineTo(x,b+34*math.sin(x/110+a[0])+18*math.sin(x/47+a[1]))
        p.lineTo(w,h); p.close(); c.drawPath(p,P(col))
    save(s,n)
landscape('art_hills',['#ffb56b','#ffe0a8'],['#b56a6a','#7a5a7c','#3f5a6a','#24404a'],((480,190),55,'#fff1c4'),1)
landscape('art_sea',['#8fd0e0','#e8f4e0'],['#6fb0b8','#3f8a9a','#e8cf98','#c99a5a'],((180,130),45,'#fff6d8'),2)
landscape('art_night',['#1a2050','#4a4a90'],['#3a3a7a','#2a2a60','#1a1a44','#101030'],((520,120),40,'#fff3d0'),5)
landscape('art_meadow',['#a8dcea','#f6f2d0'],['#9cc088','#78a868','#5a8f58','#3f7248'],((150,120),46,'#ffe9a0'),8)
def photo(n,bg,figs,sepia=False):
    w,h=500,620; s,c=surf(w,h); grad(c,w,h,bg)
    for x,y,sc,skin,hair,cl in figs:
        c.save(); c.translate(x,y); c.scale(sc,sc)
        c.drawRoundRect(skia.Rect.MakeXYWH(-95,70,190,330),80,80,P(cl)); c.drawRoundRect(skia.Rect.MakeXYWH(-95,70,190,330),80,80,P('#2a1458',1,Style=skia.Paint.kStroke_Style,StrokeWidth=7))
        c.drawCircle(0,-8,88,P(hair)); c.drawCircle(0,10,78,P(skin)); c.drawCircle(0,10,78,P('#2a1458',1,Style=skia.Paint.kStroke_Style,StrokeWidth=7))
        p=skia.Path(); p.addArc(skia.Rect.MakeXYWH(-80,-90,160,150),180,180); p.close(); c.drawPath(p,P(hair)); c.drawPath(p,P('#2a1458',1,Style=skia.Paint.kStroke_Style,StrokeWidth=6))
        for e in (-27,27): c.drawOval(skia.Rect.MakeXYWH(e-6,8,12,20),P('#2a1458'))
        p=skia.Path(); p.addArc(skia.Rect.MakeXYWH(-26,25,52,36),20,140); c.drawPath(p,P('#2a1458',1,Style=skia.Paint.kStroke_Style,StrokeWidth=6,StrokeCap=skia.Paint.kRound_Cap)); c.restore()
    if sepia: c.drawRect(skia.Rect.MakeWH(w,h),P('#8a5a2a',.28))
    save(s,n)
photo('ph_two',['#9fd0c0','#e8dca8'],[(330,250,1.15,'#f4ead8','#e8e4dc','#a33b2c'),(170,400,.85,'#fbf3e4','#e2bd68','#3f7fa0')])
photo('ph_1971',['#d8c08a','#b98f5a'],[(170,280,1.05,'#f4e4c8','#4a2f22','#6a7f4a'),(335,300,1.0,'#f8ead2','#6a3420','#d99a3a')],True)
photo('ph_kid',['#f2b56a','#f6dca0'],[(250,320,1.3,'#fbf3e4','#e2bd68','#c9912a')])
def poster(n,kind):
    w,h=600,840; s,c=surf(w,h); r=random.Random(9)
    if kind=='planet':
        grad(c,w,h,['#1a1548','#4a2a7a','#c0508a'])
        for i in range(120): c.drawCircle(r.random()*w,r.random()*h,r.uniform(1,3.5),P('#ffffff',r.uniform(.4,1)))
        c.drawCircle(320,360,170,P('#f0a24a')); 
        for y,cc in ((300,'#e07a3a'),(360,'#ffd07a'),(420,'#d9603a')): 
            c.save(); pp=skia.Path(); pp.addCircle(320,360,170); c.clipPath(pp,doAntiAlias=True); c.drawRect(skia.Rect.MakeXYWH(100,y,460,26),P(cc)); c.restore()
        c.save(); c.translate(320,360); c.rotate(-20); c.drawOval(skia.Rect.MakeXYWH(-280,-50,560,100),P('#ffe3b0',1,Style=skia.Paint.kStroke_Style,StrokeWidth=16)); c.restore(); c.drawCircle(130,680,44,P('#6fd0d0'))
    if kind=='wave':
        grad(c,w,h,['#f6d28a','#f29a5a']); c.drawCircle(300,300,150,P('#d9452e'))
        for i in range(9):
            p=skia.Path(); y=430+i*50; p.moveTo(0,h); p.lineTo(0,y)
            for x in range(0,w+10,10): p.lineTo(x,y+22*math.sin(x/60+i*1.1))
            p.lineTo(w,h); p.close(); c.drawPath(p,P(['#f4ead0','#2f6f88'][i%2]))
    if kind=='guitar':
        grad(c,w,h,['#2f8a8a','#184a5a']); 
        for i in range(12):
            p=skia.Path(); p.moveTo(300,470); a=i*math.pi/6; p.lineTo(300+900*math.cos(a),470+900*math.sin(a)); p.lineTo(300+900*math.cos(a+.26),470+900*math.sin(a+.26)); p.close(); c.drawPath(p,P('#3fa8a0',.8))
        c.save(); c.translate(300,470); c.rotate(24); c.drawRect(skia.Rect.MakeXYWH(-17,-400,34,330),P('#3a1d10')); c.drawRect(skia.Rect.MakeXYWH(-28,-450,56,70),P('#e8b04a'))
        for x,y,q in ((0,120,125),(0,-10,92)): c.drawCircle(x,y,q,P('#d9452e'))
        c.drawCircle(0,20,36,P('#2a1010')); c.drawRect(skia.Rect.MakeXYWH(-40,130,80,20),P('#f4e4c0')); c.restore()
    if kind=='heart':
        grad(c,w,h,['#e6f0ee','#cfe2e2']); p=skia.Path(); p.moveTo(300,620); p.cubicTo(60,440,90,200,240,220); p.cubicTo(290,226,300,280,300,290); p.cubicTo(300,280,330,210,400,230); p.cubicTo(540,270,500,470,300,620); p.close(); c.drawPath(p,P('#d9665a')); c.drawPath(p,P('#7a2a30',1,Style=skia.Paint.kStroke_Style,StrokeWidth=9))
        for q in ([(300,290),(330,170),(420,130)],[(250,230),(240,130),(180,110)],[(300,300),(290,420),(330,540)],[(230,330),(200,400),(260,480)],[(400,320),(410,400),(360,450)]):
            p=skia.Path(); p.moveTo(*q[0]); p.quadTo(*q[1],*q[2]); c.drawPath(p,P('#5a7fb0',1,Style=skia.Paint.kStroke_Style,StrokeWidth=16,StrokeCap=skia.Paint.kRound_Cap))
    save(s,'po_'+n)
for k in ('planet','wave','guitar','heart'): poster(k,k)
# vending machine front: rows of snack packs behind glass
s,c=surf(700,1000); grad(c,700,1000,['#f4fbff','#d8ecff']); r=random.Random(5)
for j in range(6):
    y=40+j*160; c.drawRect(skia.Rect.MakeXYWH(0,y+118,700,14),P('#8a9ab0'))
    for i in range(6):
        x=24+i*112; col=r.choice(['#e0482e','#f2b02e','#3fa05a','#3a7fd0','#d85a9a','#f07a2a','#7a4ab0','#5cc0c0'])
        if j<4: 
            c.drawRoundRect(skia.Rect.MakeXYWH(x,y,88,118),12,12,P(col)); c.drawRect(skia.Rect.MakeXYWH(x,y+6,88,8),P('#ffffff',.35)); c.drawOval(skia.Rect.MakeXYWH(x+14,y+34,60,46),P('#fff3d0',.9)); c.drawCircle(x+44,y+58,13,P(r.choice(['#7a3a1a','#d9452e','#f2b02e'])))
        else:
            c.drawRoundRect(skia.Rect.MakeXYWH(x+18,y,52,118),16,16,P(col)); c.drawRect(skia.Rect.MakeXYWH(x+18,y+44,52,34),P('#ffffff',.8)); c.drawRect(skia.Rect.MakeXYWH(x+26,y+6,8,106),P('#ffffff',.4))
save(s,'vending')
# hospital monitor
s,c=surf(800,600); c.clear(C('#04121a'))
for i in range(0,800,50): c.drawLine(i,0,i,600,P('#0e3540',1,StrokeWidth=2))
for i in range(0,600,50): c.drawLine(0,i,800,i,P('#0e3540',1,StrokeWidth=2))
def line(f,col,wd=9):
    p=skia.Path(); p.moveTo(0,f(0)); [p.lineTo(x,f(x)) for x in range(0,801,3)]
    c.drawPath(p,P(col,.5,Style=skia.Paint.kStroke_Style,StrokeWidth=wd*2.4,MaskFilter=blur(10))); c.drawPath(p,P(col,1,Style=skia.Paint.kStroke_Style,StrokeWidth=wd))
def ecg(x):
    t=(x%200)/200; g=lambda m,s,a:a*math.exp(-((t-m)/s)**2)
    return 190-g(.25,.04,22)+g(.39,.012,25)-g(.43,.016,130)+g(.47,.014,45)-g(.66,.05,34)
line(ecg,'#6dffb0'); line(lambda x:370-32*math.sin(x/800*6.28*4)-10*math.sin(x/800*6.28*8),'#6fd4ff',7); line(lambda x:510-26*abs(math.sin(x/800*6.28*1.5)),'#ffd45e',7)
save(s,'monitor')
