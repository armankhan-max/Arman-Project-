"""second, strongly emotional pass of the narrator (and Rose on the tape). python tts/emo_vo.py  -> voe/<id>.wav + voe/lines.json ; resumable"""
import os,sys; sys.path.insert(0,'tts')
import make_vo as mv; from make_vo import *
VE=W+'/voe'; TE=W+'/tts/takes_e'; [os.makedirs(p,exist_ok=True) for p in(VE,TE)]; mv.VO=VE; mv.T=TE
OLD={l['id']:l for l in json.load(open(W+'/vo/lines.json'))}
MOOD=dict(neutral='wry',sarc='wry',tender='tender',sad='tender',epic=os.environ.get('EPIC','tender'),tense='tender',panic='tender',whisper='tender',fun='wry',soft='tender')
BASE=dict(neutral='vivid and animated storytelling, lively melody, clearly feeling every word',sarc='teasing, mischievous comic timing, big smile, holding back a laugh',tender='voice full of love, trembling a little, close to tears, intimate',sad='heartbroken, voice cracking, fighting back tears',epic='passionate, swelling with pride and emotion, building to the last words',tense='urgent, breathless suspense, frightened for him',panic='screaming in desperate terror, begging him',whisper='breathy whisper, trembling with hope',fun='laughing out loud with love',soft='very soft, voice breaking with love')
D=dict(o01='starts warm, then pity, then the last sentence breaks your heart',o02='proud and bright, then it all collapses',o03='amused, chuckling',o04='mysterious, drawing the listener in, wonder on the last question',o05='hushed awe',o07='bold challenge, then each No hits harder, then a wry smile',o08='mocking everybody, then fierce, then a secret promise',
a01='delighted introduction of a man she adores',a02='bursting to tell the joke',a03='proud, tickled by the memory',a04='teasing, then suddenly quiet and sad',a06='quiet heartbreak, protecting something precious',a07='playful vanity, glowing, grandly pleased with herself',a08='cheeky, very pleased with herself',a09='voice cracking with grief, almost unable to say the last words',a10='tears and a tender smile',a12='aching, weary',a13='deep sorrow and wonder',
b01='cheerful, then puzzled, then sinking dread',b05='bitter, disbelieving',b06='fond, proud chuckle',b07='tight and bitter, sarcastic about the bank',b09='stung, dry, wounded',b10='ominous, chilling',b13='horrified, wishing she could stop him',b14='panicking, faster and faster, then breaking on the last line',b15='anguished',b16='dread, then the floor falls away',b17='devastated, flat with shock',b18='furious, protective anger, fierce love',b19='heart torn, quiet tears',b20='barely able to speak, tears',
c01='tender pity, then a spark of hope',c03='pleading with him to say it, frustrated, desperate love',c06='exasperated, rolling her eyes',c07='creeping horror',c09='cold fear, whispering',c11='disgusted, very funny',
d01='bright, plucky, amused',d02='wonder, warmth, discovery',d03='tickled, mischievous, about to burst out laughing',d05='giggling at his cheek',d06='mock-grand, amused',
e03='gleefully mocking',e05='exasperated, then outraged and laughing',e06='crushed, more tired with every word',
f01='like the start of a legend, thrilled',f03='delighted, relishing the fight',f06='wincing, then awe and joy',f07='gleeful list, comic punchline',f08='pure relief and delight',f10='tense hope, holding her breath',f11='deeply moved, tearful gratitude',f13='overwhelmed tenderness, tears of relief',
g01='proud, brisk, then playful alarm',g02='excited, hopeful',g03='crestfallen, comic',g06='melting with compassion',g07='breathless hope, then pure wonder',g08='crying softly, happy tears',g09='revelation, overwhelmed, tears of understanding',g10='thrilled, more excited with each one',g13='delighted, laughing at the arithmetic',g14='fascinated, eager, defiant joy',g15='triumphant, teasing, loving',
h01='happy, then a groan of dread',h03='anxiety rising, trapped',h06='heartsick',h07='lonely, on the edge of crying',h08='growing alarm, fear',h11='SCREAMING at him in terror, begging, sobbing, then yelling the answer',h12='breathless',h13='urgent hope, trembling, hands shaking',h15='explosion of joy and tears',
i01='sparkling, festive, amused',i03='caught red-handed, trying not to laugh',i06='tender worry, then proud',j01='urgent, then each thing he finds hurts more, breaking on the hat',j07='grief and exasperated love for both of them',j10='laughing through tears',j12='seductive warning, uneasy',j18='swelling awe, tears of pride',
k01='sudden alarm',k03='recognising the horror, sick feeling',k06='shaking with anger',k07='wicked delight',k09='gleeful, savouring every detail, giggling',k13='triumphant, rousing',k14='sudden deadly quiet',k18='earnest, protective, urgent advice',k19='playful, laughing',
l01='hushed night-time tenderness',l03='careful, breath held, loving memory',l04='trembling whisper',l08='the softest, most loving hello, voice breaking',l09='smiling through tears, revealing the secret',m01='loving, crying a little, remembering',m02='fierce and funny',m03='emotional, reliving the terror, then overflowing love',m08='enormous tenderness, crying',m09='passionate, building sentence by sentence to a triumphant, tearful climax',m10='gentle, encouraging, tears',m11='victorious little laugh',
n01='wise, wry, content',n02='proud, amused',n04='delicious revenge, laughing',n05='affectionate, then wistful',n08='scandalised delight',n09='heart stopping, breath catching',n11='brave, letting him go, tears in her voice, smiling',n12='laughing softly through tears',n13='breathless wonder, joy',n15='amused suspense',n17='inspiring, passionate, defiant hope',n18='speaking straight to one lonely listener, deeply loving, then fierce',n19='saying goodbye, holding back tears, proud',n21='loving smile, through tears',n22='bursting into loving laughter',
l05='excited, laughing, mock-scolding him',l06='sudden tenderness, she knows she is dying, tears and a smile',m04='playful, bossy, laughing',m05='pleading, serious love',m06='crying, insisting, letting him go')
L=[l for l in S if l['spk'] in('NARR','ROSE') and not os.path.exists(f"{TE}/{l['id']}.line.json")]
AN={k:(torch.load(f'{W}/tts/anchor/N_{k}.pt',weights_only=True),open(f'{W}/tts/anchor/N_{k}.txt').read()) for k in('wry','tender','epic')}
n0=np.load(W+'/tts/anchor/N_wry.npy')
def ins(l): return 'Woman, sixty years old, American, warm husky alto voice, rich and lively. Highly emotional, expressive film acting. '+D.get(l['id'],'')+'; '+BASE.get(l['note'],BASE['neutral'])+'.'
def jd(l,x,w16,h,sr):
    e=qa.wer(l['text'],h)
    if e>.02: h2=qa.asr(w16,mv.PR)[0]; e2=qa.wer(l['text'],h2); h,e=(h2,e2) if e2<e else (h,e)
    d=len(x)/sr; l_=l; sim=float(n0@qa.emb(w16)); a,b=qa.f0(w16); r=np.log(d/OLD[l['id']]['dur']); E_=20*np.log10(np.abs(w16).std()+1e-6)
    sc=-6*max(0,e-.04)+3.2*sim+.32*min(b,6.5)-1.6*max(0,abs(r)-.08)-(1.5 if sim<.6 else 0)-max(0,(a-(330 if l['note']=='panic' else 280))/35)-max(0,(185-a)/35)
    return dict(score=round(float(sc),2),wer=round(e,2),sim=round(sim,2),f0=round(a),sd=round(b,1),r=round(float(np.exp(r)),2),dur=round(d,2),asr=h)
