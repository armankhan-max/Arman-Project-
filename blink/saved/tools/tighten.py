"""python tighten.py blinkN  : shortens unnatural pauses in vo/clean.wav and moves every word time and music cue with them (the old files are kept in old/before_tight)"""
import json,sys,os,shutil,re,numpy as np,soundfile as sf
N=sys.argv[1]; F=f'/root/glassgirl/films/{N}/'; K=F+'old/before_tight/'; os.makedirs(K,exist_ok=True)
for f in('vo/clean.wav','vo/lines.json','notes/cues.json'):
    if not os.path.exists(K+os.path.basename(f)): shutil.copy(F+f,K)
x,sr=sf.read(K+'clean.wav'); L=json.load(open(K+'lines.json')); C=json.load(open(K+'cues.json'))
h=sr//100; e=np.sqrt(np.convolve(x*x,np.ones(2*h)/(2*h),'same')[::h]+1e-12); q=20*np.log10(e/np.percentile(e,95))<-32; P=[]; i=0
while i<len(q):
    j=i
    while j<len(q) and q[j]: j+=1
    if j-i>12: P.append((i/100,j/100))
    i=max(j,i+1)
W=[(l['at']+w[1],l['at']+w[2],w[0],l['id'],k==len(l['words'])-1) for l in L for k,w in enumerate(l['words'])]
cut=[]; rep=[]
for a,b in P:
    d=b-a
    if a<.05 or b>len(x)/sr-.05: continue
    m=(a+b)/2; n=min(range(len(W)-1),key=lambda i:abs((W[i][1]+W[i+1][0])/2-m)+(.0 if W[i][0]<a+.05 else 1)); pn=lambda s:re.search(r'[,:;—.!?…]["”]?$',s)
    if not pn(W[n][2]) and n and pn(W[n-1][2]) and W[n][0]>a-.45 and not any(c>W[n-1][0]+.05 and d_<a-.02 for c,d_ in P): n-=1     # the listener put the next word before the pause
    w=W[n][2]; sec=W[n][3][0]!=W[n+1][3][0]
    t=.34 if sec else .30 if w.endswith(('...','…')) else .27 if re.search(r'[.!?]["”]?$',w) else .17 if re.search(r'[,:;—]$',w) else .10
    t={('Zero','notifications.'):.27,('Right','eye,'):.22,('Hit','buy'):.25,('zero','and'):.16,('minute','equals'):.16,('faint','buzz...'):.16,('is','dead'):.13}.get((w,W[n+1][2]),t)
    if re.search(r'^(One|Two|Three|Four|Five|Six|Seven|Eight|Nine)!',w): t=.30
    if W[n][3]=='a07' and N=='blink7' and W[n][4]: t=.6     # everyone holds their breath
    if d>t+.05: cut.append((a+t*.55,b-t*.45)); rep.append((round(a,1),round(d,2),t,w,W[n+1][2]))
g=lambda t:t-sum(max(0,min(t,b)-a) for a,b in cut)
y=x; n=sr//100
for a,b in reversed(cut):
    i,j=int(a*sr),int(b*sr); u=np.linspace(0,1,n); y=np.concatenate([y[:i],y[i:i+n]*(1-u)+y[j:j+n]*u,y[j+n:]])
en=np.sqrt(np.convolve(y*y,np.ones(1200)/1200,'same')); pk=np.percentile(en[en>.004],92)
for l in L:
    A=l['at']; at=g(A); W2=[[w,round(g(A+p)-at,3),round(max(g(A+p)+.04,g(A+r))-at,3)] for w,p,r in l['words']]; end=at+W2[-1][2]
    l.update(at=round(at,3),dur=round(end-at,3),words=W2)
    if 'env' in l: l['env']=[round(float(np.clip(en[min(len(en)-1,int((at+f/24)*sr))]/pk,0,1)**.8),3) for f in range(int((end-at)*24)+2)]
for k in('music','ambience'):
    for m in C.get(k,[]):
        for q_ in('from','to'):
            if isinstance(m.get(q_),(int,float)): m[q_]=round(g(m[q_]),2)
sf.write(F+'vo/clean.wav',y,sr); json.dump(L,open(F+'vo/lines.json','w'),ensure_ascii=False); json.dump(C,open(F+'notes/cues.json','w'))
print(N,'cuts',len(cut),'removed',round(sum(b-a for a,b in cut),2),'s; now',round(len(y)/sr,2)); json.dump(cut,open(F+'notes/tight_cuts.json','w'))
if '-v' in sys.argv: print(*rep,sep='\n')
