import sys,os; from eng import *; import ant,fast,time
def one(sh,t,out,sc=.4):
    surf=skia.Surface(W,H); c=surf.getCanvas(); X={}; s=dict(i=1,start=0,end=4,txt=[]); s.update(sh); t0=time.time(); draw(c,s,t,X,100,900); a=finish(surf,3); return cv2.resize(cv2.cvtColor(a,cv2.COLOR_RGBA2BGR),None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA),time.time()-t0
if __name__=='__main__':
    T=[dict(kind='atitle'),dict(kind='amap',a=(0,-89,4000),b=(145,-68,420),reg='mawson',pins=[(142.7,-67,'CAPE DENISON')]),dict(kind='amap',a=(0,-89,4600),b=(0,-89.9,2600),pins=[(106.8,-78.46,'VOSTOK')]),dict(kind='amap',a=(168,-80,900),b=(168,-77.5,160),reg='ross',pins=[(167.15,-77.53,'EREBUS')]),dict(kind='ship'),dict(kind='ship',dark=.2,sun=1),dict(kind='under'),dict(kind='crev'),dict(kind='crev',mode='rope'),dict(kind='crev',mode='look',cam=300),dict(kind='buried',b0=0,b1=.3,men=1,night=.2),dict(kind='buried',b0=.4,b1=1),dict(kind='white'),dict(kind='white',rev=1.,alarm=1),dict(kind='drill'),dict(kind='plane2'),dict(kind='erupt'),dict(kind='bug'),dict(kind='drill',fix=1,rush=.5),dict(kind='amap',a=(-86,-70.8,1500),b=(-86,-70.8,600),reg='belg',night=1,pins=[(-86,-71.2,'BELGICA')])]
    I=[]
    for s in T:
        for tt in ([1.0,2.8] if s['kind'] in('crev','drill','white','buried') else [2.4]): 
            im,dt=one(s,tt,None); print(s['kind'],round(dt*1000),flush=True); I.append(im)
    while len(I)%6: I.append(I[0]*0)
    cv2.imwrite(f'{S}/build/kit.jpg',np.vstack([np.hstack(I[i:i+6]) for i in range(0,len(I),6)]))
