"""Adult 2D ink puppets on a real skeleton (clavicles, ribcage, pelvis, two-bone limbs, five-finger hands with phalanges),
hard two-tone face/body light, blendable facial expressions. Units = cm, origin between the feet, y down, facing right; d=-1 mirrors."""
import skia as sk
from math import *
from ink import *
from props import prop
from cast import SPEC
from hair import hair_back,hair_front,hat
from sets import font
EX=13 # leg extension of the shared pose frame (hip at -86-EX)
# ------------------------------------------------------------------ faces: every mood is a set of muscles, so moods blend
_B=dict(bi=0,bo=0,bk=0,uo=.92,ll=0,lt=0,ir=1,mc=.6,mw=5.2,mo=0,mt=0,sk=0,pu=0,arc=0,wob=0,kink=0)
def _f(**k):return dict(_B,**k)
FACE={
'normal':_f(uo=.88,mc=.4),'happy':_f(bi=1.2,bo=1.5,ll=.22,mc=2.6,mw=6.4),'joy':_f(bi=3,bo=3.2,uo=.05,ll=.75,arc=1,mc=2.6,mw=8,mo=5.4,mt=1),'dry':_f(bi=-1.6,bo=-1,uo=.5,mc=-.2,mw=4.8),'smug':_f(bi=-1.8,bo=2.2,uo=.55,ll=.25,mc=1.6,mw=5.4,sk=1.6,kink=1.6),
'angry':_f(bi=-4.6,bo=1.6,bk=1.6,uo=.66,ll=.28,lt=-1.5,mc=-2.2,mw=5.4),'sad':_f(bi=3.6,bo=-1.8,bk=.6,uo=.68,lt=1.8,ir=1.04,mc=-2,mw=4.6),'cry':_f(bi=4.6,bo=-2.2,bk=1.2,uo=.6,ll=.35,lt=2,ir=1.08,mc=-2.6,mw=5.6,wob=1),
'wow':_f(bi=5,bo=5,uo=1.24,ir=.74,mc=-.2,mw=3.4,mo=6),'scared':_f(bi=5.6,bo=1.5,bk=.8,uo=1.24,ir=.66,mc=-1.8,mw=6.2,mo=2.6,mt=2,wob=.6),'closed':_f(uo=0,mc=.6),'love':_f(bi=2.8,bo=.6,uo=.98,ll=.12,ir=1.18,mc=2.2,mw=5.4),
'worried':_f(bi=3.6,bo=-.6,bk=1,uo=.98,ir=.92,mc=-1.2,mw=4.6,wob=.5),'focus':_f(bi=-2.8,bo=.4,bk=1.2,uo=.72,ll=.2,lt=-.6,mc=-.2,mw=4.2),'pain':_f(bi=-3.4,bo=.4,bk=2.4,uo=0,ll=.8,arc=-1,mc=-1.6,mw=6.4,mo=3.4,mt=2),
'calc':_f(bi=-1.6,bo=.4,bk=1,uo=.6,ll=.12,ir=1.12,mc=0,mw=3.6),'cold':_f(bi=-2.4,bo=-.6,bk=.4,uo=.56,ir=.84,mc=-.4,mw=5.4),'coldsmile':_f(bi=-2.4,bo=.6,uo=.55,ir=.84,ll=.2,mc=1.8,mw=6.6,sk=1),'rage':_f(bi=-5,bo=2.4,bk=2,uo=.98,ir=.7,lt=-1.4,mc=-1.4,mw=6.8,mo=4,mt=2)}
def fmix(a,b,u):A,B=FACE[a],FACE[b];return {k:A[k]+(B[k]-A[k])*u for k in A}
# ------------------------------------------------------------------ hands: palm + 5 fingers with joints
FB=[(8.6,-4.9),(9.7,-1.7),(9.2,1.6),(7.6,4.6)];FL=[(6,5),(6.8,5.4),(6.2,5),(4.9,4.2)];FW=[4.1,4.2,4.0,3.6]
HS={ # finger base angles, curl of 2nd joint, thumb (angle, curl)
'relax':([-1,2,6,11],[16,20,24,30],(-26,20)),'open':([-16,-3,10,24],[4,4,5,8],(-66,8)),'spread':([-30,-8,12,34],[3,2,3,6],(-86,4)),'flat':([-3,0,3,7],[2,2,2,2],(-20,10)),'point':([-5,86,90,92],[2,88,88,84],(-14,58)),
'fist':None,'grip':None,'pinch':([24,30,16,20],[34,36,20,20],(-6,30)),'claw':([-22,-4,14,32],[46,48,48,46],(-70,40))}
def hand(p,x,y,a,shape,skin,s=1.,flip=1,L=0,flat=0):
    c=p.c;c.save();c.translate(x,y);c.rotate(degrees(a));c.scale(s,s*flip);sh=dk(skin,.62);J=HS[shape];hl=0 if not L else (1 if cos(a)*L>=0 else -1)
    def seg(b,ang,cu,l1,l2,w):
        m=(b[0]+l1*cos(radians(ang)),b[1]+l1*sin(radians(ang)));e=(m[0]+l2*cos(radians(ang+cu)),m[1]+l2*sin(radians(ang+cu)));return [b,m,e],w
    if J:
        fs=[seg(FB[i],J[0][i],J[1][i],*FL[i],FW[i]) for i in(3,2,1,0)];th=seg((1.6,-5.6),J[2][0],J[2][1],5.8,5,4.6)
        palm=path([(-5,-4.4),(2,-6.6),(8.6,-6.4),(11,-1),(9.4,6),(3,7),(-5,4.8)],sm=.9)
        if flat:
            for q,w in fs+[th]:c.drawPath(path(q,False),P(K,w))
            c.drawPath(palm,P(K));c.restore();return
        for q,w in fs+[th]:c.drawPath(path(q,False,.7),P(K,w+2.7))
        c.drawPath(palm,P(K,2.7))
        for q,w in fs:
            c.drawPath(path(q,False,.7),P(skin,w))
        c.drawPath(palm,P(skin));p.cel(palm,2.6,1,0)
        for i,(q,w) in enumerate(fs):
            u=(q[1][0]-q[0][0],q[1][1]-q[0][1]);l=hypot(*u);n=(-u[1]/l,u[0]/l);k=w*.42;c.drawLine(q[1][0]-n[0]*k,q[1][1]-n[1]*k,q[1][0]+n[0]*k*.2,q[1][1]+n[1]*k*.2,P(sh,.7)) # joint crease
            if L:c.drawPath(path([(z[0]+n[0]*w*.28,z[1]+n[1]*w*.28) for z in q],False,.7),P('38'+dk(skin,.4),w*.36))
        for i in range(4):c.drawPath(path([(FB[i][0]-2.1,FB[i][1]-1),(FB[i][0]-1.1,FB[i][1]+.1),(FB[i][0]-2.1,FB[i][1]+1.1)],False,1),P(sh,.8)) # knuckles
        if shape!='point':
            for i in(0,1,2):g=((FB[i][0]+FB[i+1][0])/2+.6,(FB[i][1]+FB[i+1][1])/2);c.drawLine(g[0]-1.2,g[1],g[0]+2.6,g[1],P(K,.8))
        c.drawPath(path(th[0],False,.7),P(skin,th[1]));c.drawPath(path([(-2.4,-4),(1,-2.6),(3.4,-3)],False,1),P(sh,.7))
    else:
        o=path([(-5,-4.6),(1,-7),(6.6,-7.4),(9.8,-6.2),(10.6,-3.4),(11.2,-1),(10.7,1.8),(10.2,4.4),(8.4,6.8),(3,7.2),(-5,4.8)],sm=.85);c.drawPath(o,P(K,2.7));c.drawPath(o,P(skin))
        if flat:c.restore();return
        p.cel(o,3,1,0)
        for i,y0 in enumerate((-3.7,-.4,2.9)):c.drawPath(path([(4.6,y0-.1),(7.6,y0),(10.6,y0-.2)],False,.8),P(K,.9)) # folded fingers
        for y0 in(-5.4,-2,1.3,4.6):c.drawPath(path([(4.4,y0-1.1),(3.2,y0),(4.4,y0+1.1)],False,1),P(sh,.8)) # knuckle bones
        t=[(-.4,-6),(4.4,-3.2),(7.4,.2)] if shape=='fist' else [(0,-6.2),(5.4,-7.4),(9.4,-6)];c.drawPath(path(t,False,.8),P(K,6.4));c.drawPath(path(t,False,.8),P(skin,4.1));c.drawLine(t[1][0]-.9,t[1][1]-1.2,t[1][0]+.3,t[1][1]-1.5,P(sh,.7))
    c.restore()
# ------------------------------------------------------------------ head
def skull(S):
    """outline of the face: cranium + cheekbone + jaw + chin"""
    q=S.get('hw',1.);j=S.get('jaw',.5);cw=lerp(5.4,10.4,j);jw=lerp(15.0,19.2,j);ch=lerp(25.6,27.6,S.get('chin',.5))
    R=[(21.6*q,-2),(20.8*q,6),(jw*q,15.4),(cw*1.55*q,22.9),(cw*.62*q,ch)]
    top=[(-20.4*q,-12),(-12.4*q,-20.4),(0,-23.4),(12.4*q,-20.4),(20.4*q,-12)];return path(top+R+[(-x,y) for x,y in R[::-1]],sm=.95)
