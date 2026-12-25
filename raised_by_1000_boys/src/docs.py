import sys,os,json,re; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import audio
from script import L
R='./'
C=json.load(open(audio.S+'fsd/cc0.json')); ID={c[1]:c for c in C}; used={q[2] for q in audio.CUES if q[3]>-90}|{q[0] for q in audio.AMB}
rows=[]
for l in open(audio.S+'sfx/list.txt'):
    n,i=l.split()
    if n in used: c=ID[i[1:]]; rows.append(f"- {c[2]} by {c[5]} (freesound.org/s/{c[1]}, CC0)")
mus=sorted({m[0] for m in audio.MUS})
o=["# Credits","","## Music (credit required: paste this in the YouTube description)","",]+[f'"{m}" Kevin MacLeod (incompetech.com)  ' for m in mus]+["Licensed under Creative Commons: By Attribution 4.0 License  ","http://creativecommons.org/licenses/by/4.0/","","The ice cream truck tune is \"Pop Goes the Weasel\" (public domain), played by code.","","## Sound effects","","All recordings are CC0 (no credit required), taken from the FSD50K collection of Freesound clips. Boing, pop, bulb, light and sparkle sounds are made by code.",""]+sorted(rows)+["","## Voices","","Made on this machine with VoxCPM2 (Apache-2.0). Every character is an invented voice with its own reference; no real person was copied.","","## Pictures","","3D world: built and rendered by code (Blender Cycles). Characters: flat 2D, drawn by code (Skia)."]
open(R+'CREDITS.md','w').write('\n'.join(o)+'\n')
N=dict(N='NARRATOR',BUG='BUG / JUNE',CAP='CAPTAIN',CER='CEREAL',PROF='PROFESSOR DAVE',MOM2='A MOM',MOM3='A MOM',MOM4='A MOM',OSTICK='OLD EUGENE',ODEX='OLD DEX',OPROF='OLD DAVE',OTINY='OLD TINY',ALL='ALL THE BOYS')
open(R+'script.md','w').write('# What If You Were Raised by 1000 Boys\n\n'+'\n'.join(('\n' if i and l['id'][0]!=L[i-1]['id'][0] else '')+f"**{N.get(l['sp'],l['sp'])}:** {l['text']}  " for i,l in enumerate(L))+'\n')
print(len(rows),len(mus))
