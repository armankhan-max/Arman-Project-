import json, subprocess, re, os, time, sys
import os
S = os.path.join(os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work')), 'assets/mixkit')
lf=f'{S}/lic.json'
ids=sys.argv[1:]
for vid in ids:
    lic=json.load(open(lf))
    if lic.get(vid,['?'])[0] in ('videoFree','videoRestricted'): continue
    r=subprocess.run(['curl','-s','-L','--max-time','30','-w','\n%{http_code}',f'https://mixkit.co/free-stock-video/x-{vid}/'],capture_output=True,text=True).stdout
    code=r.rsplit('\n',1)[-1]
    if code=='429':
        print(vid,'429 -> stop',flush=True); break
    l=re.findall(r'data-license="([^"]*)"',r)
    d=re.search(r'"duration":"PT(\d+)M(\d+)S"',r)
    lic[vid]=[(l[0] if l else '?'),(int(d.group(1))*60+int(d.group(2)) if d else 0)]
    json.dump(lic,open(lf,'w'))
    print(vid,lic[vid],flush=True)
    time.sleep(2.5)
