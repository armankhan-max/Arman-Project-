import re, json, soundfile as sf, numpy as np, sys, os
from kokoro_onnx import Kokoro
S = os.environ['VIDEO_WORK']
k = Kokoro(f"{S}/tts/kokoro-v1.0.onnx", f"{S}/tts/voices-v1.0.bin")
voice = 0.5*k.get_voice_style("am_michael") + 0.5*k.get_voice_style("am_fenrir")
SPEED=float(sys.argv[1])
REPL = [
 (r"Kuh-e Kolang Gaz La", "Koo-eh Koh-lang Gaz Lah"), (r"Kolang", "Koh-lang"),
 (r"Fordow", "For-doe"), (r"Natanz", "Nah-tahnz"), (r"Araghchi", "Ah-rahg-chee"), (r"Pezeshkian", "Peh-zesh-kee-ahn"),
 (r"Rezaei", "Reh-zah-ee"), (r"Baghaei", "Bah-ghah-ee"), (r"Eisenkot", "Eye-zen-kot"), (r"Khamenei", "Khah-meh-nay"),
 (r"Mojtaba", "Moj-tah-bah"), (r"Udeid", "Oo-dayd"), (r"Hengam", "Hen-gahm"), (r"Pourdastan", "Poor-dahs-tahn"),
 (r"Larijani", "Lah-ree-jah-nee"), (r"Hajizadeh", "Hah-jee-zah-deh"), (r"Bagheri", "Bah-gheh-ree"), (r"Salami", "Sah-lah-mee"),
 (r"Fakhrizadeh", "Fahk-ree-zah-deh"), (r"Kharrazi", "Khah-rah-zee"), (r"Grossi", "Gro-see"), (r"Huckabee", "Huckabee"),
 (r"Doral", "Dor-al"), (r"Minab", "Mee-nahb"), (r"Shuaiba", "Shoo-ay-bah"), (r"Arifjan", "Ah-rif-jahn"), (r"Ras Laffan", "Rahs Lah-fahn"),
 (r"Kharg", "Kharg"), (r"Nakhchivan", "Nahkh-chee-vahn"), (r"Muwaffaq Salti", "Moo-wah-fak Sahl-tee"), (r"Bushehr", "Boo-shehr"),
 (r"Isfahan", "Is-fah-hahn"), (r"Beersheba", "Beer-sheba"), (r"Abdul Qadeer Khan", "Abdul Kah-deer Khan"),
 (r"IAEA", "I A E A"), (r"IRGC", "I R G C"), (r"\bUN\b", "U N"), (r"U\.S\.", "U.S."), (r"\bCNN\b", "C N N"), (r"\bCIA\b", "C I A"), (r"\bJD\b", "J D"),
 (r"\bG20\b", "G twenty"), (r"\bG7\b", "G seven"), (r"GBU-57", "G B U fifty-seven"), (r"B-2s", "B twos"), (r"B-2", "B two"), (r"F-16", "F sixteen"),
 (r"Rising Lion", "Rising Lion"), (r"True Promise Three", "True Promise Three"),
 (r"December 15th, 2026", "December fifteenth, twenty twenty-six"), (r"December 10th, 2026", "December tenth, twenty twenty-six"),
 (r"June 13th, 2025", "June thirteenth, twenty twenty-five"), (r"June 12th, 2025", "June twelfth, twenty twenty-five"),
 (r"June 21st, 2025", "June twenty-first, twenty twenty-five"), (r"June 17th, 2026", "June seventeenth, twenty twenty-six"),
 (r"February 28th, 2026", "February twenty-eighth, twenty twenty-six"), (r"February 28th", "February twenty-eighth"), (r"February 27th", "February twenty-seventh"),
 (r"March 1st", "March first"), (r"March 4th", "March fourth"), (r"March 13th", "March thirteenth"), (r"March 17th", "March seventeenth"),
 (r"April 7th", "April seventh"), (r"April 13th", "April thirteenth"), (r"July 8th", "July eighth"), (r"July 14th", "July fourteenth"),
 (r"December 14th", "December fourteenth"), (r"December 16th and 17th", "December sixteenth and seventeenth"), (r"December 20th", "December twentieth"),
 (r"December 22nd", "December twenty-second"), (r"June 24th", "June twenty-fourth"),
 (r"\b1957\b", "nineteen fifty-seven"), (r"\b1967\b", "nineteen sixty-seven"), (r"\b1979\b", "nineteen seventy-nine"), (r"1980s", "nineteen-eighties"),
 (r"\b2002\b", "two thousand two"), (r"\b2003\b", "two thousand three"), (r"\b2009\b", "two thousand nine"), (r"\b2010\b", "twenty ten"),
 (r"\b2015\b", "twenty fifteen"), (r"\b2018\b", "twenty eighteen"), (r"\b2019\b", "twenty nineteen"), (r"\b2020\b", "twenty twenty"),
 (r"\b2021\b", "twenty twenty-one"), (r"\b2023\b", "twenty twenty-three"), (r"\b2024\b", "twenty twenty-four"), (r"\b2025\b", "twenty twenty-five"), (r"\b2026\b", "twenty twenty-six"),
]
def norm(t):
    for a,b in REPL: t=re.sub(a,b,t)
    t=t.replace('"','')
    return t
L=json.load(open(f'{S}/build/script_lines.json'))
only=set(sys.argv[2:])
old={}
if os.path.exists(f'{S}/build/lines.json'):
    for l in json.load(open(f'{S}/build/lines.json')): old[l['wav']]=l
for i,l in enumerate(L):
    l['tts']=norm(l['text']); import hashlib; fn=f"{S}/build/vo/h_{hashlib.md5((l['tts']+'|'+str(SPEED)).encode()).hexdigest()[:12]}.wav"; l['wav']=fn
    if (only and str(i) not in only) or (not only and os.path.exists(fn)):
        a,sr=sf.read(fn); l['dur']=len(a)/sr; continue
    a,sr=k.create(l['tts'],voice=voice,speed=SPEED,lang='en-us')
    e=np.abs(a); nz=np.where(e>0.01)[0]
    a=a[max(0,nz[0]-240):min(len(a),nz[-1]+1200)]
    sf.write(fn,a,sr); l['dur']=len(a)/sr
    print(i,round(l['dur'],2),l['tts'][:70],flush=True)
json.dump(L,open(f'{S}/build/lines.json','w'),indent=1)
print('total', sum(l['dur'] for l in L)/60)
