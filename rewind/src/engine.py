"""Realtime-style renderer: baked 3D sets + dynamic cars + depth-tested 2D skia puppets + post FX. (moderngl/EGL, CPU ok)"""
import os;os.environ.setdefault('LP_NUM_THREADS','1')
import moderngl as mg,numpy as np,json,skia as sk,random
from math import *
from PIL import Image
import rig
W=os.environ['VIDEO_WORK'];VW,VH=1920,1080
VS='''#version 330
in vec3 p;in vec2 uv;in vec2 lu;in vec3 n;uniform mat4 M;uniform mat4 VP;uniform float flip,skyk;invariant gl_Position;out vec2 u;out vec2 l;out vec3 N;out vec3 w;out vec3 lp;
void main(){vec4 q=M*vec4(p,1);lp=p;w=q.xyz;u=uv;l=lu;N=mat3(M)*n;if(flip>.5)q.z=-q.z;gl_ClipDistance[0]=flip>.5?w.z-.03:1.0;gl_Position=VP*q;if(skyk>0.)gl_Position.z=gl_Position.w*.999999;}'''
FS='''#version 330
in vec2 u;in vec2 l;in vec3 N;in vec3 w;in vec3 lp;uniform sampler2D A;uniform sampler2D L;uniform sampler2D RF;uniform sampler2D DT;uniform sampler2D EV;uniform vec3 col;uniform float det,alpha,envk,envr,skyk;uniform float emis,wet,gloss,expo,isCar,flip,useRF,time;uniform vec3 eye,sun,sunc,amb,fogc;uniform float fog;uniform vec2 res;out vec4 o;
float h(vec2 p){return fract(sin(dot(p,vec2(12.9,78.2)))*43758.5);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3-2*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
vec3 env(vec3 d,float lod){return textureLod(EV,vec2(atan(d.x,d.y)/6.2831853+.5+envr,.5+asin(clamp(d.z,-1,1))/3.1415927),lod).rgb*envk;}
float lum(vec3 c){return dot(c,vec3(.3,.6,.1));}
void main(){if(skyk>0.){vec3 d=normalize(w-eye);o=vec4(env(d,0.)*skyk,1);return;}
 vec4 tx=texture(A,u);if(alpha>.5&&tx.a<.45)discard;vec3 a=pow(tx.rgb,vec3(2.2))*pow(col,vec3(2.2));vec3 li=texture(L,l).rgb;float rl=0.;
 if(det>.5){vec3 q=abs(normalize(N));vec2 g=q.z>.6?lp.xy:(q.x>q.y?lp.yz:lp.xz);float k=lum(texture(DT,g*.55).rgb)/.42,k2=lum(texture(DT,g*.13+.37).rgb)/.42;a*=clamp(.8+.2*mix(k,k2,.6),.7,1.2);}
 else if(emis<=0.&&alpha<.5&&gloss<.5){vec2 e=vec2(.0022,.0022);rl=lum(texture(A,u-e).rgb)-lum(texture(A,u+e).rgb);a*=clamp(1.+rl*.5,.8,1.2);}
vec3 V=normalize(w-eye);vec3 n=normalize(N);if(dot(n,V)>0)n=-n;
 vec3 c;if(isCar>.5){li=li.rrr;float d=max(dot(n,-normalize(sun)),0);c=a*(li*amb+sunc*d*.72);}else c=a*(gloss>1.5?vec3(.30)/expo:li);
 if(alpha>.5)c*=1.25+.35*max(dot(V,normalize(sun)),0.);
 c*=expo;c+=a*emis;
 vec3 r=reflect(V,n);float cs=max(dot(-V,n),0.);
 if(gloss>.5){vec3 nn=normalize(vec3(ns(w.xz*.9+w.y)-.5,ns(w.yz*.9)-.5,ns(w.xy*.8)-.5));vec3 q=gloss>1.5?normalize(r+nn*.035):r;float fr=(gloss>1.5?.10:.055)+.85*pow(1-cs,isCar>.5?4.:3.5);c+=env(q,isCar>.5?1.5:1.)*fr;float sp=pow(max(dot(r,-normalize(sun)),0),220.);c+=sunc*sp*2.5*(isCar>.5?1.:.3);}
 else if(alpha<.5&&isCar<.5&&emis<=0.){float fr=.012+.22*pow(1-cs,5.);c+=env(r,6.)*fr*clamp(lum(li),0.,1.2);}

 if(wet>0.&&useRF>.5){vec2 s=gl_FragCoord.xy/res;float q=ns(w.xy*1.7)*.6+ns(w.xy*5.)*.4;vec2 rp=vec2(ns(w.xy*14.+time*2.)-.5,ns(w.yx*11.-time*2.)-.5);vec3 rf=texture(RF,s+rp*vec2(.012,.03)).rgb;float fr=.16+.75*pow(1-max(dot(-V,vec3(0,0,1)),0),2.5);c=c*.62+rf*fr*wet*smoothstep(.15,.75,q+.18);}
 float D=length(w-eye);c=mix(c,fogc,1-exp(-max(D-8,0)*fog));o=vec4(c,1);}'''
