"""Synthetic French reference voices (Piper: tom, siwis, upmc, MLS speakers) for each character -> $VIDEO_WORK/ref/<SPK>.wav"""
import os,numpy as np,soundfile as sf
from piper import PiperVoice,SynthesisConfig
W=os.environ['VIDEO_WORK'];os.makedirs(W+'/ref',exist_ok=True);V={}
T="Oh, tu ne vas jamais croire ce qui m'est arrivé aujourd'hui ! Je marchais tranquillement dans la rue, quand un énorme chien a couru droit sur moi. Et tu sais quoi ? Il voulait seulement mon sandwich. Franchement, j'ai tellement ri que je lui en ai donné la moitié."
C={'N':('tom',None,.92),'YOU':('upmc',1,.95),'MIA':('upmc',0,.95),'OLD':('mls',16,.62),'BOSS':('mls',52,.62),'KEVIN':('mls',56,.52),'VICTOR':('mls',84,.55),'RICO':('mls',28,.6),'PLAYER':('mls',122,.52),'MASTER':('mls',98,.55),'FRANK':('mls',80,.55),'LINDA':('mls',88,.7),
'DOGMAN':('mls',74,.6),'HAROLD':('mls',10,.5),'WIFE':('siwis',None,.95),'LADY':('mls',62,.6),'BABY':('siwis',None,1.1)}
for n,(m,s,ls) in C.items():
    v=V.setdefault(m,PiperVoice.load(f'{W}/piper/fr_FR-{m}-medium.onnx'));a=np.concatenate([c.audio_float_array for c in v.synthesize(T,SynthesisConfig(speaker_id=s,length_scale=ls,noise_scale=.75,noise_w_scale=.9))]);sf.write(f'{W}/ref/{n}.wav',a,v.config.sample_rate);print(n,round(len(a)/v.config.sample_rate,1))
