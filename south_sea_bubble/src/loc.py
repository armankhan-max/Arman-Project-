import json,sys,subprocess,urllib.parse,time,os
S='/tmp/claude-0/s/318970908325/scratchpad/work2/assets/loc'; os.makedirs(S,exist_ok=True)
IDX=f'{S}/index.json'; idx=json.load(open(IDX)) if os.path.exists(IDX) else {}
UA='HistoryDocumentary/1.0 (low-volume research; generic client)'
for q in sys.argv[1:]:
    tag,_,query=q.partition('=')
    u='https://www.loc.gov/photos/?'+urllib.parse.urlencode({'q':query,'fo':'json','c':25,'fa':'online-format:image'})
    r=''
    for att in range(3):
        r=subprocess.run(['curl','-s','-L','-A',UA,'--max-time','60',u],capture_output=True,text=True).stdout
        if r.startswith('{'): break
        time.sleep(5)
    try: d=json.loads(r)
    except Exception: print('FAIL',tag); continue
    res=[]
    for x in d.get('results',[]):
        imgs=x.get('image_url') or []
        if not imgs: continue
        res.append({'title':x.get('title','')[:150],'img':imgs[-1],'thumb':imgs[0],'id':x.get('id'),'date':x.get('date'),'rights':(x.get('rights') or x.get('rights_advisory') or [''])[:1]})
    idx[tag]=res; print(tag,len(res),flush=True); time.sleep(1)
json.dump(idx,open(IDX,'w'),indent=0)
