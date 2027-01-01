"""python softsfx.py blinkN : softer, never sharp sound effects. Adds a soft filter to anim/build.py audio (the picture is not touched)."""
import sys,re
p=f'/root/glassgirl/films/{sys.argv[1]}/anim/build.py'; t=open(p).read()
if 'SOFT=' not in t:
    t=t.replace("def audio():","""from scipy.signal import butter,sosfilt,sosfiltfilt
# sound effects that are sharp to the ear: (low-pass Hz, extra dB)
SOFT=dict(coin_ding=(2300,-7),clink=(2600,-8),bell=(2400,-6),clock_ticks=(2600,-7),shoe_squeak=(1500,-12),whoosh_fast=(3000,-4),seat_creak=(1800,-9),magic_shimmer=(3200,-5),flash=(2500,-6),crack2=(2500,-6),crinkle1=(2800,-6),crinkle2=(2800,-6),crinkle3=(2800,-6),crinkle_100=(2800,-6),rip_paper=(3000,-6),bills_flutter=(3200,-4),bills_pour=(3200,-4),phone_typing=(2800,-5),metalsqueeze=(1800,-10),metalsnap=(2600,-4),soup_spoon=(2500,-5),sigh_cloth=(3200,-5),splash=(3200,-4),faucet=(3000,-5),heartbeat=(900,-4),thump=(900,-3),pop=(2600,-3),record_scratch=(2400,-5),slip_whistle=(1800,-5),phone_buzz=(1200,-3),clang=(2200,-5),elevator_ding=(2400,-5),message_send=(2800,-4),buzzer=(1400,-6),crowd_cheer=(4500,-3))
def audio():""")
    t=t.replace("x=rd(p)\n        if length:","x=rd(p); q_=SOFT.get(os.path.basename(p)[:-4])\n        x=sosfilt(butter(2,(q_ or (5500,0))[0],'low',fs=SR,output='sos'),x,axis=0).astype('float32') if b is fx else x\n        if q_ and b is fx: g+=q_[1]; r_=min(len(x),int(.006*SR)); x[:r_]*=np.linspace(0,1,r_)[:,None]\n        if length:")
    # many dings in a row: every next one within .45 s is quieter
    t=t.replace("    for d in load_shots():\n        for t,n,g in pickle","    last={}\n    for d in load_shots():\n        for t,n,g in pickle",1)
    t=t.replace("            add(fx,p,t,g-9,","            if n in('coin_ding','clink','pop','bell','phone_buzz','clock_ticks','rip_paper'):\n                k_=last.get(n,(-9,0)); m_=min(4,k_[1]+1) if abs(t-k_[0])<.45 else 0; last[n]=(t,m_); g-=3*m_\n            add(fx,p,t,g-9,",1)
    # no effect is louder than the voice
    t=t.replace("    # duck music under the voice","    e_=np.sqrt(np.convolve((fx**2).mean(1),np.ones(960)/960,'same')+1e-12); lim=.075; gl=np.minimum(1,lim/np.maximum(e_,1e-6))**.7; gl=np.convolve(np.pad(gl,480,'edge'),np.ones(961)/961,'valid')[:N]; fx*=gl[:,None].astype('float32')\n    # duck music under the voice",1)
    open(p,'w').write(t)
print(sys.argv[1],'SOFT=' in t,'q_[1]' in t,'last={}' in t,'gl=' in t)
