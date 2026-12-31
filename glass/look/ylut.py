import numpy as np
from scipy.ndimage import map_coordinates
def cube(f): a=np.loadtxt(f,skiprows=1,dtype='f4').reshape(33,33,33,3); return a      # [b,g,r]
Y=np.arange(256,dtype='f4')
for n in('bg','ch'):
    L=cube(n+'.cube'); o=np.memmap(n+'.bin','<u4','w+',shape=(256,256,256))
    for u in range(256):
        V,Yy=np.meshgrid(np.arange(256,dtype='f4'),Y,indexing='ij'); y=(Yy-16)/219; cb=(u-128)/224.; cr=(V-128)/224
        r=np.clip(y+1.402*cr,0,1); g=np.clip(y-.344136*cb-.714136*cr,0,1); b=np.clip(y+1.772*cb,0,1); q=np.stack([b,g,r])*32
        R,G,Bl=[map_coordinates(L[...,k],q,order=1,mode='nearest') for k in range(3)]
        yo=.2126*R+.7152*G+.0722*Bl; uo=(Bl-yo)/1.8556; vo=(R-yo)/1.5748
        Yo=np.clip((16+219*yo)*256,0,65280).astype('u4'); Uo=np.clip(np.rint(128+224*uo),16,240).astype('u4'); Vo=np.clip(np.rint(128+224*vo),16,240).astype('u4'); o[u]=(Yo<<16)|(Uo<<8)|Vo
    o.flush()
