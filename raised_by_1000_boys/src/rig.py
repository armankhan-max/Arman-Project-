import skia,math,random,zlib
OL='#2a1b3d'
def col(h,a=1.0):
    h=h.lstrip('#'); return skia.Color(int(h[0:2],16),int(h[2:4],16),int(h[4:6],16),int(255*a))
_pc={}
def F(h,a=1.0):
    k=(h,a)
    if k not in _pc: _pc[k]=skia.Paint(Color=col(h,a),AntiAlias=True)
    return _pc[k]
def K(h,w,a=1.0):
    k=(h,w,a,'s')
    if k not in _pc: _pc[k]=skia.Paint(Color=col(h,a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)
    return _pc[k]
OW=4.6
def path(pts,close=True):
    """pts: list of ('M',x,y)/( 'L',..)/('C',6)/('Q',4) or plain polyline"""
    p=skia.Path()
    for i,q in enumerate(pts):
        if not isinstance(q[0],str): (p.moveTo if i==0 else p.lineTo)(*q); continue
        {'M':p.moveTo,'L':p.lineTo,'C':p.cubicTo,'Q':p.quadTo}[q[0]](*q[1:])
    if close: p.close()
    return p
def smooth(pts,close=True):
    p=skia.Path(); n=len(pts)
    if close:
        m=lambda i:((pts[i%n][0]+pts[(i+1)%n][0])/2,(pts[i%n][1]+pts[(i+1)%n][1])/2)
        p.moveTo(*m(0))
        for i in range(1,n+1): p.quadTo(pts[i%n][0],pts[i%n][1],*m(i))
        p.close()
    else:
        p.moveTo(*pts[0])
        for i in range(1,n-1):
            e=((pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2) if i<n-2 else pts[n-1]; p.quadTo(*pts[i],*e)
    return p
def sh(c,p,fill,ol=OW,oc=OL):
    c.drawPath(p,F(fill)); 
    if ol: c.drawPath(p,K(oc,ol))
def oval(c,x,y,rx,ry,fill,ol=OW,oc=OL):
    r=skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry); c.drawOval(r,F(fill)); 
    if ol: c.drawOval(r,K(oc,ol))
def rr(c,x,y,w,h,r,fill,ol=OW):
    q=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r); c.drawRRect(q,F(fill)); 
    if ol: c.drawRRect(q,K(OL,ol))
def tube(c,p,w,fill):
    c.drawPath(p,K(OL,w+OW*1.9)); c.drawPath(p,K(fill,w))
def lerp(a,b,t): return a+(b-a)*t
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def back(t): t=max(0,min(1,t)); s=1.9; t-=1; return t*t*((s+1)*t+s)+1
def hsh(*a): return zlib.crc32(repr(a).encode())/2**32
# ---------- hands and props
def hand(c,kind,skin,flip=1,prop=None,t=0,glove=False,r=10):
    """drawn at origin, arm direction = +y (down). flip mirrors"""
    c.save(); c.scale(flip,1)
    if prop and prop in PB: PB[prop](c,t)
    if glove:
        sh(c,smooth([(-17,-6),(-24,8),(-20,26),(-4,33),(14,28),(20,12),(16,-6)]),'#a35a2c'); c.drawPath(smooth([(-13,3),(-13,18),(0,24),(10,18)],False),K('#7a3f1c',3)); c.drawPath(path([(8,2),(14,26)],False),K('#7a3f1c',3)); sh(c,smooth([(10,-4),(26,0),(27,14),(18,20),(10,10)]),'#b86a36')
    elif kind=='open':
        for a in(-.65,-.12,.42): 
            p=path([(0,4),(math.sin(a)*19,4+math.cos(a)*17)],False); c.drawPath(p,K(OL,8+OW*1.7))
        p=path([(2,2),(14,2)],False); c.drawPath(p,K(OL,7.5+OW*1.7)); oval(c,0,4,r,r,skin)
        for a in(-.65,-.12,.42): c.drawPath(path([(0,4),(math.sin(a)*19,4+math.cos(a)*17)],False),K(skin,8))
        c.drawPath(path([(2,2),(14,2)],False),K(skin,7.5))
    elif kind=='point':
        c.drawPath(path([(-1,6),(-1,27)],False),K(OL,8+OW*1.7)); oval(c,0,5,r+.5,r,skin); c.drawPath(path([(-1,6),(-1,27)],False),K(skin,8)); c.drawPath(path([(3,8),(8,8)],False),K(OL,2.4))
    elif kind=='thumb':
        c.drawPath(path([(6,2),(9,-13)],False),K(OL,8.5+OW*1.7)); oval(c,0,5,r+1,r,skin); c.drawPath(path([(6,2),(9,-13)],False),K(skin,8.5))
    else:
        oval(c,0,5,r+.5,r,skin); 
        c.drawPath(path([(-4,8),(-4,12)],False),K(OL,2.2)); c.drawPath(path([(1,9),(1,13)],False),K(OL,2.2))
    if prop and prop in PF: PF[prop](c,t)
    c.restore()
def p_stick(c,t=0,L=62):
    p=path([(2,30),(-1,5),(3,-22),(-2,-L)],False); q=path([(3,-22),(15,-36)],False)
    for x in(p,q): c.drawPath(x,K(OL,7+OW*1.7))
    for x in(p,q): c.drawPath(x,K('#9a6236',7))
    c.drawPath(path([(0,0),(2,-16)],False),K('#6e4222',2))
def p_cane(c,t=0):
    p=path([('M',0,64),('L',0,-6)],False); c.drawPath(p,K(OL,7+OW*1.7)); q=path([(1,24),(12,12)],False); c.drawPath(q,K(OL,6+OW*1.7)); c.drawPath(p,K('#9a6236',7)); c.drawPath(q,K('#9a6236',6))
def p_ball(c,t=0,y=16): oval(c,0,y,10,10,'#fff6e4',3.6); c.drawArc(skia.Rect.MakeXYWH(-17,y-9,18,18),-50,100,False,K('#e23b3b',2)); c.drawArc(skia.Rect.MakeXYWH(-1,y-9,18,18),130,100,False,K('#e23b3b',2))
def p_bulb(c,t=0,y=-14,on=False):
    if on: oval(c,0,y-6,34,34,'#fff0a8',0)
    sh(c,path([('M',-6,y+9),('C',-7,y+2,-15,y-1,-15,y-11),('C',-15,y-32,15,y-32,15,y-11),('C',15,y-1,7,y+2,6,y+9)]),'#fff3b8' if on else '#eaf4f6',3.8); rr(c,-6.5,y+8,13,11,2,'#a9adbd',3.4); c.drawPath(path([(-5,y+13),(5,y+13)],False),K(OL,2)); c.drawPath(path([(-4,y+4),(-5,y-7),(0,y-3),(5,y-7),(4,y+4)],False),K('#e0a03c',2)); c.drawPath(path([(-9,y-14),(-6,y-20)],False),K('#ffffff',3))
def p_spoon(c,t=0):
    c.drawPath(path([(0,22),(0,-22)],False),K(OL,4+OW*1.5)); oval(c,0,-28,7,9,'#c9ccd6',3.6); c.drawPath(path([(0,22),(0,-20)],False),K('#c9ccd6',4))
def p_fork(c,t=0):
    for x in(-5,0,5): c.drawPath(path([(x,-20),(x,-34)],False),K(OL,3+OW*1.4))
    c.drawPath(path([(0,22),(0,-20)],False),K(OL,4+OW*1.4)); c.drawPath(path([(-5,-20),(5,-20)],False),K(OL,3+OW*1.4))
    for x in(-5,0,5): c.drawPath(path([(x,-20),(x,-34)],False),K('#d9dbe4',3))
    c.drawPath(path([(-5,-20),(5,-20)],False),K('#d9dbe4',3)); c.drawPath(path([(0,22),(0,-20)],False),K('#d9dbe4',4))
