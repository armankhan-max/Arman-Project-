"""Shot engine. See GUIDE.md."""
import sys,os,json,re,math,subprocess,hashlib,importlib.util,glob,functools,random
import numpy as np, skia as sk, zlib
from rig import *
import props as PR, cam3d as C3
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FPS=24; PW,PH=2304,1296
# ================================================================ timeline
def script_lines():
    out=[]; sec=''
    for l in open(f'{W}/notes/script.txt'):
        l=l.rstrip('\n')
        if l.startswith('## '): sec=l[3]
        elif l and not l.startswith('#') and l.count('|')>=3:
            i,sp,note,tx=l.split('|',3); out.append(dict(id=i.strip(),spk=sp.strip(),note=note,text=tx.strip(),sec=sec))
    return out
@functools.lru_cache(1)
def timeline():
    L=script_lines(); vo={}
    try: vo={d['id']:d for d in json.load(open(f'{W}/vo/lines.json'))}
    except Exception: pass
    try: P=json.load(open(f'{W}/notes/pauses.json'))
    except Exception: P={}
    t=P.get('_start',.5); prev=None; D={}
    for l in L:
        v=vo.get(l['id'],{}); fixed=v.get('at'); dur=v.get('dur') or max(.6,len(l['text'].split())/2.75+.25)
        if prev:
            g=P['_section'] if prev['sec']!=l['sec'] else (P['_same'] if prev['spk']==l['spk'] else P['_change'])
            t+=P.get(prev['id'],g)
        if fixed is not None: t=fixed
        ws=v.get('words'); 
        if not ws: 
            w=l['text'].split(); c=[len(x)+1.5 for x in w]; s=sum(c); a=0; ws=[]
            for x,k in zip(w,c): ws.append([x,a/s*dur,(a+k)/s*dur]); a+=k
        env=v.get('env') or [0.55+.45*abs(math.sin(i*1.9))*(1 if any(a<=i/FPS<=b for _,a,b in ws) else 0) for i in range(int(dur*FPS)+1)]
        D[l['id']]=dict(l,start=t,end=t+dur,dur=dur,words=ws,env=env); t+=dur; prev=l
    D['_end']=t+P.get('_tail',4.5); return D
def when(s):
    """'a03' line start · 'a03.end' · 'a03:word' word start · 'a03:word#2' 2nd occurrence · any of them '+0.4' / '-0.2'"""
    if isinstance(s,(int,float)): return float(s)
    m=re.match(r"^([a-z]\d+[a-z]?)(\.end|:([A-Za-z'\-]+)(#\d+)?)?\s*([+-]\s*[\d.]+)?$",s.strip()); assert m,f'bad time {s}'
    D=timeline(); l=D[m[1]]; t=l['start']
    if m[2]=='.end': t=l['end']
    elif m[3]:
        k=m[3].lower().replace('-','').strip("'"); n=int(m[4][1:]) if m[4] else 1; hit=[w for w in l['words'] if re.sub(r"[^a-z']",'',w[0].lower()).strip("'").startswith(k)]
        assert len(hit)>=n,f'{s}: word not in {[w[0] for w in l["words"]]}'; t=l['start']+hit[n-1][1]
    return t+(float(m[5].replace(' ','')) if m[5] else 0)
# ================================================================ tracks
EASE=dict(smooth=smooth,back=back,lin=lambda x:clamp(x),out=lambda x:1-(1-clamp(x))**3,**{'in':lambda x:clamp(x)**3},grav=lambda x:clamp(x)**2,snap=lambda x:back(x,2.2),cut=lambda x:1. if x>=0 else 0.)
class Track:
    def __init__(s,v): s.v0=v; s.k=[]
    def key(s,t,v,d=.35,e='smooth'): s.k.append((t,v,d,e)); s.k.sort(key=lambda a:a[0])
    def at(s,t):
        v=s.v0
        for t0,v1,d,e in s.k:
            if t<t0: break
            x=EASE[e]((t-t0)/d if d>1e-6 else 1.); 
            if v is None or v1 is None: v=v1 if x>=.5 else v; continue
            if isinstance(v1,(int,float)): v=lerp(v,v1,x)
            else: v=tuple(lerp(a,b,x) for a,b in zip(v,v1))
        return v