def head(p,S,st):
    c=p.c;T=st['T'];skn=S['skin'];hc=S['hc'];back=st.get('back');fem=S.get('fem');L=p.L;t=st['t'];sw=st.get('sway',0);F=st['face'];age=S.get('age',0);flat=st.get('flat')
    H=skull(S)
    if S.get('hair') not in('long','bob','wavy') and not back or S.get('bald'):
        ex=-20.8*S.get('hw',1)-T*.8;p.oval(ex,3,4.8,6.6,skn,LW);
        if not flat:c.drawPath(path([(ex+1.6,-1),(ex-1.8,0),(ex-1.4,4.4),(ex+1,6)],False,1),P(dk(skn,.66),1.1))
    p.fill(H,skn)
    if flat:hair_front(p,S,st,back);hat(p,S,st);return
    fx=T*7.6;half=st.get('half',.25)
    c.save();c.clipPath(H,IN,True)
    # two-tone light: terminator runs forehead > brow > nose > cheekbone > mouth > chin
    if L and not back:
        b=lerp(-14.5,-1.5,half);X=lambda u:fx+L*(b+u) if half>.5 else fx*.5+L*(b+u)
        q=[(X(2),-30),(X(-1),-16),(X(1.4),-8),(X(-1.8),-1),(X(-2.6),4),(X(2.4),8.5),(X(.2),12.5),(X(1.8),17),(X(-1),21),(X(1.5),30),(-L*40,32),(-L*40,-32)];c.drawPath(path(q[:10],False,.9),P('00000000')) if 0 else None
        pth=sk.Path(path(q[:10],False,.9));pth.lineTo(*q[10]);pth.lineTo(*q[11]);pth.close();c.drawPath(pth,mult(p.sks))
        if half>.6:c.drawPath(path([(fx-L*11.5,5.6),(fx-L*5.4,6),(fx-L*8.4,12.4)],sm=.5),P(skn)) # triangle of light on the cheek
    elif L:q=sk.Path(H);q.offset(L*9,-4);c.save();c.clipPath(q,DF,True);c.drawPaint(mult(p.sks));c.restore()
    if not back:
        a_='%02x'
        if S.get('beard'):c.drawPath(path([(-30,-2),(fx-18,3),(fx-13,10.5),(fx-7.4,9.8),(fx,10.6),(fx+7.4,9.8),(fx+13,10.5),(fx+18,3),(34,-2),(30,34),(-30,34)],sm=.7),P(a_%int(255*S['beard'])+hc))
        if S.get('goatee'):c.drawPath(path([(fx-7,12),(fx-6.6,20),(fx,23.4),(fx+6.6,20),(fx+7,12),(fx+9,14),(fx+8,30),(fx-8,30),(fx-9,14)],sm=.7),P(S['goatee']))
        if S.get('beard2'):q=path([(-30,-2),(fx-16,3),(fx-11.6,10),(fx,8),(fx+11.6,10),(fx+16,3),(34,-2),(30,34),(-30,34)],sm=.6);c.drawPath(q,P(S['beard2']));L and p.cel(q,9,0,0,'c4b6d6');[p.line([(fx+u,23),(fx+u*.6,18)],dk(S['beard2'],.8),1.1) for u in(-11,-5,5,11)]
        for h in(-1,1):p.oval(fx+h*13.2,9,3.9,2.2,('46ff6f7f' if fem else '22ff6f6f') if not st.get('blush') else '80ff5f78')
    c.save();c.translate(-2.4*(L or 1)*1,3.4);hs=st.get('_hf')
    c.restore()
    c.restore()
    if not back:face(p,S,st,F,fx,H)
    if L and not back: # shadow of the fringe on the forehead
        c.save();c.clipPath(H,IN,True);c.translate(-L*1.8,3.3);hair_front(p,S,dict(st,flat=2),back);c.restore()
    if L:
        c.save();c.clipPath(H,IN,True);q=sk.Path(H);q.offset(-L*1.5,.8);c.clipPath(q,DF,True);c.drawPaint(P('70fff8ea'));c.restore()
    hair_front(p,S,st,back);hat(p,S,st)
    if S.get('ear') and not back and S['hair'] not in('long','wavy'):
        for h in(-1,1):p.oval(h*21.6,12.6,2.1,2.7,S['ear'],.8)
