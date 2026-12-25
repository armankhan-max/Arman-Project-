import os,sys,glob,subprocess
LIFT=dict(salon=1.35,hospital=1.3,hospital_kid=1.25,nightroad=1.5,bedroom=1.45,bathroom_late=1.25,reef=1.1,bedroom_dawn=1.12,lab=1.15,kitchen_night=1.12)
os.makedirs('bgf',exist_ok=True)
for p in sorted(glob.glob('bg/*.png')):
    n=os.path.basename(p)[:-4]; k=n.rsplit('_',1)[0]; g=LIFT.get(k,1.0)
    # gamma lift, soft bloom from highlights, gentle saturation
    f=f"scale=2112:1188:flags=lanczos,eq=gamma={g}:saturation=1.08,format=gbrp,split[a][b];[b]curves=all='0/0 0.62/0 1/1',gblur=sigma=34[c];[a][c]blend=all_mode=screen:all_opacity=0.45,unsharp=5:5:0.5"
    subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-filter_complex',f,'-q:v','1','-pix_fmt','yuvj444p',f'bgf/{n}.jpg'],check=True)
print(len(glob.glob('bgf/*')))
