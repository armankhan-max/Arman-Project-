import json
sc=None;out=[]
for l in open('script.txt'):
    l=l.strip()
    if not l or l.startswith('# '):continue
    if l.startswith('## '): sc=l[3:];n=0;continue
    s,e,g,t=l.split('|',3)
    out.append(dict(id=f'{sc}_{n:02d}',scene=sc,sp=s,ex=float(e),gap=float(g),text=t));n+=1
json.dump(out,open('lines.json','w'),indent=1)
print(len(out),sum(len(x['text'].split()) for x in out))
