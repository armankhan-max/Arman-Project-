"""Original score (fluidsynth + GM soundfont), synthesised sound effects, voice bus, ducked mix at -14 LUFS.
python audio.py  ->  $VIDEO_WORK/build/mix.wav"""
import os,subprocess,random,numpy as np,soundfile as sf,mido
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
import timeline
W=os.environ['VIDEO_WORK'];B=W+'/build';SR=48000;SF2='/usr/share/sounds/sf2/FluidR3_GM.sf2'
L,TOTAL=timeline.build();SH=timeline.shots(L,TOTAL);N=int((TOTAL+.5)*SR);rnd=random.Random(5)
t0=lambda k:L[k]['t0'];e0=lambda k:L[k]['t0']+L[k]['d'];nx=lambda k:L[k]['end']
def cue(k,c):return L[k]['t0']+L[k]['d']*timeline.frac(L[k]['text'],c)
# ------------------------------------------------------------------ sequencer
PR=dict(piano=0,celesta=8,glock=9,box=10,vibes=11,marimba=12,guitar=24,bass=32,violin=40,cello=42,trem=44,pizz=45,harp=46,timp=47,strings=48,slow=49,choir=52,horn=60,bassoon=70,clar=71,flute=73,pad=89,oboe=68,acc=21)
EV={}
NN={n:i for i,n in enumerate(('C','C#','D','D#','E','F','F#','G','G#','A','A#','B'))};NN.update({'Db':1,'Eb':3,'Gb':6,'Ab':8,'Bb':10})
def nn(s):return s if isinstance(s,int) else NN[s[:-1]]+12*(int(s[-1])+1)
def note(ins,t,d,p,v=70,hum=.010):
    t+=rnd.uniform(-hum,hum);EV.setdefault(ins,[]).append((max(0,t),max(.05,d),nn(p),int(max(1,min(127,v+rnd.uniform(-5,5))))))
CH={'G':('G2','G3 B3 D4'),'Em':('E2','G3 B3 E4'),'C':('C2','G3 C4 E4'),'D':('D2','F#3 A3 D4'),'Am':('A2','A3 C4 E4'),'Bm':('B2','F#3 B3 D4'),'F':('F2','A3 C4 F4'),'Dm':('D2','A3 D4 F4'),'G/B':('B2','G3 B3 D4'),'B':('B2','F#3 B3 D#4'),
 'Cmaj7':('C2','G3 B3 E4'),'Em9':('E2','G3 B3 F#4'),'Am9':('A2','G3 B3 E4'),'D/F#':('F#2','A3 D4 F#4'),'Gsus':('G2','G3 C4 D4'),'Dsus':('D2','G3 A3 D4'),'E':('E2','G#3 B3 E4'),'Fm':('F2','G#3 C4 F4'),'Cm':('C2','G3 C4 Eb4'),'Ab':('Ab2','Ab3 C4 Eb4'),'Bb':('Bb2','F3 Bb3 D4'),'Gm':('G2','G3 Bb3 D4'),'A':('A2','A3 C#4 E4')}
def fit(a,b,bpm,n):
    """(bar length, bars) so whole bars exactly fill a..b close to the wanted tempo"""
    bar=60/bpm*n;k=max(1,round((b-a)/bar));return (b-a)/k,k
def pad(ins,a,b,prog,bpm,n,v=48,up=0):
    bar,k=fit(a,b,bpm,n);i=0
    while i<k:
        c=prog[i%len(prog)];j=1
        while i+j<k and prog[(i+j)%len(prog)]==c:j+=1
        r,ns=CH[c]
        for p in ns.split():note(ins,a+i*bar,bar*j*1.03,nn(p)+up,v)
        note(ins,a+i*bar,bar*j*1.03,nn(r)+(12 if up else 0),v-4);i+=j
def arp(ins,a,b,prog,bpm,n,pat,v=55,up=12,step=.5,ring=1.6,skip=0):
    bar,k=fit(a,b,bpm,n);bt=bar/n
    for i in range(k):
        ns=[nn(p)+up for p in CH[prog[i%len(prog)]][1].split()];ns+=[ns[0]+12,ns[1]+12]
        for j,q in enumerate(pat):
            if q is None or rnd.random()<skip:continue
            note(ins,a+i*bar+j*step*bt,bt*ring,ns[q],v*(1.0 if j==0 else .82))
def bass(ins,a,b,prog,bpm,n,pat,v=62,dr=.8):
    bar,k=fit(a,b,bpm,n);bt=bar/n
    for i in range(k):
        r=nn(CH[prog[i%len(prog)]][0])
        for q,iv in pat:note(ins,a+i*bar+q*bt,bt*dr,r+iv,v)
def tune(ins,a,b,bpm,n,s,v=70,up=0,leg=.95,bars=None,off=0):
    """melody 'D4:1 G4:2 -:1 ...' in beats, tempo from fit()"""
    bar,k=fit(a,b,bpm,n);bt=bar/n;t=a+off*bt
    for x in s.split():
        p,d=x.split(':');d=float(d)
        if t>b-.05:break
        if p!='-':note(ins,t,d*bt*leg,nn(p)+up,v,.012)
        t+=d*bt
    return t
def oom(a,b,prog,bpm,v=52,top='pizz',low='bass'):
    """waltz"""
    bass(low,a,b,prog,bpm,3,[(0,0)],v+6,1.0);bar,k=fit(a,b,bpm,3)
    for i in range(k):
        for q in(1,2):
            for p in CH[prog[i%len(prog)]][1].split():note(top,a+(i+q/3)*bar,bar/3*.6,nn(p),v-10)
