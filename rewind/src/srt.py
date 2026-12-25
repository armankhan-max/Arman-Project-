"""captions: python srt.py out.srt"""
import sys,re;from show import SC,LN
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,t*1000%1000);k=0;o=open(sys.argv[1],'w')
for l in SC:
    a,b=LN[l['id']][:2];tx=re.sub(r'\[.*?\]','',l['text']).strip();P=[];cur=''
    for w in tx.split():
        if len(cur)+len(w)>76:P.append(cur);cur=''
        cur=(cur+' '+w).strip()
        if len(cur)>34 and cur[-1] in '.?!':P.append(cur);cur=''
    if cur:P.append(cur)
    n=sum(map(len,P));t=a
    for p in P:e=t+(b-a)*len(p)/n;k+=1;o.write(f'{k}\n{f(t)} --> {f(e)}\n{p}\n\n');t=e
