import sys,os,pickle; F=sys.argv[1]; sys.path.insert(0,F+'/anim'); os.chdir(F); import stage; from stage import *
D=stage.load_shots(); o={}; 
for d in D: o[d['name']]=Shot(d,d['f0']/FPS,d['f1']/FPS).sfxs
pickle.dump(([(d['name'],d['f0'],d['f1']) for d in D],o),open('build/fx_orig.pkl','wb')); print(F[-6:],D[-1]['f1'],sum(len(v) for v in o.values()))
