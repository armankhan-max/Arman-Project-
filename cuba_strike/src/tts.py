# usage: tts.py worker nworkers outdir modeldir
import sys,os,hashlib,soundfile as sf,onnxruntime as ort,numpy as np
from kokoro_onnx import Kokoro
w,n,out,md=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]
o=ort.SessionOptions();o.intra_op_num_threads=1;o.inter_op_num_threads=1
k=Kokoro.from_session(ort.InferenceSession(md+'/kokoro-v1.0.onnx',o,providers=['CPUExecutionProvider']),md+'/voices-v1.0.bin')
v=0.5*k.get_voice_style('am_michael')+0.5*k.get_voice_style('am_fenrir')
L=[l for l in open(os.path.dirname(os.path.abspath(__file__))+'/script.txt').read().splitlines() if l and l[0]!='#']
R=[('Díaz-Canel','Dee-az Kah-nel'),('Rodríguez','Rodreegez'),('Raúl','Rah-ool'),('GBU-39','G B U thirty-nine'),('F-35A','F thirty-five A'),('F-35','F thirty-five'),('Guantánamo','Guantanamo'),('Nicolás','Nicolas'),('Milei','Mee-lay'),('Sheinbaum','Shane-baum'),('Fulgencio','Fool-hen-see-o'),('Hegseth','Heg-seth')]
for i,l in enumerate(L):
    if i%n!=w: continue
    t=l.split(' || ')[0].strip()
    if l.startswith('||'): continue
    f=f'{out}/{hashlib.md5(t.encode()).hexdigest()[:10]}.wav'
    if os.path.exists(f): continue
    for a,b in R: t=t.replace(a,b)
    a,sr=k.create(t,voice=v,speed=0.96,lang='en-us')
    sf.write(f+'.tmp%d'%w,a,sr,format='WAV');os.rename(f+'.tmp%d'%w,f)
