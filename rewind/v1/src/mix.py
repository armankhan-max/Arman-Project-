"""Voices + music (Kevin MacLeod, CC BY) + synthesized SFX/ambience -> build/mix.wav (48k stereo)"""
import os,sys,json,subprocess,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
W=os.environ['VIDEO_WORK'];H=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));sys.path[:0]=[H+'/video',H+'/blackhole']
import audio as A;import audio_bh as B
import show,shots2
from show import T,LN,SC,SH,TOTAL
SR=48000;N=int((TOTAL+.5)*SR);V=np.zeros((N,2),'f4');X=np.zeros((N,2),'f4');M=np.zeros((N,2),'f4');AM=np.zeros((N,2),'f4')
def add(bus,x,t,g=1,pan=0,sr=44100):
    x=np.asarray(x,'f4')
    if sr!=SR:x=resample_poly(x,160,147,axis=0).astype('f4')
    if x.ndim==1:x=np.stack([x*min(1,1-pan),x*min(1,1+pan)],1)
    i=int(t*SR);j=max(0,-i);i=max(0,i);n=min(len(x)-j,N-i)
    if n>0:bus[i:i+n]+=g*x[j:j+n]
bpf=lambda x,a,b:sosfilt(butter(2,[a/(SR/2),b/(SR/2)],'band',output='sos'),x).astype('f4')
rv=np.random.default_rng(1)
def room(x,d,wet):
    n=int(d*SR);ir=rv.normal(size=n)*np.exp(-np.arange(n)/SR*6.5/d);ir=bpf(ir,200,5000);ir/=np.sqrt((ir**2).sum());return x+wet*fftconvolve(x,ir)[:len(x)].astype('f4')
PAN={'MIA':.12,'YOU':-.08,'BOSS':.15,'KEVIN':-.2,'FRANK':-.12,'OLD':.1}
# ---- voices
VSET={}
for l in SC:
    p=f"{W}/build/voc/{l['id']}.wav"
    if not os.path.exists(p):continue
    x,_=sf.read(p,dtype='float32');i=l['id'];g=1.
    st=[s for s in SH if s['t']<=LN[i][0]+.1][-1]['set'];x=np.concatenate([x,np.zeros(int(.5*SR),'f4')])
    if l['spk']!='N':
        x=room(x,.35,.10 if st in('office','lobby','rest','apt','subway') else .035);g=.95
    if l['emo']=='shout':g=1.22;x=np.tanh(x*1.5)/1.35
    if l['emo']=='whisper':g=.8
    if i in('p02','p04','p07','p09','i15'):x=bpf(x,320,3300)*1.7 if i in('i15',) else x
    add(V,x,LN[i][0],g,PAN.get(l['spk'],0),SR)
# ---- music cues: (file,start,end,gain dB,offset in the track)
def track(f):
    p=f'{W}/music/{f}.wav'
    if not os.path.exists(p):subprocess.run(['ffmpeg','-v','error','-y','-i',f'{W}/music/{f}.mp3','-ar',str(SR),'-ac','2',p],check=True)
    x,_=sf.read(p,dtype='float32');k=np.sqrt(np.mean(x**2));return x*(10**(-20/20)/k)
def cue(f,a,b,db=-15,off=0,fi=.4,fo=.8):
    x=track(f);a,b=T(a),T(b);n=int((b-a)*SR);o=int(off*SR);y=x[o:o+n]
    while len(y)<n:y=np.concatenate([y,x[:n-len(y)]])
    y=y.copy();q=int(fi*SR);y[:q]*=np.linspace(0,1,q)[:,None];q=int(min(fo,(b-a)/2)*SR);y[-q:]*=np.linspace(1,0,q)[:,None]**1.5;add(M,y,a,10**(db/20),0,SR)
