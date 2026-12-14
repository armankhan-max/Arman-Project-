import json, sys, time, subprocess, urllib.parse, os, re, html, hashlib
import os
S = os.path.join(os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work')), 'assets/commons')
UA="StreetFoodDocumentary/1.0 (one-off low-volume research; generic client)"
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
    for att in range(10):
        out=subprocess.run(['curl','-s','-A',UA,'-D','-','https://commons.wikimedia.org/w/api.php?'+q],capture_output=True,text=True).stdout
        hdr,_,r=out.rpartition('\r\n\r\n')
        if r.startswith('{'): d=json.loads(r); break
        ra=re.search(r'(?im)^retry-after:\s*(\d+)',hdr)
        time.sleep(max(int(ra.group(1)) if ra else 30, 15)*(att+1))
    if d is None: print('FAILED chunk'); continue
    for p in d['query']['pages'].values():
        ii=p['imageinfo'][0]
        # Wikimedia asks automated clients to fetch thumbnails in the standard sizes, not originals
        std=[x for x in (330,500,960,1280) if x<ii['width']] or [None]
        tw=std[-1]
        u=(ii.get('thumburl') or ii['url']).split('?')[0]
        if tw and '/1280px-' in u: u=u.replace('/1280px-',f'/{tw}px-')
        elif tw:
            o=ii['url'].split('?')[0]; base=o.split('/')[-1]
            u=o.replace('/wikipedia/commons/','/wikipedia/commons/thumb/')+f'/{tw}px-'+base
            if base.lower().endswith(('.tif','.tiff')): u+='.jpg'
        else: u=ii['url'].split('?')[0]
        ext=u.split('.')[-1].lower()
        if ext in ('tif','tiff'): ext='jpg'
        fn='c_'+re.sub(r'[^A-Za-z0-9]+','_',p['title'][5:])[:60]+'.'+ext
        import glob
        base=fn.rsplit('.',1)[0]
        ex=[g for g in glob.glob(f'{S}/{base}.*') if not g.endswith('.bin')]
        if ex and subprocess.run(['file','-b','--mime-type',ex[0]],capture_output=True,text=True).stdout.startswith('image/'): fn=os.path.basename(ex[0])
        else:
            for att in range(6):
                time.sleep(8)
                hd=subprocess.run(['curl','-s','-A',UA,'-D','-','-o',f'{S}/{fn}',u],capture_output=True,text=True).stdout
                t=subprocess.run(['file','-b','--mime-type',f'{S}/{fn}'],capture_output=True,text=True).stdout.strip()
                if t.startswith('image/'): break
                os.remove(f'{S}/{fn}')
                ra=re.search(r'(?im)^retry-after:\s*(\d+)',hd)
                wait=int(ra.group(1)) if ra else 120*(att+1)
                print('429 wait',wait,flush=True)
                time.sleep(max(wait,30))
            else:
                print('DLFAIL',fn); continue
        meta[p['title']]={'file':fn,'license':idx[p['title']]['license'],'artist':idx[p['title']]['artist'],'url':ii['url']}
        print(fn, idx[p['title']]['license'], flush=True)
        json.dump(meta,open(f'{S}/dl.json','w'),indent=1)
json.dump(meta,open(f'{S}/dl.json','w'),indent=1)