def face(p,S,st,F,fx,H):
    c=p.c;T=st['T'];skn=S['skin'];fem=S.get('fem');L=p.L or 1;hc=S['hc'];gx,gy=st.get('gaze',(0,0));age=S.get('age',0);sd=dk(skn,.60);m2=dk(skn,.74);glow=st.get('glow',0);t=st['t'];bl=st.get('blink',0)
    # ---- nose: bridge plane + tip + nostril
    ns=S.get('nose',1.);nx=fx+T*2.6;ny=7.2
    q=path([(fx+T*1.2-L*.6,-3),(nx-L*.8,3.4),(nx+T*1.4,ny-.8),(nx-L*1.2,ny+1.3),(nx-L*4.2*ns,ny+.7),(fx-L*2.6,2.4)],sm=.6);c.drawPath(q,mult('d9a6a2' if p.L else 'e6c0b8'))
    w=2.6*ns;c.drawPath(path([(nx-w,ny-.6),(nx-w*.9,ny+1.1),(nx-w*.2,ny+1.2),(nx+w*.45,ny+1.7),(nx+w,ny+.4)],False,.9),P(sd,1.25))
    if not fem or T>.6:c.drawPath(path([(fx+T*3.0+w*.5,-1.5),(nx+w*.72+T*.8,3.6),(nx+w*1.02,ny+.2)],False,.8),P(sd,.95 if T>.35 else .01)) if T>.35 else 0
    # ---- age lines, cheekbones
    if age or S.get('gaunt'):
        for h in(-1,1):
            c.drawPath(path([(fx+h*5.6,8.6),(fx+h*8.6,12),(fx+h*8.8,15.4)],False,1),P(m2,1.1))
            if age>1:c.drawPath(path([(fx+h*5,7.4),(fx+h*9,8.6),(fx+h*13,7)],False,1),P(m2,.9));c.drawPath(path([(fx-6,-15.4),(fx,-16.2),(fx+6,-15.4)],False,1),P(m2,.9))
            if S.get('gaunt'):c.drawPath(path([(fx+h*16.6,5),(fx+h*13,10.6),(fx+h*12,15)],False,1),P(m2,1.2))
    # ---- eyes
    for h in(-1,1):
        ex=fx+h*(8.9-abs(T)*.7);ew=(5.3 if fem else 5.0)*(1-.2*max(0,h*T));eh=7.0 if fem else 6.4;ey=.4;uo=F['uo'];ll=F['ll'];lt_=F['lt']
        if bl:uo=0
        inn=lambda y:(ex-h*ew,y);out=lambda y:(ex+h*ew,y)
        if uo<.16: # closed: arc of a smile, soft lid, or squeeze
            ar=F['arc'] if not bl else 0
            if ar<-.5:p.line([(ex+h*4.6,-2.6),(ex-h*3.6,1.4),(ex+h*4.6,4.6)],K,2.1,0)
            else:
                d=-5.2*ar+3.0*(1-ar);y0=2.8 if ar>.5 else 1.8;p.line([inn(y0),(ex,y0+d),out(y0-.5)],K,2.2)
                if fem:p.line([out(y0-.5),(ex+h*(ew+3),y0-2.2+ (3 if ar<.5 else 0))],K,1.4)
            continue
        top=ey-eh*uo;bot=ey+eh*.86*(1-ll*.75);iy=ey+.6-lt_*.5;oy=ey-.4+lt_*.6
        e=sk.Path();e.moveTo(*inn(iy));e.cubicTo(ex-h*ew*.82,top+.2-lt_*.9,ex+h*ew*.45,top-.6+lt_*.4,*out(oy));e.cubicTo(ex+h*ew*.72,bot+.4,ex-h*ew*.55,bot+.7,*inn(iy));e.close()
        c.drawPath(e,P(K,2.0 if fem else 1.7));c.drawPath(e,P('fffdf8'));c.save();c.clipPath(e,IN,True)
        r=(4.3 if fem else 4.0)*F['ir'];ix=ex+gx*2.5+T*.9;iy2=ey+gy*2.1+.3;ic=mixc(S.get('iris','6a4a3a'),'ffc93a',glow)
        if glow:c.drawCircle(ix,iy2,r*2.1,P('%02xffd35a'%int(110*glow)))
        c.drawOval(sk.Rect.MakeLTRB(ix-r,iy2-r*1.14,ix+r,iy2+r*1.14),P(K));c.drawOval(sk.Rect.MakeLTRB(ix-r*.84,iy2-r*.96,ix+r*.84,iy2+r*.96),P(ic));c.drawOval(sk.Rect.MakeLTRB(ix-r*.84,iy2-r*.96,ix+r*.84,iy2+r*.1),P('58'+K))
        c.drawOval(sk.Rect.MakeLTRB(ix-r*.44,iy2-r*.52,ix+r*.44,iy2+r*.52),P(K if glow<.5 else '7a3a10'));c.drawOval(sk.Rect.MakeLTRB(ix-r*.62,iy2-r*.86,ix+r*.02,iy2-r*.14),P('ffffff'));c.drawCircle(ix+r*.42,iy2+r*.5,r*.18,P('e6ffffff'))
        if p.L and h==-L:c.drawPath(e,mult('d8c4dc'))
        c.drawPath(path([(ex-ew-1,top-3),(ex+ew+1,top-3),(ex+ew+1,top+2.4),(ex-ew-1,top+2.4)]),P('30'+K));c.restore()
        c.drawPath(path([inn(iy),(ex-h*ew*.5,lerp(iy,top,.80)),(ex+h*ew*.22,top+.4),out(oy)],False,1),P(K,2.5 if fem else 2.1))
        if uo<.8:c.drawPath(path([(ex-h*ew*.8,top-1.2),(ex+h*ew*.2,top-2.6),(ex+h*ew*.95,oy-2.6)],False,1),P(m2,1.05)) # lid fold
        if ll>.2:c.drawPath(path([(ex-h*ew*.7,bot+1.8),(ex+h*.4,bot+2.6),(ex+h*ew*.8,bot+1.2)],False,1),P(m2,.95))
        if fem:
            for a,b in((.55,2.3),(1.0,3.1)):c.drawLine(ex+h*ew*a,lerp(top,oy,a**2),ex+h*(ew*a+b),lerp(top,oy,a**2)-2.4,P(K,1.35))
    # ---- brows
    bc=S.get('brow') or (dk(S.get('beard2') or S.get('stache') or hc,.66) if S['hair']!='tufts' else dk(hc,.58));th=S.get('bw',1.)*(1.9 if fem else 2.9)
    for h in(-1,1):
        ex=fx+h*(9.2-abs(T)*.7);kn=F['kink'] if h>0 else 0;up=1.2 if st.get('mouth',0)>.6 else 0;xi=ex-h*(6.4-F['bk']*.2)-h*F['bk']*.9;yi=-10.2-F['bi']-up*.6;xo=ex+h*7;yo=-10.0-F['bo']-kn-up*.4;xm=ex+h*.6;ym=(yi+yo)/2-1.9-kn*.5
        c.drawPath(path([(xi,yi+th*.55),(xi+h*.2,yi-th*.5),(xm,ym-th*.55),(xo,yo),(xm,ym+th*.55)],sm=.8),P(bc))
        if F['bk']>1.1 and h<0:
            for g in(-1,1):c.drawPath(path([(fx+g*1.7,-11.4),(fx+g*1.3,-8.4)],False),P(m2,1.05))
    # ---- mouth (visemes blend over the expression)
    a=st.get('mouth',0);v=st.get('vis',0);mx,my=fx+T*1.1,14.8;mc=F['mc'];w=F['mw'];mo=F['mo'];s=F['sk'];wb=F['wob']
    if a>.05:w=w*(.62+.5*v)+1.4;mo=max(mo*.45,.8+6.6*a*(1-.22*v));mc=mc*.75
    lip=S.get('lip');Lc=(mx-w,my-mc+s*.5);Rc=(mx+w,my-mc-s)
    if mo<.6:
        mid=my+mc*.62;pts=[Lc,(mx-w*.5,my+mc*.28+wb*.9*sin(t*9)),(mx,mid),(mx+w*.5,my+mc*.28-wb*.9*sin(t*9+1)),Rc]
        if lip:c.drawPath(path([Lc,(mx-1.7,mid-1.9),(mx,mid-1.2),(mx+1.7,mid-1.9),Rc,(mx,mid+3.0)],sm=.8),P(lip))
        c.drawPath(path(pts,False,1),P(K,1.75))
        for q,h in((Lc,-1),(Rc,1)):c.drawLine(q[0]-h*.2,q[1]-.9*(1 if mc>1 else -.6),q[0]+h*.9,q[1]+.7*(1 if mc>1 else -.6),P(K,1.2)) if abs(mc)>1 else 0
        c.drawPath(path([(mx-2.4,my+mc*.6+4.4),(mx,my+mc*.6+5.1),(mx+2.4,my+mc*.6+4.4)],False,1),P(m2,1.15))
    else:
        up=my-mo*.20-(.4 if mc>0 else 1.2);lo=my+mo*.86;q=path([Lc,(mx-w*.48,up),(mx,up+.5),(mx+w*.48,up),Rc,(mx+w*.62,lerp(Rc[1],lo,.74)),(mx,lo),(mx-w*.62,lerp(Lc[1],lo,.74))],sm=.85)
        if lip:c.drawPath(q,P(lip,3.2))
        c.drawPath(q,P(K,1.7));c.drawPath(q,P('5a1732'));c.save();c.clipPath(q,IN,True);p.oval(mx,lo+.4,w*.66,mo*.38,'ea6f78');b=q.getBounds();tt=F['mt'] if a<=.05 else (1 if a>.22 else .6)
        if tt:c.drawPath(path([(b.left()-1,b.top()-2),(b.right()+1,b.top()-2),(b.right()+1,up+1.9),(mx,up+2.6),(b.left()-1,up+1.9)]),P('fffaf2'))
        if tt>1.5:
            c.drawRect(sk.Rect.MakeLTRB(b.left(),lo-1.9,b.right(),lo+2),P('fffaf2'));[c.drawLine(mx+i*2.6,b.top(),mx+i*2.6,b.bottom(),P('60'+K,.6)) for i in(-2,-1,0,1,2)]
        c.restore();c.drawPath(path([(mx-2.2,lo+2.3),(mx,lo+2.9),(mx+2.2,lo+2.3)],False,1),P(m2,1.1))
    if S.get('stache'):q=path([(mx-9.4,my-2.0),(mx-4,my-6),(mx,my-4.6),(mx+4,my-6),(mx+9.4,my-2.0),(mx+4,my-1.5),(mx,my-2.5),(mx-4,my-1.5)],sm=.9);p.fill(q,S['stache'],1)
    if S.get('beard2'):p.fill(path([(mx-10,my-1.4),(mx-4,my-5.8),(mx,my-4.6),(mx+4,my-5.8),(mx+10,my-1.4),(mx+4,my-1.4),(mx,my-2.6),(mx-4,my-1.4)],sm=.9),lt(S['beard2'],.5),.8)
    if S.get('thinst'):p.line([(mx-6,my-3.2),(mx-1,my-4.6)],S['thinst'],1.5);p.line([(mx+6,my-3.2),(mx+1,my-4.6)],S['thinst'],1.5)
    if S.get('scar'):c.drawPath(path([(fx+12.4,-8),(fx+11.4,-2),(fx+13.4,5),(fx+12.6,9.6)],False,.8),P(dk(skn,.7),1.7));[c.drawLine(fx+10.8,y,fx+13.8,y-.6,P(dk(skn,.7),.9)) for y in(3,6.4)]
    if S.get('freck'):[p.oval(fx+h*(8+i*2.6),7.6+(i%2)*1.6,.55,.5,'90c0704a') for h in(-1,1) for i in range(3)]
    g=S.get('glasses')
    if g:
        for h in(-1,1):
            ex=fx+h*(9.2-abs(T));r=sk.Rect.MakeLTRB(ex-7.6,-6.8,ex+7.6,7.8);rd=7.4 if g=='rd' else 3;c.drawRoundRect(r,rd,rd,P('30bfe6ff'));c.drawRoundRect(r,rd,rd,P(K,1.7));c.drawLine(ex-3,-4,ex-5,.6,P('b0ffffff',1.4))
        c.drawPath(path([(fx-1.8,-.6),(fx,-1.6),(fx+1.8,-.6)],False,1),P(K,1.7));c.drawLine(fx-16.4,-.4,-21,-1.4,P(K,1.7))
    if st.get('tears') or st.get('crying'):
        for h in(-1,1):ph=(t*.8+h*.23)%1;ex=fx+h*11;p.line([(ex,7),(ex+h*.6,9+10*ph)],'a8dcff',2.2);p.oval(ex+h*.6,9+11*ph,1.8,2.4,'d4f0ff',.5)
    if st.get('sweat'):ph=(t*.7)%1;y=-10+9*ph;p.fill(path([(fx-16.6,y-4),(fx-14.4,y),(fx-16.6,y+2.4),(fx-18.8,y)],sm=.9),'a8dcff',.8)
    if st.get('bruise'):c.save();c.clipPath(H,IN,True);p.oval(fx+12,8,5.4,4.4,'50a03a7a');p.oval(fx+12,8,3,2.4,'50702a6a');c.restore()
