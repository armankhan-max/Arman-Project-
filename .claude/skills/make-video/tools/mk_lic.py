import json, subprocess, re, os, time
from concurrent.futures import ThreadPoolExecutor
import os
S = os.path.join(os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work')), 'assets/mixkit')
idx=json.load(open(f'{S}/index.json'))
lf=f'{S}/lic.json'
lic=json.load(open(lf)) if os.path.exists(lf) else {}
todo=[v for v in idx if v not in lic]
def chk(vid):
    h=subprocess.run(['curl','-s','-L','--max-time','30',f'https://mixkit.co/free-stock-video/x-{vid}/'],capture_output=True,text=True).stdout
    l=re.findall(r'data-license="([^"]*)"',h)
    d=re.search(r'"duration":"PT(\d+)M(\d+)S"',h)
    time.sleep(0.3)
    return vid,(l[0] if l else '?'),(int(d.group(1))*60+int(d.group(2)) if d else 0)
with ThreadPoolExecutor(3) as ex:
    for n,(vid,l,dur) in enumerate(ex.map(chk,todo)):
        lic[vid]=[l,dur]
        if n%50==0:
            json.dump(lic,open(lf,'w')); print(n,flush=True)
json.dump(lic,open(lf,'w')); print('done',sum(1 for v in lic.values() if v[0]=='videoFree'))
