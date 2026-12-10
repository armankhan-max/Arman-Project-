import json, sys, time, subprocess, urllib.parse, os, re, html
import os
S = os.path.join(os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work')), 'assets/commons')
UA="BabyProductsDocumentary/1.0 (one-off low-volume research; generic client)"
IDX=f'{S}/index.json'
idx=json.load(open(IDX)) if os.path.exists(IDX) else {}
def get(url):
    for attempt in range(4):
        r=subprocess.run(['curl','-s','-A',UA,'--max-time','40',url],capture_output=True,text=True).stdout
        if r.startswith('{'): return json.loads(r)
        time.sleep(10*(attempt+1))
    return {}
def api(params):
    params['format']='json'
    time.sleep(2.0)
    return get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(params))
def strip(s): return re.sub(r'<[^>]+>','',html.unescape(s or '')).strip()
mode=sys.argv[1]
if mode=='search':
    for q in sys.argv[2:]:
        d=api({'action':'query','generator':'search','gsrsearch':q,'gsrnamespace':6,'gsrlimit':20,'prop':'imageinfo','iiprop':'url|size|extmetadata|mime','iiurlwidth':400})
        pages=d.get('query',{}).get('pages',{})
        n=0
        for p in sorted(pages.values(), key=lambda x:x.get('index',0)):
            ii=p.get('imageinfo',[{}])[0]; em=ii.get('extmetadata',{})
            if not ii.get('mime','').startswith(('image/jpeg','image/png','image/tiff','image/gif','image/webp')) and not ii.get('mime','').startswith('video'): continue
            idx[p['title']]={'q':q,'w':ii.get('width'),'h':ii.get('height'),'mime':ii.get('mime'),'thumb':ii.get('thumburl'),'url':ii.get('url'),
              'license':strip(em.get('LicenseShortName',{}).get('value')),'artist':strip(em.get('Artist',{}).get('value'))[:120],'desc':strip(em.get('ImageDescription',{}).get('value'))[:200]}
            n+=1
        print(q, n, flush=True)
    json.dump(idx,open(IDX,'w'),indent=0)