Tr=[('Investigations','b01','b04$',-16,0),('Sneaky_Snitch','b06','b07$+1.2',-15,0),('Carefree','c01+-.4','c06$',-17,0),('Airport_Lounge','c08+-.4','c12$+.5',-18,8),('Hidden_Agenda','c13','c13$+.9',-16,0),('Fluffing_a_Duck','d01+-.3','d12$',-17,0),('Hidden_Agenda','d13','d14$+.8',-16,0),
('Local_Forecast_-_Elevator','s01+-.4','s06$',-16,4),('Heartbreaking','s07+-.2','s08$+.8',-17,0),('Scheming_Weasel_(faster_version)','e01+-.3','e09+-.1',-17,0),('Marty_Gots_a_Plan','e10','e12@.5',-16,0),('Sneaky_Snitch','e14','e31$+.6',-17,0),
('Carefree','f01+-.3','f10$',-17,32),('Marty_Gots_a_Plan','m01','m05$+.3',-16,0),('Investigations','f11','f14',-15,10),('Hidden_Agenda','f17','f26$+.9',-16,20),('Wallpaper','p01+-.2','p05$',-18,0),('Heartbreaking','p06$+-.2','p12$+.8',-17,12),
('Fluffing_a_Duck','k01+-.3','k14$',-17,0),('Heartbreaking','k15','k16$+.2',-19,30),('Wallpaper','k17','k21$+.8',-17,20),('Airport_Lounge','g01+-.5','g09',-18,30),('Local_Forecast_-_Elevator','g11','g15$',-17,30),('Heartbreaking','g16@.4','g25$+1',-16,0),
('Long_Note_Two','h01','h04$',-12,30),('Heartbreaking','h06','h08$+.5',-15,45),('Airport_Lounge','i03@.6','i07',-19,60),('Long_Note_Two','i10','i12$',-12,90),('Hidden_Agenda','i13','i20$',-14,0),('Heartbreaking','i21','i22$',-17,20),('Investigations','i23','i27',-13,20),('Heartbreaking','i28','i37$+.8',-16,60),
('Wallpaper','j10$+.1','j13$',-16,40),('Sneaky_Snitch','j15','j18$+.9',-16,0),('Carefree','l01+-.4','l06$',-17,0),('Hidden_Agenda','l07','l09$',-15,0)]
if '--nomusic' not in sys.argv:[cue(*q) for q in Tr]
# ---- SFX
LOG=[]
def fx(fn,t,g=1.,pan=0):
    LOG.append((round(float(np.sqrt((np.asarray(fn)**2).mean())*g),3),round(float(np.abs(fn).max()*g),2),t));add(X,fn,T(t) if isinstance(t,str) else t,g,pan)
def car_pass(d=2.4,f0=95,f1=66,g=.5):
    t=A.tt(d);u=t/d;f=np.where(u<.5,f0,f1)*1.;f=np.interp(u,[0,.45,.55,1],[f0,f0,f1,f1]);ph=2*np.pi*np.cumsum(f)/A.SR;e=np.exp(-((u-.5)/.17)**2);x=(np.sign(np.sin(ph))*.25+np.sin(ph*.5)*.4+np.sin(ph*2)*.2);x=A.lp(x,900)+A.bp(A.noise(d),400,3500)*.7;return x*e*g
def horn(d=1.1,g=.3,k=1.):
    t=A.tt(d);x=sum(np.sign(np.sin(2*np.pi*f*k*t))*.5+np.sin(2*np.pi*f*k*t) for f in(392,494));e=np.minimum(1,np.minimum(t/.02,(d-t)/.08));return A.lp(x,2600)*e*g*.4
def screech(d=1.,g=.25):t=A.tt(d);f=1500+250*np.sin(2*np.pi*9*t)-300*t;x=np.sin(2*np.pi*np.cumsum(f)/A.SR)*.4+A.bp(A.noise(d),1200,4200);return x*np.minimum(1,np.minimum(t/.04,(d-t)/.25))*g
def glass(g=.5):
    d=2.2;x=A.hp(A.noise(d),2500)*np.exp(-A.tt(d)*5)*.8
    for i in range(46):
        q=A.tt(.25);f=rv.uniform(2200,8000);s=int(rv.random()**1.7*1.6*A.SR);y=np.sin(2*np.pi*f*q)*np.exp(-q*rv.uniform(14,40))*rv.uniform(.1,.45);x[s:s+len(y)]+=y[:len(x)-s]
    return x*g
def crash(g=.9):
    d=2.2;t=A.tt(d);return (np.sin(2*np.pi*(70*t+30*np.exp(-t*8)))*np.exp(-t*4)*1.1+A.lp(A.noise(d),1400)*np.exp(-t*6)*1.1+A.bp(A.noise(d),900,5000)*np.exp(-t*9)*.7)*g
def flap(d=1.,g=.3):t=A.tt(d);return A.bp(A.noise(d),300,2600)*np.maximum(0,np.sin(2*np.pi*11*t))**3*np.minimum(1,np.minimum(t/.05,(d-t)/.2))*g
def coo(g=.25):t=A.tt(.7);f=330+60*np.sin(2*np.pi*3*t)+25*np.sin(2*np.pi*28*t);return np.sin(2*np.pi*np.cumsum(f)/A.SR)*np.sin(np.pi*t/.7)*g
def yap(g=.3):t=A.tt(.16);f=900*np.exp(-t*4);return A.lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/A.SR)),2600)*np.sin(np.pi*t/.16)*g
def applause(d=2.6,g=.25):
    x=np.zeros(int(d*A.SR));
    for i in range(int(d*85)):
        q=A.tt(.03);s=int(rv.random()*(d-.05)*A.SR);x[s:s+len(q)]+=A.bp(rv.normal(size=len(q)),900,4500)*np.exp(-q*160)*rv.uniform(.3,1)
    t=np.arange(len(x))/A.SR;return x*np.minimum(1,np.minimum(t/.3,(d-t)/.7))*g