NUM=dict(bndn=-1,bnd=0,bndl=1.,bndf=0,roll=0,sock=0,yaw=0,twist=0,hyaw=0,hpitch=0,hroll=0,lean=0,side=0,sway=0,shiftb=0,crouch=0,wind=0,bulge=0,alpha=1,lift=0,shsize=1,blur=0,squash=0,rot=0,seat=None,fwd=None,fside=9,flift=0,fpit=0,crown=1,fRf=0,fRu=0,fRp=0,fLf=0,fLu=0,fLp=0,wet=0,hem=0,gl=0,gly=0,glr=0,mark=0,marble=0,pink=0,stain=0,smear=0,smw=1,pack=0,tug=0,mud=0,flush=0,slv=0,armx=0,armh=0,pkt=0,red=0,foam=0,lidsq=1,gog=0,gogy=0)
FACE=[k for k in F0]
class ActorX:
    def __init__(s,sh,name,at=None,yaw=0,sit=None,emo='neutral',pose='rest',look=None,cast=None,scale=1,layer=0,order=None,px=None,ppm=None,speaker=None,jacket=False,legs=1,seed=0,shadow=1,feet=None,**kw):
        s.sh=sh; s.name=name; L=cast if isinstance(cast,Look) else LOOKS.get(cast or name) ; s.look=L; s.rig=Actor(name,L,seed); s.rig.jacket_on=jacket; s.scale=scale; s.layer=layer; s.order=order; s.legs=legs; s.shadow=shadow
        s.speaker=speaker or {'popmid':'POP','popyoung':'POP','fisher':'FISHERMAN','bell':'BELL'}.get(name,name.upper()); s.px=px; s.ppm=ppm; s.sit=sit; s.feet=feet
        if isinstance(at,str): at=sh.mark(at)
        s.pos=Track(tuple(at) if at is not None else (0,0,0)); s.tr={k:Track(v) for k,v in NUM.items()}; s.tr['yaw'].v0=yaw
        s.face={k:Track(EMO[emo][k]) for k in FACE}; p=POSE[pose]; s.arms={}; s.poles={}
        for h in'RL': s.arms[h]=Track(tuple(p[h][:3])+tuple(HAND[p[h][3]])+(p[h][4],)); s.poles[h]=Track(tuple(p.get('pole',(.45,-.2,-1))))
        s.posesh=Track(p.get('sh',0)); s.flags=[(-9,p)]; s.gaze=Track((0,0)); s.abs={'R':[],'L':[]}; s.props={'R':[(-9,None)],'L':[(-9,None)]}; s.walks=[]; s.jumps=[]; s.osc=[]; s.blinks=[]; s.mute=[]; s.lookkeys=[]; s.sitting=Track(0 if sit is None else 1)
        r=random.Random(s.rig.seed+int(sh.t0*10)); t=r.uniform(.4,2.2)
        while t<sh.dur+2: s.blinks.append(t); t+=r.uniform(1.6,4.4)
        if look is not None: s.lookkeys.append((-9,look,.01))
        if kw: s.do(-9,dur=.01,**kw)
    # ---- acting
    def do(s,t,dur=.35,ease='smooth',**k):
        """change anything at local time t: emo, pose, yaw, look, R=(out,up,fwd,shape,wrist), any numeric param, at=(x,y,z)"""
        t=s.sh.T(t)
        for a,v in k.items():
            if a=='emo':
                for f in FACE: s.face[f].key(t,EMO[v][f],min(dur,.22),'smooth')
            elif a=='pose':
                p=POSE[v]; e='back' if ease=='smooth' else ease
                for i,h in enumerate('RL'): s.arms[h].key(t+i*.04,tuple(p[h][:3])+tuple(HAND[p[h][3]])+(p[h][4],),dur,e); s.poles[h].key(t,tuple(p.get('pole',(.45,-.2,-1))),dur)
                s.posesh.key(t,p.get('sh',0),dur); s.flags.append((t,p)); s.flags.sort(key=lambda x:x[0])
            elif a in('R','L'):
                v=tuple(v)+(('relax',0) if len(v)==3 else (0,) if len(v)==4 else ()); s.arms[a].key(t,tuple(v[:3])+tuple(HAND[v[3]] if isinstance(v[3],str) else v[3])+(v[4],),dur,'back' if ease=='smooth' else ease)
            elif a in('poleR','poleL'): s.poles[a[-1]].key(t,tuple(v),dur)
            elif a=='look': s.lookkeys.append((t,v,dur)); s.lookkeys.sort(key=lambda x:x[0])
            elif a=='at': s.pos.key(t,tuple(s.sh.mark(v) if isinstance(v,str) else v),dur,ease)
            elif a=='sitting': s.sitting.key(t,v,dur)
            elif a in s.tr: s.tr[a].key(t,v,dur,ease)
            elif a in s.face: s.face[a].key(t,v,dur,ease)
            else: raise KeyError(a)
        return s
    def hold(s,t,hand,prop): s.props[hand].append((s.sh.T(t),prop)); s.props[hand].sort(key=lambda x:x[0]); return s
    def walk(s,t0,t1,to,run=False,stride=None,swing=1,turn=None):
        """planted-foot walk (or run) from the current spot to `to` (mark or xyz). Faces the travel direction; turns to yaw `turn` at the end."""
        t0,t1=s.sh.T(t0),s.sh.T(t1); a=s.pos.at(t0); b=tuple(s.sh.mark(to) if isinstance(to,str) else to); D=math.hypot(b[0]-a[0],b[1]-a[1]); y=s.sh.dir_yaw((b[0]-a[0],b[1]-a[1]))
        s.walks.append(dict(t0=t0,t1=t1,a=a,b=b,D=D,step=(stride or (.78 if run else .52))*s.look.h*s.scale,run=run,sw=swing)); s.pos.key(t0,b,t1-t0,'walk'); y0=s.tr['yaw'].at(t0); y=y0+((y-y0+180)%360-180)
        s.tr['yaw'].key(t0-.12,y,.3); 
        if turn is not None: s.tr['yaw'].key(t1-.12,turn,.35)
        return s
    def touch(s,t,hand,target,dur=.25,shape=None,wrist=None):
        """hand travels to a target and stays glued to it. target: world (X,Y,Z), fn(t)→world or ('px',x,y,zbody), or None to let go"""
        t=s.sh.T(t); s.abs[hand].append((t,target,dur)); s.abs[hand].sort(key=lambda x:x[0])
        if shape is not None: a=s.arms[hand].at(t); s.arms[hand].key(t+dur*.5,tuple(a[:3])+tuple(HAND[shape])+(wrist if wrist is not None else 0,),max(.08,dur*.5),'smooth')
        return s
    def tobody(s,tg,t):
        """target → body coordinates of this actor (exact on screen)"""
        if callable(tg): tg=tg(t)
        rx,ry,ppm,pi=s.root(t); k=ppm/100*s.look.h*s.scale; h=100/s.look.h/s.scale
        if tg[0]=='px': sx,sy,z=tg[1:4]
        else: X=s.pos.at(t); sx,sy=s.sh.project(*tg); f=s.sh.P[2,:3].copy(); f[2]=0; f/=np.linalg.norm(f)+1e-9; z=-((tg[0]-X[0])*f[0]+(tg[1]-X[1])*f[1])*h
        dx,dy=(sx-rx)/k,(sy-ry)/k; r=-math.radians(s.tr['rot'].at(t)); dx,dy=dx*math.cos(r)-dy*math.sin(r),dx*math.sin(r)+dy*math.cos(r); dy+=s._lift(t)
        return (dx,(-dy+z*math.sin(pi))/math.cos(pi),z)
    def _lift(s,t): return s.tr['lift'].at(t)*100
    def bone(s,what,t,off=(0,0,0)):
        """('px',x,y,z) of a bone (head neck chest pel shR elR wrR knR anR …) with an offset in body cm, for touch()"""
        kc=(t,s.scale,len(s.sh.props)); bc=getattr(s,'_bc',None)
        if bc is None or len(bc)>6: bc=s._bc={}
        if kc not in bc: s._nb=getattr(s,'_nb',0)+1; q=s.q(t); s._nb-=1; bc[kc]=(q,Actor(s.name,s.look,s.rig.seed).pose3d(q,1/24))
        q,B=bc[kc]; p=B[what]+np.array(off,float); rx,ry,ppm,pi=s.root(t); k=ppm/100*s.look.h*s.scale
        x,y=p[0]*k,-(p[1]*math.cos(pi)-p[2]*math.sin(pi)+q['lift'])*k; r=math.radians(s.tr['rot'].at(t)); return ('px',rx+x*math.cos(r)-y*math.sin(r),ry+x*math.sin(r)+y*math.cos(r),p[2]*s.look.h)
    def jump(s,t,h=.25,dur=.5): s.jumps.append((s.sh.T(t),h,dur)); return s
    def blink(s,t,eyes='RL',d0=.075,d1=.05,d2=.10):
        if not hasattr(s,'wk'): s.wk=[]
        s.wk.append((s.sh.T(t),eyes,d0,d1,d2)); return s
    def wob(s,t0,t1,param,amp,hz,phase=0): s.osc.append((s.sh.T(t0),s.sh.T(t1),param,amp,hz,phase)); return s
    def nod(s,t,n=1,amp=9): return s.wob(t,s.sh.T(t)+.36*n,'hpitch',amp,2.8,-1.57/1.57*0)
    def shake(s,t,n=2,amp=14): return s.wob(t,s.sh.T(t)+.4*n,'hyaw',amp,2.5)
    def laugh(s,t0,t1,amp=1.): s.wob(t0,t1,'bob',1.3*amp,5.2); s.wob(t0,t1,'hpitch',4*amp,2.6); return s
    def sob(s,t0,t1,amp=1.): s.wob(t0,t1,'bob',.9*amp,2.7); s.wob(t0,t1,'sh',2.4*amp,2.7,.6); return s
    def tremble(s,t0,t1,amp=.5): s.wob(t0,t1,'sway',amp,11); return s
    def flinch(s,t): s.do(t,dur=.09,ease='out',lean=-7,crouch=.05); s.do(s.sh.T(t)+.12,dur=.5,lean=0,crouch=0); return s
    def quiet(s,*ids): s.mute+=ids; return s
    # ---- evaluation
    def q(s,t):
        sh=s.sh; q=dict(t=t+sh.t0,legs=s.legs,round=0.,kneeout=.1,frontR=0,frontL=0,bob=0.,sh=0.)
        for k,v in s.tr.items(): q[k]=v.at(t)
        f={k:v.at(t) for k,v in s.face.items()}
        for k,v in f.items():
            if k=='hp': q['hpitch']+=v
            elif k=='sh': q['sh']+=v
            else: q[k]=v
        q['sh']+=s.posesh.at(t)
        if q['gl']>.5: q['eye']=min(q['eye'],1.04)   # pupils stay inside the glasses
        for h in'RL': a=s.arms[h].at(t); q['hand'+h]=list(a[:3]); q['shape'+h]=a[3:8]; q['wrist'+h]=a[8]; q['pole'+h]=s.poles[h].at(t)
        p=[x for x in s.flags if x[0]<=t][-1][1]
        if p.get('wave'): q['wristR']+=28*math.sin(t*13); q['handR'][0]+=4*math.sin(t*13-.5)
        if p.get('scr'): q['handR'][1]+=2*math.sin(t*22)
        q['footR']=(8,0,0); q['footL']=(8,0,0); q['fpitchR']=q['fpitchL']=0.
        if s.feet: q['footR'],q['footL']=s.feet
        si=s.sitting.at(t); q['sit']=None; q['sitk']=si
        if s.sit is not None:
            H=(s.sit if q['seat'] is None else q['seat'])*100/s.look.h/s.scale
            if si>.5 or True:
                stand=((s.look.leg*.97+2)*.985+6.5); q['sit']=lerp(stand-6,H,si); fw=s.look.leg*.52*si; drop=max(0,H-s.look.leg*.52)*si
                ft=s.feet or ((9,0,0),(9,0,0)); q['footR'],q['footL']=[(lerp(8,q['fside'],si) if not s.feet else a[0],a[1]+q['flift']*si,a[2]+(fw if q['fwd'] is None else q['fwd']*si)) for a in ft]; q['fpitchR']=q['fpitchL']=q['fpit']*si
        # idle life
        n=lambda w,ph:math.sin((t+sh.t0)*w+s.rig.seed*ph); q['hyaw']+=1.4*n(.9,1.1)+.8*n(2.3,.7); q['hpitch']+=.9*n(1.2,.4); q['hroll']+=.9*n(.7,2.2); q['sway']+=.9*n(.8,1.9)*(1-si)
        # gaze
        gx=gy=0.
        for i,(tk,target,d) in enumerate(s.lookkeys):
            if tk>t: break
            g=sh.gaze_of(s,target,t); x=smooth((t-tk)/max(d*.5,.05)); gx,gy=lerp(gx,g[0],x),lerp(gy,g[1],x)
        hx=clamp(gx,-1,1)*30; xh=0
        # head follows gaze slower than eyes
        gh=[0.,0.]
        for tk,target,d in s.lookkeys:
            if tk>t: break
            g=sh.gaze_of(s,target,t); x=smooth((t-tk-.06)/max(d*1.2,.1)); gh=[lerp(gh[0],g[0],x),lerp(gh[1],g[1],x)]
        q['hyaw']+=gh[0]*26; q['hpitch']+=-gh[1]*16; q['gx']=clamp(gx*9,-10,10)+.6*n(3.1,.3)*(n(.5,3)>.3); q['gy']=clamp(gy*7,-8,7)
        # blink
        q['blink']=max([0]+[math.sin(math.pi*clamp((t-b)/.17)) for b in s.blinks if 0<=t-b<.17])
        # written blinks and winks: (time, eyes, closing, held, opening)
        q['lidR']=q['lidL']=0.
        for (b,w_,d0,d1,d2) in getattr(s,'wk',()):
            u=t-b
            if 0<=u<d0+d1+d2:
                v=smooth(u/d0) if u<d0 else 1. if u<d0+d1 else 1-smooth((u-d0-d1)/d2)
                for h in w_: q['lid'+h]=max(q['lid'+h],v)
        # voice
        amp,rnd,cl,slow=sh.voice(s,t)
        if amp is not None:
            o=clamp(amp*(.62 if s.name not in('coach','viewer') else .9)); q['mopen']=max(q['mopen']*.35,o*(1-cl)); q['round']=rnd; q['mw']*=1+.12*(1-rnd); q['hpitch']-=5*slow; q['browh']+=2.2*slow; q['lean']+=1.5*slow; q['hroll']+=2*math.sin(t*3.1+s.rig.seed)*slow
            for h in'RL':
                if abs(q['hand'+h][1]+43)<3: q['hand'+h][2]+=7*slow; q['hand'+h][1]+=6*slow
        if amp is None:   # strict lip-sync: closed mouth while somebody else is talking
            if any(l['start']-.05<=t+sh.t0<=l['end']+.05 for k_,l in timeline().items() if k_!='_end'): q['mopen']=min(q['mopen'],getattr(s,'mcap',.10)); q['teeth']=q.get('teeth',0)
        for (a,b,k,am,hz,ph) in s.osc:
            if a<=t<=b: q[k]=q.get(k,0)+am*math.sin((t-a)*hz*2*math.pi+ph)*min(1,(t-a)/.08,(b-t)/.12)
        # gravity: jumps
        lift=q['lift']*100
        for (tj,h,d) in s.jumps:
            u=t-tj
            if -.16<u<0: q['crouch']+=.30*smooth((u+.16)/.16)
            elif 0<=u<d: x=u/d; lift+=400*h*x*(1-x); q['fpitchR']=q['fpitchL']=-35*math.sin(math.pi*min(1,x*1.5)); q['wind']+=0
            elif d<=u<d+.32: x=(u-d)/.32; q['crouch']+=.34*math.sin(math.pi*x**.6)*(1-x*.4)
        q['lift']=lift
        for h in'RL': f_=q['foot'+h]; q['foot'+h]=(f_[0],f_[1]+q['f'+h+'u'],f_[2]+q['f'+h+'f']); q['fpitch'+h]+=q['f'+h+'p']
        for h in'RL':
            cur=None; w=0.
            for i,(tk,tg,d) in enumerate(() if getattr(s,'_nb',0) else s.abs[h]):
                if tk>t: break
                x=smooth((t-tk)/max(d,1e-3))
                if tg is None: w*=1-x
                else:
                    b=np.array(s.tobody(tg,t),float); cur=b if cur is None or w<.02 else lerp(cur,b,x); w=lerp(w,1,x)
            if cur is not None and w>.001: q['abs'+h]=cur; q['absw'+h]=w
        # walking bones
        for w in s.walks:
            if not(w['t0']-.02<=t<=w['t1']+.02) or w['D']<.01 or t>w.get('cut',1e9): continue
            d=w['D']*walkease((t-w['t0'])/(w['t1']-w['t0']),w['D']/w['step']); st=w['step']; S=w['D']; amp=clamp(min(d/st*1.6,(S-d)/st*1.6)); 
            ph=d/(2*st); cm=100/s.look.h/s.scale; duty=.42 if w['run'] else .60
            for h,o in(('R',0.),('L',.5)):
                p=ph+o; cy=math.floor(p); fr=p-cy; hs=(cy-o)*2*st; mid=duty/2*2*st
                if fr<duty: fd=hs+mid-d; lift_=0; k=fr/duty; pit=lerp(16,0,smooth(k/.18)) if k<.18 else (-38*smooth((k-.68)/.32) if k>.68 else 0)
                else:
                    k=(fr-duty)/(1-duty); fd=lerp(hs+mid-d,hs+2*st+mid-d,smooth(k)); lift_=math.sin(math.pi*k)**.8*(15 if w['run'] else 7.5); pit=lerp(-38,16,smooth(k))
                    if w['run']: lift_+=10*math.sin(math.pi*min(1,k*1.4))
                heel=max(0,math.sin(math.radians(-min(0,pit))))*8.5
                q['foot'+h]=(6.5,(lift_+heel)*amp,fd*cm*amp); q['fpitch'+h]=pit*amp
            c2=math.cos(ph*4*math.pi+(-1.2 if not w['run'] else .4)); q['bob']+=(-1.9 if not w['run'] else 3.4)*c2*amp-(1.6*amp); s2=math.sin(ph*2*math.pi+.5)
            q['sway']+=1.4*s2*amp; q['twist']+=7*math.cos(ph*2*math.pi)*amp*w['sw']; q['hyaw']-=5*math.cos(ph*2*math.pi)*amp*w['sw']; q['lean']+=(13 if w['run'] else 4)*amp; q['hroll']+=1.5*s2*amp; yy=(q['yaw']+180)%360-180; cheat=clamp((abs(yy)-45)/45)*(1 if abs(yy)<130 else 0)*(1 if yy>0 else -1)*amp; q['hyaw']-=26*cheat; q['twist']-=14*cheat; q['hpitch']+=1.6*c2*amp
            sw=math.cos(ph*2*math.pi-.15)*amp*w['sw']
            for h,sg in(('R',-1),('L',1)):
                if abs(q['hand'+h][1]+43)<8 or w['run']:
                    if w['run'] : q['hand'+h]=[lerp(q['hand'+h][0],4,amp),lerp(q['hand'+h][1],-20+10*sg*sw,amp),lerp(q['hand'+h][2],6+22*sg*sw,amp)]; q['shape'+h]=HAND['fist']
                    else: q['hand'+h][2]+=17*sg*sw; q['hand'+h][1]+=4*abs(sw)
        return q
    def root(s,t):
        """→ (px,py,ppm,pitch) in plate pixels"""
        if s.px is not None: return s.px[0],s.px[1],s.ppm,.10
        X=s.pos.at(t); x,y=s.sh.project(*X); ppm=s.sh.ppm(*X); return x,y,ppm,s.sh.pitch(*X)
    def point(s,what,t):
        """plate-pixel position of 'head','pocket','handR','handL','chest','feet' at local time t (static pose estimate)"""
        t=s.sh.T(t); surf=sk.Surface(4,4); r=Actor(s.name,s.look,s.rig.seed); r.jacket_on=s.rig.jacket_on; x,y,ppm,pi=s.root(t); k=ppm/100*s.look.h*s.scale; q=s.q(t); r.draw(surf.getCanvas(),q,Light(),pitch=pi)
        if what=='feet': return x,y
        p=r.info.get(what) or r.info['chest']; return x+p[0]*k,y+(p[1]-q['lift'])*k
