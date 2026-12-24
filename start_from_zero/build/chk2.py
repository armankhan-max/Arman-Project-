import sys,json; sys.path.insert(0,'tts')
import qa,librosa
a=int(sys.argv[1]); L=[l for l in json.load(open('voe/lines.json'))][:int(sys.argv[3]) if len(sys.argv)>3 else None][int(sys.argv[2])+a::3]
for l in L:
    x,_=librosa.load(f"vof2/{l['id']}.wav",sr=16000); h=qa.asr(x)[0]; e=qa.wer(l['text'],h)
    if e>.04: print(l['id'],round(e,2),'|',l['text'][:110],'|',h[:110],flush=True)
print('part',a,'ok',len(L))
