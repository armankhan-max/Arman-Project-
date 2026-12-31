import numpy as np
n=33; g=np.linspace(0,1,n); B,G,R=np.meshgrid(g,g,g,indexing='ij'); c=np.stack([R,G,B],-1).reshape(-1,3); r_,g_,b_=c[:,:1],c[:,1:2],c[:,2:]
W=np.array([.2126,.7152,.0722]); Y=(c@W)[:,None]; mx=c.max(1,keepdims=True); mn=c.min(1,keepdims=True); S=(mx-mn)/np.maximum(mx,1e-3); cl=lambda v:np.clip(v,0,1)
X=[0,.05,.13,.25,.41,.54,.70,.80,.88,.94,1]; x=np.linspace(0,1,512); k=np.hanning(61); k/=k.sum()
def tone(T): t=np.interp(x,X,T); t=np.convolve(np.r_[2*t[0]-t[60:0:-1],t,2*t[-1]-t[-2:-62:-1]],k,'same')[60:-60]; t=np.clip(t,0,1); t[-1]=1; return t
def write(o,f): h=open(f,'w'); h.write(f'LUT_3D_SIZE {n}\n'); [h.write('%.5f %.5f %.5f\n'%tuple(v)) for v in np.clip(o,0,1)]
# character light parts: white skin with its lavender shade, white and cool grey cloth
lav=cl((b_-g_-.015)/.045)*cl((r_-g_+.03)/.03)*cl((Y-.42)/.18)*cl((.42-S)/.12); white=cl((Y-.86)/.08)*cl((.16-S)/.08); ch=np.maximum(lav,white)
def grade(T,sat,lift):
    Yn=np.interp(Y,x,tone(T)); Yn=Yn+(np.minimum(1,Y+lift*(1-Y)*2.2*Y)-Yn)*np.maximum(.9*lav,white); o=c*(Yn/np.maximum(Y,1e-4)); Y2=(o@W)[:,None]; w=cl((.93-Y)/.25)*(1-.85*lav); o=Y2+(o-Y2)*(1+sat*w); blue=cl((b_-r_)/np.maximum(mx,.02)*2.2); wm=w*cl(Y/.15)*(1-.75*blue); return o*np.concatenate([1+.045*wm,1+.003*wm,1-.105*wm],1)
lav=lav*0; white=white*0
t=tone([0,.046,.120,.234,.386,.510,.664,.761,.838,.900,.970]); Yn=np.interp(Y,x,t); o=c*(Yn/np.maximum(Y,1e-4)); Y2=(o@W)[:,None]; w=cl((.95-Y)/.25); o=Y2+(o-Y2)*(1+.05*w); write(o*np.concatenate([1+.010*w,1+0*w,1-.022*w],1),'bg.cube')
Y0=Y; lav=cl((b_-g_-.015)/.045)*cl((r_-g_+.03)/.03)*cl((Y-.42)/.18)*cl((.42-S)/.12)
t=tone([0,.040,.118,.266,.440,.580,.750,.852,.925,.968,1]); Yn=np.interp(Y,x,t); o=c*(Yn/np.maximum(Y,1e-4)); Y2=(o@W)[:,None]; w=cl((.93-Y)/.25)*(1-.7*lav); o=Y2+(o-Y2)*(1+.08*w); warm=cl((Y-.55)/.3)*cl((.3-S)/.2); write(o*np.concatenate([1+.012*warm,1+.006*warm,1-.006*warm],1),'ch.cube')
