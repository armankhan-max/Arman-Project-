import json,subprocess,os,sys,time,concurrent.futures as cf
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
W='/tmp/claude-0/s/318970908325/scratchpad/work'
UA='HistoryDocumentary/1.0 (generic client)'
c=json.load(open(f'{W}/assets/img/credits.json'))
def curl(u,o,t=300):
    return subprocess.run(['curl','-s','-L','-A',UA,'--max-time',str(t),'-o',o,'-w','%{http_code}',u],capture_output=True,text=True).stdout
def one(k):
    v=c[k]; out=f'{W}/assets/hires/{k}.jpg'
    if os.path.exists(out): return
    if v['src']!='Library of Congress': return
    js=f'{W}/assets/hires/{k}.json'
    for a in range(4):
        if curl(v['id'].rstrip('/')+'/?fo=json',js,60)=='200': break
        time.sleep(10)
    try: d=json.load(open(js))
    except Exception: print(k,'nojson',flush=True); return
    files=[x for r in d.get('resources',[]) for f in r.get('files',[]) for x in f]
    tif=[x['url'] for x in files if x.get('mimetype')=='image/tiff']
    jp=sorted([x for x in files if x.get('mimetype')=='image/jpeg'],key=lambda x:-(x.get('width') or 0))
    tmp=f'{W}/assets/hires/{k}.tmp'
    for u in tif[:1]+[x['url'] for x in jp[:1]]:
        if curl(u,tmp)=='200':
            try:
                im=Image.open(tmp); im.load(); im=im.convert('RGB')
                if max(im.size)>2600: im.thumbnail((2600,2600),Image.LANCZOS)
                if max(im.size)<=640: continue
                im.save(out,quality=92); print(k,im.size,flush=True); break
            except Exception as e: print(k,'err',e,flush=True)
    if os.path.exists(tmp): os.remove(tmp)
with cf.ThreadPoolExecutor(4) as ex: list(ex.map(one,list(c)))
