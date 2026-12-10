import json, sys, time, subprocess, urllib.parse, os, re, html, hashlib
import os
S = os.path.join(os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work')), 'assets/commons')
UA="BabyProductsDocumentary/1.0 (one-off low-volume research; generic client)"
idx=json.load(open(f'{S}/index.json'))
pats=[l.strip() for l in open(sys.argv[1]) if l.strip() and not l.startswith('#')]
titles=[]
for p in pats:
    m=[t for t in idx if p.lower() in t.lower()]
    if not m: print('NOMATCH',p); continue
    titles.extend(m[:int(sys.argv[2]) if len(sys.argv)>2 else 3])
titles=list(dict.fromkeys(titles))
meta=json.load(open(f'{S}/dl.json')) if os.path.exists(f'{S}/dl.json') else {}
todo=[t for t in titles if t not in meta]
for i in range(0,len(todo),40):
    chunk=todo[i:i+40]
    q=urllib.parse.urlencode({'action':'query','titles':'|'.join(chunk),'prop':'imageinfo','iiprop':'url|size','iiurlwidth':1280,'format':'json'})
    time.sleep(2)
    d=None
    for att in range(5):
        r=subprocess.run(['curl','-s','-A',UA,'https://commons.wikimedia.org/w/api.php?'+q],capture_output=True,text=True).stdout
        if r.startswith('{'): d=json.loads(r); break
        time.sleep(20*(att+1))
    if d is None: print('FAILED chunk'); continue
    for p in d['query']['pages'].values():
        ii=p['imageinfo'][0]; u=ii.get('thumburl') or ii['url']
        if ii['width']<=1280: u=ii['url']
        u=u.split('?')[0]; ext=u.split('.')[-1].lower()
        if ext in ('tif','tiff'): u=ii['thumburl']; ext='jpg' if 'jpg' in u.lower() else u.split('.')[-1].lower()
        fn='c_'+re.sub(r'[^A-Za-z0-9]+','_',p['title'][5:])[:60]+'.'+ext
        import glob
        base=fn.rsplit('.',1)[0]
        ex=[g for g in glob.glob(f'{S}/{base}.*') if not g.endswith('.bin')]
        if ex and subprocess.run(['file','-b','--mime-type',ex[0]],capture_output=True,text=True).stdout.startswith('image/'): fn=os.path.basename(ex[0])
        else:
            for att in range(5):
                time.sleep(6)
                subprocess.run(['curl','-s','-A',UA,'-o',f'{S}/{fn}',u])
                t=subprocess.run(['file','-b','--mime-type',f'{S}/{fn}'],capture_output=True,text=True).stdout.strip()
                if t.startswith('image/'): break
                time.sleep(60*(att+1))
            else:
                print('DLFAIL',fn); continue
        meta[p['title']]={'file':fn,'license':idx[p['title']]['license'],'artist':idx[p['title']]['artist'],'url':ii['url']}
        print(fn, idx[p['title']]['license'], flush=True)
        json.dump(meta,open(f'{S}/dl.json','w'),indent=1)
json.dump(meta,open(f'{S}/dl.json','w'),indent=1)