# ------------------------------------------------------------------ poses: near hand (x,y,angle,shape), far hand, extras; fN/fF feet, hip drop hy
POSE={
'idle':dict(N=(-24.4,-77.6,95,'relax'),F=(24.4,-77.6,85,'relax')),'talk':dict(N=(-24.4,-77.6,95,'relax'),F=(50,-120,-40,'open')),'talk2':dict(N=(-50,-120,-140,'open'),F=(51,-121,-40,'open')),'talk3':dict(N=(-24,-82,95,'relax'),F=(44,-112,-20,'flat'),tilt=3),
'shout':dict(N=(-46,-134,-125,'spread'),F=(48,-140,-50,'spread'),lean=7,hy=4),'point':dict(N=(-24.4,-77.6,95,'relax'),F=(66,-134,-6,'point'),lean=4),'pointup':dict(N=(-24.4,-77.6,95,'relax'),F=(42,-146,-80,'point')),'shrug':dict(N=(-50,-116,-150,'open'),F=(50,-116,-30,'open'),tilt=6,shy=3),
'cross':dict(N=(15,-112,-20,'fist'),F=(-13,-107,200,'fist')),'hips':dict(N=(-21,-90,20,'fist'),F=(21,-90,160,'fist'),eb=1),'phone':dict(N=(-24.4,-77.6,95,'relax'),F=(24,-118,-80,'grip'),nod=2,tilt=5),'call':dict(N=(-24.4,-77.6,95,'relax'),F=(27,-152,-105,'grip'),tilt=4),'cup':dict(N=(-24.4,-77.6,95,'relax'),F=(27,-112,-20,'grip')),
'watch':dict(N=(-8,-110,-20,'point'),F=(6,-116,195,'fist'),nod=3,tilt=6),'face':dict(N=(-24.4,-77.6,95,'relax'),F=(20,-166,-125,'open'),nod=5,tilt=8),'headgrab':dict(N=(-25,-172,-70,'spread'),F=(25,-172,-110,'spread')),'clap':dict(N=(4,-122,-50,'flat'),F=(14,-122,-120,'flat')),
'hold':dict(N=(6,-108,-10,'grip'),F=(28,-108,-20,'grip')),'offer':dict(N=(-24,-82,95,'relax'),F=(48,-122,-10,'open'),lean=4),'up':dict(N=(-34,-186,-100,'fist'),F=(34,-186,-80,'fist'),hy=-3),'wave':dict(N=(-24.4,-77.6,95,'relax'),F=(38,-168,-80,'spread')),'think':dict(N=(12,-106,-10,'fist'),F=(13,-122,-75,'fist'),tilt=6,nod=2),
'grab':dict(N=(-25,-84,95,'relax'),F=(58,-112,0,'grip'),lean=-7),'heart':dict(N=(4,-122,-30,'flat'),F=(22,-90,85,'relax')),'stop':dict(N=(-40,-126,-110,'spread'),F=(56,-138,-65,'spread'),lean=-4),'reach':dict(N=(-30,-100,160,'open'),F=(64,-128,-12,'spread'),lean=18,fN=(-26,0,0),fF=(20,0,0),hy=8),
'shoot':dict(N=(6,-196,-80,'open'),F=(22,-200,-80,'open'),hy=-4),'table':dict(N=(-9,-92,18,'flat'),F=(37,-91,14,'flat')),'chin':dict(N=(-14,-98,10,'relax'),F=(15,-134,-100,'fist'),tilt=8),'kneel':dict(N=(-20,-84,60,'relax'),F=(46,-128,-15,'grip'),kneel=1),
# the secret gesture: two fingers on the pulse / a hand hidden behind the back
'calc':dict(N=(4,-106,-6,'pinch'),F=(13,-104,190,'fist'),nod=4,tilt=-4,shy=2),'calcsit':dict(N=(4,-110,-6,'pinch'),F=(14,-108,190,'fist'),nod=4,tilt=-4,shy=2),'calck':dict(N=(4,-106,-6,'pinch'),F=(13,-104,190,'fist'),nod=4,tilt=-4,shy=2,kneel=1,k2=1,lean=6),'behind':dict(N=(-14,-94,150,'fist'),F=(14,-94,30,'fist')),
'guard':dict(N=(6,-128,-60,'fist'),F=(26,-134,-65,'fist'),lean=6,fN=(-20,0,0),fF=(22,0,0),hy=7),'punch':dict(N=(4,-126,-60,'fist'),F=(63,-138,-4,'fist'),lean=16,fN=(-30,0,0),fF=(26,0,0),hy=9),'punch2':dict(N=(60,-134,-4,'fist'),F=(14,-128,-60,'fist'),lean=16,fN=(-30,0,0),fF=(26,0,0),hy=9),'windup':dict(N=(-20,-132,-60,'fist'),F=(-6,-138,-120,'fist'),lean=-10,fN=(-24,0,0),fF=(20,0,0),hy=6),
'kick':dict(N=(-16,-124,-60,'fist'),F=(22,-128,-70,'fist'),lean=-22,fN=(-6,0,0),fF=(74,-74,-55),hy=2),'duck':dict(N=(-8,-122,-60,'spread'),F=(24,-126,-65,'spread'),lean=26,fN=(-24,0,0),fF=(22,0,0),hy=38,nod=2),'dodge':dict(N=(-34,-120,-130,'open'),F=(18,-124,-70,'open'),lean=-28,fN=(-16,0,0),fF=(22,0,0),hy=10),
'hit':dict(N=(-48,-128,-150,'claw'),F=(34,-150,-70,'claw'),lean=-26,tilt=-22,fN=(-18,0,0),fF=(26,-6,-18),hy=6),'crouch':dict(N=(-4,-86,60,'relax'),F=(44,-36,70,'open'),lean=30,fN=(-18,0,0),fF=(16,0,0),hy=52),'collapse':dict(N=(-6,-92,60,'open'),F=(30,-94,70,'open'),lean=20,kneel=1,k2=1,nod=8,tilt=14),'sob':dict(N=(-2,-156,-50,'spread'),F=(16,-157,-125,'spread'),lean=18,kneel=1,k2=1,nod=6,tilt=12),
'hug':dict(N=(40,-122,-20,'flat'),F=(36,-134,-160,'flat'),lean=6,tilt=8),'hugged':dict(N=(26,-118,-30,'flat'),F=(34,-128,-60,'flat'),lean=-2,tilt=6),'wrist':dict(N=(-24,-84,95,'relax'),F=(56,-118,-8,'grip'),lean=8),'held':dict(N=(-30,-96,120,'claw'),F=(52,-120,-20,'fist'),lean=-8),'news':dict(N=(4,-126,-10,'grip'),F=(40,-128,-170,'grip'),nod=2),'clapslow':dict(N=(6,-120,-46,'flat'),F=(20,-120,-128,'flat')),'pockets':dict(N=(-17,-88,80,'fist'),F=(17,-88,100,'fist')),'write':dict(N=(4,-112,0,'grip'),F=(20,-116,150,'pinch'),nod=5,tilt=4),
'belly':dict(N=(4,-98,10,'open'),F=(12,-98,170,'open')),
}
def pose_mix(a,b,u):
    A,B=POSE[a],POSE[b];o={}
    for k in('N','F'):
        x0,y0,a0,_=A[k];x1,y1,a1,_=B[k];d=(a1-a0+180)%360-180;v=min(1.,max(0.,u));arc=sin(v*pi)*min(10,hypot(x1-x0,y1-y0)*.14)*(1 if k=='F' else -1);o[k]=(lerp(x0,x1,u)+arc,lerp(y0,y1,u),a0+d*u,(B if u>.4 else A)[k][3])
    for k in('lean','hy','tilt','nod','kneel','eb','k2','shy'):o[k]=lerp(A.get(k,0),B.get(k,0),u)
    for k,z in(('fN',(-9,0,0)),('fF',(10,0,0))):o[k]=tuple(lerp(p,q,u) for p,q in zip(A.get(k,z),B.get(k,z)))
    return o
def cyc(tab,ph):
    u=(ph/(2*pi))%1
    for (a,p),(b,q) in zip(tab,tab[1:]):
        if a<=u<=b:v=(u-a)/(b-a+1e-9);return [lerp(x,y,v) for x,y in zip(p,q)]
    return list(tab[0][1])
