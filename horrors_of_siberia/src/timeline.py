import json,os,glob
S=os.environ['VIDEO_WORK']; L=json.load(open(f'{S}/build/raw_lines.json')); al={}
for f in glob.glob(f'{S}/build/al?.json'): al.update(json.load(open(f)))
TITLE=4.6  # opening title before line 0
t=TITLE; prev=None
for i,l in enumerate(L):
    l.update(al[str(i)])
    if prev is not None and l['sec']!=prev['sec']: t+=1.15 if l['sec'] not in('overview',) else .5
    elif prev is not None: t+=.20 if not prev['text'].endswith('...') else .35
    t+=l['p']*.75*(0 if i==0 else 1) if False else 0
    l['start']=t; t+=l['dur']+l['p']; l['end']=l['start']+l['dur']; prev=l
TOTAL=t+4.5
json.dump(dict(total=TOTAL,lines=L),open(f'{S}/build/tl.json','w'))
if __name__=='__main__':
    print('TOTAL',TOTAL/60); print([(i,l['ratio'],l['asr'][:60]) for i,l in enumerate(L) if l['ratio']<.75])
