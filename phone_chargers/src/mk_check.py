"""check Mixkit pages one by one (polite): license, title, duration, contentUrl -> assets/mixkit/lic.json"""
import json, subprocess, re, os, time, sys, html
S = os.path.join(os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work')), 'assets/mixkit')
lf = f'{S}/lic.json'
lic = json.load(open(lf)) if os.path.exists(lf) else {}
ids = [x for x in sys.argv[1:] if x.isdigit()]
for vid in ids:
    if vid in lic and lic[vid][0] in ('videoFree', 'videoRestricted'):
        continue
    for att in range(4):
        r = subprocess.run(['curl', '-s', '-L', '--max-time', '30', '-w', '\n%{http_code}', f'https://mixkit.co/free-stock-video/x-{vid}/'],
                           capture_output=True, text=True).stdout
        body, code = r.rsplit('\n', 1)
        if code != '429': break
        print(vid, '429 backoff', flush=True); time.sleep(90 * (att + 1))
    l = re.findall(r'data-license="([^"]*)"', body)
    d = re.search(r'"duration":"PT(\d+)M(\d+)S"', body)
    t = re.search(r'<title>(.*?)</title>', body, re.S)
    cu = re.search(r'"contentUrl":"([^"]+)"', body)
    lic[vid] = [(l[0] if l else '?'), (int(d.group(1)) * 60 + int(d.group(2)) if d else 0),
                html.unescape(t.group(1)).replace(' - Free Stock Video', '').strip()[:90] if t else '', cu.group(1).replace('\\/', '/') if cu else '']
    json.dump(lic, open(lf, 'w'))
    print(vid, lic[vid][0], lic[vid][1], lic[vid][2], flush=True)
    time.sleep(3.0)
