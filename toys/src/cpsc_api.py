import json, subprocess, sys, os, urllib.parse, time
# usage: cpsc_api.py tag "title query" [maxrecalls]
tag, q = sys.argv[1], sys.argv[2]; mx = int(sys.argv[3]) if len(sys.argv)>3 else 3
url = "https://www.saferproducts.gov/RestWebServices/Recall?format=json&RecallTitle=" + urllib.parse.quote(q)
d = json.loads(subprocess.run(['curl','-s',url],capture_output=True,text=True).stdout or '[]')
meta = json.load(open('api_meta.json')) if os.path.exists('api_meta.json') else {}
for r in d[:mx]:
    for j,im in enumerate(r.get('Images',[])):
        fn = f"cpsc_{tag}_{r['RecallNumber']}_{j}.jpg"
        if not os.path.exists(fn):
            subprocess.run(['curl','-sL',im['URL'],'-o',fn]); time.sleep(0.5)
            if 'image' not in subprocess.run(['file','--mime-type',fn],capture_output=True,text=True).stdout: os.remove(fn); continue
        meta[fn] = {'recall':r['RecallNumber'],'date':r['RecallDate'][:10],'title':r['Title'],'url':r['URL'],'img':im['URL'],'caption':im.get('Caption','')}
    print(tag, r['RecallNumber'], r['RecallDate'][:10], r['Title'][:90], len(r.get('Images',[])))
json.dump(meta, open('api_meta.json','w'), indent=1)
