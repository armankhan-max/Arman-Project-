"""python render.py still SHOT [u] out.png | sheet a b out.png | part f0 f1 out.mp4 [crf]"""
import os,sys,time,subprocess,functools,numpy as np,cv2,skia as sk
import comp,rig,timeline
from comp import Cam,ease,OWD,OHT
from fx import FN,PRE,LAST
from math import sin,cos,pi
from rig import CAST
FPS=25;L,TOTAL=timeline.build();SHOTS=timeline.shots(L,TOTAL);ENV=timeline.envelopes(L,TOTAL)
YOUNG=dict(CAST['nan'],hairc='8a4a34',glasses=0,old=0,hair='bob',top='e2574a')
def key(v,u):
    if isinstance(v,list) and v and isinstance(v[0],tuple):
        if isinstance(v[0][1],str):
            r=v[0][1]
            for k,x in v:
                if u>=k:r=x
            return r
        for (a,x),(b,y) in zip(v,v[1:]):
            if u<=b:return x+(y-x)*ease((u-a)/(b-a)) if u>=a else x
        return v[-1][1]
    return v
MV={'in':(0,0,.085,0),'out':(0,0,-.085,.085),'l':(-.06,0,.02,0),'r':(.06,0,.02,0),'up':(0,.05,.03,0),'still':(.012,0,.02,0),'shake':(0,0,.05,0)}
def camat(s,u,Z,x0,y0,t=0,T=0):
    d=(s['f1']-s['f0'])/FPS;mv=s['mv'];A=s['A'];name=s['plate'];c0=Cam(name)
    if A:p=A[0];q=at0(p['x']),p['y'],.9 if not isinstance(p.get('z0',0),list) else 2;fz=max(.7,c0.project(q)[3])
    else:
        z=c0.z[comp.PH//3:comp.PH*2//3,comp.PW//3:comp.PW*2//3];fz=float(max(.9,np.percentile(z,12)*1.6))
    fz=min(fz,14);mx,my,mz,m0=MV[mv];sp=min(1.25,.45+d*.16);uu=.55*u+.45*ease(u)
    tx=(mx*(uu-.5)*2*sp+.004*sin(T*.9))*fz;ty=(my*(uu-.5)*2*sp+.003*sin(T*1.13+1))*fz;tz=(m0*sp+mz*uu*sp)*fz
    # keep the real parallax small relative to the nearest thing in frame; the rest of the push is optical
    zn=near(name);soft=name.endswith('window') or name[:5]=='beach';c1=(.03 if soft else .10)*zn;c2=(.014 if soft else .055)*zn
    lost=max(0,tz-c1)/fz;tz=min(tz,c1);tx=max(-c2,min(c2,tx));ty=max(-c2,min(c2,ty))
    if lost>0:
        w0=1/max(1.0,Z);w1=w0*(1-lost);x0+=(w0-w1)/2;y0+=(w0-w1)/2;Z=1/w1
    shx=shy=0
    if mv=='shake':e=np.exp(-t*2.4) if s['line']=='d15' else .5;shx=16*e*sin(T*43);shy=13*e*sin(T*37+1)
    Z=max(1.0,Z)+.004;w=1-1/Z;return Cam(name,tx,ty,tz,Z,min(1,max(0,x0/w)),min(1,max(0,y0/w)),shx,shy),fz
@functools.lru_cache(None)
def near(n):return float(np.percentile(comp.plate(n)[1][::6,::6],1))
at0=lambda v:v[0][1] if isinstance(v,list) and v and isinstance(v[0],tuple) else v
def act(a,u):
    b={k:key(v,u) if k not in('look','lt','to','hands') else v for k,v in a.items()}
    if 'to' in b:b['x']+=(b['to'][0]-b['x'])*u;b['y']+=(b['to'][1]-b['y'])*u
    return b
FIT={}
def fit(s):
    """choose the crop (zoom, window) - and only then nudge/scale actors - so that every head stays in frame for the whole move"""
    if s['i'] in FIT:return FIT[s['i']]
    Z0=max(1.0,s.get('zoom',1)*s.get('zoom2',1));w=1-1/Z0;X0,Y0=s.get('cx',.5)*w,s.get('cy',.5)*w;A=[dict(a) for a in s['A']];mL,mR,mT,mB=.012,.988,.02,.995
    def boxes(A):
        o=[]
        for a in A:
            bb=[comp.headbox(camat(s,u,1,0,0)[0],act(a,u)) for u in((0,1) if not a.get('nofit') else ())]
            if a.get('to'):bb=bb[1:]
            o.append(None if not bb or bb[0] is None else (min(b[0] for b in bb)/OWD,min(b[1] for b in bb)/OHT,max(b[2] for b in bb)/OWD,max(b[3] for b in bb)/OHT))
        return o
    def solve(o):
        o=[b for b in o if b];Z=Z0
        if not o:return Z0,X0,Y0
        l,t,r,b=min(q[0] for q in o),min(q[1] for q in o),max(q[2] for q in o),max(q[3] for q in o)
        while Z>=1:
            q=1/Z;xl,xh=max(0,r-mR*q),min(1-q,l-mL*q);yl,yh=max(0,b-mB*q),min(1-q,t-mT*q)
            if xl<=xh+1e-6 and yl<=yh+1e-6:return Z,min(xh,max(xl,s.get('cx',.5)*(1-q))),min(yh,max(yl,s.get('cy',.5)*(1-q)))
            Z=round(Z-.02,3) if Z>1.02 or Z==1 else 1.0
        return None
    r=solve(boxes(A));n=0
    while r is None and n<14:
        for a,b in zip(A,boxes(A)):
            if not b:continue
            wd=b[2]-b[0]
            over=(mL-b[0]) if b[0]<mL else ((mR-b[2]) if b[2]>mR else 0)
            if over and abs(a.get('_mv',0))<(.5 if not a.get('z0') else .28):
                c=Cam(s['plate']);x,y,k,d=c.project((a['x'] if not isinstance(a['x'],list) else 0,a['y'],0));dx=max(-.12,min(.12,over*OWD/k));a['x']=a['x']+dx*(1 if c.R[0][0]>0 else -1);a['_mv']=a.get('_mv',0)+dx
            if b[3]>mB and b[1]>.25:
                c=Cam(s['plate']);F=-c.R[2];a['x']+=F[0]*.07 if not isinstance(a['x'],list) else 0;a['y']+=F[1]*.07
            elif b[1]<mT or b[3]>mB or (over and abs(a.get('_mv',0))>=.28):a['s']=a.get('s',1)*.965;a['z0']=a['z0']+.012 if a.get('z0') and not isinstance(a['z0'],list) and s['plate'].endswith('cribcu') and at0(a['pose']) in('stand','standpoint','bounce') else a.get('z0',0)
        n+=1;r=solve(boxes(A))
    if r is None:r=(1.0,0,0);print('NOFIT',s['i'],s['line'],[tuple(round(v,2) for v in b) if b else None for b in boxes(A)],flush=True)
    for a in A:a.pop('_mv',0)
    FIT[s['i']]=(r,A);return FIT[s['i']]
def draw(cv,s,f):
    t=(f-s['f0'])/FPS;d=(s['f1']-s['f0'])/FPS;u=min(1,t/max(.04,d));T=f/FPS;name=s['plate'];setn=name.split('.')[0]
    (Z,x0,y0),A=fit(s);cam,fz=camat(s,u,Z,x0,y0,t,T)
    cv.drawImage(comp.fromnp(cam.bg(fz,s.get('dof',.75 if A else .25))),0,0)
    fx=s['fx'];post=[];last=[]
    for n,p in fx:
        if n in PRE:FN[n](cv,t,u,d,p)
        else:(last if n in LAST else post).append((n,p))
    ln=L[s['line']];spk=timeline.BB.get(ln['id']) or timeline.WHO.get(ln['sp']);tl=0
    if ln['id'] in ENV:
        e=ENV[ln['id']];i=f-round(ln['t0']*FPS);tl=float(e[i]) if 0<=i<len(e) else 0
    acts=[]
    for a in A:
        b=act(a,u)
        tk=tl if (a['who']==spk or a.get('talkas')==ln['sp']) else 0
        if a.get('talkfake') and ln['sp']=='N':tk=max(0,sin(T*13)*.6+.35*sin(T*7.3))
        if b.get('k')=='young':b['kk']=1
        acts.append((cam.project((b['x'],b['y'],0))[3],b,tk))
    for _,b,tk in sorted(acts,key=lambda q:-q[0]):
        if b.get('kk'):
            sv=CAST['nan'];CAST['nan']=YOUNG
            try:comp.actor(cv,cam,setn,b,T,tk)
            finally:CAST['nan']=sv
        else:comp.actor(cv,cam,setn,b,T,tk)
    if s.get('skip'):t+=s['skip']
    for n,p in post:
        p=dict(p)
        if 'at' in p and isinstance(p['at'],list):p['at']=[x if not isinstance(x,str) else ln['d']*timeline.frac(ln['text'],x) for x in p['at']]
        if n in('notes','bubbles') and acts and not p.get('fix'):
            hb=comp.headbox(cam,next((b for _,b,_ in acts if b['who']==spk or b.get('talkas')==ln['sp']),acts[0][1]))
            if hb:
                dr=p.get('dir',1);r=hb[6]
                if n=='notes':p['x'],p['y']=hb[4]+dr*r*1.3,hb[5]-r*.35
                else:p['x'],p['y']=hb[4]+r*.7,hb[5]+r*.5
        rig.OW=2.7;cv.save();FN[n](cv,t,u,d,p);cv.restore();rig.OW=2.7
    comp.vignette(cv,.42)
    for n,p in last:FN[n](cv,t,u,d,p)
    if u is not None and t<.0:pass
def frame(surf,f):
    s=next(x for x in SHOTS if x['f0']<=f<x['f1']);cv=surf.getCanvas();cv.restoreToCount(1);cv.clear(0xff000000);draw(cv,s,f)
def overlaps():
    for s in SHOTS:
        if not s['A']:continue
        (Z,x0,y0),A=fit(s);cam=camat(s,.6,Z,x0,y0)[0];o=[]
        for a in A:
            b=act(a,.6);h=comp.headbox(cam,b)
            if h:o.append((cam.project((b['x'],b['y'],0))[3],b['who'],h,b.get('s',1)))
        o.sort(key=lambda q:q[0]);m=[]
        for i,(d,w,h,sc) in enumerate(o):
            if h[2]<20 or h[0]>OWD-20 or h[1]<-20:m.append(f'{w} OUT {[int(v) for v in h[:4]]}')
            if sc<.8:m.append(f'{w} s={sc:.2f}')
            if h[6]<62:m.append(f'{w} small {h[6]:.0f}')
            for d2,w2,h2,_ in o[:i]:
                ix=max(0,min(h[2],h2[2])-max(h[0],h2[0]))*max(0,min(h[3],h2[3])-max(h[1],h2[1]));f=ix/((h[2]-h[0])*(h[3]-h[1]))
                if f>.22:m.append(f'{w2} covers {w} {f:.0%}')
        if m:print(s['i'],s['line'],s['plate'],'; '.join(m))
def main():
    m=sys.argv[1]
    if m=='check':return overlaps()
    surf=sk.Surface(OWD,OHT)
    if m=='still':
        s=SHOTS[int(sys.argv[2])];u=float(sys.argv[3]);frame(surf,int(s['f0']+u*(s['f1']-s['f0']-1)));surf.makeImageSnapshot().save(sys.argv[4]);print(s['line'],s['cue'])
    elif m=='sheet':
        a,b=int(sys.argv[2]),int(sys.argv[3]);us=[float(x) for x in (sys.argv[5].split(',') if len(sys.argv)>5 else ['.6'])];im=[]
        for s in SHOTS[a:b]:
            for u in us:
                try:
                    frame(surf,int(s['f0']+u*(s['f1']-s['f0']-1)));x=surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kBGRA_8888_ColorType)[...,:3];x=cv2.resize(x,(480,270),interpolation=cv2.INTER_AREA)
                except Exception as e:
                    import traceback;print('ERR',s['i'],s['line'],repr(e)[:120],[q.strip()[:90] for q in traceback.format_exc().splitlines() if 'File' in q][-2:]);x=np.zeros((270,480,3),'u1')
                x=x.copy();cv2.putText(x,f"{s['i']} {s['line']}",(5,14),0,.45,(255,255,255),1);im.append(x)
        n=4
        while len(im)%n:im.append(np.zeros_like(im[0]))
        cv2.imwrite(sys.argv[4],np.vstack([np.hstack(im[i:i+n]) for i in range(0,len(im),n)]))
    elif m=='part':
        f0,f1,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{OWD}x{OHT}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-threads','1','-crf',sys.argv[5] if len(sys.argv)>5 else '14','-pix_fmt','yuv420p',out+'.tmp.mp4'],stdin=subprocess.PIPE);t0=time.time()
        for f in range(f0,f1):
            frame(surf,f);ff.stdin.write(surf.makeImageSnapshot().toarray(colorType=sk.ColorType.kBGRA_8888_ColorType).tobytes())
        ff.stdin.close();assert ff.wait()==0;os.rename(out+'.tmp.mp4',out);print(out,f1-f0,round((time.time()-t0)/(f1-f0),3),'s/frame',flush=True)
if __name__=='__main__':main()