ZF='''#version 330
void main(){}'''
QV='''#version 330
in vec2 p;out vec2 s;uniform vec4 rect;void main(){s=p;vec2 q=rect.xy+p*rect.zw;gl_Position=vec4(q*2-1,0,1);}'''
BL='''#version 330
in vec2 s;uniform sampler2D T;uniform vec2 d;uniform float thr;out vec4 o;void main(){vec3 c=vec3(0);float k=0;for(int i=-6;i<=6;i++){float g=exp(-i*i/14.);vec3 x=texture(T,s+d*i).rgb;x=min(x,vec3(6));if(thr>0)x=max(x-thr,0);c+=x*g;k+=g;}o=vec4(c/k,1);}'''
TM='''#version 330
in vec2 s;uniform sampler2D T;uniform sampler2D B;uniform sampler2D G;uniform sampler2D D;uniform float focus,dof,nearz,farz,sat,con,bl;uniform vec3 gr;uniform vec2 px;out vec4 o;
float lin(float z){return nearz*farz/(farz-z*(farz-nearz));}
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1);}
vec3 T1(vec2 q){return aces(texture(T,q).rgb*.8);}
void main(){vec3 c=T1(s);vec3 a=T1(s+vec2(px.x,px.y)*.5),b=T1(s-vec2(px.x,px.y)*.5),e=T1(s+vec2(px.x,-px.y)*.5),f=T1(s-vec2(px.x,-px.y)*.5);vec3 lw=vec3(.3,.6,.1);float m0=min(min(dot(a,lw),dot(b,lw)),min(dot(e,lw),dot(f,lw))),m1=max(max(dot(a,lw),dot(b,lw)),max(dot(e,lw),dot(f,lw)));if(m1-m0>.06)c=(a+b+e+f+c)/5.;
 float z=lin(texture(D,s).r);float k=clamp((abs(z-focus)/max(focus,.5)-.10)*dof,0,1);c=mix(c,aces(texture(B,s).rgb*.8),k);
 {vec2 e=px*1.35;float z0=1./z,e1=1./lin(texture(D,s+vec2(e.x,0)).r)+1./lin(texture(D,s-vec2(e.x,0)).r)-2.*z0,e2=1./lin(texture(D,s+vec2(0,e.y)).r)+1./lin(texture(D,s-vec2(0,e.y)).r)-2.*z0;
 float ed=smoothstep(.012,.05,max(abs(e1),abs(e2))*z)*(1.-k*.85)*smoothstep(70.,18.,z);c*=mix(vec3(1),vec3(.20,.13,.17),ed*.8);}
 vec3 g=texture(G,s).rgb;c+=g*bl;c=pow(c,vec3(1/2.2));float y=dot(c,lw);c=mix(vec3(y),c,sat);c=(c-.5)*con+.5;c*=gr;o=vec4(clamp(c,0,1),1);}'''
AC='''#version 330
in vec2 s;uniform sampler2D T;uniform sampler2D D;uniform float z,nearz,farz,sh,rimk;uniform vec3 tint,rim;uniform vec4 rect;uniform vec2 tp,rd;out vec4 o;
void main(){vec2 q=rect.xy+s*rect.zw;float d=texture(D,q).r;float lz=nearz*farz/(farz-d*(farz-nearz));if(z>0.&&lz<z)discard;vec2 v=vec2(s.x,1-s.y);vec4 c=texture(T,v);if(c.a<.004)discard;
 vec3 e=c.rgb/c.a;e*=tint;float r=0;for(int i=1;i<=3;i++)r+=1-texture(T,v+rd*tp*float(i)*2.2).a;e+=rim*clamp(r/3.,0,1)*rimk;e*=mix(1.,.80+.24*s.y,sh);o=vec4(clamp(e,0,1)*c.a,c.a);}'''