def hit(ins,t,ps,d=3,v=70):[note(ins,t,d,p,v,.004) for p in ps.split()]
def gliss(t,a='G4',n=14,v=48,dt=.055,ins='harp',sc=(0,2,4,7,9)):
    r=nn(a)
    for i in range(n):note(ins,t+i*dt,1.6,r+12*(i//5)+sc[i%5],v+i*1.2)
# the seven notes, as a waltz
TH='G4:2 A4:1 B4:3 D5:2 B4:1 A4:3 G4:2 A4:1 B4:3 A4:2 F#4:1 G4:3';PK='D4:1'
THC=['G','Em','Bm','D','C','Em','D','G']
THM=['Em','C','G','D','C','Am','B','Em']           # same tune, unsettled harmony
def theme(a,b,bpm,ins,v=66,up=0,prog=THC,pick=True,leg=1.0):
    bar,k=fit(a,b,bpm,3)
    if pick:note(ins,a-bar/3,bar/3,nn('D4')+up,v-8)
    r=0;bt=bar/3
    s=(TH+' ')*(k//8+1);tune(ins,a,b,bpm,3,s,v,up,leg)
def score():
    # ---- cold open: music box, unsettled harmony
    a,b=.5,t0('a4')-.35;theme(a+1.0,b,84,'box',58,12,THM);pad('slow',a,b,['Em','C'],42,3,34);arp('celesta',a+7,b,THM,84,3,[0,None,2,None,3,None],38,12,.5)
    hit('pad',t0('a4')-.1,'E2 B2 F#4',5.2,46);hit('slow',t0('a4')+.4,'E5 B5',4.6,26)                       # she speaks: air
    p=t0('a5');bass('pizz',p,t0('a6')-.2,['G','C','D','G'],104,4,[(0,12),(2,19)],60);tune('clar',p,t0('a6')-.2,104,4,'-:1 D5:.5 B4:.5 G4:1 A4:.5 B4:.5 C5:1 A4:1 F#4:1 -:1 D5:.5 -:.5 D5:.5 -:.5 G4:1',52)
    a,b=t0('a7'),t0('a10')-.1;pad('slow',a,b,['Em','Em','C','B'],50,4,40);bass('pizz',a,b,['Em','Em','C','B'],100,4,[(0,0),(1.5,7),(2.5,12)],56);arp('celesta',a+4,b,['Em','Em','C','B'],100,4,[0,2,3,2,1,2,3,2],36,12,.5)
    a,b=t0('a10'),nx('a11')-1.4;pad('trem',a,b,['Am','C','Em','B'],60,4,44);bass('cello',a,b,['Am','C','Em','B'],120,4,[(0,0),(1,0),(2,0),(3,0)],54,.5);arp('harp',a,b,['Am','C','Em','B'],120,4,[0,1,2,3,4,3,2,1],46,12);hit('timp',b-1.3,'E2',1,46);hit('slow',b,'E3 B3 G4',2.2,34);theme(t0('a11')+.4,b,96,'horn',42,0,THM)
    # ---- fun
    P=['C','Am','F','G','C','Am','Dm','G']
    F1='G4:.5 C5:.5 E5:1 D5:.5 C5:.5 E5:1 A4:.5 C5:.5 E5:1 D5:1 C5:1 A4:.5 C5:.5 F5:1 E5:.5 D5:.5 C5:1 B4:1 D5:1 G4:2 G4:.5 C5:.5 E5:1 G5:1 E5:1 A5:1 G5:.5 E5:.5 C5:2 D5:.5 E5:.5 F5:1 A4:1 D5:1 B4:.5 C5:.5 D5:1 G4:1 -:1 '
    F2='-:1 E5:.5 -:.5 E5:.5 D5:.5 C5:1 -:1 C5:.5 -:.5 C5:.5 B4:.5 A4:1 -:1 A4:.5 C5:.5 F5:1 E5:1 D5:1 G5:1 F5:.5 D5:.5 B4:1 '
    def fun(a,b,mel,s,v=58,dr=1,off=0):
        bass('bass',a,b,P,112,4,[(0,0),(2,7)],66);arp('pizz',a,b,P,112,4,[None,0,None,2,None,1,None,2],56,0,.5,.5);tune(mel,a,b,112,4,s*4,v,0,.8,off=off);arp('glock',a+(b-a)*.5,b,P,112,4,[3,None,None,None,None,None,4,None],30,12)
        bar,k=fit(a,b,112,4)
        for i in range(k*8):
            if dr:note('drums',a+i*bar/8,.1,70 if i%2 else 82,34 if i%2 else 24)
            if dr and i%8==4:note('drums',a+i*bar/8,.1,37,30)
    fun(t0('b1')-.3,t0('b3')-.25,'clar',F1);hit('box',t0('b3')+.2,'C5 G5 E6',3,40);hit('pad',t0('b3')-.1,'C3 G3 E4',4.2,34)
    fun(t0('b4')-.3,t0('b5')-.2,'bassoon',F2,60,1);bass('pizz',t0('b5'),e0('b5'),['C'],100,4,[(0,0)],44)
    fun(t0('b6')-.2,t0('b10')-.2,'flute',F1,50);fun(t0('b10')-.2,t0('b12')-.2,'clar',F2+F1,56);fun(t0('b12')-.2,t0('b14')-.4,'marimba',F1,52)
    a,b=t0('b14'),nx('b15')-.4;arp('piano',a,b,['Am','F','C','E'],66,4,[0,1,2,3,2,1,2,1],46,0,.5,2);pad('slow',a+2,b,['Am','F','C','E'],66,4,34);tune('box',cue('b14','For good'),b,66,4,'D5:1 G5:1 A5:1 B5:4',50)
    # ---- strange: the bakery (warm waltz), then the question
    a,b=t0('c1')-.3,t0('c3')-.2;oom(a,b,['G','C','D','G','Em','C','Am','D'],118,48);tune('acc',a,b,118,3,'B4:2 D5:1 C5:2 E5:1 D5:1 C5:1 A4:1 B4:3 G4:2 B4:1 C5:2 B4:1 A4:1 B4:1 C5:1 D5:3 ',44)
    hit('slow',t0('c3')-.1,'G3 D4 B4',5.4,34);tune('box',t0('c3')+3,e0('c3')+.8,100,4,'D5:1 G5:1 A5:1 B5:2',34)
    a,b=t0('c4'),nx('c5')-.2;pad('slow',a,b,['Em','C','G','D','Am','Em','C','D'],63,4,46);arp('piano',a,b,['Em','C','G','D','Am','Em','C','D'],63,4,[0,1,2,3,4,3,2,1],50,0,.5,2);theme(a+2.2,b,96,'violin',50,0);hit('cello',b-3,'C3 G3',3,50)
    a,b=t0('c7')-.2,t0('c9')-.2;arp('harp',a,b,['C','G/B','Am','F'],84,4,[0,1,2,3,4,3,2,1],44,0,.5,1.6);pad('slow',a,b,['C','G/B','Am','F'],84,4,34)
    hit('pad',t0('c9')-.1,'F2 C3 A3 E4',5,38);tune('flute',t0('c9')+1.2,t0('c10')+.4,72,4,'C5:1 F5:1 A5:2 G5:2',36)
    a,b=t0('c10')-.1,t0('c12')-.1;arp('piano',a,b,['Dm','Bb','F','C'],76,4,[0,2,3,2,4,2,3,2],46,0,.5,2);pad('slow',a,b,['Dm','Bb','F','C'],76,4,38)
    hit('pad',t0('c12')-.1,'Bb2 F3 D4 A4',5,38);gliss(cue('c12','little bird'),'C5',10,34)
    a,b=t0('c13')-.1,t0('c14')-.3;arp('piano',a,b,['Gm','Dm','Bb','C'],76,4,[0,2,3,2,4,2,3,2],46,0,.5,2);pad('slow',a,b,['Gm','Dm','Bb','C'],76,4,42)
    a,b=t0('c14')-.1,t0('c16')-.2;Q=['Em','Em','C','B','Em','Em','Am','B'];bass('pizz',a,b,Q,96,4,[(0,0),(1.5,7),(2.5,12),(3.5,7)],58);pad('trem',a,b,Q,96,4,34);tune('clar',a,b,96,4,'-:4 -:2 B4:1 E5:1 G5:3 F#5:1 D#5:2 B4:2 -:4 -:1 E5:.5 F#5:.5 G5:1 A5:1 C6:2 B5:1 A5:1 F#5:4 '*2,44);arp('vibes',a+8,b,Q,96,4,[3,None,None,1,None,None,2,None],36,12)
    a,b=t0('c16')-.1,nx('c17')-.6;hit('pad',a,'E1 E2 B2',b-a,60);hit('trem',a+.5,'E4 F4',5,24);hit('trem',a+5.2,'D#4 E4 A#4',b-a-5.4,28);[note('timp',cue('c16','standing beside')+i*.9,.5,'E2',44) for i in range(4)];tune('box',t0('c17')+.2,b+2,84,3,'D5:1 G5:2 A5:1 B5:3',44)
    # ---- investigation
    S=['Am','Am','Dm','E'];SN='A3:.5 -:.5 C4:.5 -:.5 E4:1 D#4:.5 D4:.5 C4:.5 -:.5 B3:.5 -:.5 A3:1 -:1 D4:.5 -:.5 F4:.5 -:.5 A4:1 G#4:.5 G4:.5 E4:.5 D4:.5 B3:.5 G#3:.5 E3:1 -:1 '
    def sneak(a,b,mel='bassoon',v=60,tk=1):
        bass('pizz',a,b,S,102,4,[(0,0),(1,7),(2,12),(3,7)],58,.5);tune(mel,a,b,102,4,SN*4,v,0,.6);bar,k=fit(a,b,102,4)
        for i in range(k*4):
            if tk:note('drums',a+i*bar/4+bar/8,.1,76,20)
    sneak(t0('d1')-.3,t0('d4')-.1);sneak(t0('d4')-.1,t0('d5')-.6,'clar',46)
    hit('pad',t0('d6')-.2,'E2 B2 G3 F#4',t0('d9')-t0('d6'),42);arp('celesta',t0('d6'),t0('d9')-.6,['Em9','Cmaj7'],60,4,[0,None,2,None,3,None,4,None],34,12,.5,3);hit('slow',t0('d9')-.2,'C3 G3 E4',4.2,30)
    a,b=t0('d11')-.5,t0('d12')-.4;pad('slow',a,b,['Cmaj7','G','Am9','D'],60,4,40);theme(a+.3,b,92,'celesta',40,12)
    a,b=t0('d12')-.1,t0('d13')-.4;R=['Em','C','Am','B'];bass('pizz',a,b,R,132,4,[(0,0),(1,7),(2,12),(3,7)],60,.5);arp('marimba',a,b,R,132,4,[0,2,3,2,1,2,3,2],46,12,.5,.6);tune('clar',a,b,132,4,('E5:1 -:.5 E5:.5 G5:1 F#5:1 E5:1 -:.5 C5:.5 E5:2 A4:1 -:.5 C5:.5 E5:1 D5:1 D#5:1 F#5:1 B4:2 ')*3,52,0,.7)
    a,b=t0('d13')-.1,t0('d14')-.25;arp('guitar',a,b,['G','C','G','D'],92,4,[0,1,2,3,2,1,2,1],50,0,.5,1.2)
    a,b=t0('d18')-.1,t0('d20')-.2;V=['Em','C','Am','B'];arp('piano',a,b,V,58,4,[0,1,2,3,2,1,2,1],46,0,.5,2);pad('slow',a+4,b,V,58,4,38)
    a,b=t0('d20')-.1,nx('d21')-.7;theme(a+.5,b,80,'box',50,12,THC);pad('slow',a,b,['G','Em','C','D','Em','Am'],80,6,44);tune('cello',t0('d21'),b,60,4,'E3:3 G3:1 A3:2 B3:2 E3:4',58);hit('timp',cue('d21','The sea took'),'E2',2,50)
    # ---- the wrong answer
    a,b=t0('e1')-.2,t0('e5')-.5;V=['Em','Em','C','C','G','D','Am','B'];pad('slow',a,b,V,54,4,48);pad('choir',t0('e2'),b,V,54,4,32,12);tune('oboe',t0('e2')+1,b,54,4,'B4:2 E5:2 D5:1 B4:3 G4:2 C5:2 B4:4 D5:2 B4:2 A4:3 F#4:1 E4:2 A4:2 G4:1 F#4:3 '*2,46);arp('piano',t0('e3'),b,V,54,4,[0,2,3,2,4,2,3,2],38,0,.5,2);hit('cello',b-4.6,'E2 B2',4.6,54)
    a,b=t0('e5')+.0,t0('e8')-.15;V=['Cm','Cm','Ab','Gm','Cm','Fm','Gm','Cm'];bass('pizz',a,b,V,88,4,[(0,0),(1,7),(2,12),(3,7)],62,.4);bass('cello',a,b,V,88,4,[(0,0),(2,-1)],44,.6);tune('bassoon',a+1,b,88,4,'C4:1 Eb4:.5 D4:.5 C4:1 G3:1 Ab3:1 C4:.5 B3:.5 C4:2 Eb4:1 F4:.5 Eb4:.5 D4:1 C4:1 B3:1 D4:1 G3:2 '*2,56,0,.75);hit('vibes',cue('e7','more money'),'C5 Eb5 G5 B5',3,40)
    a,b=t0('e9')-.1,t0('e10')-.3;tune('horn',a,b,112,4,'G4:.5 C5:.5 E5:1 G5:2 E5:4',46);hit('strings',a+.6,'C3 G3 E4 C5',2.2,46)
    a,b=t0('e10')-.1,t0('e13')-.1;V=['Am','F','C','E'];bass('cello',a,b,V,112,4,[(i*.5,0) for i in range(8)],48,.3);pad('trem',a,b,V,56,4,40);arp('pizz',a,b,V,112,4,[0,None,2,None,3,None,2,None],50,0,.5,.4);tune('violin',t0('e12'),b,56,4,'E5:2 C5:2 A4:2 F5:2 E5:4 B4:2 G#4:2 ',50)
    a,b=t0('e13')-.1,nx('e13')-.5;hit('slow',a,'A2 E3 C4',b-a,42);tune('piano',a+.4,b+2,60,4,'E4:1 A4:1 B4:1 C5:3',48)
    # ---- Nan: the same tune, but it keeps losing its last notes
    a,b=t0('f1')-.3,t0('f4')-.2;oom(a,b,THC,92,38,'harp','harp');bar,k=fit(a,b,92,3)
    for i in range(0,k,4):
        for j,(p,q,d) in enumerate((('D5',-1,1),('G5',0,2),('A5',2,1),('B5',3,3),('D6',6,2))):
            if i+q/3<k and not(i>=8 and j==4):note('box',a+(i+q/3)*bar,d*bar/3,p,50)
    hit('slow',t0('f4')-.1,'A2 E3 C4 G4',4.4,34)
    a,b=t0('f5')-.1,t0('f8')-.15;V=['Am','Em','F','C','Dm','Am','E','E'];arp('harp',a,b,V,76,4,[0,1,2,3,4,3,2,1],42,0,.5,1.8);pad('slow',a+2,b,V,76,4,36);tune('box',a+3,b,76,4,'D5:1 G5:1 A5:1 B5:3 -:6 D5:1 G5:1 A5:2 -:7 D5:1 G5:3',40)
    a,b=t0('f9')-.1,t0('f14')-.2;V=['Em','Em','C','C','Am','Am','B','B'];bass('cello',a,b,V,126,4,[(i*.5,0) for i in range(8)],50,.35);pad('trem',a,b,V,126,4,38)
    a,b=t0('f11')-.1,t0('f14')-.2;arp('pizz',a,b,['Em','C','Am','B'],126,4,[0,2,3,2,4,2,3,2],48,0,.5,.4)
    for i,k in enumerate(('The coat','The door','The song')):hit('glock',cue('f12',k),('B5','D6','F#6')[i],2.5,58);hit('horn',cue('f12',k),('E3 B3','G3 D4','B3 F#4')[i],1.0,50)
    a,b=t0('f14')-.2,nx('f17')-.6;V=THC;pad('strings',a,b,V,108,3,54);pad('choir',t0('f15'),b,V,108,3,38,12);arp('harp',a,b,V,108,3,[0,1,2,3,4,3],48,0,.5,1.2);theme(a,b,108,'violin',62,12);theme(t0('f15'),b,108,'horn',46,0);bass('bass',a,b,V,108,3,[(0,0)],58,2.6);hit('timp',a,'G2',2,60);gliss(t0('f17')+2.6,'G4',15,44)
    # ---- last night
    a,b=t0('g1')-.2,t0('g3')-.3;V=['Em','C','G','D'];arp('guitar',a,b,V,72,4,[0,1,2,3,2,1,2,1],44,0,.5,1.4);pad('slow',a,b,V,72,4,34)
    a,b=t0('g5')+.2,t0('g6')-.2;tune('piano',a,b,60,4,'E4:1 G4:1 B4:2 A4:2',44);hit('slow',a,'C3 G3',b-a,34)
    hit('pad',t0('g6')-.1,'C3 G3 E4 B4',t0('g8')-t0('g6'),42);arp('celesta',cue('g6','without'),t0('g8')-.2,['Cmaj7','G','Am9','D'],72,4,[0,None,2,None,3,None,4,None],36,12,.5,3);hit('slow',t0('g7'),'E3 B3 G4 D5',t0('g8')-t0('g7'),36)
    hit('pad',t0('g8')-.1,'E2 B2 G3 F#4',t0('g9')-t0('g8'),42);theme(t0('g8')+.4,t0('g9')-.2,72,'box',34,12);hit('slow',t0('g9')-.1,'D3 A3 F#4 D5',2.8,48)
    a,b=t0('g10')-.3,t0('g14')-.05;V=['Em','Em','C','D','Em','G','Am','B'];bass('cello',a,b,V,144,3,[(0,0),(1,0),(2,0),(2.5,7)],60,.45);bass('timp',a,b,['Em'],144,3,[(0,0)],44,.8);pad('strings',a,b,V,144,3,46);arp('pizz',a,b,V,144,3,[0,1,2,3,2,1],50,0,.5,.4);theme(t0('g10')+3,t0('g13')-.1,144,'horn',60,0,V);theme(t0('g13'),b,144,'violin',58,12,V);hit('strings',t0('g11'),'E3 B3 E4 G4 B4',2.6,48)
    gliss(cue('g15','was a key')-.75,'G4',14,42);hit('glock',cue('g15','was a key')+.1,'B5 D6 G6',3,56);hit('slow',t0('g15')-.1,'G3 D4 B4',4.6,44)
    a,b=t0('g16')-.1,t0('g18')-.5;V=['Em9','Em9','Cmaj7','Cmaj7','Am9','Am9','B','B'];hit('pad',a,'E2 B2',b-a,44);arp('harp',a,b,V,66,4,[0,None,2,None,3,None,4,None],38,0,.5,2.5);pad('slow',t0('g17'),b,V,66,4,38);tune('cello',t0('g17')+.5,b,66,4,'E3:2 G3:2 B3:3 A3:1 G3:2 F#3:2 ',52)
    a,b=t0('g18')-.1,t0('g19')+1.2;pad('slow',a,b,['C','D','Em'],56,4,42);theme(a+.4,b,84,'celesta',42,12)
    a,b=t0('g20')-.1,t0('g22')-.15;V=['G','Em','C','D','G','Bm','C','D'];arp('piano',a,b,V,63,4,[0,1,2,3,2,1,2,1],40,0,.5,2);pad('slow',t0('g21')-.1,b,V,63,4,34)
    def under(k,beat,parts,ins,v):                                        # harmony locked to a hummed line
        t=t0(k)
        for part in parts:
            for bt,c,ln in((0,'G',3),(3,'Em' if part==2 else 'G',2),(5,'Bm' if part==1 else 'D',1+(1.6 if part==1 else 1.4)),(7.6 if part==1 else 7.4,'D' if part==1 else 'G',3 if part==1 else 3.6)):
                for p in CH[c][1].split():note('slow',t+bt*beat,ln*beat*1.05,p,v)
                note('cello',t+bt*beat,ln*beat*1.05,CH[c][0],v+4)
                for j in range(int(ln*2)):
                    ns=[nn(p)+12 for p in CH[c][1].split()];note(ins,t+(bt+j*.5)*beat,beat*1.5,ns[j%3]+(12 if j%4==3 else 0),v+2)
            t+=(10.6 if part==1 else 11)*beat
    under('g22',.46,(1,2),'harp',40);a=t0('g23')-.3;pad('slow',a,t0('g24')-.05,['C','D'],50,4,46)
    under('g24',.5,(2,),'harp',46);hit('choir',t0('g24')+3,'G4 B4 D5',3,30)
    a,b=t0('g25')-.1,t0('g27')-.2;V=THC;oom(a,b,V,126,50);pad('strings',a,b,V,126,3,46);theme(a,b,126,'violin',60,12);theme(t0('g26'),b,126,'clar',48,0);arp('harp',t0('g26'),b,V,126,3,[0,1,2,3,4,3],40,12)
    hit('slow',t0('g27')-.1,'C3 G3 E4 B4',4.8,42);tune('box',t0('g27')+.5,t0('g28'),66,4,'D5:1 G5:1 A5:1 B5:4',44)
    a,b=t0('g28')-.1,nx('g28')-.6;arp('piano',a,b,['Cmaj7','G'],60,4,[0,1,2,3,4,3,2,1],44,0,.5,2);hit('slow',a,'C3 G3 E4',b-a,38);hit('piano',b,'G2 D3 B3 G4',3,46)
    # ---- first word
    a,b=t0('h1')-.2,t0('h2')-.3;arp('guitar',a,b,['G','C','G','D'],96,4,[0,1,2,3,2,1,2,1],46,0,.5,1.1);tune('flute',a,b,96,4,'-:2 D5:.5 G5:.5 B5:1 A5:.5 G5:.5 E5:1 C5:2 D5:1 G5:1 B5:1 G5:1 A5:4',38)
    hit('strings',t0('h3')-.1,'G3 D4 B4 G5',2.8,46);hit('glock',cue('h3','Was my'),'D6 G6',2,44)
    a,b=t0('h4')-.1,t0('h5')-.2;arp('piano',a,b,['Em','C','G','D'],66,4,[0,1,2,3,2,1,2,1],42,0,.5,2);pad('slow',a,b,['Em','C','G','D'],66,4,38)
    a,b=t0('h5')-.1,nx('h6')-.8;pad('strings',a,b,THC,96,3,44);oom(a,b,THC,96,40,'harp','bass');theme(a,b,96,'cello',62,-12);theme(t0('h6'),b,96,'violin',56,12);pad('choir',cue('h6','And sometimes'),b,THC,96,3,40,12)
    # ---- twist
    a,b=t0('i1')-.3,t0('i3')-.1;theme(a+.6,b,84,'box',54,12,THM);pad('slow',a,b,['Em','C'],42,3,32)
    hit('pad',t0('i3')-.1,'E2 B2 G3',t0('i5')-t0('i3'),40);a,b=t0('i5')-.1,t0('i6')-.1;V=['Am','Em','C','B'];pad('slow',a,b,V,60,4,38);tune('piano',a,b,60,4,'E5:1 C5:1 A4:2 G4:2 B4:2 ',40)
    a,b=t0('i6')-.1,t0('i7')-.1;theme(a+.4,b,84,'box',46,12,THM);pad('slow',a,b,['Em','C','G','D'],42,3,34);arp('celesta',a+5,b,THM,84,3,[0,None,2,None,3,None],32,12)
    hit('pad',t0('i7')-.1,'C3 G3 D4 B4',5.6,40);hit('box',t0('i9')-.1,'D6',3,40)
    a,b=t0('i10')-.1,t0('i12')-.2;V=['C','D','Bm','Em','C','D'];arp('piano',a,b,V,63,4,[0,1,2,3,2,1,2,1],42,0,.5,2);pad('slow',t0('i11'),b,V,63,4,42)
    under('i12',.44,(1,),'harp',44)
    a,b=t0('i13')-.35,TOTAL-2.2;V=THC;pad('strings',a,t0('i14')+.1,V,92,3,58);pad('choir',a,t0('i14')+.1,V,92,3,42,12);pad('slow',t0('i14'),b,V,92,3,42);arp('harp',a,b,V,92,3,[0,1,2,3,4,3],46,0,.5,1.2);theme(a,t0('i14'),92,'violin',66,12,pick=False);theme(t0('i14'),b,92,'box',52,12);hit('timp',a,'G2',2,56);hit('slow',b,'G2 D3 G3 B3 D4',3,40);hit('box',b,'G5 G6',3,48)
def render_midi():
    ins=[k for k in EV if k!='drums'];groups=[ins[i:i+15] for i in range(0,len(ins),15)];out=np.zeros((N,2),'f4');ps=[]
    GAIN=dict(piano=1.27,harp=1.2,guitar=1.2,box=1.15,celesta=1.1,violin=.72,horn=.8,acc=.6,clar=.8,bassoon=.95,flute=.8,oboe=.75,choir=.8,strings=.9,trem=.8,glock=.85,timp=1.0,pad=.9)
    for g,names in enumerate(groups):
        m=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();m.tracks.append(tr);ev=[]
        for i,k in enumerate(names):
            c=i if i<9 else i+1;ev+=[(0,0,mido.Message('program_change',channel=c,program=PR[k])),(0,0,mido.Message('control_change',channel=c,control=91,value=70)),(0,0,mido.Message('control_change',channel=c,control=10,value={'violin':46,'cello':82,'harp':84,'box':58,'celesta':74,'piano':60,'pizz':50,'bassoon':76,'clar':54,'flute':72,'horn':42,'guitar':50}.get(k,64))),(0,0,mido.Message('control_change',channel=c,control=7,value=int(min(127,100*GAIN.get(k,1)))))]
            for t,d,p,v in EV[k]:
                p=max(12,min(108,p));ev+=[(t,2,mido.Message('note_on',channel=c,note=p,velocity=v)),(t+d,1,mido.Message('note_off',channel=c,note=p))]
        if g==0:
            for t,d,p,v in EV.get('drums',[]):ev+=[(t,2,mido.Message('note_on',channel=9,note=p,velocity=v)),(t+d,1,mido.Message('note_off',channel=9,note=p))]
        ev.sort(key=lambda q:(q[0],q[1]));last=0
        for t,_,msg in ev:k=int(round(t*960));tr.append(msg.copy(time=k-last));last=k
        m.save(f'{B}/m{g}.mid');ps.append(subprocess.Popen(['fluidsynth','-ni','-q','-g','.55','-r',str(SR),'-o','synth.polyphony=512','-o','synth.reverb.room-size=.7','-o','synth.reverb.level=.5','-F',f'{B}/m{g}.wav',SF2,f'{B}/m{g}.mid'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL))
    for g,p in enumerate(ps):
        assert p.wait()==0;a,_=sf.read(f'{B}/m{g}.wav',dtype='f4');n=min(N,len(a));out[:n]+=a[:n]
    return out
# ------------------------------------------------------------------ dsp helpers
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],'bandpass',fs=SR,output='sos'),x,axis=0)
def lp(x,f,o=2):return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x,axis=0)
def hp(x,f,o=2):return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x,axis=0)
rng=np.random.default_rng(4);noise=lambda d:rng.standard_normal(int(d*SR)).astype('f4');tt=lambda d:np.arange(int(d*SR))/SR
def env(d,a,r):n=int(d*SR);e=np.ones(n);i,j=int(a*SR),int(r*SR);e[:i]=np.linspace(0,1,i);e[n-j:]*=np.linspace(1,0,j)**1.5;return e
IR=None
def verb(x,wet=.2,rt=1.4):
    d=noise(rt)*np.exp(-6.9*tt(rt)/rt);d=lp(hp(d,250),5200);d/=np.sqrt((d**2).sum());return x+wet*np.pad(fftconvolve(x,d)[:len(x)+0],(0,0))