def steps(d,rate=6,g=.25):
    x=np.zeros(int(d*A.SR));
    for s in np.arange(0,d-.1,1/rate):q=A.tt(.07);i=int(s*A.SR);x[i:i+len(q)]+=(A.lp(rv.normal(size=len(q)),500)*np.exp(-q*60)*1.6+A.bp(rv.normal(size=len(q)),1500,5000)*np.exp(-q*110)*.2)
    return x*g
def scratch(g=.4):t=A.tt(.35);f=600+1600*np.sin(np.pi*t/.35);return A.bp(A.noise(.35),500,5000)*np.sin(np.pi*t/.35)*g+np.sin(2*np.pi*np.cumsum(f)/A.SR)*.15*g*np.sin(np.pi*t/.35)
def rimdrop(g=.5):return B.thud(g)
for i,s in enumerate(SH):
    if 'rew' in s['o']:
        d=(SH[i+1]['t'] if i+1<len(SH) else TOTAL)-s['t'];q=max(.5,d+.12);fx(A.tape_rewind(q,.34),s['t']-.05,min(1,.55+.45*d));fx(A.tape_stop(.32),s['t']-.08,.8);fx(A.hit(.4),s['t']+d,.55)
    ov=s['o'].get('ov')
for k,s in enumerate(SH):
    if 'rew' in s['o']:continue
    for tt_,am in s['o'].get('shake',[]) if s['o'].get('shake') else []:pass
