import json,os,subprocess,re,sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
sys.path.insert(0,'tools')
W='/tmp/claude-0/s/318970908325/scratchpad/work'
UA='HistoryDocumentary/1.0 (generic client)'
src=open('tools/getimgs.py').read()
L=eval(re.search(r"^L=(\{.*?\})\nO=",src,re.S|re.M).group(1))
loc=json.load(open('assets/loc/index.json'))
c=json.load(open('assets/img/credits.json'))
miss=[k for k,v in c.items() if v['src']=='Library of Congress' and not os.path.exists(f'assets/hires/{k}.jpg')]
for k in miss:
    t,i=L[k].rsplit('_',1); u=loc[t][int(i)]['img'].split('#')[0]
    base=re.sub(r'(_150px|[a-z])?\.(jpg|gif)$','',u)
    cands=[base.replace('/service/','/master/')+'u.tif', base.replace('/service/','/master/')+'a.tif', base+'v.jpg']
    tmp=f'{W}/assets/hires/{k}.tmp'; ok=False
    for cu in cands:
        r=subprocess.run(['curl','-s','-L','-A',UA,'--max-time','300','-o',tmp,'-w','%{http_code}',cu],capture_output=True,text=True).stdout
        if r!='200': continue
        try:
            im=Image.open(tmp); im.load(); im=im.convert('RGB')
            if max(im.size)>2600: im.thumbnail((2600,2600),Image.LANCZOS)
            if max(im.size)<=700: continue
            im.save(f'{W}/assets/hires/{k}.jpg',quality=92); print(k,im.size,cu[-12:]); ok=True; break
        except Exception as e: pass
    if not ok: print(k,'FAIL',u)
    if os.path.exists(tmp): os.remove(tmp)
