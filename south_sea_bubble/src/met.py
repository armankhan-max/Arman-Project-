import json,sys,subprocess,urllib.parse,time,os,concurrent.futures as cf
S='/tmp/claude-0/s/318970908325/scratchpad/work2/assets/met'
IDX=f'{S}/index.json'; idx=json.load(open(IDX)) if os.path.exists(IDX) else {}
UA='HistoryDocumentary/1.0 (generic client)'
def get(u):
    for a in range(3):
        r=subprocess.run(['curl','-s','-A',UA,'--max-time','40',u],capture_output=True,text=True).stdout
        if r.startswith('{'):
            try: return json.loads(r)
            except Exception: pass
        time.sleep(3)
    return {}
def obj(i):
    d=get(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}')
    if not d.get('isPublicDomain') or not d.get('primaryImage'): return None
    return {'id':i,'title':d.get('title','')[:160],'artist':d.get('artistDisplayName',''),'date':d.get('objectDate',''),'img':d['primaryImage'],'small':d.get('primaryImageSmall'),'url':d.get('objectURL'),'dept':d.get('department','')}
for q in sys.argv[1:]:
    tag,_,query=q.partition('=')
    n=14
    d=get('https://collectionapi.metmuseum.org/public/collection/v1.1/search?'+urllib.parse.urlencode({'q':query,'hasImages':'true','limit':n}))
    ids=(d.get('objectIDs') or [])[:n]
    with cf.ThreadPoolExecutor(4) as ex: res=[r for r in ex.map(obj,ids) if r]
    idx[tag]=res; print(tag,len(res),flush=True)
    json.dump(idx,open(IDX,'w'),indent=0)
