import json,subprocess,os,re
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
W='/tmp/claude-0/s/318970908325/scratchpad/work2'
UA='HistoryDocumentary/1.0 (generic client)'
loc=json.load(open(f'{W}/assets/loc/index.json'))
L=dict(a.split('=') for a in open(f'{W}/notes/picks_loc.txt').read().split())
for name,k in L.items():
    out=f'{W}/assets/img/{name}.jpg'
    if os.path.exists(out): continue
    t,i=k.rsplit('_',1); r=loc[t][int(i)]
    b=re.sub(r'_150px\.jpg.*$','',r['img'])
    cands=[b.replace('/service/','/master/')+'u.tif', b+'r.jpg']
    for u in cands:
        tmp=out+'.tmp'
        c=subprocess.run(['curl','-s','-L','-A',UA,'--max-time','240','-o',tmp,'-w','%{http_code}',u],capture_output=True,text=True).stdout
        if c=='200':
            try:
                im=Image.open(tmp); im.load(); im=im.convert('RGB') if im.mode!='I;16' else im.point(lambda x:x/256).convert('RGB')
                if max(im.size)>2600: im.thumbnail((2600,2600),Image.LANCZOS)
                if max(im.size)<500: continue
                im.save(out,quality=92); print(name,im.size,u[-12:],flush=True); break
            except Exception as e: print(name,'err',e)
        if os.path.exists(tmp): os.remove(tmp)
    if os.path.exists(out+'.tmp'): os.remove(out+'.tmp')
    if not os.path.exists(out): print(name,'FAILED')