def cbox(c,x,y,s,fill='#ef5a3c',wr=False):
    rr(c,x-18*s,y-27*s,36*s,54*s,2,fill if not wr else '#d9a468',4)
    if wr:
        for i in range(6): c.drawPath(smooth([(x-13*s,y-18*s+i*7*s),(x-6*s,y-20*s+i*7*s),(x+2*s,y-17*s+i*7*s),(x+(12-5*(i%3))*s,y-19*s+i*7*s)],False),K(OL,1.9))
    else: rr(c,x-14*s,y-22*s,28*s,10*s,2,'#fff6e4',0); oval(c,x,y+4*s,10*s,10*s,'#ffd25a',2.5); oval(c,x,y+4*s,4*s,4*s,fill,2)
def p_box(c,t=0): cbox(c,0,-12,1.0)
def p_note(c,t=0): cbox(c,2,-16,1.15,wr=True)
def p_bowl(c,t=0):
    c.drawPath(smooth([(-20,-6),(-10,-13),(4,-14),(20,-6)]),F('#e8b04a')); c.drawPath(smooth([(-20,-6),(-10,-13),(4,-14),(20,-6)]),K(OL,3)); sh(c,path([('M',-22,-6),('L',22,-6),('C',20,14,-20,14,-22,-6)]),'#37b0a6',3.8)
def p_book(c,t=0):
    c.save(); c.translate(0,-4); sh(c,path([(-28,-20),(0,-15),(28,-20),(28,18),(0,23),(-28,18)]),'#8a5a9e'); c.drawPath(path([(0,-15),(0,23)],False),K(OL,3)); oval(c,-14,-1,7,7,'#ffd25a',2.5); c.restore()
def p_pencil(c,t=0): c.drawPath(path([(0,16),(0,-18)],False),K(OL,5+OW*1.5)); c.drawPath(path([(0,16),(0,-14)],False),K('#ffd25a',5)); c.drawPath(path([(0,-15),(0,-18)],False),K('#f5d3b0',4))
def p_scoop(c,t=0): c.drawPath(path([(0,16),(0,-20)],False),K(OL,5+OW*1.5)); c.drawPath(path([(0,16),(0,-18)],False),K('#e8573d',5)); oval(c,0,-26,10,9,'#c9ccd6',3.6)
def p_bandaid(c,t=0): c.save(); c.rotate(70); rr(c,-18,-6,36,12,6,'#e8b98a',3.4); rr(c,-6,-6,12,12,1,'#d79c6a',0); c.restore()
def p_diagram(c,t=0):
    rr(c,-34,-44,68,50,2,'#dff0f7',4); oval(c,-10,-20,11,11,'#dff0f7',2.4,'#3a6ea8'); c.drawPath(smooth([(0,-28),(16,-36),(24,-20),(20,-6)],False),K('#3a6ea8',3)); c.drawPath(path([(6,-22),(18,-12)],False),K('#e23b3b',2.5)); c.drawPath(path([(-30,-38),(-22,-38)],False),K('#3a6ea8',2))
def p_gavel(c,t=0): c.drawPath(path([(0,18),(0,-20)],False),K(OL,5+OW*1.5)); c.drawPath(path([(0,18),(0,-20)],False),K('#8a5636',5)); rr(c,-15,-34,30,15,4,'#8a5636',3.8)
def p_helmet(c,t=0): c.save(); c.translate(0,-8); helm(c,'#4a90d9',.62); c.restore()
def p_plate(c,t=0): oval(c,0,-2,26,8,'#fffaf0',3.8); sh(c,smooth([(-17,-3),(-14,-15),(0,-19),(14,-15),(17,-3),(0,0)]),'#f0c860',3); oval(c,0,-17,7,5,'#d8452f',2.6)
PB={'stick':p_stick,'cane':p_cane,'spoon':p_spoon,'fork':p_fork,'pencil':p_pencil,'scoop':p_scoop,'gavel':p_gavel}
PF={'ball':p_ball,'bulb':p_bulb,'box':p_box,'note':p_note,'bowl':p_bowl,'book':p_book,'bandaid':p_bandaid,'diagram':p_diagram,'helmet':p_helmet,'plate':p_plate}
def helm(c,fill,s=1,stripe='#fff6e4',strap=True):
    c.save(); c.scale(s,s)
    if strap: c.drawPath(path([('M',-44,8),('C',-36,40,-18,50,0,50)],False),K(OL,4)); c.drawPath(path([('M',44,8),('C',36,40,18,50,0,50)],False),K(OL,4))
    p=path([('M',-54,2),('C',-56,-66,56,-66,54,2),('C',30,-8,-30,-8,-54,2)]); c.save(); c.drawPath(p,F(fill)); c.clipPath(p,True); c.drawRect(skia.Rect.MakeXYWH(-9,-60,18,70),F(stripe)); c.restore(); c.drawPath(p,K(OL,OW/ s if s<1 else OW)); c.restore()
# ---------- hair: (back(c,ch,yaw), front(c,ch,yaw))
def h_pony_b(c,ch,y,t):
    sw=math.sin(t*2.1)*3; h=ch['hair']; c.save(); c.translate(-y*26,-40)
    sh(c,smooth([(-6,2),(-10,-22),(8,-42),(36+sw,-44),(60+sw,-22),(66+sw*2,14),(56+sw*2,44),(48+sw*2,24),(40+sw,38),(36+sw,10),(20,-6)]),h); c.drawPath(smooth([(14,-22),(36+sw,-26),(50+sw,2)],False),K(ch['hair2'],4)); c.restore()
    oval(c,-y*4,-3,53,52,h)
def h_pony_f(c,ch,y,t):
    h=ch['hair']; k=y*9
    sh(c,path([('M',-52,6),('C',-58,-60,58,-60,52,6),('C',47,-6,44,-14,36,-22),('L',30+k,-8),('C',24+k,-18,18+k,-24,12+k,-27),('L',2+k,-10),('C',-4+k,-20,-8+k,-24,-14+k,-26),('L',-27+k,-9),('C',-32+k,-16,-36,-18,-40,-20),('C',-46,-12,-49,-4,-52,6)]),h)
    c.drawPath(smooth([(-30,-37),(-8,-47),(16,-46)],False),K(ch['hair2'],4)); c.drawPath(smooth([(-3,-55),(-8,-66),(-16,-68)],False),K(OL,4))
    c.save(); c.translate(-y*26+2,-44); c.rotate(22); rr(c,-10,-7,20,12,4,'#ffd25a',3.6); c.drawPath(path([(8,-6),(19,-16)],False),K(OL,6)); c.drawPath(path([(8,-6),(19,-16)],False),K('#ffd25a',3)); c.restore()
def h_short(c,ch,y,t):
    h=ch['hair']; k=y*8
    sh(c,path([('M',-51,2),('L',-57,-14),('L',-49,-22),('L',-52,-38),('L',-36,-40),('L',-32,-55),('L',-14,-51),('L',-2,-62),('L',12,-51),('L',30,-56),('L',34,-41),('L',50,-37),('L',48,-21),('L',56,-12),('L',50,3),('L',42,-12),('L',32+k,-24),('L',22+k,-14),('L',12+k,-27),('L',0+k,-13),('L',-10+k,-27),('L',-22+k,-14),('L',-32+k,-24),('L',-42,-10)]),h); c.drawPath(smooth([(-28,-38),(-6,-45),(18,-42)],False),K(ch['hair2'],4))