def walkease(x,n):
    x=clamp(x); e=clamp(.9/max(n,1.8),.06,.4); # trapezoid speed profile
    v=1/(1-e)
    if x<e: return v*x*x/(2*e)
    if x>1-e: return 1-v*(1-x)**2/(2*e)
    return v*(x-e/2)
EASE['walk']=lambda x:clamp(x) # replaced per walk below
_VIS=dict(o=1,u=1,w=1,q=.8,r=.35); _CL=dict(m=1,b=1,p=1,f=.75,v=.75)
# ================================================================ shots
SHOTS=[]
def shot(name,start,speed=1):
    def deco(f): SHOTS.append(dict(name=name,start=start,fn=f)); return f
    return deco
def Track2(camk):
    tr=Track(camk[0][1]); [tr.key(a,b,max(d,1e-6),e) for a,b,d,e in camk[1:]]; return tr
class Shot:
    def __init__(s,d,t0,t1):
        s.name=d['name']; s.t0,s.t1=t0,t1; s.dur=t1-t0; s.actors=[]; s.props=[]; s.P=None; s.meta={}; s.img=None; s.layers={}; s.blur=0; s.camk=[]; s.shakes=[]; s.hand=1.0; s.lightfn=None; s.fades=[]; s.gradecol=None; s.sfxs=[]; s.par=.05; s.bg=None; s.vig=.13; s.bloom=.10; s.vm=None; s.flip=False; s.plate_grade=None; s.dk=[]; s.c3=1.; s.focus=None; s._zf=None; s.cx0=0.
        d['fn'](s)
        for a in s.actors:
            for w in a.walks: # exact trapezoid easing for the root track
                nm=f"walk{w['D']/w['step']:.3f}"; EASE[nm]=(lambda n:(lambda x:walkease(x,n)))(w['D']/w['step'])
                a.pos.k=[(t,v,dd,nm if e=='walk' and abs(t-w['t0'])<1e-6 else e) for t,v,dd,e in a.pos.k]
    def T(s,x):
        """time → seconds inside this shot. Strings are script anchors, numbers are already local"""
        return when(x)-s.t0 if isinstance(x,str) else float(x)
    # ---- set
    def plate(s,name,blur=0,fg=True,grade=None):
        base=next((d for d in(f'{W}/plates',f'{W}/build/b',f'{W}/build/la') if os.path.exists(f'{d}/{name}.png') and os.path.exists(f'{d}/{name}.json')),f'{W}/plates') # low-res previews until the final plate lands
        if '/build/' in base: PREV.append(name)
        s.img=load(f'{base}/{name}.png'); s.blur=blur; s.plate_grade=grade; s.pname=name
        try: s.meta=json.load(open(f'{base}/{name}.json')); s.P=np.array(s.meta['P'],float)
        except Exception as e: print('no json',name,e)
        pv=f"{base}/{name.replace('midc','mid')}_vm.png"; s.vm=load(pv) if os.path.exists(pv) else None
        s.fg=[]; s.fgp=[]; s.path=f'{base}/{name}.png'
        if fg:
            for suf in('_fg','_fg2','_fg3'):
                p=f'{base}/{name}{suf}.png'
                if os.path.exists(p): s.fg.append(load(p)); s.fgp.append((p,suf[1:]))
        l=s.meta.get('light',{}); f=lambda k,d:tuple(l.get(k) or d)
        rs=l.get('rim_side',0); s.L0=dict(dir=f('dir',(-.6,-.8)),shade=soft(f('shade',(.74,.66,.89))),tint=f('tint',(1,1,1)),rim=l.get('rim')); return s
    def color_bg(s,c1,c2=None): s.bg=(c1,c2 or c1); s.L0=dict(dir=(-.6,-.8),shade=(.74,.66,.89),tint=(1,1,1),rim=None); s.fg=[]; return s
    def light(s,**k):
        """override / animate the light: dir, shade, tint, rim, amount; or fn=lambda t: dict(...)"""
        if 'fn' in k: s.lightfn=k['fn']
        else: s.L0.update(k)
        return s
    def getlight(s,t):
        d=dict(s.L0)
        if s.lightfn: d.update(s.lightfn(t))
        return Light(**d)
    def mark(s,n):
        m=s.meta.get('marks',{}); assert n in m,f'{s.name}: mark {n} not in {list(m)}'; return tuple(m[n])
    def project(s,X,Y,Z=0.): v=s.P@np.array([X,Y,Z,1.]); return float(v[0]/v[2]),float(v[1]/v[2])
    def ppm(s,X,Y,Z=0.): a=s.project(X,Y,Z); b=s.project(X,Y,Z+1); return math.hypot(a[0]-b[0],a[1]-b[1])
    def campos(s): M=s.P[:,:3]; return -np.linalg.solve(M,s.P[:,3])
    def pitch(s,X,Y,Z=0.): C=s.campos(); return clamp(math.atan2(C[2]-(Z+.8),math.hypot(C[0]-X,C[1]-Y)),-.25,.9)
    def dir_yaw(s,d):
        """world direction (dx,dy) → yaw relative to the camera (0 = toward camera, 90 = screen right)"""
        if s.P is None: return 90 if d[0]>0 else -90
        f=s.P[2,:3].copy(); f[2]=0; f/=np.linalg.norm(f)+1e-9; r=np.array([f[1],-f[0],0]); 
        a=s.P[0,:3]-s.P[2,:3]*PW/2; 
        if np.dot(a[:2],r[:2])<0: r=-r
        return math.degrees(math.atan2(d[0]*r[0]+d[1]*r[1],-(d[0]*f[0]+d[1]*f[1])))
    # ---- people
    def actor(s,name,at=None,**k): a=ActorX(s,name,at,**k); s.actors.append(a); return a
    def get(s,n): return next((a for a in s.actors if a.name==n),None)
    def gaze_of(s,a,target,t):
        if target in(None,'cam'): return (0.,0.)
        if target=='down': return (0.,-.9)
        if target=='up': return (0.,.9)
        if isinstance(target,(tuple,list)): return tuple(target)
        fx=0
        b=s.get(target) if isinstance(target,str) else None; x,y,p,_=a.root(t); hy=y-p*a.look.h*a.scale*1.3
        if b: x2,y2,p2,_=b.root(t); y2=y2-p2*b.look.h*b.scale*1.3; 
        else: raise KeyError(f'look target {target}')
        ang=clamp((x2-x)/(p*.9),-1.,1.); ya=a.tr['yaw'].at(t)/60. # already turned body needs less
        return (clamp(ang*1.25-ya,-1.1,1.1),clamp(-(y2-hy)/(p*1.4),-1,1))
    def voice(s,a,t):
        tt=t+s.t0; D=timeline()
        for l in _spk().get(a.speaker,[]):
            if l['start']-.03<=tt<=l['end']+.05 and l['id'] not in a.mute:
                i=(tt-l['start'])*FPS; E=l['env']; g=lambda j:E[int(clamp(j,0,len(E)-1))]; am=lerp(g(math.floor(i)),g(math.floor(i)+1),i-math.floor(i)); sl=np.mean([g(i+j) for j in range(-5,6)]); u=tt-l['start']; r=c=0.
                for w,x,y in l['words']:
                    if x<=u<=y:
                        lt=re.sub('[^a-z]','',w.lower()) or 'a'; k=(u-x)/max(.02,y-x)*len(lt); ch=lt[int(min(k,len(lt)-1))]; r=_VIS.get(ch,0); c=_CL.get(ch,0)*(1-abs((k%1)-.5)*.8); break
                return float(am),r,c,float(sl)
        return None,0,0,0
    # ---- props / overlays : fn(canvas,t)
    def prop(s,fn,layer='mid',t0=None,t1=None):
        """layer: 'back' behind actors · 'mid' in front of actors, behind the fg plate · 'front' over fg (all in plate pixels) · 'screen' 1920x1080 overlay"""
        s.props.append((layer,fn,-1 if t0 is None else s.T(t0),1e9 if t1 is None else s.T(t1))); return s
    # ---- camera
    def cam(s,t,x=.5,y=.5,z=1.,dur=0,ease='smooth',rot=0):
        """centre (x,y) as a fraction of the plate, or plate pixels if >1.5; z=1 shows the full plate, 1.2 = native pixels. first call = start framing; later calls move over dur"""
        x=x/PW if x>1.5 else x; y=y/PH if y>1.5 else y; s.camk.append((s.T(t),(x,y,math.log(z),rot),dur,ease)); return s
    def push(s,z0=1.06,z1=1.16,x=.5,y=.5,x1=None,y1=None): s.cam(0,x,y,z0); s.cam(0,x if x1 is None else x1,y if y1 is None else y1,z1,dur=s.dur,ease='lin'); return s
    def dolly(s,t,dx=0,dy=0,dz=0,dur=0,ease='smooth'):
        s._dol=1
        """a real camera move in metres: right, up, forward (on top of the automatic one). First call = start position"""
        s.dk.append((s.T(t),(dx,dy,dz),dur,ease)); return s
    def zfocus(s):
        """depth of the main person: this plane stays still, the room moves around it"""
        if s._zf is None:
            P,f,cx,cy=C3.intr(s.P0); A=[a for a in s.actors if not getattr(a,'onlymir',False)]; a=s.get(s.focus) if isinstance(s.focus,str) else None
            a=a or next((a for a in A if a.px is not None),None) or next((a for a in A if a.name=='tum'),None) or (A[0] if A else None); zf=None
            if isinstance(s.focus,(int,float)): zf=float(s.focus)
            elif a is not None and a.px is not None: zf=f/a.ppm
            elif a is not None: zf=float(P[2]@np.array([*a.pos.at(s.dur*.5),1.]))
            if zf is None or zf<.25:
                z=C3.dzmap(s.pname,'z',tuple(P.ravel())); zf=float(1/np.median(z[120:400,150:620])) if z is not None else 4.
            zs=[math.exp(Track2(s.camk).at(t)[2]) for t in np.linspace(0,s.dur,9)] if s.camk else [1.06,1.12]; xs=[Track2(s.camk).at(t)[:2] for t in(0,s.dur)] if s.camk else [(.5,.5)]*2
            s._zf=(min(max(zf,.5),12.),f,min(zs),((xs[0][0]+xs[1][0])/2,(xs[0][1]+xs[1][1])/2),(zlib.crc32(s.name.encode())%628)/100)
        return s._zf
    def eye(s,t):
        """camera offset (m) and the matrices for this moment"""
        zf,f,zm,(x0,y0),ph=s.zfocus(); cx,cy,z,r=s.camat(t); k=clamp(z*PW/1920/zm,1.,1.75); T=t+s.t0; g=s.c3
        dz=zf*(1-1/k)*.85*g; lim=.20*zf; dx=clamp((cx/PW-x0)*PW*zf/f*.6,-lim,lim)*g; dy=clamp(-(cy/PH-y0)*PH*zf/f*.35,-lim*.5,lim*.5)*g; w=.011*zf*g*s.hand
        dx+=w*math.sin(T*.62+ph); dy+=.5*w*math.sin(T*.83+ph*2)
        if s.dk:
            tr=Track(s.dk[0][1]); [tr.key(a,b,max(d,1e-6),e) for a,b,d,e in s.dk[1:]]; v=tr.at(t); dx+=v[0]; dy+=v[1]; dz+=v[2]
        return dx,dy,dz
    def safe(s):
        """how much of the written camera move fits on this plate (1 = all of it)"""
        if getattr(s,'_safe',None) is None:
            zf=s.zfocus()[0]; T_=np.linspace(0,s.dur,7); ok=0.
            lim=.004 if s.blur<4 else .012
            for g in(1.,.85,.7,.55,.42,.3,.2,.1,.05):
                good=True
                for t in T_:
                    d=tuple(v*g for v in s.eye(t)); d=(-d[0],d[1],d[2]) if s.flip else d; Pn,A,b=C3.shift(s.P0,d,zf); cx,cy,z,r=s.camat(t); w,h=960/z,540/z; x0,x1=cx-w,cx+w; (x0,x1)=(PW-x1,PW-x0) if s.flip else (x0,x1)
                    if not C3.inside(s.pname,Pn,A,b,(max(0,x0),max(0,cy-h),min(PW,x1),min(PH,cy+h))): good=False; break
                    if t in(T_[0],T_[3],T_[-1]) and C3.rough(s.pname,tuple(np.asarray(s.P0).ravel()),A,b,(max(0,x0),max(0,cy-h),min(PW,x1),min(PH,cy+h)))>lim: good=False; break
                if good: ok=g; break
            s._safe=ok
        return s._safe
    def shake(s,t,amp=14,dur=.4): s.shakes.append((s.T(t),amp,dur)); return s
    def camat(s,t):
        k=s.camk or [(0,(.5,.5,math.log(1.06),0),0,'smooth'),(0,(.5,.5,math.log(1.12),0),s.dur,'lin')]
        tr=Track(k[0][1]); [tr.key(a,b,max(d,1e-6),e) for a,b,d,e in k[1:]]; x,y,z,r=tr.at(t); z=math.exp(z)
        h=s.hand; T=t+s.t0; x+=h*(.0011*math.sin(T*.9)+.0006*math.sin(T*2.1+1))/z; y+=h*(.0013*math.sin(T*.7+2)+.0006*math.sin(T*1.9))/z; r+=h*.10*math.sin(T*.6+.5)
        for a,am,d in s.shakes:
            if 0<=t-a<d: k=(1-(t-a)/d)**2; x+=am*k*math.sin((t-a)*71)/PW/z; y+=am*k*math.cos((t-a)*83)/PH/z
        sr=abs(math.sin(math.radians(r))); ex=sr*.5*PH/PW+.0015; ey=sr*.5*PW/PH+.0015; z=max(z,1+2*max(ex,ey)); mx=min(.5,(.5+ex)/z); my=min(.5,(.5+ey)/z); x=clamp(x,mx,1-mx); y=clamp(y,my,1-my); return x*PW,y*PH,z*1920/PW,r
    def sfx(s,t,name,gain=0.): s.sfxs.append((s.t0+s.T(t),name,gain)); return s
    def fade(s,t0,t1,a0=0,a1=1,col='0d0820'): s.fades.append((s.T(t0),s.T(t1),a0,a1,col)); return s
    def grade(s,**k): s.gradecol=k; return s  # sat=1, tint=(r,g,b), contrast=1, sepia=0..1
    # ---- drawing
    def frame(s,c,t):
        s.now=t; s.AB=None; P0=s.P
        if getattr(s,'retime',None): t=s.retime(t)
        if s.img is not None and s.P is not None and s.c3>0 and not getattr(s,'mir',False):
            s.P0=P0; g=s.safe(); d=tuple(v*g for v in s.eye(t)); d=(-d[0],d[1],d[2]) if s.flip else d; Pn,A,b=C3.shift(P0,d,s.zfocus()[0]); s.AB=(Pn,A,b); s.P=C3.moveP(Pn,A,b)
        try: s.frame_(c,t)
        finally: s.P=P0
    def bgimg(s,path,name,key,small):
        Pn,A,b=s.AB if s.AB else (np.zeros((3,4)),None,None); return C3.warped(path,name,key,Pn,A,b,s.blur,s.flip)
    def frame_(s,c,t):
        small=c.getBaseLayerSize().width()<64
        L=s.getlight(t); cx,cy,z,r=s.camat(t); c.save(); c.translate(960,540); c.scale(z,z); c.rotate(r); c.translate(-cx,-cy)
        if s.img is not None:
            p=sk.Paint(); 
            if s.plate_grade: p.setColorFilter(cmat(**s.plate_grade))
            c.save(); 
            if s.flip: c.translate(PW,0); c.scale(-1,1)
            small or c.drawImageRect(s.bgimg(s.path,s.pname,'z',small),sk.Rect.MakeWH(PW,PH),sk.SamplingOptions(sk.CubicResampler.Mitchell()) if z>1.02 else sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear),p); c.restore()
        elif s.bg: c.drawRect(sk.Rect.MakeLTRB(-400,-400,PW+400,PH+400),sk.Paint(Shader=sk.GradientShader.MakeLinear([(0,0),(0,PH)],[hexc(x).toColor() for x in s.bg])))
        def P_(layer):
            for l,fn,a,b in s.props:
                if l==layer and a<=t<=b: c.save(); fn(c,t); c.restore()
        if s.vm is not None:
            ox,oy,rt=s.vmfn(t) if getattr(s,'vmfn',None) else (0,0,0); bx,by=s.project(1.42,1.1,0); p=sk.Paint()
            if s.blur: p.setImageFilter(sk.ImageFilters.Blur(s.blur,s.blur,sk.TileMode.kDecal))
            c.save(); c.translate(bx+ox,by+oy); c.rotate(rt); c.translate(-bx,-by); c.drawImageRect(s.vm,sk.Rect.MakeWH(PW,PH),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear),p); c.restore()
        P_('back')
        if getattr(s,'mir',False): s.reflect(c,t,L); P_('back2')
        A=sorted(s.actors,key=lambda a:a.order if a.order is not None else a.root(t)[1])
        for a in A:
            if a.shadow and a.layer==0: s.floorshadow(c,a,t,L)
        for a in A:
            if a.layer==0: s.drawactor(c,a,t,L)
        P_('mid')
        for i,im in enumerate(s.fg):
            for a in A:
                if a.layer==10+i: s.drawactor(c,a,t,L)
            P_(f'mid{i}'); p=sk.Paint()
            if s.plate_grade: p.setColorFilter(cmat(**s.plate_grade))
            small or c.drawImageRect(s.bgimg(s.fgp[i][0],s.pname,s.fgp[i][1],small),sk.Rect.MakeWH(PW,PH),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear),p)
        P_('front')
        for a in A:
            if a.layer==1: s.drawactor(c,a,t,L)
        P_('top'); c.restore(); P_('screen')
        for a,b,x,y,col in s.fades:
            v=lerp(x,y,clamp((t-a)/max(b-a,1e-3))) if t>=a else (x if a<=0 else 0)
            if v>.002: c.drawRect(sk.Rect.MakeWH(1920,1080),fill(col,v))
    def drawactor(s,c,a,t,L):
        al=a.tr['alpha'].at(t)
        if al<=.01 or getattr(a,'onlymir',False) or s.behind(a,t): return
        x,y,ppm,pi=a.root(t); q=a.q(t); k=ppm/100*a.look.h*a.scale
        for h in'RL': pr=[p for tt,p in a.props[h] if tt<=t][-1]; q['prop'+h]=pr
        tint=L.tint; bl=a.tr['blur'].at(t); need=al<.99 or tint!=(1,1,1) or bl>.1
        if need:
            p=sk.Paint(); p.setAlphaf(min(1,al)); p.setColorFilter(sk.ColorFilters.Matrix([tint[0],0,0,0,0, 0,tint[1],0,0,0, 0,0,tint[2],0,0, 0,0,0,1,0]))
            if bl>.1: p.setImageFilter(sk.ImageFilters.Blur(bl,bl))
            m=k*95; c.saveLayer(sk.Rect.MakeLTRB(x-m*2.6,y-m*3.2,x+m*2.6,y+m*2.2),p)
        mb=a.tr['marble'].at(t)
        if mb>.01:
            g=lambda i,j:lerp(1. if i==j else 0.,(.30,.52,.12)[j]*.62,mb); p=sk.Paint(); p.setColorFilter(sk.ColorFilters.Matrix([g(0,0),g(0,1),g(0,2),0,.40*mb, g(1,0),g(1,1),g(1,2),0,.40*mb, g(2,0),g(2,1),g(2,2),0,.45*mb, 0,0,0,1,0])); c.saveLayer(None,p)
        c.save(); cp_=a.clipp(t) if getattr(a,'clipp',None) else None
        if cp_ is not None: c.clipPath(cp_,sk.ClipOp.kIntersect,True)
        c.translate(x,y); c.rotate(a.tr['rot'].at(t)); sq=a.tr['squash'].at(t); c.scale(k*(1+sq*.5),k*(1-sq)); c.translate(0,-q['lift']); (c.clipRect(sk.Rect.MakeLTRB(-400,-500,400,a.clipdn),True) if getattr(a,'clipdn',None) is not None else None); a.rig.draw(c,q,L,pitch=pi,ol=clamp(3.4/k,1.05*min(1,13/k),1.9)); c.restore()
        if mb>.01:
            q3=random.Random(5); hy=-175*k
            for i in range(17):
                x0,y0=q3.uniform(-60,60)*k,q3.uniform(-185,-4)*k; pts=[(x+x0,y+y0)]
                for j in range(5): x0+=q3.uniform(-13,16)*k; y0+=q3.uniform(-15,17)*k; pts.append((x+x0,y+y0))
                p2=stroke('8f93b8',q3.uniform(.5,1.7)*k,.8*mb); p2.setBlendMode(sk.BlendMode.kSrcATop); c.drawPath(spline(pts,False),p2)
            c.restore()
        if need: c.restore()
    def behind(s,a,t):
        if a.px is not None or s.P is None: return False
        X=a.pos.at(t); return float(s.P[2]@np.array([X[0],X[1],X[2],1.]))<.45
    def reflect(s,c,t,L):
        """true reflections: every actor mirrored in the plane y=YM, clipped to the glass"""
        m=s.meta['marks']; YM_=m['mTL'][1]; f=s.P[2,:3].copy(); f[2]=0; f/=np.linalg.norm(f); r_=np.array([f[1],-f[0],0])
        c.save(); c.clipPath(poly([s.project(*m[k]) for k in('mTL','mTR','mBR','mBL')]),sk.ClipOp.kIntersect,True)
        for l,fn,a,b in s.props:
            if l=='mirback' and a<=t<=b: c.save(); fn(c,t); c.restore()
        for a in sorted(s.actors,key=lambda a:a.pos.at(t)[1]):
            al=a.tr['alpha'].at(t)*getattr(a,'mirror',1.) if not callable(getattr(a,'mirror',1.)) else a.mirror(t)
            if al<.02 or a.px is not None: continue
            X=a.pos.at(t); Xm=(X[0],2*YM_-X[1],X[2]); x,y=s.project(*Xm); ppm=s.ppm(*Xm); pi=s.pitch(*Xm); q=dict(a.q(t)); k=ppm/100*a.look.h*a.scale
            for h in'RL': q['prop'+h]=[p for tt,p in a.props[h] if tt<=t][-1]
            yr=math.radians(q['yaw']); d=math.sin(yr)*r_-math.cos(yr)*f; q['yaw']=-s.dir_yaw((d[0],-d[1]))
            for h in'RL':
                if q.get('abs'+h) is not None: v=q['abs'+h]; w=v[0]*r_-v[2]*f; w[1]=-w[1]; q['abs'+h]=np.array([-float(w@r_),v[1],-float(w@f)])
            if not hasattr(a,'rigm'): a.rigm=Actor(a.name,a.look,a.rig.seed)
            L2=Light((-L.dx,L.dy),shade=L.shade,tint=L.tint,rim=L.rim); pt=None
            if al<.99: pt=sk.Paint(); pt.setAlphaf(al); c.saveLayer(None,pt)
            c.save(); c.translate(x,y); c.scale(-k,k); c.translate(0,-q['lift']); a.rigm.draw(c,q,L2,pitch=pi,ol=clamp(3.2/k,1.05,1.9)); c.restore()
            if pt: c.restore()
        for l,fn,a,b in s.props:
            if l=='mirror' and a<=t<=b: c.save(); fn(c,t); c.restore()
        a_,b_=s.project(*m['mTL']),s.project(*m['mBR']); w=b_[0]-a_[0]; H=b_[1]-a_[1]
        for u,wd in((.16,.05),(.23,.018),(.70,.07)): c.drawPath(poly([(a_[0]+w*u,a_[1]-60),(a_[0]+w*(u+wd),a_[1]-60),(a_[0]+w*(u+wd)-H*.55,b_[1]+60),(a_[0]+w*u-H*.55,b_[1]+60)]),fill('ffffff',.13))
        c.restore()
    def mirpoint(s,a,what,t,off=(0,0,0)):
        """screen point of a reflected body part (head, wrR …); off in body cm (right on screen, up, toward us)"""
        m=s.meta['marks']; YM_=m['mTL'][1]; f=s.P[2,:3].copy(); f[2]=0; f/=np.linalg.norm(f); r_=np.array([f[1],-f[0],0]); X=a.pos.at(t); Xm=(X[0],2*YM_-X[1],X[2]); x,y=s.project(*Xm); k=s.ppm(*Xm)/100*a.look.h*a.scale; pi=s.pitch(*Xm)
        a._nb=getattr(a,'_nb',0)+1; q=dict(a.q(t)); a._nb-=1; yr=math.radians(q['yaw']); d=math.sin(yr)*r_-math.cos(yr)*f; q['yaw']=-s.dir_yaw((d[0],-d[1])); B=Actor(a.name,a.look,a.rig.seed).pose3d(q,1/24); p=B[what]
        return x-p[0]*k+off[0]*k,y-((p[1]+off[1])*math.cos(pi)-p[2]*math.sin(pi)+q['lift'])*k
    def floorshadow(s,c,a,t,L):
        if (a.px is not None and not a.shadow>1) or getattr(a,'onlymir',False) or s.behind(a,t): return
        x,y,ppm,pi=a.root(t); q=a.q(t); k=ppm/100*a.look.h*a.scale; al=a.tr['alpha'].at(t); up=clamp(1-q['lift']/90,.25,1)
        if a.sit is not None and a.sitting.at(t)>.5: 
            yy=y-a.sit*ppm; c.drawOval(sk.Rect.MakeLTRB(x-24*k,yy-3*k,x+24*k,yy+7*k),fill('1c0f3c',.42*al,blur=5*k)); 
        rp=Actor(a.name,a.look,a.rig.seed); rp.jacket_on=a.rig.jacket_on; rec=sk.PictureRecorder(); cc=rec.beginRecording(sk.Rect.MakeLTRB(-150,-260,150,60)); q2=dict(q); q2['propR']=q2['propL']=None; rp.draw(cc,q2,Light(amount=0),pitch=pi); pic=rec.finishRecordingAsPicture()
        if a.sit is None:
            p=sk.Paint(); p.setColorFilter(sk.ColorFilters.Matrix([0,0,0,0,.10, 0,0,0,0,.05, 0,0,0,0,.22, 0,0,0,.40*al*up,0])); p.setImageFilter(sk.ImageFilters.Blur(1.6+q['lift']*.05,1.0+q['lift']*.03)); 
            c.save(); c.translate(x,y); c.scale(k,k); sy=clamp(.10+math.sin(max(.05,pi))*.55,.12,.6)
            m=sk.Matrix(); m.setAll(1,L.dx*.62,0, 0,-sy,0, 0,0,1); c.concat(m); c.saveLayer(sk.Rect.MakeLTRB(-150,-230,150,40),p); c.translate(0,-q['lift']*.0); c.drawPicture(pic); c.restore(); c.restore()
        for h in'RL': # contact shadow under each foot bone
            B=rp.B; f=B['an'+h]; hgt=max(0,f[1]-5.5)+q['lift']; k2=clamp(1-hgt/22,0,1)
            if k2>0: px,py=rp.pr((f[0],0,f[2]+3)); c.drawOval(sk.Rect.MakeLTRB(x+(px-10)*k,y+(py-2.6)*k,x+(px+10)*k,y+(py+3.4)*k),fill('160a33',.5*k2*al,blur=1.8*k))