WALK=[(0,(38,0,-20)),(.08,(29,0,0)),(.32,(-3,0,0)),(.5,(-26,-1,12)),(.6,(-38,-5,34)),(.72,(-28,-15,44)),(.86,(10,-11,4)),(.95,(33,-5,-18)),(1,(38,0,-20))]
RUN=[(0,(25,-1,-8)),(.12,(0,0,0)),(.28,(-37,-6,40)),(.42,(-55,-36,84)),(.6,(-14,-42,58)),(.78,(38,-30,0)),(.92,(42,-8,-12)),(1,(25,-1,-8))]
# half widths (outer,inner) along the bones: deltoid > biceps > elbow, forearm bulge > wrist; thigh > knee, calf > ankle
ARM1=[(0,5.2,5.2),(.2,6.5,6.0),(.45,6.2,6),(.75,5.2,5),(1,4.9,4.6)];ARM2=[(0,4.9,4.6),(.2,5.7,5),(.42,5.3,4.6),(.75,4,3.8),(1,3.5,3.4)]
LEG1=[(0,8.6,8.4),(.2,9,8.4),(.55,7.6,7.2),(.85,6.3,6),(1,6.2,5.8)];LEG2=[(0,6.2,5.8),(.22,6.9,5.8),(.45,6.2,5.2),(.8,4.5,4.3),(1,4.2,4.1)]
W_=lambda W,k,add=0:[(s,a*k+add,b*k+add) for s,a,b in W]
def draw(c,who,st):
    """st: x,y (px feet), s(px per cm), d, T, pose, face/mood, t, gait, ph, front, mouth, vis, blink, gaze, props, back, sit, lit, half, glow, sks, cls, flat"""
    S=SPEC[who];fl=st.get('flat');d=st['d'];L=0 if fl else st.get('lit',1)*d;p=Pen(c,L,st.get('sks',SKS),st.get('cls',CLS));k=st['s']*S.get('h',1);t=st['t'];po=dict(st['pose']);c.save();c.translate(st['x'],st['y']);c.scale(k*d,k);c.rotate(st.get('rot',0));back=st.get('back')
    if 'face' not in st:st=dict(st,face=FACE[st.get('mood','normal')])
    if st.get('mood')=='cry':st=dict(st,crying=1)
    fem=S.get('fem');bel=S.get('belly',0);tc=S['tc'];td=dk(tc,.7);top=S['top'];seed=sum(map(ord,who));br=sin(t*2.0+seed%7);mu=S.get('mus',1.);cl=S.get('cl',16.5 if fem else 21.5)
    g=st.get('gait');ph=st.get('ph',0);lean=po.get('lean',0)+st.get('lean',0);hy=-86-EX+po.get('hy',0)+st.get('hy',0);hx=0;kn=po.get('kneel',0);k2=po.get('k2',0);shy=po.get('shy',0)
    fN=list(po.get('fN',(-9,0,0)));fF=list(po.get('fF',(10,0,0)));ws=0;tw=0;fr=st.get('front',0)
    for key,o in(('N',-1),('F',1)):
        q=po[key]
        if q[3]=='relax' and q[1]>-90 and 20<abs(q[0])<30:po[key]=(o*(cl+2.6 if not fem else cl+4.4),q[1]+.6,q[2],'relax')
    if not g and not st.get('sit') and kn<.05:ws=.9*sin(t*.55+seed);hx+=ws # slow weight shift, hip and shoulders counter-tilt
    if g:
        tab=WALK if g=='walk' else RUN;run=g=='run';am=1-.62*fr
        for f,o in((fN,0),(fF,pi)):f[:]=cyc(tab,ph+o);f[0]=f[0]*am+(-7 if f is fN else 7)*fr;f[1]*=1+.35*fr;f[2]*=1-.5*fr
        hy+=(2.3*cos(2*ph) if not run else 6*cos(2*ph+.9)-2);lean+=(3 if not run else 16)*(1-.4*fr);tw=(2.6 if not run else 4.4)*cos(ph)
        for key,o in(('N',pi),('F',0)):
            if st.get('fix'+key):continue
            sg=cos(ph+o);a1=radians((17 if not run else 38)*sg*am+(0 if not run else -6));fx_=radians((13+9*max(0,sg)) if not run else 88+8*sg);sx=(-cl+2.6 if key=='N' else cl-2.6);ex_,ey_=sx+28*sin(a1),-131+28*cos(a1);hx_,hy_=ex_+27*sin(a1+fx_),ey_+27*cos(a1+fx_);po[key]=(hx_,hy_,90-degrees(a1+fx_),'relax' if not run else 'fist');st=dict(st,**{'bend'+key:-1})
    if st.get('sit'):hy=-54+st.get('hy',0);fN=[30,0,0];fF=[40,0,0]
    if kn>0:hy=lerp(hy,lerp(-60,-54,k2),kn);fN=[lerp(-9,-38,kn),0,lerp(0,58,kn)];fF=[lerp(10,lerp(24,-24,k2),kn),0,lerp(0,58,k2)*kn]
    lc=S['leg'];ca=1.0*mu*(.86 if fem else 1)
    def leg(f,ox,far):
        a=(hx+ox,hy);b=(f[0],f[1]-7);D=hypot(a[0]-b[0],a[1]-b[1]);Z=1. if (g or kn>0 or st.get('sit') or f[1]<-2 or po.get('hy',0)>4) else min(1,max(.9,(D+.7)/94.5))
        if fr>.5:Z=min(1,max(.72,(D+.8)/94.5))
        kk,b=ik(a,b,49*Z,45.5*Z,-1);col=dk(lc,.84) if far else lc;sk_=dk(S['skin'],.88) if far else S['skin'];skirt=top=='dress'
        bare=S.get('short') or skirt;pw=0 if bare else S.get('baggy',1.0)
        q=bone2(a,kk,b,W_(LEG1,ca*(.8 if bare else 1),pw),W_(LEG2,ca*(.86 if bare else .9),pw*1.3 if not bare else 0),0)
        if fl:c.drawPath(q,P(K,LW*2))
        else:
            p.fill(q,sk_ if bare else col);p.cel(q,4.6,bare)
            u=(b[0]-kk[0],b[1]-kk[1])
            if not bare: # knee cap + hem folds
                c.drawPath(path([(kk[0]-4,kk[1]-1.6),(kk[0]+.6,kk[1]+1.2),(kk[0]+4.4,kk[1]-1.4)],False,1),P(dk(col,.68),1.2));c.drawPath(path([(kk[0]-4.6,kk[1]+3),(kk[0]-1,kk[1]+4.4)],False,1),P(dk(col,.68),1.1));z=(lerp(kk[0],b[0],.84),lerp(kk[1],b[1],.84));c.drawPath(path([(z[0]-4.4,z[1]-1),(z[0]-.6,z[1]+.8),(z[0]+3.4,z[1]-.6)],False,1),P(dk(col,.68),1.1))
            else:c.drawPath(path([(kk[0]-2.6,kk[1]+1.8),(kk[0]+.6,kk[1]+3),(kk[0]+3.2,kk[1]+1)],False,1),P(dk(sk_,.7),1.05))
            if S.get('short'):s2=(lerp(a[0],kk[0],.8),lerp(a[1],kk[1],.8));q=bone2(a,(lerp(a[0],kk[0],.5),lerp(a[1],kk[1],.5)),s2,[(0,9.4,9.2),(1,9.6,9.6)],[(0,9.6,9.6),(1,10,10)],0);p.fill(q,col);p.cel(q,5);z=.66;c.drawLine(lerp(kk[0],b[0],z),lerp(kk[1],b[1],z),b[0],b[1],P('ffffff',8.6))
        c.save();c.translate(b[0],b[1]);c.rotate(f[2]);sc=S['shoe'];boot=fem and top in('coat','trench');sh=dk(sc,.66)
        if boot:q=path([(-6,-26),(6.2,-26),(5.6,-8),(8,-3),(15,1.4),(16.4,7),(-6.4,7),(-6.8,-4)],sm=.45);p.fill(q,sc,LW*.95);p.cel(q,3.4);c.drawRect(sk.Rect.MakeLTRB(-7,5.6,16.8,7.8),P(K));c.drawPath(path([(-5.6,-6),(1,-3.6),(6.4,-7)],False,1),P(sh,1.1))
        elif fem and top=='dress' and not S.get('kid'):q=path([(-5.4,-1),(-3,3),(3,1.4),(11,3),(16,7),(6,7.6),(-2,5.4),(-3.2,8),(-5.6,8)],sm=.35);p.fill(q,sc,LW*.95)
        else:
            q=path([(-7.4,-6),(3.6,-7),(6.8,-3),(12,-.4),(18.4,2),(19,7),(-8,7)],sm=.55);p.fill(q,sc,LW*.95);p.cel(q,3.2);p.rr(-8.6,4.8,28,3.2,1.4,'ffffff' if sc[0] in 'fd' else dk(sc,.55),.8)
            if sc[0] in 'fd':[c.drawLine(4+i*2.7,-4.4+i*1.2,7.4+i*2.7,-2+i*1.2,P(K,1)) for i in range(3)]
        c.restore()
    shN=(-cl+2.2+tw,-131-shy);shF=(cl-2.2-tw*.8,-131-shy);a_=radians(lean);tilt_s=(-ws*.55)
    def tf(q):x,y=q[0]-hx,q[1]+86;return (hx+x*cos(a_)-y*sin(a_),hy+x*sin(a_)+y*cos(a_))
    slv=S.get('sl') or tc;bare=top in('jersey','tank') or (top=='dress' and not S.get('sleeve'));add=dict(puffer=2.0,hoodie=1.3,coat=1.1,trench=1.3,suit=.9,blazer=.9,cardigan=1.1,pyjama=1.4).get(top,.6)
    def weld(s0,col,side,am,add):
        return
        rr_=(4.6*am+add);x0=s0[0]-side*1.2;y0=s0[1]+.6;z=col if L*side>0 or not L else mixc(col,dk(col,.62),.0);c.save();c.translate(x0,y0);c.rotate(lean+side*18);p.oval(-side*2.6,.4,rr_*1.0,rr_*.82,z)
        if L and side*L<0:c.save();c.clipRect(sk.Rect.MakeLTRB(-30,-30,-side*-1.0*0+30,30));c.restore()
        c.restore()
    def arm(key,behind):
        sh=shN if key=='N' else shF;x,y,a,shp=po[key];b=tf((x+hx,y+br*.5));s0=tf((sh[0]+hx,sh[1]+br*.35+(tilt_s if key=='N' else -tilt_s)));bend=st.get('bend'+key);side=1 if key=='F' else -1
        if bend is None:e1,_=ik(s0,b,28,27,1);e2,_=ik(s0,b,28,27,-1);bend=1 if e1[1]+.3*side*e1[0]>e2[1]+.3*side*e2[0] else -1
        e,b=ik(s0,b,28,27,bend);sk_=S['skin'] if not behind else dk(S['skin'],.90,0);col=slv if not behind else dk(slv,.84);cd=dk(col,.66);am=mu*(.8 if fem else 1)
        u=(b[0]-e[0],b[1]-e[1]);U=hypot(*u)+1e-6;ha=radians(a+lean);pr=st.get('props',{}).get(key)
        if fl:c.drawPath(bone2(s0,e,b,W_(ARM1,am,add),W_(ARM2,am,add)),P(K));hand(p,b[0]+u[0]/U*2,b[1]+u[1]/U*2,ha,shp,sk_,1,side,0,1);return
        q=bone2(s0,e,b,W_(ARM1,am),W_(ARM2,am));p.fill(q,sk_);p.cel(q,3.6,1)
        if bare: # elbow bone + short sleeve
            c.drawPath(path([(e[0]-2,e[1]-1),(e[0]+.4,e[1]+1.6),(e[0]+2.4,e[1])],False,1),P(dk(sk_,.68),1))
            if top!='tank':m=(lerp(s0[0],e[0],.34),lerp(s0[1],e[1],.34));q=bone2(s0,(lerp(s0[0],e[0],.17),lerp(s0[1],e[1],.17)),m,W_([(0,7.4,7),(1,7.6,7)],am),W_([(0,7.6,7),(1,8,7.6)],am));p.fill(q,tc if not behind else dk(tc,.84));p.cel(q,4);behind or weld(s0,tc,side,am,add)
        else:
            f=.84 if S.get('rolled') is None else .12;z=(lerp(e[0],b[0],f),lerp(e[1],b[1],f))
            if f>.5:q=bone2(s0,e,z,W_(ARM1,am,add),[(s,o*am+add*1.15,i*am+add*1.15) for s,o,i in((0,4.9,4.6),(.24,5.7,5),(.5,5.4,4.8),(1,4.9,4.7))])
            else:q=bone2(s0,(lerp(s0[0],e[0],.5),lerp(s0[1],e[1],.5)),(lerp(s0[0],e[0],.97),lerp(s0[1],e[1],.97)),W_(ARM1,am,add+.6),[(0,6,5.8),(1,6.6,6.4)])
            p.fill(q,col);c.save();c.clipPath(q,IN,True)
            if top=='puffer':
                for A,B,n in((s0,e,4),(e,z,3)):
                    for i in range(n):
                        v=(i+.55)/n;m=(lerp(A[0],B[0],v),lerp(A[1],B[1],v));r=(B[0]-A[0],B[1]-A[1]);l=hypot(*r)+1e-6;nx,ny=-r[1]/l*9,r[0]/l*9;c.drawPath(path([(m[0]-nx,m[1]-ny),(m[0]+r[0]/l*1.8,m[1]+r[1]/l*1.8),(m[0]+nx,m[1]+ny)],False,1),P(cd,1.4))
            elif top=='plaid' or top=='pyjama':
                for i in range(6):v=i/5;m=(lerp(s0[0],e[0],v),lerp(s0[1],e[1],v));n=(lerp(e[0],z[0],v),lerp(e[1],z[1],v));r=(-(e[1]-s0[1])/28*9,(e[0]-s0[0])/28*9);w=(-u[1]/U*9,u[0]/U*9);c.drawLine(m[0]-r[0],m[1]-r[1],m[0]+r[0],m[1]+r[1],P(dk(col,.62),1.5));c.drawLine(n[0]-w[0],n[1]-w[1],n[0]+w[0],n[1]+w[1],P(dk(col,.62),1.5))
            # cloth folds radiate from the inside of the elbow
            cr=(e[0]-s0[0])*(b[1]-e[1])-(e[1]-s0[1])*(b[0]-e[0]);o=1 if cr>0 else -1;m=((s0[0]+b[0])/2-e[0],(s0[1]+b[1])/2-e[1]);l=hypot(*m)
            if l>3:
                m=(m[0]/l,m[1]/l);n_=(-m[1],m[0]);W0=5*am+add
                for z0,z1,h0 in((-1,-.25,4.6),(1,.25,3.6)):i0=(e[0]+m[0]*(W0-1.2)+n_[0]*z0*1.5,e[1]+m[1]*(W0-1.2)+n_[1]*z0*1.5);c.drawLine(i0[0],i0[1],i0[0]-m[0]*h0+n_[0]*z0*h0*.7,i0[1]-m[1]*h0+n_[1]*z0*h0*.7,P(cd,1.2))
                o_=(e[0]-m[0]*(W0-3.4),e[1]-m[1]*(W0-3.4));c.drawPath(path([(o_[0]+n_[0]*3.4+m[0]*1.2,o_[1]+n_[1]*3.4+m[1]*1.2),(o_[0]-m[0]*.5,o_[1]-m[1]*.5),(o_[0]-n_[0]*3.4+m[0]*1.2,o_[1]-n_[1]*3.4+m[1]*1.2)],False,1),P(cd,1.3)) # elbow bone
            c.restore();p.cel(q,5.2)
            if not behind and slv==tc:weld(s0,col,side,am,add)
            if f>.5 and top in('puffer','hoodie','coat','trench','suit','blazer','cardigan','vest','plaid','shirt','pyjama'):
                w=(lerp(e[0],b[0],.79),lerp(e[1],b[1],.79));cc={'suit':S['under'],'blazer':S['under'],'vest':slv}.get(top,dk(tc,.80));p.limb([w,(lerp(e[0],b[0],.87),lerp(e[1],b[1],.87))],(9.6 if not fem else 8)*mu+add*1.4,cc)
        if key=='F' and who[:3]=='you' and st.get('watchon',1) or st.get('watchF') and key=='F':
            w=(lerp(e[0],b[0],.93),lerp(e[1],b[1],.93));c.save();c.translate(*w);c.rotate(degrees(atan2(u[1],u[0])));p.rr(-2.4,-5.0,4.8,10,1.5,'6b3a26',1)
            if st.get('glow'):c.drawCircle(0,0,13,P('%02xffd35a'%int(90*st['glow'])));c.drawCircle(0,0,8,P('%02xffe9a0'%int(120*st['glow'])))
            p.oval(0,0,4.6,4.6,'d9a441',1);p.oval(0,0,3.1,3.1,st.get('wc','a8f0c0'));c.restore()
        hs=(.98 if not fem else .82)*S.get('hnd',1);OH=dict(mug=1.35,cake=1.25,ring=1.75,watch=1.7,tray=1.2,box=1.3,shoe=1.0,wallet=1.1);pa=st.get('pa',0)
        if pr and pr not in('money',) and pr not in OH:prop(p,pr,b[0]+cos(ha)*5,b[1]+sin(ha)*5,pa,st.get('ps',1.15))
        hand(p,b[0]+u[0]/U*2,b[1]+u[1]/U*2,ha,shp,sk_,hs,side*(-1 if shp=='relax' and y>-100 else 1),L)
        if pr in OH:prop(p,pr,b[0]+cos(ha)*(10 if pr!='cake' else 13),b[1]-(9 if pr!='cake' else 6),pa,OH[pr])
        if pr=='money':prop(p,pr,b[0]+cos(ha)*8,b[1]-4,0,1.1)
    far_b=st.get('farback',bool(g));near_b=st.get('nearback',0)
    if po['N'][3]=='fist' and po['N'][0]==-14:far_b=near_b=1
    if far_b:arm('F',1)
    if near_b:arm('N',1)
    leg(fF,5.6,1);leg(fN,-5.6,0)
    if st.get('sit') and top in('coat','trench','dress'):
        kk,_=ik((hx-5.6,hy),(fN[0],fN[1]-7),49,45.5,-1);k3,_=ik((hx+5.6,hy),(fF[0],fF[1]-7),49,45.5,-1);h_=S.get('hip',15.);dl=20 if top!='dress' else 9
        q=path([(-h_-3,hy-7),(-h_+4,hy-11),(h_,hy-11),(k3[0]-1,k3[1]-9.4),(k3[0]+(5 if top=='dress' else -3),k3[1]-3),(kk[0]+(3 if top=='dress' else -5),kk[1]+7),(kk[0]-9,kk[1]+dl*.8),(6,hy+dl),(-h_-1,hy+dl*.9)],sm=.55)
        if fl:c.drawPath(q,P(K,LW*2))
        else:p.fill(q,tc);p.cel(q,5);[c.drawPath(path([(-4+i*9,hy-6+i),(6+i*9,hy-1+i),(15+i*9,hy-2+i)],False,1),P(td,1.2)) for i in(0,2)]
    # ---- hair that falls behind the shoulders
    def headT():c.translate(st['T']*2.4+st.get('hdx',0),-146.2-shy*.35+po.get('nod',0)*.6);k_=.875*S.get('hs',1);c.scale(k_,k_);c.rotate(po.get('tilt',0)+st.get('tilt',0)-lean*.6+sin(t*1.5+seed)*.8);c.translate(0,-23.2+br*.3)
    if not back:c.save();c.translate(hx,hy);c.rotate(lean);c.translate(0,86);headT();hair_back(p,S,st,back);c.restore()
    # ---- torso
    c.save();c.translate(hx,hy);c.rotate(lean);c.translate(0,86);rb=S.get('rib',13.6 if fem else 17.6);wa=S.get('wa',10.8 if fem else 15.2)+bel*.9;hip=S.get('hip',15.6 if fem else 15.0);o=st['T']*4;q=torso(S,top,cl,rb,wa,hip,bel,shy,t,g,back,tw,st.get('sit') and not back)
    base=S['under'] if (top in('puffer','suit','blazer','cardigan','trench') and not back) else tc
    if fl:c.drawPath(q,P(K,2))
    else:
        p.fill(q,base);c.save();c.clipPath(q,IN,True);dress(p,c,S,who,top,o,back,t,wa,bel,tc,td,slv,shy)
        if not back:
            sl=S.get('slope',2.2)
            if top in('puffer','shirt','hoodie','cardigan'): # open neckline: bare skin, sternum notch, both collarbones
                nk=path([(-cl*.50,-146-shy),(o*.7-cl*.46,-133.5-shy),(o*.8,-123.5-shy*.6),(o*.7+cl*.46,-133.5-shy),(cl*.50,-146-shy)],sm=.5) if top!='shirt' else path([(-cl*.44,-147-shy),(o-cl*.36,-133-shy),(o,-117),(o+cl*.36,-133-shy),(cl*.44,-147-shy)],sm=.3)
                if top in('puffer','hoodie') or top=='shirt':c.drawPath(nk,P(S['skin']));c.drawPath(nk,P(K,1.2));c.save();c.clipPath(nk,IN,True);clav(c,cl,o,shy,dk(S['skin'],.62),'50ffffff',sl);c.restore()
            clav(c,cl,o,shy,dk(tc,.60),'38ffffff',sl) if top!='dress' else 0
        c.restore();p.cel(q,8.6)
        if fem and top in('dress','shirt','coat','trench','hoodie','suit','puffer') and not back:c.drawPath(path([(o-9,-119),(o-4,-115.6),(o+1,-118)],False,1),P('60'+dk(tc,.5),1.2));c.drawPath(path([(o+4,-118),(o+8.6,-115.6),(o+12.6,-119)],False,1),P('60'+dk(tc,.5),1.2))
    # ---- neck with the two tendons, collarbones, collar
    nw=S.get('nk',8.6 if fem else 12.2)*(1 if fem else mu**.5);nb=(0,-134-shy*.4);nt=(st['T']*1.8,-147)
    q=path([(-nw/2-2.6,-134),(-nw/2,-139),(nt[0]-nw/2,-154),(nt[0]+nw/2,-154),(nw/2,-139),(nw/2+2.6,-134)],sm=.5)
    if fl:c.drawPath(q,P(K,2))
    else:
        p.fill(q,S['skin']);c.save();c.clipPath(q,IN,True);c.drawPath(path([(-20,-150),(20,-150),(20,-143.2),(nt[0],-140.4),(-20,-143.2)],sm=.3),mult(p.sks));c.restore();p.cel(q,3.4,1,0)
        if not back:c.drawPath(path([(nt[0]-nw*.34,-143),(-1.6,-135.4)],False),P(dk(S['skin'],.74),.95));c.drawPath(path([(nt[0]+nw*.34,-143),(1.6,-135.4)],False),P(dk(S['skin'],.74),.95))
        if not back and top in('puffer','shirt','hoodie'): # bare throat runs into the chest: sternum notch + both collarbones
            w0=cl*(.40 if top!='shirt' else .33);yb=-123.5 if top!='shirt' else -117;nk=path([(-w0,-141-shy*.5),(o*.7-w0,-133-shy*.6),(o*.8,yb-shy*.6),(o*.7+w0,-133-shy*.6),(w0,-141-shy*.5)],sm=.3)
            c.save();c.clipRect(sk.Rect.MakeLTRB(-40,-137,40,-90));c.drawPath(nk,P(K,2.6));c.drawPath(nk,P(S['skin']));p.cel(nk,3.2,1,0);c.clipPath(nk,IN,True);clav(c,cl*.8,o,-4.6-shy*.3 if 0 else shy*.6-4.6,dk(S['skin'],.60),'70ffffff',0);c.drawLine(o*.6,-128,o*.7,-121,P('60'+dk(S['skin'],.6),1));c.restore()
        collar(p,c,S,top,o,tc,td,back,cl,st)
    c.save();headT();head(p,S,st);c.restore();c.restore()
    if not near_b:arm('N',0)
    if not far_b:arm('F',0)
    if st.get('eq') and not fl: # chalk equation, always readable (un-mirrored)
        txt,u=st['eq'];al=min(1,max(0,u/.25))*min(1,max(0,(st.get('eqd',9)-u)/.3))
        if al>0:
            F=font('Kalam-Bold',17);w=F.measureText(txt);c.save();c.translate(st.get('eqx',-52)*d,-176+(hy+86+EX)*.9-4*min(1,u)+1.2*sin(t*3));c.scale(d,1);c.rotate(-4);v=max(0.,min(1.,u/.5));c.clipRect(sk.Rect.MakeXYWH(-w/2-6,-30,(w+12)*v,46))
            for col,sw in(('c81c1030',5.4),('ffe28a',0)):
                pa=P('%02x%s'%(int(255*al*(.8 if sw else 1)),col[-6:]))
                if sw:pa.setStyle(sk.Paint.kStroke_Style);pa.setStrokeWidth(sw);pa.setStrokeJoin(sk.Paint.kRound_Join)
                c.drawString(txt,-w/2,0,F,pa)
            c.restore()
    c.restore()
