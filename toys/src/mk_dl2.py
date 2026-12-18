"""download ONLY license-verified (videoFree) Mixkit clips. uses JSON-LD contentUrl when present."""
import json, subprocess, os, sys, time
S = os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work'))
lic = json.load(open(f'{S}/assets/mixkit/lic.json'))
mf = f'{S}/assets/mk/meta.json'
meta = json.load(open(mf)) if os.path.exists(mf) else {}
for vid in sys.argv[1:]:
    L = lic.get(vid, ['?'])
    if L[0] != 'videoFree': print(vid, 'not confirmed free:', L[0]); continue
    out = f'{S}/assets/mk/{vid}.mp4'
    if vid in meta and os.path.exists(out) and meta[vid].get('res', '').startswith(('1920', '1080')): continue
    urls = [f'https://assets.mixkit.co/videos/{vid}/{vid}-1080.mp4']
    if len(L) > 3 and L[3]: urls.append(L[3])
    urls.append(f'https://assets.mixkit.co/videos/{vid}/{vid}-720.mp4')
    ok = False
    for u in urls:
        r = subprocess.run(['curl', '-s', '-L', '--max-time', '300', '-o', out, '-w', '%{http_code}', u], capture_output=True, text=True).stdout
        if r == '429': print(vid, '429 backoff', flush=True); time.sleep(60); continue
        if r == '200' and os.path.getsize(out) > 100000:
            pr = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout.strip()
            if pr: ok = True; break
        time.sleep(1.0)
    if ok:
        meta[vid] = {'license': 'Mixkit Stock Video Free License', 'page': f'https://mixkit.co/free-stock-video/x-{vid}/', 'title': L[2], 'res': pr}
        json.dump(meta, open(mf, 'w'), indent=0); print(vid, pr, L[2][:60], flush=True)
    else:
        if os.path.exists(out): os.remove(out)
        print(vid, 'DLFAIL', flush=True)
    time.sleep(1.5)