def soft(v): m=sum(v)/3; k=min(1,.30/max(1e-3,1-m)); return tuple(clamp(1-(1-x)*k) for x in v) # keep the face shadow readable, never muddy
@functools.lru_cache(1)
def _spk():
    d={}
    for k,l in timeline().items():
        if k!='_end': d.setdefault(l['spk'],[]).append(l)
    return d
PREV=[]
@functools.lru_cache(24)
def load(p): im=sk.Image.open(p); return im.makeRasterImage() if hasattr(im,'makeRasterImage') else im
def cmat(sat=1,tint=(1,1,1),contrast=1,sepia=0,bright=0):
    lr,lg,lb=.2126,.7152,.0722; M=np.array([[lr+(1-lr)*sat,lg*(1-sat),lb*(1-sat)],[lr*(1-sat),lg+(1-lg)*sat,lb*(1-sat)],[lr*(1-sat),lg*(1-sat),lb+(1-lb)*sat]])
    S=np.array([[.45,.72,.18],[.38,.64,.15],[.28,.50,.12]]); M=(1-sepia)*M+sepia*S; M=np.diag(tint)@M*contrast; o=(1-contrast)/2+bright
    return sk.ColorFilters.Matrix([*M[0],0,o,*M[1],0,o,*M[2],0,o,0,0,0,1,0])
