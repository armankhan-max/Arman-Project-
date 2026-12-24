import kokoro_onnx,soundfile as sf,numpy as np,librosa
k=kokoro_onnx.Kokoro('tts/kokoro-v1.0.onnx','tts/voices-v1.0.bin')
print(k.get_voices())
g=k.get_voice_style
hype="Oh my gosh, you will not believe what happened! I was right there, and then, boom! Everything exploded! Are you serious? No way! That was the most incredible thing I have ever seen in my whole life!"
nar="Wait, wait, wait. Look at this! One second he's standing right there, and the next, gone! Nobody saw it. Nobody! And here's the crazy part... it was only the beginning."
soft="Hey, sweetheart. Come here. It's okay, I promise. We are going to be just fine, you and me. Oh, I missed you so much. Now, who wants breakfast?"
V={'N':(0.5*g('am_michael')+0.5*g('am_fenrir'),nar,1.12,0),
'YOU':(0.6*g('af_bella')+0.4*g('am_puck'),hype,1.1,3.0),
'LITTLE':(0.7*g('af_bella')+0.3*g('am_puck'),soft,1.0,4.5),
'MAX':(0.5*g('am_puck')+0.5*g('af_nicole') if False else 0.55*g('am_puck')+0.45*g('af_sky'),hype,1.12,3.5),
'DEREK':(0.8*g('am_puck')+0.2*g('af_sky'),soft,1.0,2.0),
'MOM':(g('af_heart'),soft,1.05,0),
'DAD':(0.6*g('am_eric')+0.4*g('am_onyx'),soft,1.05,0),
'CRANE':(0.6*g('bf_isabella')+0.4*g('af_kore'),hype,1.1,-1.0),
'DOG':(g('am_puck'),hype,1.2,1.0),
'DOC':(g('af_sarah'),soft,1.05,0),
'MIA':(g('af_bella'),soft,.95,6.5),
'MONSTER':(g('am_onyx'),hype,.95,-2)}
for n,(st,tx,sp,p) in V.items():
    a,sr=k.create(tx,voice=st,speed=sp,lang='en-us')
    if p: a=librosa.effects.pitch_shift(a,sr=sr,n_steps=p)
    a=a/np.abs(a).max()*.85
    sf.write(f'refs/{n}.wav',a,sr); print(n,len(a)/sr)
