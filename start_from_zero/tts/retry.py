"""more takes for the weak lines only (ids on the command line); keeps the old ones, best score wins"""
import sys,re
ids=sys.argv[1:]; s=open('tts/emo_vo.py').read()
s=s.replace("L=[l for l in S if","L=[l for l in S if l['id'] in RIDS and").replace(" and not os.path.exists(f\"{TE}/{l['id']}.line.json\")","").replace("for k in range(3)]","for k in range(3,6)]").replace("seed=500+bi","seed=900+bi").replace("MOOD.get(l['note'],'warm')","('wry' if k%2 else MOOD.get(l['note'],'wry'))")
s=s.replace("G=[[l for l in L if l['id'][0] in g] for g in('oab','cdef','gh','ijk','lmn')]","G=[L]"); assert 'RIDS' in s and 'range(3,6)' in s
s=s.replace("M[str(k)]=jd(l,x,x16,h,sr)","M[str(k)]=jd(l,x,x16,h,sr); M[str(k)]['score']-=3*max(0,np.log(M[str(k)]['r'])-.06); M[str(k)]['adj']=1")
s=s.replace("+BASE.get(l['note'],BASE['neutral'])+'.'","+BASE.get(l['note'],BASE['neutral'])+(', brisk pace, no long pauses.' if OLD[l['id']]['dur']>4 else '.')")
import json,math
for i in ids:
    p=f'tts/takes_e/{i}.json'; M=json.load(open(p))
    for m in M.values():
        if not m.get('adj') and m['r']>0: m['score']-=3*max(0,math.log(m['r'])-.06); m['adj']=1
    json.dump(M,open(p,'w'))
RIDS=set(ids); sys.argv=sys.argv[:1]; exec(compile(s,'emo_vo','exec'))
