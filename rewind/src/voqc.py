"""Transcribe every voice line and list the ones that differ from the script. -> build/voqc.json"""
import os,json,re,sys,glob;from faster_whisper import WhisperModel;import soundfile as sf,difflib;from scipy.signal import resample_poly
W=os.environ['VIDEO_WORK'];L=json.load(open(W+'/build/script.json'));f=W+'/build/voqc.json';D=json.load(open(f)) if os.path.exists(f) else {}
m=WhisperModel(os.environ.get('WM','base.en'),device='cpu',compute_type='int8',cpu_threads=int(os.environ.get('THR','2')))
n=lambda s:re.sub(r"[^a-z0-9 ]",' ',re.sub(r'\[.*?\]',' ',s.lower()).replace("'",'')).split()
for l in L:
    p=f"{W}/build/vo/{l['id']}.wav"
    if not os.path.exists(p) or (l['id'] in D and D[l['id']][3]==os.path.getmtime(p)):continue
    a,sr=sf.read(p,dtype='float32');s,_=m.transcribe(resample_poly(a,2,3).astype('f4') if sr==24000 else a,beam_size=1,language='en');t=' '.join(x.text for x in s);r=difflib.SequenceMatcher(None,n(l['text']),n(t)).ratio();D[l['id']]=[round(r,2),round(sf.info(p).duration,2),t,os.path.getmtime(p)];json.dump(D,open(f,'w'))
for l in L:
    if l['id'] in D and (D[l['id']][0]<.8):print(l['id'],l['spk'],*D[l['id']][:2],'|',l['text'],'|',D[l['id']][2])
