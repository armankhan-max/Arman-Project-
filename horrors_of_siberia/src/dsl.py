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
CROP={'nazino_kennan_barge_1885':(.12,.12,.89,.87),'nazino_kennan_convicts_resting':(.10,.12,.90,.88),'nazino_kennan_etape':(.095,.14,.915,.86),
'nazino_kennan_hard_labor_convicts':(.08,.12,.925,.825),'nazino_kennan_women_exiles':(.125,.12,.91,.84),'gen_kennan_algachi_mine':(.08,.12,.915,.81),'gen_kennan_sledge_cold':(.10,.12,.90,.875),'nazino_tomsk_1885':(.09,.12,.905,.885),
'gen_lena_bank_1890':(.05,.06,.90,.92),'gen_yakutsk_street_1890':(.05,.08,.89,.89),'gen_lena_pillars_1890':(.08,.06,.90,.86),'lykov_old_believers_1':(.05,.06,.91,.91),'lykov_old_believers_2':(.05,.07,.91,.90),'lykov_old_believers_3':(.06,.04,.94,.80),
'gen_baikal_ice_1903':(.01,.08,.99,.99),'gen_baikal_icebreaker':(.01,.2,.99,.99),'nazino_tomsk_embankment':(.01,.15,.99,.99),'gen_amazar_river_1908':(.02,.03,.98,.94),'gen_forest_fire_1908':(.03,.03,.97,.96),'gen_rail_rocks_1908':(.03,.03,.97,.95),'gen_taiga_winter_road_1908':(.03,.04,.97,.95),'tunguska_evenki_reindeer_trek':(.17,.15,.95,.90),'gen_chikan_valley_1930':(.03,.05,.95,.88),'gen_lena_raft_1890':(.07,.05,.92,.92)}
for n in 'nazino_burning_stumps nazino_burnt_forest nazino_clearing_forest nazino_cutter_boat nazino_dugouts nazino_komendatura nazino_logging nazino_logjam nazino_mud_road nazino_narym_taiga nazino_settlers_village_1 nazino_settlers_village_2 nazino_vasyugan_river kolyma_dalstroi_conference kolyma_nagaev_bay_construction kolyma_nagaevo_street kolyma_sevlag_hospital'.split(): CROP[n]=(.03,.04,.97,.95)
FILES={os.path.basename(f).rsplit('.',1)[0]:os.path.basename(f) for d in('ph_hist','ph_nasa','own') for f in glob.glob(f'{S}/assets/{d}/*.*g')}
ARCH=[('nazino_ob_',''),('tunguska_three','ARCHIVE: EVENKI, C. 1930'),('tunguska_evenki_chum','ARCHIVE: EVENKI, C. 1930'),('tunguska_evenki_winter','ARCHIVE: EVENKI, C. 1930'),('nazino_kennan','ARCHIVE: SIBERIAN EXILES, 1885'),('nazino_katorga','ARCHIVE: SIBERIAN PENAL COLONY, 1906'),('gen_katorga','ARCHIVE: SIBERIA, 1906'),('nazino_tomsk','ARCHIVE: TOMSK'),('nazino_','ARCHIVE: NARYM REGION, 1930s'),('tunguska_ev','ARCHIVE: EVENKI, EARLY 1900s'),('tunguska_three','ARCHIVE: EVENKI, EARLY 1900s'),('tunguska_f','PHOTO: KULIK EXPEDITION, 1929'),('kolyma_nag','ARCHIVE: NAGAEVO, 1930s'),('kolyma_dals','ARCHIVE: DALSTROI, 1930s'),('lykov_old','ARCHIVE: OLD BELIEVERS, C. 1900'),('lykov_log','DRAWING: OLD BELIEVER VILLAGE, 1926'),('gen_ussuri','ARCHIVE: 1899'),('gen_yakutsk','ARCHIVE: YAKUTSK, 1890'),('flight593_cockpit','SIMULATOR'),('asteroid','ILLUSTRATION: NASA')]
SH=[]; CUES=[]; MISS=[]
def add(t,src,o=None,txt=()):
    o=dict(o or {}); 
    if isinstance(src,dict): o={**src,**o}
    elif src.startswith('v:'):
        o.update(kind='video',src=src[2:])
        if not os.path.exists(f'{S}/assets/mk/{src[2:]}.mp4'): MISS.append(src)
    else:
        if src not in FILES: MISS.append(src); src='gen_lena_bank_1890'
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