SHV='''#version 330
in vec2 p;uniform vec3 o,ax,ay;uniform mat4 VP;out vec2 s;void main(){s=p;gl_Position=VP*vec4(o+ax*p.x+ay*p.y,1);gl_Position.z-=.0012*gl_Position.w;}'''
SHF='''#version 330
in vec2 s;uniform sampler2D T;uniform float k;out vec4 o;void main(){float a=0;for(int i=-2;i<=2;i++)for(int j=-2;j<=2;j++)a+=texture(T,vec2(s.x,1-s.y)+vec2(i,j)*(.006+.012*s.y)).a;a/=25.;o=vec4(0,0,0,a*k*(1-.45*s.y));}'''
BLF='''#version 330
in vec2 s;uniform float k;out vec4 o;void main(){float d=length(s*2-1);o=vec4(0,0,0,k*pow(max(1-d,0),1.3));}'''
FX='''#version 330
in vec2 s;uniform sampler2D T;uniform float t,rew,vig,fade,flash,grain;uniform vec3 flc;out vec4 o;
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+t*3.1)*43758.5453);}
void main(){vec2 q=s;if(rew>0){float l=floor(q.y*54.);float j=(h(vec2(l,floor(t*24)))-.5);float b=smoothstep(.06,0.,abs(fract(q.y*1.-t*2.3)-.5));q.x+=j*.012*rew+b*(.05*rew)*(h(vec2(floor(q.y*200),1))-.3);q.x=clamp(q.x,0,1);}
 vec3 c=texture(T,q).rgb;if(rew>0){float a=.0065*rew;c=vec3(texture(T,q+vec2(a,0)).r,c.g,texture(T,q-vec2(a,0)).b);c*=1-.13*rew*step(.5,fract(q.y*270));float b=smoothstep(.035,0.,abs(fract(q.y-t*2.3)-.5));c=mix(c,vec3(h(q*vec2(300,900))),b*.5*rew);c=mix(c,c*vec3(1.08,.98,.86)+vec3(.05,.02,0),rew*.7);}
 float v=length((s-.5)*vec2(1.15,1));c*=1-vig*smoothstep(.38,.85,v);c+=(h(s*vec2(1920,1080))-.5)*grain;c=mix(c,flc,flash);c*=1-fade;o=vec4(c,1);}'''
def look(eye,tgt,roll=0):
    e=np.array(eye,float);f=np.array(tgt,float)-e;f/=np.linalg.norm(f);r=np.cross(f,(0,0,1));r/=np.linalg.norm(r)+1e-9;u=np.cross(r,f);c,s=cos(roll),sin(roll);r,u=r*c+u*s,u*c-r*s
    m=np.eye(4);m[0,:3]=r;m[1,:3]=u;m[2,:3]=-f;m[:3,3]=-m[:3,:3]@e;return m
def persp(fov,n,f):
    t=1/tan(radians(fov)/2);a=VW/VH;return np.array([[t/a,0,0,0],[0,t,0,0],[0,0,-(f+n)/(f-n),-2*f*n/(f-n)],[0,0,-1,0]])
NEAR,FAR=.12,160
SETP={ # exposure, fog colour, fog density, grade, actor tint, rim colour, rim dir, sun dir, sun col, ambient, sat, contrast, shadow (dx,dy,len)
'nyc':dict(env='wide_street_01',envk=.75,sky='kloofendal_48d_partly_cloudy_puresky',skyk=.95,skyr=.30,expo=1.0,fogc=(.62,.74,.9),fog=.004,gr=(1.03,1.0,.97),tint=(1,.985,.965),rim=(.35,.26,.12),rd=(-1,-1),sun=(.62,.55,-.95),sunc=(1.7,1.45,1.1),amb=(.62,.72,.95),sat=1.24,con=1.06,sh=(.62,.55),shk=.5),
'nyc_n':dict(env='cobblestone_street_night',envk=.22,sky='shanghai_bund',skyk=.13,skyr=0,expo=1.75,fogc=(.045,.06,.14),fog=.008,gr=(1.0,1.0,1.06),tint=(.91,.87,.96),rim=(.42,.26,.16),rd=(-1,-.5),sun=(.3,.5,-1),sunc=(.12,.14,.25),amb=(.26,.28,.46),sat=1.22,con=1.06,sh=(.2,.3),shk=.35),
'brook':dict(env='konigsallee',envk=.8,sky='kloofendal_48d_partly_cloudy_puresky',skyk=.95,skyr=.1,expo=1.0,fogc=(.85,.62,.5),fog=.003,gr=(1.05,.99,.94),tint=(1.0,.94,.87),rim=(.5,.3,.1),rd=(1,-1),sun=(-.75,.75,-.62),sunc=(1.9,1.2,.65),amb=(.6,.6,.85),sat=1.22,con=1.05,sh=(-.9,.75),shk=.5),
'office':dict(env='lythwood_room',envk=.6,expo=1.75,fogc=(1,1,1),fog=0,gr=(1.02,1.0,.98),tint=(.985,.965,.945),rim=(.25,.2,.12),rd=(-1,-.4),sun=(.9,.25,-.55),sunc=(.4,.35,.3),amb=(.7,.7,.7),sat=1.08,con=1.05,sh=(.5,.3),shk=.3),
'rest':dict(env='warm_restaurant_night',envk=.25,expo=2.55,fogc=(.2,.1,.08),fog=0,gr=(1.05,.98,.93),tint=(.98,.86,.80),rim=(.5,.27,.08),rd=(0,-1),sun=(.2,.3,-1),sunc=(.7,.5,.3),amb=(.5,.36,.3),sat=1.04,con=1.05,sh=(.1,.4),shk=.35)}
SETP['brook_n']=dict(SETP['nyc_n']);SETP['lobby']=dict(SETP['office']);SETP['court']=dict(SETP['nyc'],sh=(.55,.8));SETP['roof']=dict(SETP['nyc'],sh=(.5,.6));SETP['subway']=dict(SETP['office'],tint=(.95,.96,.98),gr=(.98,1.0,1.03));SETP['apt']=dict(SETP['rest'],tint=(.97,.9,.86),expo=1.3)
def smooth(lm):
    import cv2;x=np.ascontiguousarray(np.log(np.maximum(np.nan_to_num(lm.astype('f4')),0)+.02));x=cv2.merge([cv2.medianBlur(np.ascontiguousarray(x[...,i]),5) for i in range(3)]);x=cv2.bilateralFilter(x,9,.5,3);return (np.exp(x)-.02).clip(0).astype('f2')
