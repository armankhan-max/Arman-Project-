import json,os,sys,re,numpy as np,soundfile as sf
L=json.load(open('lines.json'));FPS=24
SPLIT={'storm':[(0,2,'bus'),(2,16,'storm'),(16,17,'class3')],'kitchen':[(0,4,'bed3'),(4,99,'kitchen')],'hosp1':[(0,3,'hosp1'),(3,5,'boop'),(5,99,'hosp1b')],'hosp2':[(0,2,'phone'),(2,99,'hosp2')]}
# lead-in and tail per scene (visual breathing)
LEAD={'bed1':.5,'pizza':.35,'bed2':.35,'hosp1':.5,'boop':.25,'hosp1b':.2,'rules':.2,'class1':.2,'rock':.25,'class2':.3,'dog':.2,'promo':.25,'bus':.2,'storm':.3,'class3':.3,'bed3':.2,'kitchen':.7,'doors':.4,'phone':.5,'hosp2':.3,'night':.5,'hosp3':.35,'end':.5}
TAIL={'bed1':.1,'pizza':.25,'bed2':.15,'hosp1':.1,'rules':.2,'class1':.25,'rock':.9,'class2':.2,'dog':.7,'promo':.2,'bus':.3,'storm':.8,'class3':.5,'bed3':.45,'kitchen':.9,'doors':.6,'phone':.2,'hosp2':.5,'night':1.6,'hosp3':1.4,'end':2.6}
EXTRA=json.load(open('extra.json')) if os.path.exists('extra.json') else {}
best=json.load(open('best.json')) if os.path.exists('best.json') else {}
words=json.load(open('words.json')) if os.path.exists('words.json') else {}
S={};order=[]
for l in L:
    sc,n=l['id'].rsplit('_',1);n=int(n)
    for a,b,nm in SPLIT.get(sc,[(0,99,sc)]):
        if a<=n<b: sc=nm;break
    l['sc']=sc
    if sc not in S:S[sc]=[];order.append(sc)
    S[sc].append(l)
out={'scenes':{},'order':[]};T=0
for sc in order:
    t=LEAD.get(sc,.2);ls=[]
    for l in S[sc]:
        f=f"voc/{l['id']}.wav"
        if os.path.exists(f):
            x,sr=sf.read(f);d=len(x)/sr;h=sr//FPS;r=[float(np.sqrt(np.mean(x[i*h:(i+1)*h]**2))) if len(x[i*h:(i+1)*h]) else 0 for i in range(int(d*FPS)+1)]
            p=np.percentile(r,92)+1e-5;m=[round(min(1.1,max(0,(v/p-.12)*1.0))**.85,2) for v in r]
        else:
            d=len(l['text'].split())/2.9+.25;m=[abs(np.sin(i*.9))*.7 for i in range(int(d*FPS)+1)]
        w=words.get(l['id'])
        if not w:
            ws=l['text'].split();tot=sum(len(q)+2 for q in ws);w=[];c=0
            for q in ws:w.append([q,round(c/tot*d,3),round((c+len(q))/tot*d,3)]);c+=len(q)+2
        t+=EXTRA.get(l['id'],0)
        ls.append(dict(id=l['id'],sp=l['sp'],s=round(t,3),e=round(t+d,3),words=[[q,round(t+a,3),round(t+b,3)] for q,a,b in w],m=m));t+=d+l['gap']*.8
    dur=np.ceil((t+TAIL.get(sc,.2))*FPS)/FPS
    out['scenes'][sc]=dict(start=round(T,4),dur=round(float(dur),4),lines=ls);out['order'].append(sc);T+=dur
out['total']=T;json.dump(out,open('timeline.json','w'))
print('total',T,{k:v['dur'] for k,v in out['scenes'].items()})
