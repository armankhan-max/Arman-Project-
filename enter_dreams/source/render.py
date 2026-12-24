"""parallel resumable render: python3 render.py <workers> ; segments in seg/<scene>_<i>.mp4"""
import json,os,subprocess,sys,time,threading,queue
T=json.load(open('timeline.json'));os.makedirs('seg',exist_ok=True);N=int(sys.argv[1]);only=sys.argv[2:];FPS=24
def frames(n):a=round(T['scenes'][n]['start']*FPS);b=round((T['scenes'][n]['start']+T['scenes'][n]['dur'])*FPS);return b-a
J=[]
for n in T['order']:
    if only and n not in only:continue
    f=frames(n);k=max(1,round(f/240))
    for i in range(k):J.append((n,i,f*i//k,f*(i+1)//k))
q=queue.Queue();[q.put(j) for j in sorted(J,key=lambda j:0 if j[0] in('bed1','pizza') else 1)];t0=time.time();done=[0]
def w():
    while True:
        try:n,i,a,b=q.get_nowait()
        except queue.Empty:return
        o=f'seg/{n}_{i:02d}.mp4'
        if not os.path.exists(o):
            for tr in range(3):
                r=subprocess.run(['node','drv.mjs','seg',o,n,str(a),str(b)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
                if os.path.exists(o):break
                print('RETRY',o,r.stdout[-300:],flush=True)
        done[0]+=b-a;print(f'{o} {b-a}f total {done[0]} {time.time()-t0:.0f}s',flush=True)
th=[threading.Thread(target=w) for _ in range(N)];[t.start() for t in th];[t.join() for t in th]
if not only:open('seg/list.txt','w').write(''.join(f"file '{n}_{i:02d}.mp4'\n" for n,i,_,_ in J));print('ALL DONE',sum(b-a for *_,a,b in J))