E=[(A.riser(3.4,.32),'a03$+-3.2'),(horn(1.5,.42),'a03$+-.35'),(horn(.7,.5),'a04@.4'),(screech(1.,.3),'a04+.05'),(A.whoosh(1.6,False,.4),'a01$+-.1'),(A.engine_hum(5,60,.14),'a03@.5'),
(A.whoosh(1.2,False,.35),'b01@.3'),(car_pass(2.6),'b05$+-1.0'),(horn(1.6,.36),'b05$+-.55'),(A.tick(.4),'b07$+.5'),(A.tick(.4),'b07$+1.0'),
(A.ding(1318,.25),'c04$+.15'),(A.chime_sparkle(.3),'c05@.35'),(A.pop(500,.4),'c06'),(A.bp(A.noise(.45),700,6000)*np.exp(-A.tt(.45)*9)*.9,'c08@.66'),(A.chime_sparkle(.3),'c10@.5'),(A.riser(1.6,.2),'c13$+-1'),
(A.ding(1568,.25),'d02$+-.2'),(flap(1.4),'d08@.2'),(A.pop(420,.5),'d08@.55'),(flap(1.2),'d08@.6'),(flap(2.2,.25),'d10'),(coo(),'d10@.76'),(A.buzzer(.4),'d11$+.12'),(A.ding(1760,.35),'d13@.86'),(A.hit(.4),'d14'),
(yap(),'s01$+-1.9'),(yap(),'s01$+-1.6'),(A.squish(.4),'s02b@.7'),(yap(),'s03+.2'),(yap(),'s03$'),(B.beep(1300,.09,.2),'s05@.55'),(B.beep(1600,.09,.2),'s05@.7'),(B.beep(1900,.09,.2),'s05@.85'),(A.chime_sparkle(.35),'s08@.55'),
(A.ding(988,.35),'e01+.2'),(scratch(),'e09$+.05'),(B.boing(.25),'e09$+.2'),(A.tick(.4),'e11$+.2'),(A.tick(.4),'e11$+.6'),(B.bloop(.4),'e12@.55'),(scratch(.5),'e12@.86'),(A.hit(.4),'e14'),(A.pop(700,.4),'e20'),(applause(),'e26'),(B.slide_whistle(.22),'e27@.75'),(applause(2.4,.2),'e30$'),
(rimdrop(.5),'f02'+'+.65'),(rimdrop(.5),'f02@.22+.75'),(coo(.4),'f02@.52'),(flap(.8),'f02@.52'),(rimdrop(.5),'f02@.60'),(A.whoosh(.6,True,.3),'f03'),(A.chime_sparkle(.4),'f03+.95'),(applause(1.6,.2),'f03+1.1'),(A.pop(500,.4),'f08+.2'),(A.pop(500,.4),'f08@.36+.2'),(A.pop(500,.4),'f08@.74+.2'),(A.buzzer(.2),'f08+.5'),(A.buzzer(.2),'f08@.36+.5'),(A.buzzer(.2),'f08@.74+.5'),(A.ding(1318,.3),'f09'),
(A.click(.6),'m01@.7'),(A.click(.6),'m02@.05'),(A.click(.6),'m02@.2'),(A.click(.6),'m02@.4'),*[(A.click(.5),f'm02@{q:.2f}') for q in(.52,.57,.62,.67,.72)],(A.ding(1318,.3),'m03'),(A.ding(1760,.4),'f11@.4'),(applause(1.2,.15),'f12$'),(steps(3.6,6),'f13'),(A.tick(.4),'f13@.8'),(A.hit(.6),'f14'),(scratch(.5),'f14+-.2'),(A.hit(.6),'f15'),(A.wind(6,.10),'f16'),(A.whoosh(.7,False,.3),'f26@.5'),(A.ding(880,.25),'f26$+.2'),
(B.phone_buzz(1.6,.3),'p01@.3'),(car_pass(3.4,70,58,.6),'p03+.2'),(horn(.9,.2,.7),'p03+.6'),(A.ding(660,.2),'p05$+.4'),(A.ding(1760,.3),'p11+.2'),
(coo(),'k01+.8'),(coo(),'k10@.8'),(coo(.35),'k11b'),(A.hit(.4),'k06'),(A.hit(.4),'k08'),(flap(.7,.2),'k17@.75'),(A.ding(1760,.3),'k20+.3'),
(A.ding(1568,.3),'g01@.42'),(A.crunch(.7),'g03+-.1'),(applause(1.6,.15),'g04'),(B.boing(.2),'g05'),(A.heartbeat(.8),'g09+.3'),(A.heartbeat(.8),'g09+1.2'),(A.heartbeat(.8),'g09$+.3'),(A.hit(.5),'g10+-.1'),*[(A.click(.6),T('g16')+k*.19) for k in range(11)],(A.hit(.5),'g22+-.15'),
(A.ding(1100,.25),'h01$+-.5'),(horn(1.8,.35),'h02@.72'),(screech(1.1,.22),'h03+.3'),(horn(.6,.45),'h03$+-.02'),(crash(1.),'h03$+.35'),*[(A.tick(.45),T('h05')+k*1.) for k in range(int(T('h08')-T('h05')))],*[(A.heartbeat(.7),T('h06')+k*1.) for k in range(int(T('h08')-T('h06')))],(A.ding(1760,.35),'h08+-.2'),
(A.riser(2.6,.3),'i07@.3'),(horn(1.5,.28),'i07$+-.6'),(car_pass(2.6,90,64,.5),'i07$+-1.3'),(A.riser(1.3,.35),'i09'),(horn(.6,.4),'i09@.35'),(crash(1.2),'i09@.55'),(glass(.7),'i09@.55'),(A.hit(.6),'i11@.5'),(A.hit(.4),'i12'),
(B.phone_buzz(1.,.2),'i14@.5'),(screech(.9,.3),'i16+1.0'),(steps(1.3,6),'i16'),(horn(.5,.3),'i18+.3'),(steps(2,6),'i19b'),(crash(.45),'i19b@.36'),(steps(2,6),'i19b@.5'),(B.boing(.25),'i19b@.62'),(crash(.45),'i19b@.8'),(A.pop(600,.5),'i20+.3'),(A.engine_hum(5,48,.12),'i20@.42'),(steps(5.,6.2),'i23+.5'),(screech(.5,.15),'i24+.9'),(A.engine_hum(9,48,.10),'i24'),(B.thud(.9),'i27+.95'),(A.click(.7),'i30@.05'),(B.hatch(.35),'i30@.1'),(A.engine_die(.4),'i29$'),
(steps(3,6),'j01'),(A.heartbeat(.8),'j02+-.3'),(A.ding(1760,.3),'j04+.2'),(A.click(.6),'j05'),(A.heartbeat(.8),'j09+.2'),(A.heartbeat(.8),'j09+1.2'),(A.heartbeat(.8),'j09@.6'),(A.heartbeat(.8),'j09$'),(A.chime_sparkle(.45),'j10+-.1'),(scratch(.5),'j13'),(A.hit(.4),'j16+-.1'),(A.hit(.5),'j17+-.1'),
(A.ding(1318,.25),'l05$+.1'),(A.pop(500,.4),'l06+.3'),(A.riser(1.6,.35),'l07$+-1.3'),(A.hit(.6),'l10$+.1'),(B.sub_boom(.8),'l10$+.1'),(A.whoosh(1.4,True,.35),'l10')]
for q in E:fx(q[0],q[1],q[2] if len(q)>2 else .8)
for q in('b02','b07','c03','e03','e08'):pass
A.SFX_EVENTS if hasattr(A,'SFX_EVENTS') else 0
# subtle whoosh on pops of the watch insert
for s in SH:
    o=s['o'].get('ov')
    if o and getattr(o,'__qualname__','').startswith('watch_ov'):fx(A.whoosh(.35,True,.22),s['t']);[fx(A.tick(.22),s['t']+.4+k*.5) for k in range(3)]
