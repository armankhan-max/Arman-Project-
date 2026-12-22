"""story.txt -> build/script_lines.json : [{sec,text,dirs:[(anchor,occ,expr)]}]"""
import json, os, re
S = os.environ['VIDEO_WORK']
out=[]; sec=None; pend=[]
for raw in open(f'{S}/notes/story.txt'):
    raw=raw.rstrip('\n').strip()
    if not raw: continue
    if raw.startswith('##'): sec=raw[2:].strip(); continue
    if raw.startswith('>'):
        d=raw[1:].strip(); anc=None; occ=0
        m=re.match(r'@(\S+)\s+(.*)$', d)
        if m:
            anc=m.group(1); d=m.group(2)
            if '#' in anc: anc,o=anc.split('#'); occ=int(o)
        pend.append([anc,occ,d]); continue
    out.append({'sec':sec,'text':raw,'dirs':pend}); pend=[]
assert not pend
json.dump(out,open(f'{S}/build/script_lines.json','w'),indent=0)
print(len(out),'lines', sum(len(l['text'].split()) for l in out),'words')