@functools.lru_cache(1)
def grain():
    r=np.random.default_rng(3); g=(128+r.normal(0,17,(1080+64,1920+64))).clip(0,255).astype(np.uint8); a=np.dstack([g,g,g,np.full_like(g,255)]); return sk.Image.fromarray(a,colorType=sk.kRGBA_8888_ColorType)
def finish(surf,s,fi):
    c=surf.getCanvas(); im=surf.makeImageSnapshot()
    if s.gradecol: p=sk.Paint(); p.setColorFilter(cmat(**s.gradecol)); c.drawImage(im,0,0,sk.SamplingOptions(),p); im=surf.makeImageSnapshot()
    if s.bloom:
        q=sk.Surface(240,135); q.getCanvas().drawImageRect(im,sk.Rect.MakeWH(240,135),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)); p=sk.Paint(); p.setImageFilter(sk.ImageFilters.Blur(5,5,sk.TileMode.kClamp)); q2=sk.Surface(240,135); q2.getCanvas().drawImage(q.makeImageSnapshot(),0,0,sk.SamplingOptions(),p)
        p=sk.Paint(); p.setBlendMode(sk.BlendMode.kScreen); p.setAlphaf(s.bloom); p.setColorFilter(sk.ColorFilters.Matrix([1.5,0,0,0,-.42, 0,1.5,0,0,-.45, 0,0,1.5,0,-.42, 0,0,0,1,0])); c.drawImageRect(q2.makeImageSnapshot(),sk.Rect.MakeWH(1920,1080),sk.SamplingOptions(sk.FilterMode.kLinear),p)
    if s.vig: c.drawRect(sk.Rect.MakeWH(1920,1080),sk.Paint(Shader=sk.GradientShader.MakeRadial((960,540),1180,[sk.Color(0,0,0,0),sk.Color(10,4,34,0),sk.Color(10,4,34,int(255*s.vig))],[0,.55,1])))
    p=sk.Paint(); p.setBlendMode(sk.BlendMode.kOverlay); p.setAlphaf(.07); c.drawImage(grain(),-(fi*37%64),-(fi*53%64),sk.SamplingOptions(),p)
