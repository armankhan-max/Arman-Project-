import json, sys, urllib.request, urllib.parse, os, re, time
UA={'User-Agent':'doc-video-builder/1.0 (educational)'}
def get(req):
    for k in range(6):
        try: return urllib.request.urlopen(req,timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(8*(k+1)); continue
            raise
    raise Exception('429 forever')
def api(params):
    params.update(format='json')
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(params)
    time.sleep(1.5); return json.loads(get(urllib.request.Request(u,headers=UA)))
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
meta={}
for q in sys.argv[2:]:
    tag,query=q.split('=',1)
    r=api(dict(action='query',generator='search',gsrsearch=query+' filetype:bitmap',gsrnamespace=6,gsrlimit=4,prop='imageinfo',iiprop='url|extmetadata|size',iiurlwidth=1280))
    pages=sorted(r.get('query',{}).get('pages',{}).values(),key=lambda p:p.get('index',0))
    for i,p in enumerate(pages):
        ii=p['imageinfo'][0]; em=ii.get('extmetadata',{})
        lic=em.get('LicenseShortName',{}).get('value','?'); art=re.sub('<[^>]+>','',em.get('Artist',{}).get('value','?'))[:60]
        fn=f'{tag}_{i}.jpg'
        try:
            time.sleep(2); data=get(urllib.request.Request(ii.get('thumburl',ii['url']),headers=UA))
            open(os.path.join(out,fn),'wb').write(data)
            meta[fn]=dict(title=p['title'],lic=lic,artist=art.strip())
            print(fn,p['title'][:70],lic,art.strip()[:30])
        except Exception as e: print('ERR',fn,e)
old=json.load(open(os.path.join(out,'meta.json'))) if os.path.exists(os.path.join(out,'meta.json')) else {}
old.update(meta); json.dump(old,open(os.path.join(out,'meta.json'),'w'),indent=1)