def h_bowl(c,ch,y,t):
    sh(c,path([('M',-52,4),('C',-58,-62,58,-62,52,4),('L',44,2),('L',42,-14),('C',14,-20,-14,-20,-42,-14),('L',-44,2)]),ch['hair']); c.drawPath(smooth([(-26,-38),(0,-46),(22,-41)],False),K(ch['hair2'],4))
def h_mop(c,ch,y,t):
    pts=[]
    for i in range(15):
        a=math.pi+ i*math.pi/14; r=57+(8 if i%2 else -2); pts.append((math.cos(a)*r,math.sin(a)*r*.98+4))
    k=y*8; sh(c,smooth(pts+[(44,2),(34+k,-8),(24+k,-20),(12+k,-6),(-2+k,-20),(-14+k,-5),(-26+k,-18),(-38+k,-4)]),ch['hair']); c.drawPath(smooth([(-28,-36),(-8,-44),(14,-44)],False),K(ch['hair2'],4))
def h_curl(c,ch,y,t):
    p=skia.Path()
    for i in range(11):
        a=math.pi*1.03+i*math.pi*.94/10; q=skia.Path(); q.addCircle(math.cos(a)*46,math.sin(a)*46-2,15); p=skia.Op(p,q,skia.PathOp.kUnion_PathOp)
    q=skia.Path(); q.addOval(skia.Rect.MakeLTRB(-46,-54,46,-18)); p=skia.Op(p,q,skia.PathOp.kUnion_PathOp); sh(c,p,ch['hair'])
    for x,yy in((-22,-42),(4,-48),(26,-38)): c.drawArc(skia.Rect.MakeXYWH(x-7,yy-6,14,12),180,150,False,K(ch['hair2'],3.4))
def h_cap(c,ch,y,t):
    h=ch['hair']; k=y*10
    sh(c,path([('M',-51,8),('L',-54,-12),('L',-34+k*.4,-18),('L',-42,2)]),h,3.6); sh(c,path([('M',51,8),('L',54,-12),('L',34+k*.4,-18),('L',42,2)]),h,3.6)
    for x in(-20,-4,12): sh(c,path([(x+k-9,-20),(x+k+9,-20),(x+k-3,-6)]),h,3.4)
    cc=ch.get('cap','#2f6db5'); sh(c,path([('M',-54,-14),('C',-56,-70,56,-70,54,-14),('C',30,-24,-30,-24,-54,-14)]),cc); c.drawPath(path([('M',0,-58),('L',k*.8,-22)],False),K(OL,2.6)); oval(c,0,-57,5,3.5,cc,3)
    b=y*30; sh(c,path([('M',-34+b*.6,-20),('C',-30+b,-36,30+b,-36,34+b*.6,-20),('C',30+b*1.3,-8,-30+b*1.3,-8,-34+b*.6,-20)]),ch.get('brim','#e8573d'))
def h_flat(c,ch,y,t):
    h=ch['hair']; k=y*8
    for s in(-1,1): sh(c,smooth([(s*48,-20),(s*56,-6),(s*53,10),(s*46,12),(s*42,-6)]),h,3.6)
    if not ch.get('old'):
        for x in(-24,-6,14): sh(c,path([(x+k-11,-24),(x+k+11,-24),(x+k-2,-8)]),h,3.4)
    cc=ch.get('cap','#8a6a4a'); sh(c,smooth([(-56,-16),(-62,-38),(-34,-64),(10,-66),(50,-54),(62,-30),(56,-14),(0,-22)]),cc); b=y*22; sh(c,smooth([(-42+b,-22),(-30+b,-32),(30+b,-32),(42+b,-22),(26+b*1.4,-11),(-26+b*1.4,-11)]),ch.get('brim','#6e5238')); oval(c,0,-64,5,3.4,cc,3)
def h_helm(c,ch,y,t):
    k=y*8
    for x in(-22,-2,18): sh(c,path([(x+k-11,-18),(x+k+11,-18),(x+k-2,-4)]),ch['hair'],3.4)
    c.save(); c.translate(0,-8); helm(c,ch.get('cap','#4a90d9'),1.04,ch.get('brim','#fff6e4')); c.restore()
def h_gog(c,ch,y,t):
    h_helm(c,ch,y,t); k=y*14
    rr(c,-34+k,-46,30,21,9,'#8fe0ef',4); rr(c,4+k,-46,30,21,9,'#8fe0ef',4); c.drawPath(path([(-4+k,-36),(4+k,-36)],False),K(OL,4)); c.drawPath(path([(-27+k,-33),(-20+k,-41)],False),K('#ffffff',3)); c.drawPath(path([(11+k,-33),(18+k,-41)],False),K('#ffffff',3))
def h_paper(c,ch,y,t):
    h=ch['hair']; 
    for s in(-1,1): sh(c,smooth([(s*48,-22),(s*55,-8),(s*52,8),(s*45,10),(s*42,-8)]),h,3.6)
    sh(c,path([('M',-46,-20),('L',-40,-54),('L',40,-54),('L',46,-20),('C',20,-28,-20,-28,-46,-20)]),'#fffaf0'); c.drawPath(path([(-44,-32),(0,-38),(44,-32)],False),K('#f58fb0',6)); c.drawPath(path([('M',-46,-20),('C',-20,-28,20,-28,46,-20)],False),K(OL,OW))
def h_mom_b(c,ch,y,t):
    oval(c,-y*8,-54,21,19,ch['hair']); c.drawArc(skia.Rect.MakeXYWH(-10-y*8,-64,20,18),200,160,False,K(ch['hair2'],3.4)); sh(c,smooth([(-54,-24),(-60,8),(-54,34),(-34,42),(34,42),(54,34),(60,8),(54,-24),(0,-56)]),ch['hair'])
def h_mom_f(c,ch,y,t):
    k=y*9; sh(c,path([('M',-52,12),('C',-60,-62,60,-62,52,12),('C',46,-4,36,-20,8+k,-30),('C',-4+k,-18,-30,-12,-40,-8),('C',-46,-2,-50,4,-52,12)]),ch['hair']); c.drawPath(smooth([(-26,-34),(-6,-44),(18,-44)],False),K(ch['hair2'],4))
def h_long_b(c,ch,y,t): sh(c,smooth([(-54,-20),(-62,20),(-60,64),(-40,72),(40,72),(60,64),(62,20),(54,-20),(0,-56)]),ch['hair'])
def h_bald(c,ch,y,t):
    for s in(-1,1): sh(c,smooth([(s*46,-22),(s*58,-14),(s*60,4),(s*52,14),(s*44,4)]),ch['hair'],3.8)
    c.drawPath(smooth([(-4,-50),(-2,-60),(8,-62)],False),K(OL,3.4))
def h_grey(c,ch,y,t):
    k=y*8; sh(c,path([('M',-51,6),('C',-60,-20,-52,-54,-20,-56),('C',10,-70,56,-52,52,6),('C',48,-8,44,-20,34+k,-28),('C',10+k,-22,-18+k,-22,-36,-30),('C',-44,-20,-48,-6,-51,6)]),ch['hair']); c.drawPath(smooth([(-22,-40),(0,-48),(22,-44)],False),K(ch['hair2'],4))