# ================================================================ assembly
def load_shots(only=None):
    SHOTS.clear()
    for f in sorted(glob.glob(f'{W}/shots/[A-Z]*.py')):
        if only and os.path.basename(f)[0] not in only: continue
        sp=importlib.util.spec_from_file_location('shots_'+os.path.basename(f)[:-3],f); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    _u={d['name']:d for d in SHOTS}; SHOTS[:]=list(_u.values())   # a section that imports another one must not bring its shots twice
    for d in SHOTS: d['t0']=when(d['start'])
    SHOTS.sort(key=lambda d:d['t0'])
    D=timeline(); secs={}
    for k,l in D.items():
        if k!='_end': secs.setdefault(l['sec'],l['start'])
    if SHOTS and abs(SHOTS[0]['t0']-D[next(iter(D))]['start'])<1.0: SHOTS[0]['t0']=0.
    for i,d in enumerate(SHOTS):
        nxt=SHOTS[i+1]['t0'] if i+1<len(SHOTS) else None
        if only: # section preview: ends where next section starts
            later=[t for t in list(secs.values())+[D['_end']] if t>d['t0']+.05]; cap=min(later); nxt=min(nxt,1e9) if nxt else cap
        d['t1']=nxt if nxt is not None else D['_end']
        d['f0'],d['f1']=round(d['t0']*FPS),round(d['t1']*FPS)
    return SHOTS
