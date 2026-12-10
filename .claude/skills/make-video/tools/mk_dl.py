import subprocess, json, os, sys, time, re
import os
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
OUT=f'{S}/assets/mk'
ids=[x for x in open(sys.argv[1]).read().split() if x.isdigit()]
metaf=f'{OUT}/meta.json'
meta=json.load(open(metaf)) if os.path.exists(metaf) else {}
def run(cmd): return subprocess.run(cmd,capture_output=True,text=True)
for vid in ids:
    if vid in meta and os.path.exists(f"{OUT}/{vid}.mp4"): continue
    r=run(['curl','-s','-L','--max-time','40','-w','\n%{url_effective}',f'https://mixkit.co/free-stock-video/x-{vid}/'])
    h=r.stdout; url=h.strip().split('\n')[-1]
    lic=re.findall(r'data-license="([^"]*)"',h)
    if 'videoFree' not in lic or 'videoRestricted' in lic:
        print(vid,'LICENSE?',lic,flush=True); meta[vid]={'license':lic,'skip':True}; continue
    ok=False
    for res in ('1080','720'):
        u=f'https://assets.mixkit.co/videos/{vid}/{vid}-{res}.mp4'
        rr=run(['curl','-s','-L','--max-time','300','-o',f'{OUT}/{vid}.mp4','-w','%{http_code}',u])
        if rr.stdout.strip()=='200' and os.path.getsize(f'{OUT}/{vid}.mp4')>100000:
            ok=True; break
    if not ok: print(vid,'DLFAIL',flush=True); continue
    meta[vid]={'license':'Mixkit Stock Video Free License','page':url,'res':res}
    json.dump(meta,open(metaf,'w'),indent=0)
    print(vid,res,os.path.getsize(f'{OUT}/{vid}.mp4')//1000000,'MB',flush=True)
    time.sleep(0.5)
print('done')
