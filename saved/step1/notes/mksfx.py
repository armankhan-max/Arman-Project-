"""makes the band's own sounds (original): python notes/mksfx.py  (inside FILM)"""
import numpy as np,soundfile as sf,json,os
SR=48000; D='sfx/'
def tone(f,d,a=.4): t=np.arange(int(d*SR))/SR; x=np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t); e=np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02); return a*x*e
def tail(x,n=.25): # small room
    y=np.concatenate([x,np.zeros(int(n*SR))]); o=y.copy(); r=np.random.default_rng(1)
    for k,g in((.021,.22),(.037,.15),(.061,.09),(.093,.05)): i=int(k*SR); o[i:]+=y[:-i]*g
    return o
b=tail(tone(1864,.085)); bb=np.zeros(int(.5*SR)); 
low=tail(np.concatenate([tone(740,.12,.42),np.zeros(int(.05*SR)),tone(554,.22,.42)]))
t=np.arange(int(.34*SR))/SR; r=np.random.default_rng(4); z=np.sign(np.sin(2*np.pi*110*t))*.22+r.normal(0,.22,len(t))*(np.sin(2*np.pi*47*t)>.1); z*=np.exp(-t*7)*np.minimum(1,t/.003); z=tail(np.convolve(z,np.ones(4)/4,'same')*1.4,.15)
g=np.arange(int(1.3*SR))/SR; gr=np.sin(2*np.pi*np.cumsum(70+26*np.sin(2*np.pi*2.1*g)+9*np.sin(2*np.pi*13*g))/SR); gr=np.tanh(gr*2.2*(.6+.4*np.sin(2*np.pi*17*g)))*.42*np.sin(np.pi*g/1.3)**.7; gr=np.convolve(gr,np.ones(24)/24,'same')*1.3
I=json.load(open(D+'INDEX.json')); I=[e for e in I if e['name'] not in('beep','beep_low','zap','tummy')]
for n,x in(('beep',b),('beep_low',low*.70),('zap',z*.8),('tummy',gr*.33)): sf.write(D+n+'.wav',np.clip(x,-.95,.95),SR); I.append(dict(name=n,file=f'sfx/{n}.wav',dur=len(x)/SR,description='original sound of the ankle band / stomach',licence='Original, made for this film'))
json.dump(I,open(D+'INDEX.json','w'),indent=0)