HB={'pony':h_pony_b,'mom':h_mom_b,'long':h_long_b}
HF={'pony':h_pony_f,'short':h_short,'bowl':h_bowl,'mop':h_mop,'curl':h_curl,'cap':h_cap,'flat':h_flat,'helm':h_helm,'gog':h_gog,'paper':h_paper,'mom':h_mom_f,'long':h_mom_f,'bald':h_bald,'grey':h_grey}
# ---------- expressions: open,pupil,browY,browAng,smile,mouth(idle open),width, extras
EX=dict(
 neutral=(1,1,0,0,.15,0,1),happy=(1.0,1.05,-3,-.05,.8,0,1.15),grin=(.95,1,-4,0,1,.55,1.3),laugh=(.12,1,-5,-.05,1,.85,1.25),smirk=(.75,1,-1,.12,.5,0,.9),flat=(.7,.95,1,0,0,0,.8),sleepy=(.42,.95,2,-.05,-.05,0,.75),
 sad=(.9,1.15,-2,-.38,-.7,0,.85),cry=(.8,1.2,-3,-.45,-.9,.15,1),sob=(.1,1,-2,-.45,-.9,.7,1.05),worry=(1.05,.95,-4,-.32,-.45,0,.75),scared=(1.25,.62,-7,-.3,-.5,.25,.9),shock=(1.32,.55,-10,-.05,0,.7,.55),awe=(1.25,1.25,-7,-.08,.35,.4,.7),
 angry=(.8,.85,4,.42,-.7,0,1),yell=(.9,.8,3,.45,-.5,1,1.25),determined=(.85,1,3,.3,-.1,0,.95),shy=(.8,1.05,-2,-.2,.35,0,.6),tender=(.72,1.2,-3,-.22,.5,0,.85),tearsmile=(.7,1.25,-3,-.35,.75,.12,1),confused=(1,.9,-2,.0,-.25,0,.6),calm=(.03,1,-1,-.05,.45,0,.8),wow=(1.3,1.15,-9,-.1,.7,.7,.95),grit=(.55,.8,3,.35,-.2,.35,1.25),dizzy=(.9,.45,-3,-.1,-.2,.25,.7))
def face(c,ch,y,ex,t,talk=0,look=(0,0),blink=0,tears=0,sweat=0,blush=0,wide=0):
    op,pu,by,ba,sm,mo,mw=ex; fx=y*20; skin=ch['skin']
    op=op*(1-blink)
    if ch.get('lid'): op=min(op,ch['lid']+max(0,op-1)*.8)
    sep=18.5*(1-abs(y)*.18); ew=12.2; eh=17.5; ey=4
    if ch.get('cheek',1) or blush:
        a=.22+.5*blush; 
        for s in(-1,1): 
            xx=fx*1.1+s*30*(1-.25*abs(y)); 
            if abs(xx)<42: c.drawOval(skia.Rect.MakeLTRB(xx-8,18,xx+8,27),F('#ff7a6a',a))
    for s in(-1,1):
        far=max(0,-s*y); w=ew*(1-.42*far); x=fx+s*sep; h=eh*max(op,.0)
        if op<.16:
            up=1 if sm>.3 else -1; q=path([('M',x-w,ey+ (3 if up>0 else -1)),('Q',x,ey-up*8+3,x+w,ey+(3 if up>0 else -1))],False); c.drawPath(q,K(OL,4.6))
            if ch.get('lash'): c.drawPath(path([(x+s*w,ey+(3 if up>0 else -1)),(x+s*(w+5),ey-2)],False),K(OL,3.6))
        else:
            r=skia.Rect.MakeLTRB(x-w,ey-eh,x+w,ey+eh); p=skia.Path()
            lidy=ey-eh+(2*eh)*max(0,1-op)*.62; loy=ey+eh-(2*eh)*max(0,1-op)*.18
            if op>1: r=skia.Rect.MakeLTRB(x-w*1.04,ey-eh*op,x+w*1.04,ey+eh*(1+(op-1)*.4)); lidy=r.top(); loy=r.bottom()
            p.addOval(r); c.save(); c.clipRect(skia.Rect.MakeLTRB(x-w-5,lidy,x+w+5,loy),skia.ClipOp.kIntersect,True); c.drawPath(p,F('#ffffff')); c.clipPath(p,True)
            px=x+look[0]*5.5+y*2.5; py=ey+1+look[1]*6; pw=8.6*pu*(1-.35*far); phh=12.6*pu
            c.drawOval(skia.Rect.MakeLTRB(px-pw,py-phh,px+pw,py+phh),F('#2a1b3d')); c.drawOval(skia.Rect.MakeLTRB(px-pw*.78,py+phh*.12,px+pw*.78,py+phh*.86),F(ch.get('iris','#6a4a8a')))
            c.drawCircle(px-pw*.28,py-phh*.42,3.7*min(1,pu+.15),F('#ffffff')); c.drawCircle(px+pw*.38,py+phh*.35,1.9*pu,F('#ffffff'))
            c.restore()
            a0=max(0,min(1,(lidy-(r.top()))/(2*eh))); c.save(); c.clipRect(skia.Rect.MakeLTRB(x-w-8,lidy-6,x+w+8,loy+6)); 
            c.drawPath(p,K(OL,2.6)); c.restore()
            hw=w*math.sqrt(max(0,1-((lidy-ey)/(eh*max(1,op)))**2)) if lidy>r.top()+.5 else 0
            if hw>2: c.drawPath(path([(x-hw,lidy),(x+hw,lidy)],False),K(OL,5))
            else: c.drawArc(r,205,130,False,K(OL,5))
            if ch.get('lash'):
                lx=x+s*(hw if hw>2 else w*.72); ly=lidy if hw>2 else ey-eh*op*.7
                for dx,dy in((7,-5),(8,1)): c.drawPath(path([(lx,ly+ (0 if dy<0 else 4)),(lx+s*dx,ly+dy+(0 if dy<0 else 3))],False),K(OL,3.4))
            if ch.get('bags'): c.drawPath(path([('M',x-w+2,ey+eh+4),('Q',x,ey+eh+10,x+w-2,ey+eh+4)],False),K('#a8786a',3))
            if tears: c.drawPath(path([('M',x-w+3,loy-2),('Q',x,loy+4,x+w-3,loy-2)],False),K('#8fd6f5',4))
    # nose
    if ch.get('nose'): c.drawPath(smooth([(fx*1.25-3,16),(fx*1.25+6+y*4,20),(fx*1.25-1,24)],False),K(OL,3.4))
    else: c.drawPath(path([(fx*1.3-1.5,17),(fx*1.3+1.5,17.8)],False),K(OL,3.2))
    # mouth
    my=31; mx=fx*1.08; o=max(mo*(.35 if talk>0.02 else 1),talk); w=11.5*mw*(1-.2*abs(y)); 
    if talk>.02: w*=.82+.3*wide
    cu=sm*5.5
    if o<.07:
        c.drawPath(path([('M',mx-w,my-cu*.75),('Q',mx,my+cu*1.35,mx+w,my-cu*.75)],False),K(OL,4))
    else:
        h=3+15*o; tl=(mx-w,my-cu*.6); tr=(mx+w,my-cu*.6)
        p=path([('M',)+tl,('Q',mx,my-cu*.25-(2 if sm<0 else 0)-abs(min(sm,0))*4,)+tr,('C',mx+w*.95,my+h*.95+(-cu*.2),mx-w*.95,my+h*.95+(-cu*.2),)+tl])
        c.drawPath(p,F('#5a1e34')); c.save(); c.clipPath(p,True); c.drawOval(skia.Rect.MakeLTRB(mx-w*.62,my+h*.38,mx+w*.62,my+h*1.25),F('#f0707a')); 
        if o>.22: c.drawRect(skia.Rect.MakeLTRB(mx-w,my-10,mx+w,my-cu*.3+min(4,h*.22)),F('#ffffff'))
        c.restore(); c.drawPath(p,K(OL,3.8))
    if ch.get('stache'): sh(c,smooth([(mx-20,my-1),(mx-14,my-9),(mx,my-8),(mx+14,my-9),(mx+20,my-1),(mx+8,my-1),(mx,my-3),(mx-8,my-1)]),ch['hair'],3.4)
    if ch.get('freck'):
        for s in(-1,1):
            for d in((0,0),(5,3),(-5,3)):
                xx=fx*1.1+s*27*(1-.2*abs(y))+d[0]
                if abs(xx)<42: c.drawCircle(xx,20+d[1],1.5,F('#b8643c'))
    if ch.get('band'): c.save(); c.translate(fx+28*(1-.3*max(0,y)),23); c.rotate(-24); rr(c,-10,-4,20,8,4,'#f2c79a',2.6); c.drawPath(path([(-3,-3),(-3,3)],False),K('#c98d5a',1.6)); c.drawPath(path([(3,-3),(3,3)],False),K('#c98d5a',1.6)); c.restore()
    if ch.get('glasses'):
        g=[]
        for s in(-1,1): x=fx+s*sep*1.05; rx=17*(1-.3*max(0,-s*y)); c.drawOval(skia.Rect.MakeLTRB(x-rx,ey-18,x+rx,ey+18),K(OL,4)); g.append((x-s*rx if s>0 else x+rx)); 
        c.drawPath(path([(g[0],ey),(g[1],ey)],False),K(OL,4)); c.drawPath(path([(fx-sep*1.05-17,ey-2),(-49,ey-6)],False),K(OL,3.4)); c.drawPath(path([(fx+sep*1.05+17*(1-.3*max(0,-y)),ey-2),(49,ey-6)],False),K(OL,3.4))
    if ch.get('scar'): c.drawPath(path([(fx+26,-14),(fx+34,2)],False),K('#b8503c',3)); 
    if tears>0.3:
        for s in(-1,1):
            x=fx+s*(sep+3); ph=(t*.8+ (0 if s<0 else .45))%1; yy=22+ph*30
            if abs(x)<44: sh(c,path([('M',x,yy-9),('C',x+7,yy,x+6,yy+7,x,yy+7),('C',x-6,yy+7,x-7,yy,x,yy-9)]),'#8fd6f5',2.4,'#3a8fc0')
    if sweat:
        x=fx+(40 if y<=0 else -40); yy=-22+((t*.5)%1)*10; sh(c,path([('M',x,yy-10),('C',x+8,yy,x+7,yy+8,x,yy+8),('C',x-7,yy+8,x-8,yy,x,yy-10)]),'#8fd6f5',2.6,'#3a8fc0')
