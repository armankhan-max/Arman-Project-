import json,os,re,glob
S=os.environ['VIDEO_WORK']; TL=json.load(open(f'{S}/build/tl.json')); L=TL['lines']; TOT=TL['total']
nz=lambda w:re.sub(r'[^a-z0-9]','',w.lower())
def wt(i,w):
    if isinstance(w,(int,float)): return L[i]['start']+w
    occ=1
    if '#' in w: w,o=w.split('#'); occ=int(o)
    for a,b,x in L[i]['words']:
        if nz(x).startswith(nz(w)):
            occ-=1
            if occ==0: return L[i]['start']+a
    raise KeyError((i,w,L[i]['text']))
CROP={'erebus_mighty_shadow':(.26,.28,.74,.68),'erebus_satellite_summit_2013':(.25,.25,.72,.62),'erebus_ross_island_aster':(.1,.1,.95,.75),'blood_taylor_glacier_landsat':(.05,.1,.95,.85),'blood_falls_location_satellite':(.15,.1,.95,.8),'space_antarctica_limb_galileo':(.1,.05,.9,1)}
FILES={os.path.basename(f).rsplit('.',1)[0]:os.path.basename(f) for d in('ph_hist','ph_nasa','own') for f in glob.glob(f'{S}/assets/{d}/*.*g')}
ARCH=[('belgica_','ARCHIVE: BELGICA EXPEDITION, 1897-99'),('mawson_','ARCHIVE: MAWSON EXPEDITION, 1911-14'),('scott_hut_c',''),('scott_hut_o',''),('scott_cross',''),('scott_','ARCHIVE: TERRA NOVA EXPEDITION, 1910-13'),('shackleton_','ARCHIVE: SHACKLETON EXPEDITION, 1914-17'),('vostok_aerial','US NAVY PHOTO, 1974'),('vostok_ex','US NAVY PHOTO, 1973'),('vostok_station_v','US NAVY PHOTO, 1973'),('vostok_fl','US NAVY PHOTO, 1967'),('vostok_sc','US NAVY PHOTO, 1967'),('vostok_we','US NAVY PHOTO, 1966'),('gen_amundsen','ARCHIVE: AMUNDSEN EXPEDITION, 1910-12'),('flight901_zk','PHOTO: BOB FERNANDES, CC BY 2.0'),('flight901_air','PHOTO: CLIPPERARCTIC, CC BY-SA 2.0'),('flight901_mount','PHOTO: PIERRE ROUDIER, CC BY 2.0'),('novo_surgical','ILLUSTRATIVE: WELLCOME COLLECTION, CC BY 4.0'),('gen_','ARCHIVE: 1911-14')]
SH=[]; CUES=[]; MISS=[]
def add(t,src,o=None,txt=()):
    o=dict(o or {}); 
    if isinstance(src,dict): o={**src,**o}
    elif src.startswith('v:'):
        o.update(kind='video',src=src[2:])
        if not os.path.exists(f'{S}/assets/mk/{src[2:]}.mp4'): MISS.append(src)
    else:
        if src not in FILES: MISS.append(src); src='gen_mushroom_ice'
        o.update(kind='photo',src=FILES[src]); 
        for k,cv in ARCH:
            if src.startswith(k): o.setdefault('arch',cv); break
        
        if src in CROP and 'crop' not in o: o['crop']=CROP[src]
    o['start']=t; o['txt']=[]; SH.append(o); return o
def E(i,shots,texts=(),sfx=()):
    """shots: (anchor,src,opts) ; texts: (string,anchor,style,extras) ; sfx:(name,anchor,db)"""
    first=True
    for s in shots:
        a,src=s[0],s[1]; o=s[2] if len(s)>2 else {}
        t=L[i]['start']-.10 if first else wt(i,a)-.07
        first=False; add(t,src,o)
    for x in texts: TXT.append((wt(i,x[1])-.04,x[0],x[2] if len(x)>2 else 'c',x[3] if len(x)>3 else {}))
    for x in sfx: CUES.append(dict(n=x[0],t=wt(i,x[1])-.03,db=x[2] if len(x)>2 else -14,**(x[3] if len(x)>3 else {})))
TXT=[]
def K(kind,**k): return dict(kind=kind,**k)
def M(a,b,**k): return dict(kind='map',a=a,b=b,**k)
def finish():
    SH.sort(key=lambda s:s['start'])
    for k,s in enumerate(SH): s['end']=SH[k+1]['start'] if k+1<len(SH) else TOT; s['i']=k
    for t,s,st,e in TXT:
        sh=[x for x in SH if x['start']-.02<=t<x['end']][-1]
        d=dict(at=max(.0,t-sh['start']),s=s,st=st,**e); sh['txt'].append(d)
        if st in('b','r'): d.setdefault('hit',True); CUES.append(dict(n='impact_1' if st=='r' else 'impact_2',t=t,db=-9 if st=='r' else -13))
        elif st=='c': CUES.append(dict(n='text_tick',t=t,db=-20))
        elif st=='l': pass
    return SH
