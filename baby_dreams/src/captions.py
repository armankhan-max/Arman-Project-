import sys,re,json
sys.path.insert(0,'src');import shots
T=json.load(open('tl.json'));A={s['id']:s for s in T['shots']};D='/home/user/Arman-Project-/baby_dreams/'
NM={'N':'Narrator','B':'Boy','M':'Mia','K1':'Baby','K2':'Baby','G':'Grandpa','L':'Grandma','P':'Mom','D':'Dad','R':'Driver','W':'Woman','X':'Man'}
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
n=0;o=[];sc=[]
for s in shots.load():
    for (a,b),l in zip(A[s['id']]['lt'],s['lines']):
        sc.append(f"{NM[l['spk']]}: {l['t']}")
        P=[p for p in re.split(r'(?<=[.!?])\s+',l['t'])];C=[]
        for p in P:
            if C and len(C[-1])+len(p)<60: C[-1]+=' '+p
            else: C.append(p)
        L=sum(map(len,C));u=a
        for p in C:
            v=u+(b-a)*len(p)/L;n+=1;o.append(f"{n}\n{f(u)} --> {f(v)}\n{p}\n");u=v
open(D+'captions_en.srt','w').write('\n'.join(o));open(D+'script.txt','w').write('What If Babies Told You Their Dreams?\n\n'+'\n'.join(sc)+'\n');print(n)
