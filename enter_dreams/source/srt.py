import json,sys
T=json.load(open('timeline.json'));o=[];f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,round(t%1*1000)%1000)
NM={'YOU':'YOU','MAX':'MAX','DAD':'DAD','MOM':'MOM','CRANE':'MRS. CRANE','DOG':'BISCUIT','DEREK':'DEREK','LITTLE':'LITTLE YOU','MONSTER':'MONSTER','DOC':'DOCTOR','MIA':'BABY SISTER'}
for n in T['order']:
    s=T['scenes'][n]
    for l in s['lines']:
        w=l['words'];g=[];c=[]
        for x in w:
            c.append(x)
            if (len(c)>=5 and x[0][-1] in '.!?,') or len(' '.join(y[0] for y in c))>62:g.append(c);c=[]
        if c:
            if g and len(c)<3:g[-1]+=c
            else:g.append(c)
        for i,c in enumerate(g):
            a=s['start']+c[0][1];b=s['start']+(g[i+1][0][1] if i+1<len(g) else c[-1][2]+.15);t=' '.join(y[0] for y in c).replace('P D F','PDF').replace('A M,','AM,').replace('Chicago at nine AM','Chicago at 9 AM')
            o.append([a,b,(f"{NM[l['sp']]}: " if l['sp']!='N' and i==0 else '')+t])
for i in range(len(o)-1):o[i][1]=min(o[i][1],o[i+1][0])
open(sys.argv[1],'w').write('\n'.join(f"{i+1}\n{f(a)} --> {f(b)}\n{t}\n" for i,(a,b,t) in enumerate(o)))
