"""Synthetic reference voices (Kokoro) for each character -> $VIDEO_WORK/ref/<SPK>.wav"""
import os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
W=os.environ['VIDEO_WORK'];os.makedirs(W+'/ref',exist_ok=True);k=Kokoro(W+'/tts/kokoro-v1.0.onnx',W+'/tts/voices-v1.0.bin');v=k.get_voice_style
V={'MASTER':(.6*v('bm_george')+.4*v('bm_lewis'),1.0),'FRANK':(.5*v('am_onyx')+.5*v('bm_daniel'),.98),'LINDA':(v('af_sarah'),1.05),'DOGMAN':(v('bm_fable'),1.05),'HOLD':(v('af_sky'),1.05),
'N':(.5*v('am_michael')+.5*v('am_fenrir'),1.12),'YOU':(.6*v('am_puck')+.4*v('am_liam'),1.08),'MIA':(.75*v('af_heart')+.25*v('af_bella'),1.05),'OLD':(.6*v('bm_lewis')+.4*v('am_santa'),.92),
'BOSS':(v('am_onyx'),1.0),'KEVIN':(v('am_echo'),1.12),'SAL':(.6*v('am_eric')+.4*v('am_onyx'),1.05),'PLAYER':(v('am_liam'),1.12),'HUSTLER':(v('am_adam'),1.08),'HAROLD':(v('bm_george'),1.05),'WIFE':(v('bf_emma'),1.08),'LADY':(v('af_nova'),1.1)}
T="Oh, you will not believe what happened to me today! I was walking down the street, minding my own business, when this enormous dog ran straight at me. And you know what? He just wanted my sandwich. Honestly, I laughed so hard that I gave him half of it."
for n,(x,s) in V.items():
    a,sr=k.create(T,voice=x,speed=s,lang='en-us');sf.write(f'{W}/ref/{n}.wav',a,sr);print(n,len(a)/sr)
