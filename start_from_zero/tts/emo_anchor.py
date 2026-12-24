"""emotional references of the narrator, same voice identity as N"""
import os,sys; sys.path.insert(0,'tts')
from engine import *; import qa,librosa,soundfile as sf
from voices import V
A={
'warm':("Oh, he was hopeless! Truly hopeless. And I loved him for it, every single day. You should have seen his face when he danced. Like a bear, on roller skates!","laughing while she talks, delighted, affectionate, melody going up and down, big smile, very animated"),
'wry':("Of course he did! He put the ladder on top of the car, and then, he looked for the car. Forty minutes! I counted. I was having my coffee.","comic timing, teasing, mischievous, barely holding back laughter, strong emphasis on the funny words"),
'tender':("He never told me he was scared. He just held my hand, all night long. And in the morning, he whispered, don't go. Please. Not yet.","voice trembling with love, close to tears, breathy, intimate, aching, words catching in her throat"),
'tense':("Don't answer it. Please, don't answer it! The house was dark. The phone kept ringing. And then, very slowly, he reached out his hand.","frightened for him, urgent hushed whisper growing louder, heart pounding, suspense"),
'epic':("You got up! Every single time life knocked you down, you got up! And don't you ever let anybody tell you that it was too late. It was never too late!","passionate, rising, full of pride and fire, tears of joy, voice swelling with emotion"),
}

A={
'warm':("Oh, he was hopeless! Truly hopeless. And I loved him for it, every single day. Like a bear, on roller skates!","laughing while she talks, delighted, melody swinging up and down, big smile, very animated"),
'wry':("Of course he did! He put the ladder on top of the car, and then, he looked for the car. Forty minutes! I counted.","comic timing, teasing, mischievous, holding back laughter, strong emphasis on the funny words"),
'tender':("He never told me he was scared. He just held my hand, all night long. Please, he whispered. Don't go. Not yet.","crying softly, voice trembling with love, breathy, intimate, words catching in her throat"),
'tense':("Don't answer it! Please, don't answer it! The phone kept ringing. And then, very slowly, he reached out his hand.","frightened for him, urgent hushed voice growing louder, heart pounding"),
'epic':("You got up! Every single time life knocked you down, you got up! And it was never too late. Never!","passionate, rising, full of pride and fire, tears of joy, voice swelling with emotion"),
}
e=Engine(); P=[];K=[]; DS="Woman, sixty years old, American, warm husky alto voice with a smile in it, rich and lively. Highly emotional, expressive film acting. "
for k,(t,d) in A.items():
    for i in range(5): P.append(dict(text=t,instruct=DS+d[0].upper()+d[1:]+".",max=170)); K.append(k)
cs=e.generate(P,seed=int(sys.argv[1]) if len(sys.argv)>1 else 3,temp=.95,max_frames=170); R=[]
os.makedirs('tts/emo_c',exist_ok=True); C=[(np.asarray(w),sr) for w,sr in (e.decode(c) for c in cs)]
import pickle
for i,(k,c,(w,sr)) in enumerate(zip(K,cs,C)):
    x=librosa.resample(w,orig_sr=sr,target_sr=16000); a,b=qa.f0(x); R.append(dict(k=k,i=i,c=c,w=w,sr=sr,emb=qa.emb(x),x=x,f0=a,sd=b)); print(k,i,'f0',round(a),'sd',round(b,1),'dur',round(len(w)/sr,1),flush=True)
pickle.dump((A,R),open('tts/emo_c/r.pkl','wb')); E_=np.stack([r['emb'] for r in R]); print(np.round(E_@E_.T,2)[::1].tolist()); print('ALLDONE')
