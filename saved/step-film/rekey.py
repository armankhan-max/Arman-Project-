"""finished shots keep their film when only the engine text changed. rekey.py drop,drop,... (shots to make again)"""
import sys,os,glob; sys.path.insert(0,'anim'); import build,stage
drop=set(sys.argv[1].split(',')) if len(sys.argv)>1 else set(); ds={d['name']:d for d in stage.load_shots()}; n=0
for k in glob.glob(build.SEG+'/1.0_*.key'):
    a=os.path.basename(k)[4:-4]
    if a in drop or a not in ds: os.remove(k); continue
    open(k,'w').write(build.key(ds[a],1.0)); n+=1
print('kept',n,'of',len(ds))
