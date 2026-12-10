import json, subprocess, os, sys, time
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
lic=json.load(open(f'{S}/assets/mixkit/lic.json'))
meta=json.load(open(f'{S}/assets/mk/meta.json'))
for vid in sys.argv[1:]:
    if lic.get(vid,['?'])[0]!='videoFree': print(vid,'not confirmed free'); continue
    if vid in meta and not meta[vid].get('skip') and os.path.exists(f'{S}/assets/mk/{vid}.mp4'): continue
    ok=False
    for res in ('1080','720'):
        r=subprocess.run(['curl','-s','-L','--max-time','300','-o',f'{S}/assets/mk/{vid}.mp4','-w','%{http_code}',f'https://assets.mixkit.co/videos/{vid}/{vid}-{res}.mp4'],capture_output=True,text=True).stdout
        if r=='200' and os.path.getsize(f'{S}/assets/mk/{vid}.mp4')>100000: ok=True; break
    if ok:
        meta[vid]={'license':'Mixkit Stock Video Free License','page':f'https://mixkit.co/free-stock-video/x-{vid}/','res':res}
        json.dump(meta,open(f'{S}/assets/mk/meta.json','w'),indent=0); print(vid,res,flush=True)
    else: print(vid,'DLFAIL',flush=True)
    time.sleep(0.3)
