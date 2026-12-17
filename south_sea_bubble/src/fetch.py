import json,subprocess,os,sys,time,concurrent.futures as cf
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
W='/tmp/claude-0/s/318970908325/scratchpad/work2'
UA='HistoryDocumentary/1.0 (generic client)'
met=json.load(open(f'{W}/assets/met/index.json')); loc=json.load(open(f'{W}/assets/loc/index.json'))
CF=f'{W}/assets/img/credits.json'; cred=json.load(open(CF)) if os.path.exists(CF) else {}
M=dict(a.split('=') for a in open(f'{W}/notes/picks_met.txt').read().split())
L=dict(a.split('=') for a in open(f'{W}/notes/picks_loc.txt').read().split())
def curl(u,o,t=300):
    return subprocess.run(['curl','-s','-L','-A',UA,'--max-time',str(t),'-o',o,'-w','%{http_code}',u],capture_output=True,text=True).stdout
def save(name,tmp):
    im=Image.open(tmp); im.load(); im=im.convert('RGB')
    if max(im.size)>2600: im.thumbnail((2600,2600),Image.LANCZOS)
    im.save(f'{W}/assets/img/{name}.jpg',quality=92); return im.size
def gm(name):
    out=f'{W}/assets/img/{name}.jpg'
    if os.path.exists(out): return
    t,i=M[name].rsplit('_',1); r=met[t][int(i)]; tmp=out+'.tmp'
    for u in (r['img'],r.get('small')):
        if u and curl(u,tmp)=='200':
            try: print(name,save(name,tmp),flush=True); break
            except Exception as e: print(name,'err',e)
    if os.path.exists(tmp): os.remove(tmp)
    cred[name]={'src':'The Metropolitan Museum of Art','title':r['title'],'creator':r['artist'],'date':r['date'],'license':'Public domain (Met Open Access, CC0)','page':r['url']}
def gl(name):
    out=f'{W}/assets/img/{name}.jpg'
    t,i=L[name].rsplit('_',1); r=loc[t][int(i)]
    cred[name]={'src':'Library of Congress','title':r['title'],'id':r['id'],'license':'Public domain / no known restrictions (LOC)'}
    if os.path.exists(out): return
    js=out+'.json'; tmp=out+'.tmp'
    for a in range(3):
        if curl(r['id'].rstrip('/')+'/?fo=json',js,60)=='200': break
        time.sleep(5)
    try: d=json.load(open(js))
    except Exception: d={}
    files=[x for rr in d.get('resources',[]) for f in rr.get('files',[]) for x in f]
    tif=[x['url'] for x in files if x.get('mimetype')=='image/tiff']
    jp=[x['url'] for x in sorted([x for x in files if x.get('mimetype')=='image/jpeg'],key=lambda x:-(x.get('width') or 0))]
    cands=tif[:1]+jp[:1]+[r['img'].split('#')[0]]
    for u in cands:
        if curl(u,tmp)=='200':
            try:
                s=save(name,tmp)
                if max(s)<500: os.remove(out); continue
                print(name,s,flush=True); break
            except Exception as e: pass
    for f in (js,tmp):
        if os.path.exists(f): os.remove(f)
with cf.ThreadPoolExecutor(4) as ex:
    list(ex.map(gm,M)); list(ex.map(gl,L))
json.dump(cred,open(CF,'w'),indent=1)
