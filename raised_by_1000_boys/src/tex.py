import skia,random,math
S='./work/'
F='/home/user/Arman-Project-/.claude/skills/make-video/fonts/'
def font(n,s): return skia.Font(skia.Typeface.MakeFromFile(F+n),s)
def P(c,**k): return skia.Paint(Color=skia.Color(*[int(c[i:i+2],16) for i in(1,3,5)]),AntiAlias=True,**k)
def ct(c,t,x,y,f,p): c.drawString(t,x-f.measureText(t)/2,y,f,p)
def sign():
    s=skia.Surface(1100,600); c=s.getCanvas(); c.clear(skia.Color(201,141,86))
    for i in range(3): c.drawRect(skia.Rect.MakeXYWH(0,198*(i+1),1100,6),P('#7a4c2c'))
    ct(c,'NO GIRLS',550,185,font('PermanentMarker-Regular.ttf',180),P('#fff4e2')); ct(c,'ALLOWED',550,372,font('PermanentMarker-Regular.ttf',180),P('#fff4e2'))
    c.save(); c.rotate(-3,550,520); ct(c,'except her',550,535,font('CaveatBrush-Regular.ttf',170),P('#ffd25a')); c.restore()
    s.makeImageSnapshot().save(S+'bg/sign.png')
def cal():
    s=skia.Surface(800,1000); c=s.getCanvas(); c.clear(skia.Color(255,250,240)); c.drawRect(skia.Rect.MakeXYWH(0,0,800,250),P('#e8573d'))
    ct(c,'AUGUST',400,175,font('ArchivoBlack-Regular.ttf',140),P('#fff4e2')); f=font('ArchivoBlack-Regular.ttf',58)
    for i in range(31): ct(c,str(i+1),90+(i%7)*104,370+(i//7)*130,f,P('#33263a'))
    x=90+(30%7)*104; y=350+(30//7)*130
    for k in range(3): c.drawOval(skia.Rect.MakeLTRB(x-62-k*4,y-58+k*3,x+66-k*2,y+60+k*2),P('#e23b3b',Style=skia.Paint.kStroke_Style,StrokeWidth=9))
    s.makeImageSnapshot().save(S+'bg/calendar.png')
# sky panorama: 360deg wide x elevation -10..80.  4096x1024.   az 0 = +Y (centre)
def sky(kind):
    W,H=4096,1024; s=skia.Surface(W,H); c=s.getCanvas()
    G={'sunset':['#6d4fa0','#c86a9e','#ff9a76','#ffc974','#ffe0a0'],'night':['#0e1440','#1b2563','#2f3f8f','#4a5aa8','#6a72b8'],'morning':['#4fa8e4','#7cc6ee','#a8def2','#d6f0f2','#fff2d0'],'dusk':['#3a2f7a','#6f4a9a','#c4639a','#ff9a7a','#ffc07a']}[kind]
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0,0),skia.Point(0,H*.9)],[P(x).getColor() for x in G],[0,.45,.7,.86,1.0])))
    el=lambda deg: H*(1-(deg+10)/90)   # elevation->y
    az=lambda deg: W/2+deg/360*W
    r=random.Random(4)
    if kind in('night','dusk'):
        for i in range(2600 if kind=='night' else 400):
            x=r.random()*W; y=el(6+r.random()**.8*74); R=r.choice([.9,1,1.2,1.5,2,2.7]); c.drawCircle(x,y,R,P('#fff6d8',Alphaf=r.uniform(.5,1)))
        if kind=='night':
            x,y=az(-17),el(24); c.drawCircle(x,y,58,P('#fff1c8')); c.drawCircle(x-18,y-12,12,P('#ead9a8')); c.drawCircle(x+20,y+16,16,P('#ead9a8')); c.drawCircle(x+12,y-26,8,P('#ead9a8'))
    if kind in('sunset','dusk'):
        x,y=az(-24),el(5.5)
        for R,a in((330,.10),(220,.14),(140,.22)): c.drawCircle(x,y,R,P('#fff0b0',Alphaf=a))
        if kind=='sunset': c.drawCircle(x,y,66,P('#fff3c4'))
    def cloud(cx,cy,s,col,hl,puffs):
        for (dx,dy,R) in puffs: c.drawCircle(cx+dx*s,cy+dy*s,R*s,P(col))
        c.save(); pth=skia.Path(); 
        for (dx,dy,R) in puffs: pth.addCircle(cx+dx*s-R*s*.12,cy+dy*s-R*s*.2,R*s*.8)
        c.drawPath(pth,P(hl)); c.restore()
    cc={'sunset':('#e58aa0','#ffc0a0'),'night':('#34448f','#4456a6'),'morning':('#e4f3f6','#ffffff'),'dusk':('#a45a9a','#e08aa4')}[kind]
    # THE same cloud, shaped like a whale: easter egg
    whale=[(-78,8,26),(-50,-4,38),(-14,-10,44),(24,-4,38),(56,6,25),(78,4,17),(94,-6,13)]
    if kind in('sunset','dusk'): 
        x,y=az(11.5),el(13.2); z=.95
        for col,o in((cc[0],0),(cc[1],-5)):
            p=skia.Path(); p.moveTo(x+92*z,y-2*z+o); p.cubicTo(x+104*z,y-30*z+o,x+92*z,y-52*z+o,x+66*z,y-50*z+o); p.cubicTo(x+80*z,y-36*z+o,x+96*z,y-36*z+o,x+104*z,y-28*z+o); p.cubicTo(x+116*z,y-46*z+o,x+134*z,y-52*z+o,x+150*z,y-42*z+o); p.cubicTo(x+132*z,y-28*z+o,x+112*z,y-22*z+o,x+104*z,y+6*z+o); p.close(); c.drawPath(p,P(col))
        cloud(x,y,z,*cc,whale); c.drawCircle(x-72*z,y-4*z,3.6*z,P(cc[0]))
    for d,e,sz in((-55,20,1.1),(33,17,.8),(-95,27,1.4),(62,16,1.2),(110,24,1.5),(150,18,1.2),(-140,22,1.3)):
        cloud(az(d),el(e),sz,*cc,[(-60+i*24,r.uniform(-14,6),r.uniform(18,38)) for i in range(6)])
    s.makeImageSnapshot().save(S+f'bg/sky_{kind}.png')
if __name__=='__main__':
    sign(); cal(); [sky(k) for k in('sunset','night','morning','dusk')]