e=Engine(); t0=time.time(); G=[[l for l in L if l['id'][0] in g] for g in('oab','cdef','gh','ijk','lmn')]; NB=int(os.environ.get('BATCH','20')); J=[]
for g in G:
    j=[(l,k) for l in g for k in range(3)]; j.sort(key=lambda q:len(q[0]['text'])); J+=[j[i:i+NB] for i in range(0,len(j),NB)]
for bi,B in enumerate(J):
    P=[]
    for l,k in B: c,rt=AN[MOOD.get(l['note'],'warm')]; P.append(dict(text=l['text'],instruct=ins(l),ref_text=rt+' ',ref_codes=c,max=int(12.5*OLD[l['id']]['dur']*1.35)+12))
    cs=e.generate(P,seed=500+bi,temp=1.0,max_frames=420); X=[]
    for c,p in zip(cs,P): w,sr=e.decode(c,p['ref_codes'],nctx=12); X.append((np.asarray(w),sr))
    TX=[trim(w,sr) for w,sr in X]; X16=[librosa.resample(x,orig_sr=24000,target_sr=16000) for x in TX]; H=mv.asr_many(X16); ids=[]
    for (l,k),(w,sr),x,x16,h in zip(B,X,TX,X16,H):
        i=l['id']; sf.write(f'{TE}/{i}_{k}.wav',w,sr); p=f'{TE}/{i}.json'; M=json.load(open(p)) if os.path.exists(p) else {}
        try: M[str(k)]=jd(l,x,x16,h,sr)
        except Exception as z: M[str(k)]=dict(score=-9,wer=9,sim=0,sd=0,r=0,dur=0,asr=repr(z))
        json.dump(M,open(p,'w')); ids.append(i)
    for i in sorted(set(ids)):
        M=json.load(open(f'{TE}/{i}.json')); k=max(M,key=lambda k:M[k]['score']); w,sr=sf.read(f'{TE}/{i}_{k}.wav',dtype='float32'); mv.save(BY[i],w,sr); m=M[k]; print(i,k,{a:m[a] for a in('score','wer','sim','sd','r')},'' if m['wer']<.05 else 'ASR: '+m['asr'][:150],flush=True)
    print(f'== batch {bi+1}/{len(J)} elapsed {time.time()-t0:.0f}',flush=True)