def torso(S,top,cl,rb,wa,hip,bel,sy,t,g,back,tw,sit=0):
    """neck > trapezius > collarbone end > armpit > ribs > waist > pelvis"""
    fem=S.get('fem');y=lambda v:v-sy;sl=S.get('slope',2.2);sw=1.6*sin(t*2.6);wd=lambda s:s # right side then mirrored
    R=[(6,y(-143)),(cl*.52,y(-141+sl*.35)),(cl-.6,y(-138+sl*.6)),(cl+1.4,y(-132.5)),(cl+.4,-125),(rb+.8,-116),(wa+.4,-104)]
    if top in('coat','trench'):hem=-46 if top=='coat' else -34;B=[(hip+3.6,-88),(hip+8+sw,hem)]
    elif top=='dress':hem=-50;B=[(hip+1.4,-90),(hip+4.6,-76),(hip+9+sw,hem)]
    else:
        hem=-82 if top not in('shirt','jersey','tank') else -80;w2=hip+(3 if top in('puffer','hoodie') else 1.2);B=[(w2+bel,-91),(w2+bel*.9,hem)]
        if top=='puffer':R[5]=(rb+2.4,-116);R[6]=(wa+2.8,-103)
    if sit and top in('coat','trench','dress'):B=[(hip+2.4,-89),(hip+2.6,-80)]
    r=R+B;l=[(-x+(bel*.45 if i>5 else 0)-(sw*.8 if i==len(r)-1 and top in('coat','dress','trench') else 0),yy) for i,(x,yy) in enumerate(r)];return path(l[::-1]+r,True,.62)
