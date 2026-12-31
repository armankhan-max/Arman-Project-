import math,subprocess,cv2,numpy as np,json
from concurrent.futures import ThreadPoolExecutor
def ps(lon,lat):
    a=6378137.0;f=1/298.257223563;e=math.sqrt(2*f-f*f);p=math.radians(-lat);pc=math.radians(71)
    T=lambda p:math.tan(math.pi/4-p/2)/((1-e*math.sin(p))/(1+e*math.sin(p)))**(e/2)
    mc=math.cos(pc)/math.sqrt(1-(e*math.sin(pc))**2); r=a*mc*T(p)/T(pc) if lat>-89.999 else 0; l=math.radians(lon); return r*math.sin(l),r*math.cos(l)
B="https://gibs.earthdata.nasa.gov/wms/epsg3031/best/wms.cgi?SERVICE=WMS&REQUEST=GetMap&VERSION=1.1.1&SRS=EPSG:3031&FORMAT=image/jpeg&STYLES=&LAYERS=%s&BBOX=%d,%d,%d,%d&WIDTH=%d&HEIGHT=%d%s"
def get(o,lay,cx,cy,h,n,tm=''):
    u=B%(lay,cx-h,cy-h,cx+h,cy+h,n,n,f'&TIME={tm}' if tm else ''); subprocess.run(['curl','-s','-m','60','-o',o,u]); return o
J=[]; META={}
J.append(('maps/ant.jpg','BlueMarble_ShadedRelief_Bathymetry',0,0,4194304,4096,'')); META['ant']=dict(cx=0,cy=0,h=4194304)
P=dict(belg=(-86,-70.8,700e3),mawson=(145,-68,420e3),ross=(168,-78,420e3),pole=(0,-89.99,600e3),vostok=(106.8,-78.46,600e3),novo=(11.85,-70.77,420e3),thw=(-107,-75.3,420e3),route=(168,-83.5,900e3))
for k,(lo,la,h) in P.items():
    x,y=ps(lo,la); META[k]=dict(cx=x,cy=y,h=h)
    for i,d in enumerate(['2023-12-20','2022-12-28','2021-12-24','2023-01-08','2020-01-04']): J.append((f'maps/{k}_{i}.jpg','MODIS_Terra_CorrectedReflectance_TrueColor',x,y,h,2400,d))
if __name__=='__main__':
    with ThreadPoolExecutor(8) as e: list(e.map(lambda j:get(*j),J))
    for k in P:
        A=[a for a in (cv2.imread(f'maps/{k}_{i}.jpg') for i in range(5)) if a is not None and (a.max(2)<4).mean()<.1]
        print(k,len(A)); m=np.median(np.stack(A),0).astype(np.uint8); cv2.imwrite(f'maps/{k}.jpg',m,[1,92])
    json.dump(META,open('maps/meta.json','w'))
    T=[cv2.resize(cv2.imread(f'maps/{k}.jpg'),(480,480)) for k in ['ant']+[k for k in P]]
    while len(T)%5: T.append(T[0]*0)
    cv2.imwrite('maps/sheet.jpg',np.vstack([np.hstack(T[i:i+5]) for i in range(0,len(T),5)]))
