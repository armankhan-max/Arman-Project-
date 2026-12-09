import json, sys, urllib.request, urllib.parse, time
UA={'User-Agent':'doc-video-builder/1.0 (educational)'}
for t in sys.argv[1:]:
    u='https://en.wikipedia.org/api/rest_v1/page/summary/'+urllib.parse.quote(t)
    try:
        j=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read())
        print(t,'|',(j.get('originalimage') or {}).get('source'),'|',j.get('extract','')[:300].replace('\n',' '))
    except Exception as e: print(t,'ERR',e)
    time.sleep(1.5)