class Engine:
    def __init__(s):
        c=s.c=mg.create_context(standalone=True,backend='egl',require=330);s.pr={k:c.program(vertex_shader=v,fragment_shader=f) for k,v,f in(('m',VS,FS),('z',VS,ZF),('b',QV,BL),('t',QV,TM),('a',QV,AC),('x',QV,FX),('s',SHV,SHF),('o',SHV,BLF))}
        q=c.buffer(np.array([0,0,1,0,0,1,1,1],'f4').tobytes());s.va={k:c.vertex_array(s.pr[k],[(q,'2f','p')]) for k in 'btaxso'}
        T=lambda w,h,t='f2',n=4:c.texture((w,h),n,dtype=t)
        s.hdr=T(VW,VH);s.dep=c.depth_texture((VW,VH));s.dep.compare_func='';s.dep.repeat_x=s.dep.repeat_y=False;s.fh=c.framebuffer([s.hdr],s.dep)
        s.h=[T(VW//2,VH//2) for _ in range(2)];s.fhf=[c.framebuffer([x]) for x in s.h];s.q=[T(VW//4,VH//4) for _ in range(2)];s.fq=[c.framebuffer([x]) for x in s.q]
        s.rf=T(VW//2,VH//2);s.frf=c.framebuffer([s.rf],c.depth_renderbuffer((VW//2,VH//2)))
        s.ldr=T(VW,VH,'f1');s.fl=c.framebuffer([s.ldr]);s.out=T(VW,VH,'f1',3);s.fo=c.framebuffer([s.out]);s.white=c.texture((1,1),3,b'\xff'*3);s.sets={};s.al={}
        for t in [s.hdr,s.ldr,s.rf]+s.h+s.q:t.repeat_x=t.repeat_y=False;t.filter=(mg.LINEAR,mg.LINEAR)
        s.dep.filter=(mg.NEAREST,mg.NEAREST);s.buf=np.zeros((VH,VW,4),'u1');s.surf=sk.Surface(s.buf,sk.kRGBA_8888_ColorType,sk.kPremul_AlphaType);s.sb=np.zeros((320,320,4),'u1');s.ss=sk.Surface(s.sb,sk.kRGBA_8888_ColorType,sk.kPremul_AlphaType);s.at={}
    def tex(s,p):
        if p not in s.al:
            im=Image.open(p);im=im.convert('RGBA' if im.mode=='RGBA' and '/gen/leaf' in p else 'RGB').transpose(Image.FLIP_TOP_BOTTOM);t=s.c.texture(im.size,len(im.mode),im.tobytes(),alignment=1);t.build_mipmaps();t.filter=(mg.LINEAR_MIPMAP_LINEAR,mg.LINEAR);t.anisotropy=4.;s.al[p]=t
        return s.al[p]
    def env(s,n):
        k='env:'+n
        if k not in s.al:x=np.load(f'{W}/env/{n}_p.npy')[::-1];t=s.c.texture((x.shape[1],x.shape[0]),3,np.ascontiguousarray(x).tobytes(),dtype='f2',alignment=1);t.build_mipmaps();t.filter=(mg.LINEAR_MIPMAP_LINEAR,mg.LINEAR);t.repeat_y=False;s.al[k]=t
        return s.al[k]
    def skydome(s,VP,sp,flip):
        if 'sky' not in sp:return
        p=s.pr['m'];va=s.at.get('dome')
        if va is None:
            C=np.array([[x,y,z] for x in(-1,1) for y in(-1,1) for z in(-1,1)],'f4');F=[(0,1,3,2),(4,5,7,6),(0,1,5,4),(2,3,7,6),(0,2,6,4),(1,3,7,5)];v=np.concatenate([C[[a,b,c,a,c,d]] for a,b,c,d in F]);v=np.concatenate([v,np.zeros((36,7),'f4')],1).astype('f4');va=s.at['dome']=s.c.vertex_array(p,[(s.c.buffer(v.tobytes()),'3f 2f 2f 3f','p','uv','lu','n')])
        M=np.eye(4)*60;M[3,3]=1;M[:3,3]=s.eye
        if flip:M[2,3]=-s.eye[2]+0
        p['M'].write(np.asarray(M,'f4').T.tobytes());p['VP'].write(np.asarray(VP,'f4').T.tobytes());s.env(sp['sky']).use(4);p['EV'].value=4;p['envr'].value=sp.get('skyr',0);p['envk'].value=1.;p['skyk'].value=sp['skyk'];p['flip'].value=0;s.c.disable_direct(0x3000);s.c.depth_func='<=';va.render(mg.TRIANGLES);s.c.enable_direct(0x3000);p['skyk'].value=0.
    def load(s,n):
        if n in s.sets:return s.sets[n]
        if len([k for k in s.sets if not k.startswith('car')])>2:
            for k in [k for k in s.sets if not k.startswith('car')][:1]:s.sets[k]['vb'].release();s.sets[k]['lm'].release();del s.sets[k]
        d=W+'/sets/'+n;g=np.load(d+'/geo.npz');m=json.load(open(d+'/meta.json'));P,U,L,N,M=(g[k] for k in 'PULNM')
        if 'CP' in g:P,U,L,N,M=(np.concatenate([a,g['C'+k]]) for a,k in zip((P,U,L,N,M),'PULNM'))
        vp=6 if P.shape[1]==4 else 3
        if P.shape[1]==4:ix=[0,1,2,0,2,3];P,U,L,N=(a[:,ix] for a in(P,U,L,N))
        o=np.argsort(M,kind='stable');P,U,L,N,M=P[o],U[o],L[o],N[o],M[o];v=np.concatenate([P,U,L,N],2).astype('f4').reshape(-1,10);vb=s.c.buffer(v.tobytes());va=s.c.vertex_array(s.pr['m'],[(vb,'3f 2f 2f 3f','p','uv','lu','n')])
        lm=np.load(d+'/lm.npy') if os.path.exists(d+'/lm.npy') else np.full((4,4,3),.6,'f2');lm=smooth(lm);lt=s.c.texture((lm.shape[1],lm.shape[0]),3,np.ascontiguousarray(lm).astype('f2').tobytes(),dtype='f2',alignment=1);lt.filter=(mg.LINEAR,mg.LINEAR)
        gr=[(m['mats'][i],int(np.searchsorted(M,i))*vp,int((M==i).sum())*vp) for i in np.unique(M)];s.sets[n]=dict(vb=vb,va=va,zv=s.c.vertex_array(s.pr['z'],[(vb,'3f 28x','p')]),lm=lt,gr=gr,meta=m);return s.sets[n]
    def draw(s,n,M,VP,sp,car=0,flip=0,useRF=0,over=None):
        S=s.load(n);p=s.pr['m'];w=lambda k,v:p[k].__setattr__('value',v) if k in p else None
        p['M'].write(np.asarray(M,'f4').T.tobytes());p['VP'].write(np.asarray(VP,'f4').T.tobytes());w('A',0);w('L',1);w('RF',2);S['lm'].use(1);s.rf.use(2);s.tex(W+'/tex/concrete.jpg').use(3);s.env(sp['env']).use(4);w('DT',3);w('EV',4);w('envk',sp['envk']);w('envr',0.);w('skyk',0.)
        for k in('fogc','fog','sunc','amb','sun','expo'):w(k,sp[k])
        w('isCar',car);w('flip',flip);w('useRF',useRF);w('eye',tuple(s.eye));w('time',s.time);w('res',(VW,VH))
        z=s.pr['z'];z['M'].write(np.asarray(M,'f4').T.tobytes());z['VP'].write(np.asarray(VP,'f4').T.tobytes());z['flip'].value=flip
        if 1:
            s.c.depth_func='<'
            for m,a,k in S['gr']:
                if m['name']!='skip' and not m.get('alpha'):S['zv'].render(mg.TRIANGLES,vertices=k,first=a)
        s.c.depth_func='<='
        for m,a,k in S['gr']:
            if m['name']=='skip':continue
            (s.tex(m['tex']) if m['tex'] else s.white).use(0);col=[x*y for x,y in zip(m['col'],m['tint'])]
            if over and m['name'] in over:col,e=over[m['name']]
            else:e=m['emis']
            w('col',tuple(col));w('emis',e);w('wet',m['wet']);w('gloss',m['gloss']);w('alpha',float(m.get('alpha',0)));w('det',1. if not m['tex'] and e<=0 and not car and m['gloss']<1 and m['name'] not in('white_',) else 0.);S['va'].render(mg.TRIANGLES,vertices=k,first=a)
    def dynquads(s,n,dyn,VP,sp,flip=0):
        S=s.load(n);p=s.pr['m']
        for k,(fn,(w,h),em) in dyn.items():
            if k not in S['meta']['dyn']:continue
            b=np.zeros((h,w,4),'u1');sf=sk.Surface(b,sk.kRGBA_8888_ColorType,sk.kPremul_AlphaType);c=sf.getCanvas();c.clear(0xff000000);fn(c,w,h,s.time);sf.flushAndSubmit() if hasattr(sf,'flushAndSubmit') else None
            t=s.at.get(('d',k,w,h)) or s.c.texture((w,h),4);s.at[('d',k,w,h)]=t;t.write(b[::-1].tobytes());t.build_mipmaps();t.filter=(mg.LINEAR_MIPMAP_LINEAR,mg.LINEAR)
            q=np.array(S['meta']['dyn'][k],'f4');uv=np.array([[0,0],[1,0],[1,1],[0,1]],'f4');nn=np.cross(q[1]-q[0],q[3]-q[0]);nn/=np.linalg.norm(nn);v=np.concatenate([q,uv,uv*0,np.repeat(nn[None],4,0)],1).astype('f4')[[0,1,2,0,2,3]]
            vb=s.c.buffer(v.tobytes());va=s.c.vertex_array(p,[(vb,'3f 2f 2f 3f','p','uv','lu','n')]);p['M'].write(np.eye(4,dtype='f4').tobytes());p['VP'].write(np.asarray(VP,'f4').T.tobytes());p['col'].value=(1,1,1);p['emis'].value=em;p['expo'].value=.0;p['wet'].value=0;p['gloss'].value=0;p['isCar'].value=0;p['alpha'].value=0;p['det'].value=0;p['flip'].value=flip;t.use(0);va.render(mg.TRIANGLES);va.release();vb.release()
    def cam(s,eye,tgt,fov,roll=0):s.eye=np.array(eye,float);s.V=look(eye,tgt,roll);s.f=VH/2/tan(radians(fov)/2);s.VP=persp(fov,NEAR,FAR)@s.V
    def proj(s,p):
        q=s.V[:3,:3]@np.array(p,float)+s.V[:3,3];z=-q[2];return (VW/2+s.f*q[0]/max(z,.05),VH/2-s.f*q[1]/max(z,.05),z)
    def frame(s,fr):
        """fr: dict(set,cam=(eye,tgt,fov,roll),time,actors=[...],sprites=[...],cars=[...],dyn={},over2d=fn,fx={},sp overrides)"""
        c=s.c;s.time=fr['time'];n=fr['set'];sp=dict(SETP[n]);sp.update(fr.get('sp',{}));s.cam(*fr['cam']);I=np.eye(4);c.enable(mg.DEPTH_TEST);c.disable(mg.BLEND);c.enable_direct(0x3000);night=n.endswith('_n');ov=fr.get('mats')
        cars=fr.get('cars',[])
        def world(VP,flip,rf):
            s.draw(n,I,VP,sp,0,flip,rf,ov);s.dynquads(n,fr.get('dyn',{}),VP,sp,flip)
            for k in cars:
                a=k['a'];z=k.get('z',0);R=np.array([[cos(a),-sin(a),0,k['x']],[sin(a),cos(a),0,k['y']],[0,0,1,z],[0,0,0,1.]]);pt=k.get('pitch',0);Q=np.array([[1,0,0,0],[0,cos(pt),-sin(pt),0],[0,sin(pt),cos(pt),0],[0,0,0,1.]]);R=R@Q
                hl={'head':([1,.95,.78],6. if (night or n=='rest') else .9),'tail':([1,.12,.1],3. if night else .6),'sign':([1,.92,.65],2.6 if night else .7)}
                s.draw('car_'+k['kind'],R,VP,sp,1,flip,0,hl)
                for x in(-.86,.86):
                    for y in(-1.45,1.42):
                        r=k.get('roll',0);O=np.array([[1,0,0,x],[0,cos(r),-sin(r),y],[0,sin(r),cos(r),.345],[0,0,0,1.]]);s.draw('car_wheel',R@O,VP,sp,1,flip)
            s.skydome(VP,sp,flip)
        useRF=1 if night else 0
        if useRF:s.frf.use();s.frf.clear(*sp['fogc'],1);world(s.VP,1,0);s.blur(s.rf,s.fhf[0],s.h[0],(0,1.6/(VH/2)));s.blur(s.h[0],s.fhf[1],s.h[1],(1.0/(VW/2),0));s.blur(s.h[1],s.frf,s.rf,(0,4.2/(VH/2)));c.enable(mg.DEPTH_TEST)
        sky=sp.get('skyc',sp['fogc'] if night or n=='rest' else (.42,.66,.98));s.fh.use();s.fh.clear(*sky,1,depth=1.);world(s.VP,0,useRF)
        # layers: actors + sprites sorted far->near
        lay=[]
        for a in fr.get('actors',[]):
            x,y,z=s.proj((a['wx'],a['wy'],a.get('wz',0)))
            if z<.25:continue
            lay.append((z,'A',a,x,y,s.f/z/100))
        for a in fr.get('sprites',[]):
            x,y,z=s.proj((a['wx'],a['wy'],a.get('wz',0)))
            if z<.2:continue
            lay.append((z-a.get('bias',0),'S',a,x,y,s.f/z/100))
        lay.sort(key=lambda q:-q[0])
        # ground shadows
        c.enable(mg.BLEND);c.blend_func=mg.DST_COLOR,mg.ZERO;c.blend_func=(mg.ZERO,mg.ONE_MINUS_SRC_ALPHA);s.fh.depth_mask=False
        for k in cars:
            s.va_o(k['x'],k['y'],k.get('z',0)+.03,1.35,2.9,k['a'],.75)
        for z,ty,a,x,y,k in lay:
            if a.get('noshadow') or a.get('air'):continue
            fz=a.get('fz',a.get('wz',0))
            if ty=='S':
                if a.get('sh'):s.va_o(a['wx'],a['wy'],fz+.03,a['sh'],a['sh']*.7,0,.5)
                continue
            s.va_o(a['wx']+.02,a['wy'],fz+.02,.42,.26,0,.55)
            if sp['shk']>0 and not a['st'].get('sit'):
                cc=s.ss.getCanvas();cc.clear(0);st=dict(a['st'],x=160,y=312,s=1.36,flat=1);rig.draw(cc,a['who'],st);t=s.at.get('sh') or c.texture((320,320),4);s.at['sh']=t;t.repeat_x=t.repeat_y=False;t.write(s.sb.tobytes());t.use(0)
                sx,sy=sp['sh'];H=2.35;p=s.pr['s'];p['VP'].write(np.asarray(s.VP,'f4').T.tobytes());p['o'].value=(a['wx']-1.18,a['wy']-.03,fz+.022);p['ax'].value=(2.36,0,0);p['ay'].value=(sx*H*.62,sy*H*.62,0);p['k'].value=sp['shk'];s.va['s'].render(mg.TRIANGLE_STRIP)
        s.fh.depth_mask=True;c.disable(mg.BLEND);c.disable(mg.DEPTH_TEST);c.disable_direct(0x3000)
        # blur chain
        s.blur(s.hdr,s.fhf[0],s.h[0],(1.0/VW*1.6,0));s.blur(s.h[0],s.fhf[1],s.h[1],(0,1.0/VH*2.0));dof=fr.get('dof',1.);k=max(.6,min(2.6,dof))
        s.blur(s.h[1],s.fhf[0],s.h[0],(k*1.7/VW,0));s.blur(s.h[0],s.fhf[1],s.h[1],(0,k*1.7/VH));s.blur(s.h[1],s.fq[0],s.q[0],(6./VW,0),.95 if not night else .8);s.blur(s.q[0],s.fq[1],s.q[1],(0,6./VH));s.blur(s.q[1],s.fq[0],s.q[0],(14./VW,0));s.blur(s.q[0],s.fq[1],s.q[1],(0,14./VH))
        p=s.pr['t'];s.fl.use();s.hdr.use(0);s.h[1].use(1);s.q[1].use(2);s.dep.use(3)
        fo=fr.get('focus') or (min([q[0] for q in lay if q[1]=='A'],default=6))
        for kk,v in dict(T=0,B=1,G=2,D=3,focus=fo,dof=dof*.85,nearz=NEAR,farz=FAR,sat=sp['sat'],con=sp['con'],gr=sp['gr'],px=(1/VW,1/VH),bl=.5 if night else .3,rect=(0,0,1,1)).items():p[kk].value=v
        s.va['t'].render(mg.TRIANGLE_STRIP);c.enable(mg.BLEND);c.blend_func=mg.ONE,mg.ONE_MINUS_SRC_ALPHA
        for z,ty,a,x,y,k in lay:
            if ty=='A':H=k*262;box=[x-H*.75,y-H*1.02,x+H*.75,y+H*.12]
            else:q=a.get('r',(60,80,60,20));box=[x-q[0]*k,y-q[1]*k,x+q[2]*k,y+q[3]*k]
            def fn(cv,a=a,ty=ty,x=x,y=y,k=k):
                if ty=='A':
                    if 'clip' in a:cv.save();cv.clipRect(sk.Rect.MakeLTRB(0,0,VW,y-(a['clip']-a['wz'])*100*k))
                    rig.draw(cv,a['who'],dict(a['st'],x=x,y=y,s=k))
                    if 'clip' in a:cv.restore()
                else:cv.save();cv.translate(x,y);cv.scale(k,k);a['fn'](cv,s.time);cv.restore()
            s.layer(fn,box,z-((.6 if a['st'].get('sit') else .35) if ty=='A' else .12) if not a.get('ontop') else 0,sp,1 if ty=='A' else .3,a.get('blur',0),a.get('tint'))
        if fr.get('over2d'):s.layer(lambda cv:fr['over2d'](cv,s.time),[0,0,VW,VH],0,dict(sp,tint=(1,1,1)),0,0,None,0)
        c.disable(mg.BLEND);p=s.pr['x'];s.fo.use();s.ldr.use(0);fx=dict(rew=0,vig=.42,fade=0,flash=0,grain=0.,flc=(1,1,1));fx.update(fr.get('fx',{}))
        for kk,v in dict(T=0,t=s.time%50,rect=(0,0,1,1),**fx).items():p[kk].value=v
        s.va['x'].render(mg.TRIANGLE_STRIP)
        if fr.get('post2d'):c.enable(mg.BLEND);s.layer(lambda cv:fr['post2d'](cv,s.time),[0,0,VW,VH],0,dict(sp,tint=(1,1,1)),0,0,None,0,s.fo);c.disable(mg.BLEND)
        return np.frombuffer(s.fo.read(components=3,alignment=1),'u1').reshape(VH,VW,3)[::-1]
    def va_o(s,x,y,z,rx,ry,a,k):
        p=s.pr['o'];p['VP'].write(np.asarray(s.VP,'f4').T.tobytes());ca,sa=cos(a),sin(a);ax=(2*rx*ca,2*rx*sa,0);ay=(-2*ry*sa,2*ry*ca,0);p['ax'].value=ax;p['ay'].value=ay;p['o'].value=(x-ax[0]/2-ay[0]/2,y-ax[1]/2-ay[1]/2,z);p['k'].value=k;s.va['o'].render(mg.TRIANGLE_STRIP)
    def blur(s,src,fb,dst,d,thr=0):
        s.c.disable(mg.DEPTH_TEST);fb.use();src.use(0);p=s.pr['b'];p['T'].value=0;p['d'].value=d;p['thr'].value=thr;p['rect'].value=(0,0,1,1);s.va['b'].render(mg.TRIANGLE_STRIP)
    def layer(s,fn,box,z,sp,sh,blur,tint,rimk=1,dst=None):
        x0,y0=max(0,int(box[0])),max(0,int(box[1]));x1,y1=min(VW,int(box[2])+1),min(VH,int(box[3])+1)
        if x1-x0<2 or y1-y0<2:return
        x1=min(VW,x0+((x1-x0+63)//64)*64);y1=min(VH,y0+((y1-y0+63)//64)*64)
        cv=s.surf.getCanvas();cv.save();cv.clipRect(sk.Rect.MakeLTRB(x0,y0,x1,y1));cv.clear(0);fn(cv);cv.restore();w,h=x1-x0,y1-y0;sub=s.buf[y0:y1,x0:x1]
        if blur:
            import cv2;sub=cv2.GaussianBlur(sub,(0,0),blur)
        t=s.at.get((w,h))
        if t is None:
            if len(s.at)>60:[s.at.pop(k).release() for k in [k for k in s.at if type(k)==tuple and type(k[0])==int][:20]]
            t=s.c.texture((w,h),4);t.repeat_x=t.repeat_y=False;s.at[(w,h)]=t
        t.write(np.ascontiguousarray(sub).tobytes());(dst or s.fl).use();t.use(0);s.dep.use(1);p=s.pr['a'];sc=1.4
        for k,v in dict(T=0,D=1,z=float(z),nearz=NEAR,farz=FAR,sh=.75 if sh==1 else 0,rimk=float(rimk*.40) if sh else 0.,tint=tuple(a*b for a,b in zip(sp['tint'],tint or (1,1,1))),rim=sp['rim'],rect=(x0/VW,1-y1/VH,w/VW,h/VH),tp=(1/w,1/h),rd=sp['rd']).items():p[k].value=v
        s.va['a'].render(mg.TRIANGLE_STRIP)