def brows(c,ch,y,ex):
    op,pu,by,ba,sm,mo,mw=ex; fx=y*20; sep=18.5*(1-abs(y)*.18)
    for s in(-1,1):
        far=max(0,-s*y); x=fx+s*sep; yy=4-17.5*max(1,op)-8+by; L=12*(1-.3*far); d=ba*L
        c.drawPath(path([('M',x-s*L,yy+d),('Q',x,yy-3.5,x+s*L,yy-d)],False),K(ch.get('browc',OL),ch.get('brow',4.8)))
# ---------- poses (hand targets, relative to shoulder; x outward, y down) : (x,y,hand,rot)
AP=dict(rest=(5,63.5,'fist',0),hips=(4,40,'fist',0),up=(45,-44,'open',160),point=(56,-6,'point',-90),pointup=(48,-38,'point',-160),pointdown=(34,40,'point',-30),shrug=(40,14,'open',-110),out=(56,2,'open',-90),chest=(-22,24,'open',60),face=(-8,-12,'open',165),mouth=(-26,-6,'fist',150),hold=(-6,28,'fist',150),holdup=(46,-20,'fist',180),fwd=(-10,34,'open',20),behind=(-4,44,'fist',0),cheer=(46,-44,'fist',165),knee=(-2,46,'fist',10),thumb=(40,6,'thumb',0),give=(40,18,'fist',180),reach=(40,-50,'open',172),cross=(-30,28,'fist',70),head=(30,-46,'open',150),wide=(56,-26,'open',-120),eat=(-20,-2,'fist',170),lap=(-8,36,'fist',30),pray=(-19,18,'fist',160),cup=(17,-7,'open',165),hug=(-30,6,'open',90),cane=(22,34,'fist',0),stickup=(48,-14,'fist',168),down=(30,42,'open',-20))
def armv(a,t):
    """a: name | (x,y,hand,rot) | [(time,name),...]"""
    if isinstance(a,list):
        k=0
        for i,(tt,_) in enumerate(a):
            if t>=tt: k=i
        cur=armv(a[k][1],t)
        if k>0 and t-a[k][0]<.22:
            pr=armv(a[k-1][1],t); u=back((t-a[k][0])/.22); return (lerp(pr[0],cur[0],u),lerp(pr[1],cur[1],u),cur[2],lerp(pr[3],cur[3],min(1,u)))
        return cur
    if a=='wave': s=math.sin(t*11); return (47+s*9,-38,'open',165+s*18)
    if a=='flail': return (40+8*math.sin(t*19),-20+26*math.sin(t*15),'open',-120)
    if a=='pump': return (48,-20-24*abs(math.sin(t*7)),'fist',170)
    if a=='swing': return (6+22*math.sin(t*8),50,'fist',0)
    if a=='tremble': return (-19+math.sin(t*40)*1.2,18+math.sin(t*33),'fist',160)
    return AP[a] if isinstance(a,str) else a
def exv(e,t):
    if isinstance(e,list):
        k=0
        for i,(tt,_) in enumerate(e):
            if t>=tt: k=i
        cur=EX[e[k][1]]
        if k>0:
            u=min(1,(t-e[k][0])/.12)
            if u<1: pr=EX[e[k-1][1]]; return tuple(lerp(a,b,u) for a,b in zip(pr,cur))
        return cur
    return EX[e]
# ---------- body
def limb(c,ax,ay,hx,hy,l,w,fill,side,bend=1):
    d=math.hypot(hx-ax,hy-ay); L=2*l
    if d>L*.985: hx=ax+(hx-ax)*L*.985/d; hy=ay+(hy-ay)*L*.985/d; d=L*.985
    h=math.sqrt(max(0,l*l-d*d/4)); nx,ny=-(hy-ay)/max(d,1e-3),(hx-ax)/max(d,1e-3)
    s=side*bend; ex=(ax+hx)/2+nx*h*s; ey=(ay+hy)/2+ny*h*s
    p=skia.Path(); p.moveTo(ax,ay); p.quadTo(lerp((ax+hx)/2,ex,1.45),lerp((ay+hy)/2,ey,1.45),hx,hy); tube(c,p,w,fill)
    return hx,hy,math.degrees(math.atan2(hy-lerp((ay+hy)/2,ey,1.45),hx-lerp((ax+hx)/2,ex,1.45)))
