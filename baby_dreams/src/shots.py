import re,json,os
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STY=" 2D cartoon animation still, clean thick black outlines, flat cel shading, vibrant colors, expressive faces, cinematic composition. Clear readable staging with one focal action, deep perspective, colorful detailed background that fits the location. Motivated light and cast shadows. No text or lettering anywhere."
RN={'b':'r_boy','m':'r_mia','o':'r_mom','d':'r_dad','g':'r_gpa','r':'r_drv','k':'r_baker'}
def load():
    S=[];cur=None;last=None
    for l in open(W+'/script2.txt'):
        l=l.strip()
        if not l: continue
        m=re.match(r'(?:\[(\w+)\]|>)\s*(\w*)\s*\|\s*(.*)',l)
        if m:
            if m[1]: last=m[1];n=0;i='s'+last
            else: n+=1;i='s'+last+'_'+str(n)
            cur={'id':i,'refs':m[2],'p':m[3],'lines':[]};S.append(cur)
        else:
            m=re.match(r'([A-Z]\d?)([!~_]?):\s*(.*)',l);cur['lines'].append({'spk':m[1],'emo':m[2],'t':m[3]})
    return S
LV=' Location: inside a cozy living room with green walls, a dark blue armchair, wooden floor and a round rug.'
LW=' Location: a wide bright green lawn in a sunny park with a giant old tree, no houses.'
LD=' Location: a wide green lawn in a park at violet dusk, a giant old tree behind, no houses.'
BD=' Location: a dark blue bedroom at night with moonlight falling through the window.'
GR=' Location: a small old-fashioned bedroom at night with a window, an armchair and a warm lamp.'
KI=' Location: a sunny family kitchen in the morning.'
RN_=' Location: a dark rainy town street at night with street lamps and wet reflections.'
SR=' Location: a wide green lawn at golden sunrise with a giant old tree, no houses.'
CAB=' Location: inside the cab of an excavator at sunrise.'
LOC={}
def rng(a,b,l,ex=()):
    for i in range(a,b+1):
        if i not in ex: LOC[i]=l
rng(16,16,LV);rng(18,18,LV);rng(20,23,LV);rng(25,29,LV)
rng(31,43,LW,(33,));rng(44,48,LD,(46,));rng(60,65,BD);rng(69,70,GR);rng(74,77,GR);rng(78,78,KI);rng(81,85,KI,(84,))
rng(90,98,RN_,(94,96,97));rng(99,144,SR,(100,103,110,111,114,116,130,132,133,134,136));rng(110,111,CAB);rng(136,136,SR);rng(145,147,LW,(146,))
def loc(i):
    m=re.match(r's(\d+)([a-z]?)',i);n=int(m[1])
    if i=='s046_1': return LD
    if i=='s103': return SR
    if i in('s038d','s146a','s146b','s095a','s095b','s095c','s085a','s085b','s085c','s026b','s103_1'): return ''
    return LOC.get(n,'')
if __name__=='__main__':
    S=load();P={};R={}
    for s in S:
        p=s['p'];p=p[0].upper()+p[1:]+'.'
        if 'g' in s['refs'] : p=p.replace('the grandfather','the grandfather with thick white moustache and beard',1) if 'with' not in p.split('the grandfather',1)[-1][:6] else p
        if s['refs']: p+=" Same character designs as in the reference images, in a new pose and a full scene background."
        if 'b' in s['refs']: p+=" There is exactly one boy in the picture. The boy has broad shoulders, visible collarbones and well drawn hands with knuckles."
        if 'b' in s['refs'] and 'g' in s['refs']: p+=' The boy is a small child with a smooth face and no beard, only the tall old grandfather has a white beard.'
        if re.search('asleep|sleeping|snor',p): p+=' The baby is asleep with both eyes fully closed.'+(' The boy is awake with wide open eyes.' if 'b' in s['refs'] else '')
        if 'close-up' not in p.lower() and re.search(r'action|scream|shout|sprint|\bruns?\b|leap|burst|jump|\bbangs?\b|throws|\bdigs?\b|\bfalls\b|grabs',p): p+=' Dynamic exaggerated full body action pose, extreme dramatic low camera angle, motion energy.'
        if re.search('street|lawn|pavement|outside a small|stroller parked',p) and 'inside' not in p.lower(): p+=' Outdoor scene under the open sky.'
        n=int(re.match(r's(\d+)',s['id'])[1])
        if 86<=n<=107 and 'b' in s['refs'] and s['id'] not in('s095c',): p+=' The boy looks terrified and desperate, eyebrows raised in fear, not smiling.'
        P[s['id']]=p+loc(s['id'])+STY; R[s['id']]=[f"{W}/ref2/{RN[c]}.png" for c in s['refs']]
    json.dump(P,open(W+'/all.json','w'),indent=0);json.dump(R,open(W+'/refs.json','w'))
    print(len(S),sum(len(s['lines']) for s in S))
