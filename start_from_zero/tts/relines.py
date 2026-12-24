import json,glob; json.dump([json.load(open(p)) for p in sorted(glob.glob('tts/takes_e/*.line.json'))],open('voe/lines.json','w'))