def clav(c,cl,o,sy,col,hi,sl,a=1):
    # the two collarbones: S-curve from the sternum notch to the shoulder bone, with a small hollow above
    for h in(-1,1):
        q=[(o*.6+h*2.4,-133.4-sy),(o*.4+h*cl*.30,-135.6-sy+sl*.2),(h*cl*.62,-134.4-sy+sl*.5),(h*(cl-3.2),-136.4-sy+sl*.8)];c.drawPath(path([(x,y-1.5) for x,y in q],False,1),P(hi,1.5));c.drawPath(path(q,False,1),P(col,1.45));c.drawPath(path([(h*(cl-3.4),-138.4-sy+sl*.8),(h*(cl-.8),-136.6-sy+sl*.8),(h*(cl-1.2),-133.8-sy+sl*.8)],False,1),P(col,1.15))
def dress(p,c,S,who,top,o,back,t,wa,bl,tc,td,slv,sy):
    hem={'coat':-44,'trench':-32,'dress':-50}.get(top,-78)
    if back:
        c.drawPath(path([(0,-140),(.6,-110),(0,hem)],False,.6),P(td,1.4));c.drawPath(path([(-14,-134),(-9,-122),(-11,-112)],False,1),P(td,1.2));c.drawPath(path([(14,-134),(9,-122),(11,-112)],False,1),P(td,1.2)) # spine + shoulder blades
        if top=='puffer':[p.line([(-28,y),(0,y+2.4),(28,y)],td,1.6) for y in range(-128,-82,11)]
        if top in('coat','trench'):p.rr(-30,-108,60,5.4,1,dk(tc,.62),.9)
        return
    if top=='puffer':
        for h in(-1,1):
            j=path([(o+h*6.5,-146-sy),(o+h*8.5,-120),(o+h*9.5,-78),(h*36,-78),(h*36,-148-sy)]);c.drawPath(j,P(K,2.8));c.drawPath(j,P(tc))
            for y in range(-127,-82,11):p.line([(o+h*9.4,y),(h*17,y+2.6),(h*30,y+.4)],td,1.6);p.line([(o+h*11,y-6),(h*18,y-4)],lt(tc,.25),1.4)
            c.drawLine(o+h*8.5,-120,o+h*9.5,-80,P('f2c25a',1))
        p.line([(o-3,-122),(o-1,-112)],'d9d2da',1.2);p.line([(o+4,-104),(o+1,-94)],'d9d2da',1.2)
    elif top in('suit','blazer'):
        for h in(-1,1):j=path([(o+h*8,-147-sy),(o+h*5,-122),(o+h*1.2,-102),(o+h*2.6,-78),(h*42,-78),(h*42,-148-sy)]);c.drawPath(j,P(K,2.4));c.drawPath(j,P(tc));l=path([(o+h*7,-144-sy),(o+h*15.4,-131),(o+h*10.6,-127),(o+h*2,-103),(o+h*4.4,-122)]);c.drawPath(l,P(K,2));c.drawPath(l,P(lt(tc,.12)))
        p.oval(o+2.6,-95,1.2,1.2,K);p.oval(o+2.6,-88,1.2,1.2,K);c.drawRect(sk.Rect.MakeXYWH(11+o*.4,-122,7,1.8),P('f7f4f2'));p.line([(-13,-96),(-6,-98)],td,1.2);p.line([(8,-98),(14,-96)],td,1.2)
        if S.get('tie'):p.fill(path([(o-2.4,-139-sy),(o+2.4,-139-sy),(o+1.8,-134),(o+3.6,-110),(o,-104),(o-3.6,-110),(o-1.8,-134)]),S['tie'],1,dk(S['tie'],.7),(1,-1));[c.drawLine(o-3,-130+i*8,o+3,-127+i*8,P(lt(S['tie'],.4),1.2)) for i in range(3)]
    elif top in('coat','trench'):
        if top=='trench':
            for h in(-1,1):j=path([(o+h*6,-147-sy),(o+h*4,-122),(o+h*1,-106),(o+h*1.5,-30),(h*46,-30),(h*46,-148-sy)]);c.drawPath(j,P(K,2.4));c.drawPath(j,P(tc))
        c.drawLine(o+2,-128 if top=='coat' else -106,o+3,hem,P(K,1.8));p.rr(-32,-108,64,5.4,1,dk(tc,.62),.9);p.rr(o-2,-109,8,7.4,1.4,'f7dd8a' if top=='coat' else 'a9a3b5',1)
        for h in(-1,1):l=path([(o+h*2,-144-sy),(o+h*16,-136-sy),(o+h*13,-125),(o+h*3,-112)]);c.drawPath(l,P(K,2));c.drawPath(l,P(lt(tc,.14)));p.line([(h*9,-84),(h*15,-86)],td,1.6);p.line([(h*12,-70),(h*13.4,-50)],td,1.2)
        for y in((-98,-84,-70) if top=='coat' else (-97,-80,-63)):p.oval(o+7.4,y,1.4,1.4,K)
    elif top=='vest':
        v=path([(o-11,-147-sy),(o,-117),(o+11,-147-sy)]);c.drawPath(v,P(K,2.6));c.drawPath(v,P(S['under']));c.drawLine(o,-117,o+.4,-80,P(td,1.3))
        if S.get('tie'):p.fill(path([(o-2.2,-139-sy),(o+2.2,-139-sy),(o+3,-122),(o,-117),(o-3,-122)]),S['tie'],1)
        [p.oval(o+2.4,y,1.1,1.1,'f2c25a') for y in(-108,-99,-90)]
        if who=='kevin':[p.line([(-30,y),(30,y)],lt(tc,.25),1.4) for y in(-104,-99)]
    elif top=='cardigan':
        for h in(-1,1):j=path([(o+h*9,-148-sy),(o+h*3,-112),(o+h*2,-78),(h*42,-78),(h*42,-148-sy)]);c.drawPath(j,P(K,2.4));c.drawPath(j,P(tc));c.drawLine(o+h*9,-143-sy,o+h*3.2,-112,P(dk(tc,.7),2.4));[p.line([(h*x,-126),(h*x,-82)],dk(tc,.86),1) for x in(12,17,22)]
        [p.oval(o+3.4,y,1.4,1.4,'f0dfb0',.5) for y in(-108,-99,-90)]
    elif top in('plaid','pyjama'):
        for i in range(-4,6):c.drawLine(i*7,-148,i*7+bl*.2*i,-78,P(lt(tc,.25),1.5));(c.drawLine(-38,-140+(i+3)*8,42,-140+(i+3)*8,P(dk(tc,.6),1.7)) if top=='plaid' else 0)
        c.drawLine(o,-140,o+2,-80,P(K,1.5));[p.oval(o+3,y,1,1,'ffffff') for y in(-128,-117,-106,-95)];p.rr(8,-124,8,8,1,lt(tc,.12),.6)
    elif top=='hoodie':
        for h in(-1,1):p.line([(o+h*4,-136),(o+h*4.6,-120)],'ffffff',1.6)
        p.line([(-12,-84),(-8,-98),(10,-98),(14,-84)],td,1.6);p.line([(-15,-112),(-10,-108)],td,1.2)
    elif top=='shirt':
        n=path([(o-6,-147),(o,-124),(o+6,-147)]);c.drawPath(n,P(S['skin']));c.drawPath(n,mult('e2b8b4'));c.drawPath(path([(o-6,-147),(o,-124),(o+6,-147)],False),P(K,1.2));c.drawLine(o,-124,o+1,-78,P('b9b2c6',1.3));[p.oval(o+2.4,y,1,1,'b9b2c6') for y in(-114,-102,-90)];p.line([(-14,-118),(-8,-108)],'cfc8d8',1.5);p.line([(12,-104),(7,-94)],'cfc8d8',1.5)
    elif top=='dress':p.line([(-wa-3,-105),(0,-103),(wa+3,-105)],dk(tc,.6),2.6);[p.line([(x*.7,-100),(x*.9,-78),(x*1.2,-54)],td,1.3) for x in(-14,-5,6,15)]
    elif top in('jersey','tank'):
        c.drawLine(-18,-140,-17,-80,P(S['under'],2.4));c.drawLine(18,-140,17,-80,P(S['under'],2.4));p.line([(o-5,-124),(o-1,-124),(o-1,-104)],S['under'],3,0);p.line([(o+4,-124),(o+10,-124),(o+5,-104)],S['under'],3,0)
