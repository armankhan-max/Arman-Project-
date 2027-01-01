import soundfile as sf,numpy as np,sys
l=sys.argv[1]; A=[]; C=[]
for i in range(1,8):
    x,sr=sf.read(f'/root/glassgirl/films/blink{i}/vo/dub_{l}.wav'); v,r=sf.read(f'/root/glassgirl/films/blink{i}/build/vo_only_{l}.wav'); m,_=sf.read(f'/root/glassgirl/films/blink{i}/build/mix_raw_{l}.wav'); n=min(len(v),len(m)); v=v[:n].mean(1); o=m[:n].mean(1)-v; h=r//2; db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); C+=[(i,round(k/r,1)) for k in range(0,n-h,h) if db(v[k:k+h])>-26 and db(o[k:k+h])>db(v[k:k+h])-5]
    e=np.sqrt(np.convolve(x*x,np.ones(960)/960,'same')[::480]+1e-12); q=20*np.log10(e/np.percentile(e,95))<-34; k=0
    while k<len(q):
        j=k
        while j<len(q) and q[j]: j+=1
        if j-k>70 and k>50 and j<len(q)-60: A.append((i,round(k/100,1),(j-k)/100))
        k=max(j,k+1)
print(l,'silences over .7 s:',A,'| voice covered by effects:',C)
