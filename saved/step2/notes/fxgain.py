"""after 'build.py render': lowers the effects of the loudest shots by a few dB (run once per render of those shots)"""
import pickle,glob,os
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DB={'A06':-5,'A06b':-5,'A06c':-5,'A07':-5,'A08':-3,'B04':-5,'B04b':-5,'B05':-4,'B05b':-4,'D08':-4,'D08b':-5,'E01':-2,'G09b':-4}
for k,g in DB.items():
    p=glob.glob(f'{W}/build/**/{k}.fx',recursive=True)[0]; L=pickle.load(open(p,'rb')); pickle.dump([(t,n,v+g) for t,n,v in L],open(p,'wb')); print(k,len(L))