FXB=np.zeros((N,2),'f4')
def put(x,t,g=1,pan=0):
    i=int(t*SR);x=np.asarray(x,'f4');
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i)
    if n>0:FXB[i:i+n,0]+=x[:n]*g*min(1,1-pan);FXB[i:i+n,1]+=x[:n]*g*min(1,1+pan)
def tick(f=1900):d=.05;return (np.sin(2*np.pi*f*tt(d))*np.exp(-tt(d)*160)+.4*noise(d)*np.exp(-tt(d)*300))
def spans(pred):
    o=[]
    for s in SH:
        if pred(s):
            if o and abs(o[-1][1]-s['t0'])<.05:o[-1][1]=s['t1']
            else:o.append([s['t0'],s['t1']])
    return o
def has(s,*n):return any(f[0] in n for f in s['fx'])
def sfx():
    for s in SH:                                                         # clock close-ups
        if s['plate'].endswith('.clock'):
            t=s['t0']+.15;i=0
            while t<s['t1']-.1:put(tick(2100 if i%2 else 1650),t,.10);t+=.5;i+=1
    for a,b in((t0('g3'),t0('g5')+1),(t0('d5'),t0('d6')-.4)):             # the wait is only a clock
        i=0
        while a<b:put(verb(np.pad(tick(1500 if i%2 else 1250),(0,SR//2)),.35),a,.13);a+=.5;i+=1
    for a,b in spans(lambda s:has(s,'rain') and s['plate'][:4]!='beac'):  # rain
        d=b-a+.8;x=bp(noise(d),500,7000)*.5+bp(noise(d),120,500)*.35;x=x*env(d,.5,.7);put(x,a-.4,.055);put(np.roll(x,4000)*rng.choice([1]),a-.4,.02,.6)
        for _ in range(int(d*9)):q=rng.uniform(0,d-.1);put(np.sin(2*np.pi*rng.uniform(1400,3600)*tt(.02))*np.exp(-tt(.02)*260),a+q,.03,rng.uniform(-.8,.8))
    for s in SH:                                                         # thunder
        for n,p in s['fx']:
            if n=='lightning':
                for q in p['at']:d=3.4;x=lp(noise(d),160,3)*(np.exp(-tt(d)*1.3)*(1+.6*np.sin(tt(d)*9)))*env(d,.03,1);put(x*3.2,s['t0']+q+.25,.26)
    for a,b in spans(lambda s:s['plate'].split('.')[0] in('beach','cliff') and not has(s,'dogfx')):
        d=b-a+1;t=tt(d);x=lp(noise(d),900)*(.45+.55*np.sin(2*np.pi*t/4.2-1)**2)*env(d,.6,.7);put(x,a-.4,.075)
    # plate
    t=t0('d15')+.30;d=1.3;x=hp(noise(d),1800)*np.exp(-tt(d)*22)*.9+sum(np.sin(2*np.pi*f*tt(d))*np.exp(-tt(d)*k)*.22 for f,k in((2630,16),(3510,20),(4720,24),(6100,30),(1870,13)))
    for _ in range(16):q=rng.uniform(.05,.75);y=np.sin(2*np.pi*rng.uniform(2400,7200)*tt(.12))*np.exp(-tt(.12)*48);i=int(q*SR);x[i:i+len(y)]+=y*rng.uniform(.08,.3)*(1-q)
    put(verb(np.pad(x,(0,SR)),.22),t,.42)
    for i in range(3):d=.16;x=np.sin(2*np.pi*118*tt(d))*np.exp(-tt(d)*34)+bp(noise(d),200,900)*np.exp(-tt(d)*55)*.7;put(verb(np.pad(x,(0,SR//2)),.25),e0('e5')+.12+i*.21,.5)
    def click(t,g=.25,f=900):put(sum(np.sin(2*np.pi*f*k*tt(.06))*np.exp(-tt(.06)*90*k) for k in(1,1.7,2.6))+.5*noise(.06)*np.exp(-tt(.06)*160),t,g)
    click(t0('e7')+.15,.16,700);click(t0('e7')+.33,.16,760)
    q=cue('g17','Because');click(q+.75,.14,1300);click(q+1.25,.30,520)
    d=1.5;t=tt(d);x=np.sin(2*np.pi*np.cumsum(210+60*np.sin(t*4)+30*np.sin(t*23))/SR);x=bp(np.sign(x)*.5*(rng.random(len(t))>.25),300,1800)*env(d,.2,.6);put(verb(np.pad(x,(0,SR//2)),.3),t0('g18')-.55,.055)
    d=.55;x=bp(noise(d),180,1200)*env(d,.12,.12);[put(x,cue('f5',k)+.1,.09) for k in('She would look','Every drawer')]
    q=cue('g19','But her finger')+1.6-.12;click(q,.34,430)
    a,b=q+.1,t0('g22')+L['g22']['d']+.5;d=b-a;put(hp(noise(d),2500)*env(d,.15,.6),a,.012);click(b,.2,480)
    for k in(('b13','bubbles'),):
        for i in range(9):f0=rng.uniform(420,900);t=tt(.09);put(np.sin(2*np.pi*(f0*t+f0*4*t*t))*env(.09,.01,.05),cue(*k)+.1+i*.14+rng.uniform(0,.06),.07,rng.uniform(-.4,.4))
    a,b=t0('b4')-.2,nx('b5');d=b-a;x=lp(noise(d),130,3)*1.6+.10*np.sin(2*np.pi*52*tt(d)+2*np.sin(tt(d)*1.3));put(x*env(d,.6,.6),a,.10)
    for i in range(5):t=tt(.11);f=3300+500*np.sin(t*75+i);put(np.sin(2*np.pi*np.cumsum(f)/SR)*env(.11,.02,.06),cue('c12','But the')+.5+i*.19+(.25 if i>2 else 0),.035,.3)
    for q in(0,.32):t=tt(.17);x=np.sin(2*np.pi*np.cumsum(560-900*t)/SR);x=bp(np.tanh(4*x)+.4*noise(.17),300,2400)*env(.17,.01,.12);put(verb(np.pad(x,(0,SR//2)),.4),cue('c9','Every single')+.55+q,.075,-.3)
    for a,b in spans(lambda s:s['line'] in('g11','g12','g13','g14') or (s['plate']=='boat_ext.roof')):
        d=b-a+.6;t=tt(d);put(bp(noise(d),200,900)*(.5+.5*np.sin(t*1.1))*env(d,.4,.5),a-.2,.05)
def voice():
    v=np.zeros((N,2),'f4');side=np.zeros(N,'f4');import pyloudnorm as pl;m=pl.Meter(SR,block_size=.2)
    for k,l in L.items():
        if l['sp']=='X':continue
        x,sr=sf.read(f'{B}/vo/{k}.wav',dtype='f4');x=resample_poly(x,2,1).astype('f4');x=hp(x,85);sp=l['sp']
        if sp in('T','HT'):                                              # old cassette
            t=np.arange(len(x))/SR;w=(np.sin(t*2*np.pi*.8)*11+np.sin(t*2*np.pi*5.3)*2.2);x=np.interp(np.arange(len(x))+w,np.arange(len(x)),x);x=bp(np.tanh(x*2.4)/2.0,230,4300)
        if sp[0]=='H' or sp in('M','G'):x=verb(np.pad(x,(0,SR)),.20 if sp[0]=='H' else .12)
        elif sp!='N':x=verb(np.pad(x,(0,SR//2)),.06,.7)
        r=np.sqrt(lp(x**2,8,1).clip(1e-9));g=(np.maximum(r,.03)/.12)**-.28;x=x*np.clip(g,.6,1.7)       # gentle levelling
        try:lu=m.integrated_loudness(np.pad(x,(0,SR//4)))
        except Exception:lu=-20
        tg=-17 if sp[0]!='H' else -20.5;x=x*10**(np.clip(tg-lu,-20,20)/20);i=int(l['t0']*SR);n=min(len(x),N-i);v[i:i+n]+=x[:n,None];side[i:i+n]=np.maximum(side[i:i+n],np.abs(x[:n])*(.45 if sp[0]=='H' else 1))
    return v,side
def main():
    score();mu=render_midi();sfx();v,side=voice()
    q=side[:N//480*480].reshape(-1,480).max(1);e=np.zeros(len(q));g=0
    for i in range(len(q)):                                              # look-ahead ducking
        x=min(1,q[min(len(q)-1,i+12)]/.10);g=x*.16+g*.84 if x>g else g*.985+x*.015;e[i]=g
    e=np.interp(np.arange(N),np.arange(len(q))*480,e)
    import pyloudnorm as pl;m=pl.Meter(SR);mu=mu*10**((-21.5-m.integrated_loudness(mu))/20);mu=mu*(1-.60*e)[:,None]
    x=v+mu+FXB*1.0;x=x*10**((-14.3-m.integrated_loudness(x))/20)
    pk=np.abs(x).max(1);ce=.82;need=np.minimum(1,ce/np.maximum(pk,1e-6));k=240                      # soft limiter
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    x=x*uniform_filter1d(minimum_filter1d(need,2*k+1),2*k+1)[:,None];x[:int(.05*SR)]*=np.linspace(0,1,int(.05*SR))[:,None];x[-int(1.2*SR):]*=np.linspace(1,0,int(1.2*SR))[:,None]
    sf.write(f'{B}/mix.wav',x[:int(TOTAL*SR)],SR,subtype='PCM_16');sf.write(f'{B}/music.wav',mu[:int(TOTAL*SR)],SR,subtype='PCM_16')
    print('LUFS',round(m.integrated_loudness(x),2),'peak',round(float(np.abs(x).max()),3),'music under voice',round(m.integrated_loudness(mu),1))
if __name__=='__main__':main()