def draw(c,ch,t,x,y,s,yaw=0,L='rest',R='rest',ex='neutral',look=(0,0),talk=0,wide=.5,lp=None,rp=None,leg='stand',lean=0,tilt=0,back_=False,tears=0,sweat=0,blush=0,act=None,seed=0,flip=False,tint=None,noleg=False,alpha=1,glove=None,sy=1):
    H=dict(leg=46,torso=58,bw=21,armw=17,legw=18,hr=48); H.update(ch.get('body',{}))
    ph=seed*1.7; br=math.sin(t*2.6+ph); 
    dy=0; rot=lean; sx=1
    if act=='jump': u=(t*1.6+ph*.2)%1; dy=-70*4*u*(1-u); 
    elif act=='hop': u=(t*2.6+ph*.3)%1; dy=-22*4*u*(1-u); sy=sy*(1+.05*math.sin(u*math.pi)-.02)
    elif act=='shake': x+=math.sin(t*50)*2.2*s
    elif act=='tremble': x+=math.sin(t*46)*1.0*s
    elif act=='sway': rot+=math.sin(t*1.8+ph)*4
    elif act=='bounce': dy=-6*abs(math.sin(t*8)); 
    elif act=='sneeze': 
        u=min(1,t/.8); rot+=-14*ease(u)
    elif act=='pant': sy=sy*(1+.03*math.sin(t*12))
    c.save(); c.translate(x,y); c.scale(s*(-1 if flip else 1),s)
    lay=tint or alpha<1
    if lay:
        pt=skia.Paint(Alphaf=alpha)
        if tint: pt.setColorFilter(skia.ColorFilters.Blend(col(tint),skia.BlendMode.kModulate))
        c.saveLayer(None,pt)
    lw=H['leg']; tor=H['torso']; bw=H['bw']; hr=H['hr']; hs=hr/48
    walk=leg in('walk','run'); f=(8 if leg=='walk' else 13); wp=t*f+ph
    if walk: dy-= (3 if leg=='walk' else 9)*abs(math.sin(wp)); rot+=(3 if leg=='walk' else 10)*(1 if yaw>=0 else -1)
    sit=leg=='sit'; hipy=-lw+dy+(lw*.45 if sit else 0)+(lw*.25 if leg=='crouch' else 0)
    c.scale(1/ max(.6,sy)**.5,sy); c.rotate(rot*.5)
    shy=hipy-tor+br*.7; hy0=shy-hr*.86+br*1.0
    pants=ch['pants']; shoe=ch['shoe']; top=ch['top']
    hz=yaw
    def head_xf(): c.translate(hz*4,hy0); c.rotate(tilt+rot*.3+math.sin(t*1.3+ph)*1.2+talk*math.sin(t*7+ph)*2.0); c.scale(hs,hs)
    # back hair
    if ch['hs'] in HB and not back_: c.save(); head_xf(); HB[ch['hs']](c,ch,yaw,t); c.restore()
    if ch.get('cape'): sw=math.sin(t*5)*5; sh(c,smooth([(-bw,shy+4),(bw,shy+4),(bw+16+sw,hipy+14),(sw,hipy+22),(-bw-16+sw,hipy+14)]),ch['cape'])
    # legs
    if not noleg:
        for sd in(-1,1):
            hx0=sd*bw*.5; fx0=sd*bw*.58; fy=-5
            if walk: a=math.sin(wp+(0 if sd<0 else math.pi)); fx0=hx0*.5+a*(17 if leg=='walk' else 26)*(1 if yaw>=0 else -1); fy=-5-max(0,math.cos(wp+(0 if sd<0 else math.pi)))*(9 if leg=='walk' else 20)
            elif leg=='jump': fx0=sd*bw*.9; fy=dy-12
            elif leg=='wide': fx0=sd*bw*1.1
            elif leg=='tip': fy=-9
            elif leg=='climb': a=math.sin(t*6+(0 if sd<0 else math.pi)); fx0=sd*16; fy=-14-14*a
            elif leg=='dangle': fx0=sd*bw*.6+math.sin(t*4+sd)*5; fy=-3
            if sit:
                kx=sd*bw*.95; p=skia.Path(); p.moveTo(hx0,hipy); p.quadTo(kx*1.15,hipy-3,kx,hipy+lw*.52-5); 
                if not ch.get('skirt'): tube(c,p,H['legw'],pants)
                fx0,fy=kx,hipy+lw*.52+2
            else:
                kb=(hx0+fx0)/2+(6 if walk else sd*2)*(1 if yaw>=0 else -1); p=skia.Path(); p.moveTo(hx0,hipy-2); p.quadTo(kb,(hipy+fy)/2,fx0,fy-7); tube(c,p,H['legw'],pants)
                if ch.get('shorts'): 
                    p2=skia.Path(); p2.moveTo((hx0*.4+fx0*.6),lerp(hipy,fy,.62)); p2.lineTo(fx0,fy-6); tube(c,p2,H['legw']-5,ch['skin'] if not ch.get('sock') else ch['sock'])
            fw=yaw*9; sh(c,smooth([(fx0-11+fw*.2,fy-7),(fx0+11+fw*.2,fy-7),(fx0+14+fw,fy+1),(fx0+13+fw,fy+6),(fx0-13+fw*.8,fy+6),(fx0-14+fw*.6,fy+1)]),shoe if not(ch.get('shoe2') and sd>0) else ch['shoe2'],4)
    # torso
    th=shy; skirt=ch.get('skirt')
    if skirt: body=path([('M',-bw*.8,th),('C',-bw*1.1,th+tor*.5,-bw*1.2,hipy-6,-bw*1.75,hipy+lw*.42),('L',bw*1.75,hipy+lw*.42),('C',bw*1.2,hipy-6,bw*1.1,th+tor*.5,bw*.8,th)])
    else:
        lo=hipy+(5 if not ch.get('robe') else lw*.7); bl=bw*(1.06 if not ch.get('belly') else 1.3)
        body=path([('M',-bw*.82,th),('C',-bw*1.05,th+tor*.3,-bl,th+tor*.6,-bl,lo),('L',bl,lo),('C',bl,th+tor*.6,bw*1.05,th+tor*.3,bw*.82,th)])
    c.drawPath(body,F(top)); c.save(); c.clipPath(body,True)
    kx=yaw*7
    st=ch.get('style')
    if back_: pass
    elif st=='jacket':
        c.drawPath(path([(-7+kx,th-4),(7+kx,th-4),(8+kx,hipy+8),(-8+kx,hipy+8)]),F(ch['shirt'])); 
        for d in(-7.5,7.5): c.drawPath(path([(d+kx,th-4),(d*1.08+kx,hipy+8)],False),K(OL,3))
        for sd in(-1,1): rr(c,sd*(bw*.68)-6+kx*.5,hipy-22,12,12,2,top,2.8)
    elif st=='raglan': c.drawPath(path([(-30,th+tor*.0),(30,th),(30,th+3),(-30,th+3)]),F(ch['shirt'])); f=skia.Font(TF,30); c.drawString('1',-9+kx,th+tor*.66,f,F(ch['shirt']))
    elif st=='susp':
        for sd in(-1,1): c.drawPath(path([(sd*11+kx,th-4),(sd*12+kx,hipy+8)],False),K(OL,8)); c.drawPath(path([(sd*11+kx,th-4),(sd*12+kx,hipy+8)],False),K(ch['shirt'],4.6))
        c.drawRect(skia.Rect.MakeLTRB(-40,hipy-6,40,hipy+12),F(pants)); c.drawPath(path([(-40,hipy-6),(40,hipy-6)],False),K(OL,3.4))
    elif st=='hoodie': c.drawPath(path([('M',-13+kx,hipy-6),('L',-9+kx,hipy-22),('L',9+kx,hipy-22),('L',13+kx,hipy-6)]),K(OL,3)); c.drawPath(path([(-5+kx,th),(-6+kx,th+17)],False),K(ch['shirt'],3)); c.drawPath(path([(5+kx,th),(6+kx,th+15)],False),K(ch['shirt'],3))
    elif st=='stripe':
        for i in range(8): c.drawRect(skia.Rect.MakeLTRB(-50,th+8+i*14,50,th+14+i*14),F(ch['shirt']))
    elif st=='vest': c.drawPath(path([(-10+kx,th-4),(10+kx,th-4),(kx,th+22)]),F(ch['shirt'])); c.drawPath(path([(-10+kx,th-4),(kx,th+22),(10+kx,th-4)],False),K(OL,3)); sh(c,path([(-8+kx,th+2),(-8+kx,th+11),(8+kx,th+2),(8+kx,th+11)]),'#e8573d',2.6)
    elif st=='bolt': sh(c,path([(5+kx,th+8),(-9+kx,th+30),(0+kx,th+30),(-5+kx,th+48),(10+kx,th+25),(1+kx,th+25)]),ch['shirt'],2.6)
    elif st=='apron': c.drawPath(path([(-13+kx,th+12),(13+kx,th+12),(18+kx,hipy+60),(-18+kx,hipy+60)]),F(ch['shirt'])); c.drawPath(path([(-13+kx,th+12),(13+kx,th+12),(18+kx,hipy+60),(-18+kx,hipy+60)]),K(OL,3))
    elif st=='cardi':
        c.drawPath(path([(-9+kx,th-4),(9+kx,th-4),(15+kx,hipy+60),(-15+kx,hipy+60)]),F(ch['shirt'])); 
        for d in(-1,1): c.drawPath(path([(d*9+kx,th-4),(d*15+kx,hipy+60)],False),K(OL,3))
    elif st=='suit':
        c.drawPath(path([(-11+kx,th-4),(11+kx,th-4),(kx,th+34)]),F('#fffaf0')); c.drawPath(path([(-11+kx,th-4),(kx,th+34),(11+kx,th-4)],False),K(OL,3)); c.drawPath(path([(kx,th+34),(kx,hipy+40)],False),K(OL,3)); sh(c,path([(-3+kx,th+2),(3+kx,th+2),(4+kx,th+22),(kx,th+28),(-4+kx,th+22)]),ch['shirt'],2.4)
    elif st=='robe': c.drawPath(path([(-8+kx,th-4),(8+kx,th-4),(kx,th+16)]),F('#fffaf0')); c.drawPath(path([(kx,th+16),(kx,hipy+60)],False),K('#5a4a70',3))
    c.restore(); c.drawPath(body,K(OL,OW))
    # neck shadow is skipped (flat)
    def arms(which):
        for sd,a,pr in((-1,L,lp),(1,R,rp)):
            tx,ty,hk,ro=armv(a,t); front=(ty<8 and tx<10)   # hands over the face are drawn after the head
            if which!=('front' if front else 'mid'): continue
            sxx=sd*bw*.88; syy=th+9; l=(tor*.52+3)
            tx*=l/33; ty*=l/33
            b=1 if ty>-20 or tx<0 else -1
            cast=ch.get('cast') and sd<0; gl=ch.get('glove') and sd<0 if glove is None else (glove and sd<0)
            aw=H['armw']; fill=top if not ch.get('sleeve') else ch['sleeve']
            ex_,ey_,an=limb(c,sxx,syy,sxx+sd*tx,syy+ty,l,aw,fill if not cast else '#fffaf0',-sd if b>0 else sd,1)
            if ch.get('tee') and not cast:   # bare forearm
                a2=math.radians(an); 
                p=path([(ex_-math.cos(a2)*l*.62,ey_-math.sin(a2)*l*.62),(ex_,ey_)],False); tube(c,p,aw-5,ch['skin'])
            if cast:
                a2=math.radians(an); 
                for q,cc in((.35,'#e23b3b'),(.62,'#3a8fc0')): qx=ex_-math.cos(a2)*l*q; qy=ey_-math.sin(a2)*l*q; c.drawPath(path([(qx-4,qy-3),(qx+4,qy+3)],False),K(cc,2.6)); c.drawPath(path([(qx-4,qy+3),(qx+4,qy-3)],False),K(cc,2.6))
            c.save(); c.translate(ex_,ey_); c.rotate(sd*(-ro) if ro else sd*0); hand(c,hk if not pr else 'fist',ch['skin'],sd,pr,t,glove=gl,r=10 if not ch.get('big') else 13); c.restore()
    arms('mid')
    # head
    c.save(); head_xf()
    ears=ch.get('ear',0)
    if ears or not ch.get('lash'):
        for sd in(-1,1): 
            ew=7+ears; ex2=sd*(47+ears*.45)-yaw*7; oval(c,ex2,6,ew*(1-.35*max(0,sd*yaw)),9+ears,ch['skin']); 
            if ears: c.drawArc(skia.Rect.MakeLTRB(ex2-ew*.45,0,ex2+ew*.45,12+ears*.5),90 if sd>0 else -90,180 if sd<0 else -180,False,K(OL,2.6))
    if back_:
        oval(c,0,0,48,48,ch['hair']); hh=ch['hs']
        if hh in('cap','flat','helm','gog','paper'): 
            oval(c,0,0,48,48,ch['hair']); sh(c,path([('M',-54,-4),('C',-56,-70,56,-70,54,-4),('C',30,6,-30,6,-54,-4)]),ch.get('cap','#fffaf0') if hh!='paper' else '#fffaf0')
        elif hh=='bald': oval(c,0,0,48,48,ch['skin']); h_bald(c,ch,0,t)
        elif hh=='pony':
            oval(c,0,-3,53,52,ch['hair']); c.save(); c.translate(0,-10); h_ponytail_back(c,ch,t); c.restore()
        else: oval(c,0,-3,53,53,ch['hair']); c.drawPath(smooth([(-24,-32),(-4,-42),(20,-38)],False),K(ch['hair2'],4))
    else:
        oval(c,0,0,48,48,ch['skin'])
        blk=0
        T=t+seed*3.1; k=int(T/2.7); b0=k*2.7+hsh(k,seed)*1.9; d=T-b0
        if 0<=d<.16: blk=1-abs(d-.08)/.08
        face(c,ch,yaw,exv(ex,t),t,talk,look,blk,tears,sweat,blush,wide)
        hat=ch['hs'] in('cap','flat','helm','gog','paper')
        if hat: brows(c,ch,yaw,exv(ex,t)); c.translate(0,-7)
        HF[ch['hs']](c,ch,yaw,t)
        if hat: c.translate(0,7)
        else: brows(c,ch,yaw,exv(ex,t))
        if ch.get('beard'): 
            fx=yaw*20; sh(c,smooth([(-46,14),(-40,42),(-18,60),(10,62),(38,46),(46,14),(34,24),(20+fx*.4,46),(0+fx*.6,44),(-20+fx*.4,46),(-34,24)]),ch['hair'],3.8)
    c.restore()
    arms('front')
    if lay: c.restore()
    c.restore()