def render_shot(d,path,scale=1.):
    s=Shot(d,d['f0']/FPS,d['f1']/FPS); W_,H_=int(1920*scale),int(1080*scale); surf=sk.Surface(1920,1080); small=sk.Surface(W_,H_) if scale!=1 else None
    for i in range(-10,0): # settle hair springs
        s.frame(sk.Surface(8,8).getCanvas(),0) if i%5==0 else None
    tmp=path+'.tmp.mp4'; q=['-crf','13','-preset','faster'] if scale==1 else ['-crf','24','-preset','veryfast']
    pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W_}x{H_}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1',*q,'-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
    for f in range(d['f0'],d['f1']):
        t=(f-d['f0'])/FPS; c=surf.getCanvas(); c.clear(sk.ColorBLACK); s.frame(c,t); finish(surf,s,f); o=surf
        if small: small.getCanvas().drawImageRect(surf.makeImageSnapshot(),sk.Rect.MakeWH(W_,H_),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)); o=small
        pr.stdin.write(o.toarray(colorType=sk.kRGBA_8888_ColorType).tobytes())
    pr.stdin.close(); assert pr.wait()==0; os.replace(tmp,path); return s.sfxs
def still(d,ts,warm=6):
    """frames at local times ts (springs warmed up)"""
    s=Shot(d,d['f0']/FPS,d['f1']/FPS); out=[]
    for t in ts:
        for j in range(warm,0,-1): s.frame(sk.Surface(8,8).getCanvas(),max(0,t-j/FPS))
        surf=sk.Surface(1920,1080); surf.getCanvas().clear(sk.ColorBLACK); s.frame(surf.getCanvas(),t); finish(surf,s,int(t*FPS)); out.append(surf.makeImageSnapshot())
    return out
