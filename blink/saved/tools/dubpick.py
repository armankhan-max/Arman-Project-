"""python dubpick.py LANG keys : several takes of a group, keeps the one that is heard right and fits best (run with the dub env; whisper runs in the listen env)"""
import sys,os,subprocess,re,shutil
l,ks=sys.argv[1],sys.argv[2]; R='/root/glassgirl/films/dub/'; P='/root/glassgirl/env/'; best={}
for s in (int(x) for x in (sys.argv[3] if len(sys.argv)>3 else '11,12,13').split(',')):
    g=subprocess.run([P+'dub/bin/python','/root/glassgirl/dubgen.py',l,ks],env={**os.environ,'SEED':str(s),'TH':'2','OMP_WAIT_POLICY':'passive'},capture_output=True,text=True).stdout
    for k in ks.split(','): os.makedirs(f'{R}takes/{l}',exist_ok=True); shutil.copy(f'{R}raw/{l}/{k}.wav',f'{R}takes/{l}/{k}_{s}.wav')
    print(s,g,flush=True)