# ---- ambience per set
def loop(gen,n):
    x=resample_poly(gen(12.),160,147).astype('f4');q=int(.6*SR);y=x[:-q].copy();y[:q]=y[:q]*np.linspace(0,1,q)+x[-q:]*np.linspace(1,0,q);r=np.tile(y,n//len(y)+1)[:n];return r
def city(d):return A.lp(A.noise(d),420)*.5*(1+.35*np.sin(2*np.pi*.13*A.tt(d)))+A.bp(A.noise(d),500,1800)*.05
def rainy(d):return A.bp(A.noise(d),900,9000)*.26+A.lp(A.noise(d),300)*.12
def roomt(d):return A.lp(A.noise(d),260)*.35+np.sin(2*np.pi*120*A.tt(d))*.01
def train(d):t=A.tt(d);k=np.maximum(0,np.sin(2*np.pi*1.25*t))**30+np.maximum(0,np.sin(2*np.pi*1.25*t-.9))**30;return A.lp(A.noise(d),240)*.95+A.bp(A.noise(d),150,900)*k*.5
def murmur(d):x=sum(A.bp(A.noise(d),220+i*90,520+i*160)*(0.5+.5*np.sin(2*np.pi*(1.1+.37*i)*A.tt(d)+i))**2 for i in range(5));return x*.16+A.lp(A.noise(d),200)*.12
def birds(d):
    x=city(d)*.45
    for i in range(9):t=A.tt(.13);f=rv.uniform(2600,4600);y=np.sin(2*np.pi*(f*t+300*np.sin(2*np.pi*19*t)/19))*np.sin(np.pi*t/.13)*.05;s=int(rv.random()*(d-.3)*A.SR);x[s:s+len(y)]+=y
    return x
AMB={'nyc':city,'nyc_n':rainy,'brook_n':rainy,'brook':birds,'court':birds,'roof':birds,'office':roomt,'lobby':roomt,'apt':roomt,'subway':train,'rest':murmur};bufs={k:loop(f,60*SR) for k,f in AMB.items()}
for i,s in enumerate(SH):
    k=s['set'];a_=s['t'];b=SH[i+1]['t'] if i+1<len(SH) else TOTAL;n=int((b-a_+.24)*SR);o=int(a_*SR)%(50*SR);x=np.resize(bufs[k][o:],n).copy();q=int(.12*SR);x[:q]*=np.linspace(0,1,q);x[-q:]*=np.linspace(1,0,q);add(AM,x,a_-.12,.16 if 'rew' not in s['o'] else .05,0,SR)
# ---- duck + master
e=np.abs(V).max(1);h=480;e=e[:len(e)//h*h].reshape(-1,h).max(1);g=np.ones(len(e));y=0
for i,v in enumerate(e):y=max(v,y*.965);g[i]=1/(1+min(1.,y*6)*1.15)
g=np.convolve(np.pad(g,(6,6),'edge'),np.ones(13)/13,'valid');g=np.interp(np.arange(N),np.arange(len(g))*h,g).astype('f4')[:,None]
if '--log' in sys.argv:LOG.sort(key=lambda q:-q[0]);print(LOG[:45]);np.save(W+'/build/stem_x.npy',X[::8].mean(1));np.save(W+'/build/stem_v.npy',V[::8].mean(1))
mix=V*1.0+M*g*1.8+X*(.25+.75*g**1.5)*.62+AM*(.6+.4*g)
sf.write(W+'/build/mix_raw.wav',mix/max(1,np.abs(mix).max()/.98),SR);r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('rms V M X A',*[round(float(r(q)),1) for q in(V,M*g,X,AM)],'peak',np.abs(mix).max())
subprocess.run(['ffmpeg','-v','error','-y','-i',W+'/build/mix_raw.wav','-af','acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160:makeup=2,loudnorm=I=-14:TP=-2:LRA=9,alimiter=limit=.75:level=false','-ar','48000',W+'/build/mix.wav'],check=True)
