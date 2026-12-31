"""python matte.py glassN [shot,shot|-]  → per shot stacked masks: top = character matte, bottom = keep-light (outline + soft halo)"""
import sys,os,subprocess,time
from concurrent.futures import ProcessPoolExecutor
g=sys.argv[1]; W=f'/root/cartoon/films/{g}'; os.chdir(W); sys.path.insert(0,W+'/anim'); import stage, numpy as np, skia as sk
O=f'/tmp/claude-0/s/185612084532/scratchpad/fin/m/{g}'; os.makedirs(O,exist_ok=True); FPS=24; K=.5; w,h=960,540; PW,PH=stage.PW,stage.PH
def frame(s,c,e,t):
    s.now=t
    if getattr(s,'retime',None): t=s.retime(t)
    L=s.getlight(t); cx,cy,z,r=s.camat(t)
    for q in(c,e): q.save(); q.scale(K,K); q.translate(960,540); q.scale(z,z); q.rotate(r); q.translate(-cx,-cy)
    def P_(layer):
        for l,fn,a,b in s.props:
            if l==layer and a<=t<=b: e.save(); fn(e,t); e.restore()
    A=sorted(s.actors,key=lambda a:a.order if a.order is not None else a.root(t)[1])
    for a in A:
        if a.layer==0: s.drawactor(c,a,t,L)
    P_('mid')
    for im in s.fg:
        p=sk.Paint(); p.setBlendMode(sk.BlendMode.kDstOut)
        if s.blur: p.setImageFilter(sk.ImageFilters.Blur(s.blur,s.blur,sk.TileMode.kDecal))
        for q in(c,e): q.drawImageRect(im,sk.Rect.MakeWH(PW,PH),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear),p)
    P_('front')
    for a in A:
        if a.layer==1: s.drawactor(c,a,t,L)
    P_('top'); c.restore(); e.restore(); e.save(); e.scale(K,K); P_('screen'); e.restore()
def P(v,flt=None): p=sk.Paint(); p.setImageFilter(flt); return p
def job(i):
    stage.load_shots(); d=stage.SHOTS[i]; t0=time.time(); s=stage.Shot(d,d['f0']/FPS,d['f1']/FPS); s.nmid=0; out=f"{O}/{d['f0']:06d}.mkv"
    for j in range(-10,0): s.frame(sk.Surface(8,8).getCanvas(),0) if j%5==0 else None
    pr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','gray','-s',f'{w}x{2*h}','-r','24','-i','-','-c:v','ffv1','-threads','1',out+'.tmp.mkv'],stdin=subprocess.PIPE)
    sf=sk.Surface(w,h); se=sk.Surface(w,h); so=sk.Surface(w,h); sh=sk.Surface(w//4,h//4); up=sk.Surface(w,h)
    for f in range(d['f0'],d['f1']):
        c=sf.getCanvas(); c.clear(0); e=se.getCanvas(); e.clear(0); frame(s,c,e,(f-d['f0'])/FPS); im=sf.makeImageSnapshot()
        c=so.getCanvas(); c.clear(0); p=sk.Paint(); p.setImageFilter(sk.ImageFilters.Dilate(2,2)); c.drawImage(im,0,0,sk.SamplingOptions(),p)
        c=sh.getCanvas(); c.clear(0); p=sk.Paint(); p.setImageFilter(sk.ImageFilters.Blur(6.5,6.5,sk.TileMode.kDecal)); c.drawImageRect(im,sk.Rect.MakeWH(w//4,h//4),sk.SamplingOptions(sk.FilterMode.kLinear,sk.MipmapMode.kLinear),p)
        al=lambda u:u.toarray(colorType=sk.kRGBA_8888_ColorType)[...,3].astype('f4')/255
        m=al(sf); o=al(so); pr_=al(se); su=up.getCanvas(); su.clear(0); su.drawImageRect(sh.makeImageSnapshot(),sk.Rect.MakeWH(w,h),sk.SamplingOptions(sk.FilterMode.kLinear),sk.Paint()); H=al(up)
        keep=(1-.90*np.clip(o*1.5-.25,0,1))*(1-.48*np.clip(H*1.6,0,1)**.9)
        keep=1-(1-keep)*(1-pr_); m=np.maximum(m,pr_)
        pr.stdin.write((np.concatenate([m,keep])*255+.5).astype('u1').tobytes())
    pr.stdin.close(); assert pr.wait()==0; os.replace(out+'.tmp.mkv',out); return d['name'],d['f1']-d['f0'],round(time.time()-t0,1)
if __name__=='__main__':
    ds=stage.load_shots(); only=None if len(sys.argv)<3 or sys.argv[2]=='-' else sys.argv[2].split(','); I=[i for i,d in enumerate(ds) if (not only or d['name'] in only) and not os.path.exists(f"{O}/{d['f0']:06d}.mkv")]; I.sort(key=lambda i:ds[i]['f0']-ds[i]['f1']); bad=0
    with ProcessPoolExecutor(4) as ex:
        F=[(i,ex.submit(job,i)) for i in I]
        for i,f in F:
            try: r=f.result(); print(*r,flush=True)
            except Exception as e: bad+=1; print('FAILED',ds[i]['name'],repr(e)[:200],flush=True)
    print(g,'done failed',bad,'frames',ds[-1]['f1'],flush=True)
