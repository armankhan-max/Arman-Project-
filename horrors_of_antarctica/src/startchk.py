import edl,cv2,numpy as np;from multiprocessing import Pool;from eng import S,A
V=[(k,s) for k,s in enumerate(edl.SHOTS) if s['kind']=='video']
def f(a):
    k,s=a; o=[]; c=cv2.VideoCapture(f"{A}/mk/{s['src']}.mp4"); d=s['end']-s['start']
    for u in(.02,d-.1):
        c.set(0,(s.get('ss',1)+u)*1000); ok,x=c.read(); x=cv2.resize(x,(150,84)) if ok else np.full((84,150,3),(0,0,255),np.uint8); o.append(x)
    x=np.hstack(o); cv2.putText(x,f"{k} {s['src'][-12:]}",(2,12),0,.38,(0,255,255),1); return x
if __name__=='__main__':
    with Pool(3) as p: T=p.map(f,V)
    while len(T)%8: T.append(T[0]*0)
    cv2.imwrite(f'{S}/build/start.jpg',np.vstack([np.hstack(T[i:i+8]) for i in range(0,len(T),8)]))
