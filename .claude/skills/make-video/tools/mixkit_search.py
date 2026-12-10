import re, sys, json, time, subprocess, html, os
import os
OUT = os.path.join(os.environ.get('VIDEO_WORK', os.path.expanduser('~/video_work')), 'assets/mixkit/index.json')
idx=json.load(open(OUT)) if os.path.exists(OUT) else {}
def fetch(url):
    return subprocess.run(['curl','-s','--max-time','30',url],capture_output=True,text=True).stdout
for q in sys.argv[1:]:
    for page in (1,2):
        url=f'https://mixkit.co/free-stock-video/{q}/' + (f'?page={page}' if page>1 else '')
        h=fetch(url)
        blocks=h.split('data-algolia-analytics-object-id="video-')[1:]
        n=0
        for b in blocks:
            vid=b.split('"')[0]
            t=re.search(r'overlay-video-title">\s*(.*?)\s*</span>',b,re.S)
            d=re.search(r'overlay-video-description">\s*(.*?)\s*</span>',b,re.S)
            if vid not in idx:
                idx[vid]={'title':html.unescape(t.group(1)) if t else '','desc':html.unescape(d.group(1)) if d else '','q':q}
                n+=1
        print(q,page,len(blocks),'new',n, flush=True)
        time.sleep(1.0)
json.dump(idx,open(OUT,'w'),indent=0)
print('total',len(idx))
