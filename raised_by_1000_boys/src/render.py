import sys,os,time,subprocess,numpy as np,cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import film; film.IMG='img'
import build; cv2.setNumThreads(1)
from film import *
import shots3
SH=shots3.SHOTS; TT,T,END=build.shot_times(SH)
# keep order strictly increasing
for i in range(1,len(TT)):
    if TT[i]<TT[i-1]+.05: print('ORDER',SH[i].at,SH[i].off,TT[i-1],TT[i],file=sys.stderr); TT[i]=TT[i-1]+.05
TT[0]=0.0
def dur(i): return (TT[i+1] if i+1<len(TT) else END)-TT[i]
def frame(i,t,prev=None):
    r=Runner(SH[i],dur(i),build.talkf,TT[i]); f=r.render(t); return finish(f,t,dur(i),SH[i],i==0,i==len(SH)-1,prev)
if __name__=='__main__':
    m=sys.argv[1]
    if m=='stills':   # stills out.jpg i0 i1 [frac] [cols]
        film.IMG=sys.argv[6] if len(sys.argv)>6 else 'lo_img'; o,a,b=sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); fr=float(sys.argv[5]) if len(sys.argv)>5 else .6; I=[]
        for i in ([int(q) for q in sys.argv[7].split(',')] if len(sys.argv)>7 else range(a,min(b,len(SH)))):
            try: f=frame(i,dur(i)*fr)
            except Exception as e:
                import traceback; print('ERR',i,SH[i].at,SH[i].off,repr(e)); traceback.print_exc(limit=-2); f=np.zeros((H,W,3),np.uint8)
            f=cv2.resize(f,(384,216),interpolation=cv2.INTER_AREA); lb=f"{i} {SH[i].at} {SH[i].off} {dur(i):.1f}s"; cv2.putText(f,lb,(4,12),0,.4,(0,0,0),3); cv2.putText(f,lb,(4,12),0,.4,(255,255,255),1); I.append(f)
        while len(I)%5: I.append(np.zeros_like(I[0]))
        cv2.imwrite(o,np.vstack([np.hstack(I[k:k+5]) for k in range(0,len(I),5)]))
    elif m=='seg':   # seg f0 f1 out
        f0,f1,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-threads','1','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE)
        cur=-1; R=None; last=None; t0=time.time()
        for n in range(f0,f1):
            t=n/FPS; i=max(k for k in range(max(cur,0),len(TT)) if TT[k]<=t+1e-6)
            if i!=cur:
                if last is None and i>0 and SH[i].tr in('x','xs'): last=frame(i-1,dur(i-1)-1/FPS)
                prev=last; R=Runner(SH[i],dur(i),build.talkf,TT[i]); cur=i
            q=t-TT[i]; last_=finish(R.render(q),q,dur(i),SH[i],i==0,i==len(SH)-1,prev); p.stdin.write(last_.tobytes()); last=last_
            if (n-f0)%240==0: print(o[-6:],n-f0,f1-f0,round(time.time()-t0),flush=True)
        p.stdin.close(); p.wait(); print('SEGDONE',o,flush=True)