def h_ponytail_back(c,ch,t):
    sw=math.sin(t*2.1)*3; sh(c,smooth([(-14,-36),(14,-36),(26+sw,0),(20+sw*2,44),(6+sw*2,66),(-4+sw,44),(-16+sw*2,56),(-24+sw,6)]),ch['hair']); c.drawPath(smooth([(0,-20),(4+sw,8),(2+sw,34)],False),K(ch['hair2'],4)); rr(c,-13,-42,26,13,5,'#ffd25a',3.6)
TF=skia.Typeface.MakeFromFile('/home/user/Arman-Project-/.claude/skills/make-video/fonts/ArchivoBlack-Regular.ttf')
S1='#ffe2c6';S2='#f5c99d';S3='#c98a5c';S4='#8f5a3a';S5='#6b4028'
AD=dict(leg=66,torso=80,bw=25,armw=19,legw=20,hr=47)
CH=dict(
 bug=dict(skin=S1,hair='#8a3f2a',hair2='#b5613e',hs='pony',top='#f0852d',shirt='#fff4e2',pants='#4a78b8',shoe='#e8573d',shoe2='#37b0a6',style='jacket',lash=1,band=1,iris='#7a4a2a',cheek=1),
 cap=dict(skin=S1,hair='#8a3f2a',hair2='#b5613e',hs='cap',cap='#2f6db5',brim='#e8573d',top='#fff4e2',sleeve='#2f6db5',shirt='#2f6db5',pants='#5a4a70',shoe='#fff4e2',style='raglan',glove=1,iris='#7a4a2a',freck=1),
 stick=dict(skin=S1,hair='#e0b04a',hair2='#f3cf78',hs='flat',top='#f7ecd6',shirt='#a4573a',pants='#7a5a3c',shoe='#5a3a30',style='susp',shorts=1,ear=8,freck=1,tee=1,sleeve='#f7ecd6',iris='#3a6ea8'),
 cereal=dict(skin=S2,hair='#33263a',hair2='#5a4a6a',hs='mop',top='#7f5ab5',shirt='#fff4e2',pants='#4a4a5e',shoe='#e8b04a',style='hoodie',lid=.55,iris='#5a4a3a'),
 dex=dict(skin=S4,hair='#33202a',hair2='#5a3a3a',hs='gog',cap='#ffc93c',brim='#e8573d',top='#e23b3b',shirt='#ffd25a',pants='#3a5a8a',shoe='#fff4e2',style='bolt',cast=1,tee=1,cape='#37b0a6',iris='#6a4a2a'),
 tiny=dict(skin=S3,hair='#4a2f2a',hair2='#6e4a3e',hs='helm',cap='#4a90d9',top='#ffd25a',shirt='#e8573d',pants='#2f8f86',shoe='#e8573d',style='stripe',tee=1,shorts=1,body=dict(leg=26,torso=38,bw=19,armw=14,legw=15,hr=46),iris='#5a3a2a'),
 prof=dict(skin=S2,hair='#2f2a3a',hair2='#544e66',hs='bowl',top='#3f8a72',sleeve='#fffaf0',shirt='#fffaf0',pants='#6a5a4a',shoe='#5a3a30',style='vest',glasses=1),
 glen=dict(skin=S2,hair='#7a6a5a',hair2='#9a8a7a',hs='paper',top='#fffaf0',shirt='#f58fb0',pants='#fffaf0',shoe='#33263a',style='apron',bags=1,lid=.6,stache=1,nose=1,body=AD),
 mom=dict(skin=S1,hair='#8a3f2a',hair2='#b5613e',hs='mom',top='#e0a03c',shirt='#fff4e2',pants=S1,shoe='#7a3f5a',style='cardi',lash=1,skirt=1,iris='#7a4a2a',body=dict(leg=66,torso=74,bw=22,armw=16,legw=14,hr=47)),
 mom2=dict(skin=S1,hair='#e0b04a',hair2='#f3cf78',hs='mom',top='#7fb8d8',shirt='#fff4e2',pants=S1,shoe='#7a3f5a',style='apron',lash=1,skirt=1,body=dict(leg=66,torso=74,bw=22,armw=16,legw=14,hr=47)),
 mom3=dict(skin=S5,hair='#2a1b2d',hair2='#4a3a4a',hs='curl',top='#e23b5a',shirt='#ffd25a',pants=S5,shoe='#ffd25a',style='apron',lash=1,skirt=1,body=dict(leg=66,torso=74,bw=24,armw=17,legw=14,hr=47)),
 mom4=dict(skin=S2,hair='#a8a0a8',hair2='#cfc8cf',hs='long',top='#8a5a9e',shirt='#fff4e2',pants=S2,shoe='#33263a',style='cardi',lash=1,skirt=1,glasses=1,body=dict(leg=62,torso=74,bw=24,armw=17,legw=14,hr=47)),
 ostick=dict(skin=S1,hair='#efe9ea',hair2='#ffffff',hs='flat',old=1,top='#f7ecd6',shirt='#a4573a',pants='#7a5a3c',shoe='#5a3a30',style='susp',ear=11,stache=1,nose=1,browc='#b8adb5',brow=6,iris='#3a6ea8',body=dict(leg=56,torso=76,bw=25,armw=18,legw=19,hr=47)),
 odex=dict(skin=S4,hair='#d8d2d8',hair2='#ffffff',hs='gog',cap='#ffc93c',brim='#e8573d',top='#5a3a30',shirt='#ffd25a',pants='#3a5a8a',shoe='#fff4e2',style='bolt',stache=1,scar=1,cape='#37b0a6',body=AD),
 oprof=dict(skin=S2,hair='#d8d2d8',hair2='#ffffff',hs='grey',top='#2f6db5',shirt='#fffaf0',pants='#6a5a4a',shoe='#5a3a30',style='vest',glasses=1,nose=1,browc='#a89aa5',body=AD),
 otiny=dict(skin=S3,hair='#4a2f2a',hair2='#6e4a3e',hs='short',top='#3a4a6e',shirt='#ffd25a',pants='#3a4a6e',shoe='#33263a',style='suit',beard=1,nose=1,big=1,body=dict(leg=92,torso=128,bw=50,armw=30,legw=30,hr=52)),
 ocer=dict(skin=S2,hair='#a8a0a8',hair2='#cfc8cf',hs='mop',top='#7f5ab5',shirt='#ffd25a',pants='#5a3f85',shoe='#33263a',style='suit',lid=.55,nose=1,body=AD),
 judge=dict(skin=S5,hair='#efe9ea',hair2='#ffffff',hs='bald',top='#33263a',shirt='#fff',pants='#33263a',shoe='#33263a',style='robe',robe=1,glasses=1,nose=1,browc='#d8d2d8',body=AD),
 baby=dict(skin=S1,hair='#8a3f2a',hair2='#b5613e',hs='bald',top='#ffd25a',shirt='#fff',pants='#ffd25a',shoe='#ffd25a',lash=1,body=dict(leg=10,torso=26,bw=20,armw=14,legw=14,hr=40),iris='#7a4a2a'),
)
KH={k:(1.38 if 'body' not in v else {'tiny':1.08,'baby':.72,'otiny':2.3,'ostick':1.72}.get(k,1.8)) for k,v in CH.items()}
def rand_boy(i,old=False):
    r=random.Random(i*7919+(5 if old else 0)); sk=r.choice([S1,S2,S3,S4,S5,S1,S2]); 
    hc=r.choice([('#33263a','#5a4a6a'),('#6b3f2a','#8f5d42'),('#e0b04a','#f3cf78'),('#c8562f','#e68052'),('#4a2f2a','#6e4a3e')]) if not old else r.choice([('#d8d2d8','#ffffff'),('#a8a0a8','#cfc8cf'),('#6b5a5a','#8f7d7d'),('#efe9ea','#ffffff')])
    tc=r.choice(['#e8573d','#2f9d94','#ffc93c','#5a7fc0','#8a5a9e','#5b9e4a','#f58fb0','#fff4e2','#e0853c','#3a4a6e'])
    d=dict(skin=sk,hair=hc[0],hair2=hc[1],hs=r.choice(['short','mop','curl','bowl','cap','flat','short','mop','helm'] if not old else ['bald','grey','flat','cap','bald','grey','short']),top=tc,shirt=r.choice(['#fff4e2','#ffd25a','#e8573d','#2f6db5']),pants=r.choice(['#4a78b8','#7a5a3c','#3a4a6e','#6a5a4a','#5a4a70']),shoe=r.choice(['#fff4e2','#5a3a30','#e8573d','#33263a']),style=r.choice(['stripe','hoodie','jacket','susp','bolt','vest','stripe'] if not old else ['suit','susp','vest','jacket','suit','apron']),cap=r.choice(['#e8573d','#2f6db5','#5b9e4a','#33263a','#8a6a4a']),brim=r.choice(['#fff4e2','#ffd25a','#5a3a30']))
    if r.random()<.2: d['glasses']=1
    if not old and r.random()<.4: d['tee']=1
    if not old and r.random()<.35: d['shorts']=1
    if r.random()<.3: d['freck']=1
    if old:
        d['body']=dict(AD,bw=r.choice([24,27,31]),leg=r.uniform(56,72)); d['nose']=1; d['stache']=r.random()<.35; d['beard']=r.random()<.25; d['belly']=r.random()<.4; d['old']=1
    else: k=r.uniform(.82,1.06); d['body']=dict(leg=46*k,torso=58*k,bw=21*k**.5,armw=17*k**.3,legw=18*k**.3)
    return d
def height(ch):
    b=dict(leg=46,torso=58,hr=48); b.update(ch.get('body',{})); return b['leg']+b['torso']+b['hr']*1.86
