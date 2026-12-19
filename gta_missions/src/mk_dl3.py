import subprocess, json, os, sys, re, time
S = os.environ['VIDEO_WORK']; OUT=f'{S}/assets/mk'
meta=json.load(open(f'{OUT}/meta.json'))
for vid in sys.argv[1:]:
    fn=f'{OUT}/{vid}.mp4'
    if os.path.exists(fn) and subprocess.run(['file','-b','--mime-type',fn],capture_output=True,text=True).stdout.startswith('video'): continue
    h=subprocess.run(['curl','-s','-L','--max-time','40',f'https://mixkit.co/free-stock-video/x-{vid}/'],capture_output=True,text=True).stdout
    lic=re.findall(r'data-license="([^"]*)"',h)
    if 'videoFree' not in lic or 'videoRestricted' in lic: print(vid,'LIC?',lic); continue
    m=re.findall(r'"contentUrl":"([^"]+)"',h)
    if not m: print(vid,'no url'); continue
    u=m[0].replace('\\/','/')
    subprocess.run(['curl','-s','-L','--max-time','300','-o',fn,u])
    ok=subprocess.run(['file','-b','--mime-type',fn],capture_output=True,text=True).stdout.startswith('video')
    print(vid,'ok' if ok else 'FAIL',u[-30:],flush=True)
    if ok: meta[vid]={'license':'Mixkit Stock Video Free License','page':f'https://mixkit.co/free-stock-video/x-{vid}/','res':'720'}; json.dump(meta,open(f'{OUT}/meta.json','w'),indent=0)
    time.sleep(15)