def collar(p,c,S,top,o,tc,td,back,cl,st):
    sk_=S['skin'];cb=dk(sk_,.68)
    if top in('dress','jersey','tank') and not back: # open neckline with visible collarbones
        q=path([(-cl*.80,-141),(o-cl*.62,-134),(o,-125 if top=='dress' else -128),(o+cl*.62,-134),(cl*.80,-141),(0,-145)],sm=.5);c.drawPath(q,P(sk_));p.cel(q,3.6,1,0)
        c.save();c.clipPath(q,IN,True);clav(c,cl,o,0,cb,'60ffffff',S.get('slope',2.2));c.restore()
        c.drawPath(path([(-cl*.80,-141),(o-cl*.62,-134),(o,-125 if top=='dress' else -128),(o+cl*.62,-134),(cl*.80,-141)],False,.5),P(K,1.2))
    if top=='puffer':
        for h in(-1,1):q=path([(o*.5+h*9.6,-128),(h*9.4+o*.3,-139),(h*11.4+o*.3,-149),(h*16.4,-147),(h*20,-137),(h*16.4,-129)],sm=.6);p.fill(q,lt(tc,.05));p.cel(q,3.2)
    elif top in('suit','blazer','shirt','plaid','cardigan','vest','pyjama'):
        u=S['under'] if top not in('plaid','pyjama') else tc
        sp_=5.2 if top=='shirt' else 0
        for h in(-1,1):q=path([(o*.8+h*sp_,-134-sp_*.2),(h*7.6+o*.3,-146),(h*(12+sp_*.6),-140.4),(h*(7+sp_)+o*.6,-129.6)]);p.fill(q,u,1.1);p.cel(q,2.4,0,0)
        if S.get('bow'):p.fill(path([(o-7,-139),(o,-136),(o+7,-139),(o+7,-131),(o,-134),(o-7,-131)]),S['bow'],1)
    elif top=='trench':
        for h in(-1,1):q=path([(o*.6+h*2,-132),(h*10.4+o*.3,-151),(h*16,-146),(h*17,-135)],sm=.4);p.fill(q,lt(tc,.10));p.cel(q,3)
    elif top=='hoodie':q=path([(-14,-134),(-13,-145),(0,-140),(13,-145),(14,-134),(0,-127)],sm=.8);p.fill(q,dk(tc,.9));p.cel(q,4)
    if S.get('scarf'):
        sc=S['scarf'];f=st.get('sway',0);q=path([(-14,-134),(-12.6,-145.6),(0,-140.6),(12.6,-145.6),(14,-134),(0,-127)],sm=.9);p.fill(q,sc);p.cel(q,4);q=path([(o+3,-132),(o+11,-133),(o+12+f*1.5,-106),(o+4+f*1.5,-105)],sm=.4);p.fill(q,sc);p.cel(q,2.4);[c.drawLine(o+4.5+f*1.3,-110-i*7,o+11.5+f*1.3,-111-i*7,P(lt(sc,.4),1.4)) for i in range(2)]
from animals import pigeon,dog
