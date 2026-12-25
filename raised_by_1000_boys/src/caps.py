import sys,os,textwrap; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build import *
NMS=dict(BUG='JUNE',CAP='CAPTAIN',STICK='STICK',CER='CEREAL',DEX='DEX',TINY='TINY',PROF='PROFESSOR DAVE',GLEN='GLEN',MOM='MOM',MOM2='A MOM',MOM3='A MOM',MOM4='A MOM',OSTICK='EUGENE',ODEX='DEX',OPROF='DAVE',OTINY='TINY',ALL='ALL THE BOYS')
T,e=timeline(); n=0; o=[]
def ts(x): h=int(x//3600); m=int(x%3600//60); s=x%60; return f"{h:02d}:{m:02d}:{int(s):02d},{int(s%1*1000):03d}"
import re
ks=[l['id'] for l in L]
for l in L:
    if l['sp']=='BUG': NMS['BUG']='BUG' if ks.index(l['id'])<ks.index('h9') else 'JUNE'
    if l['id']=='o4': NMS['OSTICK']='OLD MAN'
    if l['id']=='o7': NMS['OSTICK']='EUGENE'
    a,b=T[l['id']]; nm='' if l['sp']=='N' else NMS[l['sp']]+': '
    ss=re.split(r'(?<=[.!?]) +',l['text']); ch=[]; 
    for x in ss:
        if ch and len(ch[-1])+len(x)<70: ch[-1]+=' '+x
        else: ch.append(x)
    tot=sum(len(c)+3 for c in ch); t=a
    for i,c in enumerate(ch):
        d=(b-a)*(len(c)+3)/tot; n+=1; o.append(f"{n}\n{ts(t)} --> {ts(min(t+d,b)+ (.25 if i==len(ch)-1 else 0))}\n"+'\n'.join(textwrap.wrap((nm if i==0 else '')+c,42))+'\n'); t+=d
open(sys.argv[1],'w').write('\n'.join(o)); print(n,'cues')