def sheet(items,path,cols=3,w=640):
    h=w*9//16; rows=math.ceil(len(items)/cols); S=sk.Surface(cols*w,rows*h); c=S.getCanvas(); f=sk.Font(sk.FontMgr.RefDefault().matchFamilyStyle('DejaVu Sans',sk.FontStyle.Bold()),15)
    for i,(im,lab) in enumerate(items):
        x,y=i%cols*w,i//cols*h; c.drawImageRect(im,sk.Rect.MakeXYWH(x,y,w,h),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear)); c.drawRect(sk.Rect.MakeXYWH(x,y,len(lab)*10+8,20),fill('000000',.6)); c.drawString(lab,x+4,y+15,f,fill('ffffff'))
    S.makeImageSnapshot().save(path,sk.kJPEG,85) if path.endswith('jpg') else S.makeImageSnapshot().save(path,sk.kPNG)
def main():
    cmd=sys.argv[1]
    if cmd=='times': # list line times
        for k,l in timeline().items():
            if k!='_end' and (len(sys.argv)<3 or k[0] in sys.argv[2].lower()): print(f"{k:5} {l['start']:7.2f}-{l['end']:7.2f} {l['spk']:9} {l['text']}  «{l['note']}»")
        print('total',timeline()['_end'])
    elif cmd=='list':
        for d in load_shots(sys.argv[2] if len(sys.argv)>2 else None): print(f"{d['name']:8} {d['t0']:7.2f} {d['t1']-d['t0']:5.2f}s  {d['start']}")
    elif cmd=='sheet': # sheet SECTION out.jpg [n per shot] [shot names…]
        ds=load_shots(sys.argv[2]); n=int(sys.argv[4]) if len(sys.argv)>4 else 2; names=sys.argv[5:]; it=[]
        for d in ds:
            if names and d['name'] not in names: continue
            du=d['t1']-d['t0']; ts=[du*(i+.5)/n for i in range(n)]
            for t,im in zip(ts,still(d,ts)): it.append((im,f"{d['name']} +{t:.1f}/{du:.1f}"))
        sheet(it,sys.argv[3],cols=(5 if n==1 else n if n<=3 else 4),w=960 if len(it)<=2 else 640 if len(it)<=12 else (480 if n>1 else 400))
    elif cmd=='clip': # clip SECTION SHOT out.mp4 [scale]
        d=next(x for x in load_shots(sys.argv[2]) if x['name']==sys.argv[3]); render_shot(d,sys.argv[4],float(sys.argv[5]) if len(sys.argv)>5 else .5)

if __name__=='__main__':
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import stage; stage.main()
