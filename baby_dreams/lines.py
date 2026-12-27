import re
def load(p='/home/user/Arman-Project-/baby_dreams/script.txt'):
    L=[];sec=None
    for r in open(p):
        r=r.strip()
        if not r: continue
        if r.startswith('##'): sec=r[2:].strip();continue
        w,t=r.split('|',1); m='n'
        if w[-1] in '!~': m=w[-1];w=w[:-1]
        L.append(dict(i=len(L),sec=sec,who=w,mood=m,text=t))
    return L
