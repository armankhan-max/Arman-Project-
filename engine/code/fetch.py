# fetch Commons files (title list) with license metadata, gentle on rate limits
import json, sys, urllib.request, urllib.parse, time, re, os
UA={'User-Agent':'doc-video-builder/1.0 (educational)'}
def get(u):
    for k in range(8):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(15*(k+1)); continue
            raise
    raise Exception('429')
out=sys.argv[1]; meta=json.load(open(out+'/meta.json')) if os.path.exists(out+'/meta.json') else {}
for arg in sys.argv[2:]:
    tag,kind,q=arg.split('|',2)
    if os.path.exists(f'{out}/{tag}.jpg'): continue
    try:
        if kind=='wiki':
            j=json.loads(get('https://en.wikipedia.org/api/rest_v1/page/summary/'+urllib.parse.quote(q,safe='')))
            src=(j.get('originalimage') or {}).get('source','')
            if '/commons/' not in src: print(tag,'no commons image',src); time.sleep(6); continue
            fn=urllib.parse.unquote(src.split('?')[0].split('/')[-1])
            if '/thumb/' in src: fn=urllib.parse.unquote(src.split('?')[0].split('/')[-2])
            title='File:'+fn
        elif kind=='file': title='File:'+q
        else:
            time.sleep(6)
            r=json.loads(get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',list='search',srsearch=q+' filetype:bitmap',srnamespace=6,srlimit=1,format='json'))))
            hits=r['query']['search']
            if not hits: print(tag,'no hits'); continue
            title=hits[0]['title']
        time.sleep(6)
        r=json.loads(get('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',titles=title,prop='imageinfo',iiprop='url|extmetadata',iiurlwidth=1600,format='json'))))
        pg=list(r['query']['pages'].values())[0]; ii=pg['imageinfo'][0]; em=ii.get('extmetadata',{})
        lic=em.get('LicenseShortName',{}).get('value','?'); art=re.sub('<[^>]+>','',em.get('Artist',{}).get('value','?')).strip()[:60]
        time.sleep(6); data=get(ii.get('thumburl',ii['url']))
        open(f'{out}/{tag}.jpg','wb').write(data); meta[tag+'.jpg']=dict(title=title,lic=lic,artist=art)
        json.dump(meta,open(out+'/meta.json','w'),indent=1)
        print(tag,title[:70],lic,art[:40],flush=True)
    except Exception as e: print(tag,'ERR',e,flush=True)
    time.sleep(8)
