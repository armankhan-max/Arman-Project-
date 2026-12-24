import json,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
M=[('Enchanted Valley','o01-0.9','o05',0,0),('Touching Moments Two - Higher','o05','o08.end+0.6',0,1),
('Wholesome','a01-0.3','a07-0.2',0,-3),('At Rest','a07-0.2','a09-0.2',70,0),('Lost Time','a09-0.2','a12-0.4',40,-2),('Promising Relationship','a12-0.4','a14.end+0.5',0,1),
('Inspired','b01-0.3','b04-0.3',0,-1),('Healing','b04-0.3','b11-0.4',60,-1),('Sad Trio','b11-0.4','b14.end+0.8',60,0),
('Funkorama','c01-0.2','c06:musique+0.6',10,-1),('Disco Medusae','c06:vendredi','c14-0.1',20,-7),('Anguish','c14+0.3','c17.end+0.9',80,1),
('Dreamer','d01-0.2','d05-0.2',0,-1),('nora_d','d05:fredonne-0.4','d05:arrete+0.1',0,-4),('Touching Moments One - Pulse','d06+0.2','d11-0.3',0,-1),('Disco Medusae','d11-0.3','d13-0.1',90,-7),('Despair and Triumph','d13:rien+0.3','d17.end+1.0',130,0),
('Long Note Two','e01-0.4','e08-0.6',30,1),('Reawakening','e08-0.4','e10.end+0.8',60,0),
('Long Note Two','f01-0.3','f03:Papi-0.3',200,0),('Anguish','f04.end+0.1','f08-0.3',140,0),('Sad Trio','f08-0.3','f11.end+0.9',100,0),
('At Rest','g01-0.4','g05-0.3',0,-1),('Sad Trio','g05-0.3','g08-0.7',150,1),('Bittersweet','g09-0.3','g13-0.5',20,0),('Touching Moments Two - Higher','g13-0.3','g17.end+0.8',40,1),('Promising Relationship','g21-1.4','g21.end+3.2',0,3),
('Reawakening','h03-0.2','h04-0.3',110,0),('Memory Lane','h04-0.3','h06.end+0.8',0,-1),
('Touching Moments One - Pulse','i01-0.3','i06-0.5',0,0),('Frost Waltz','i06-0.4','i10-0.4',50,0),('At Rest','i12.end+0.2','i18.end+0.3',120,-4),
('nora_i','i19:chanter','i20-0.1',0,-2),('nora_i','i20-0.6',"i20:Et#2-0.2",'i19:chanter',-5),('nora_i',"i20:Et#2-0.7",'j01:arrete+0.05','i19:chanter',-3),('nora_ipad','i19:chanter','j01:arrete+0.25',0,0),('nora_d','j04:puis','j06.end+1.4',0,-5),('Reawakening','j05-0.2','j06.end+1.6',60,-1),
('nora_k','k02.end+0.1','k03-0.05',0,0),('nora_k','k03-0.6','k05-0.3','k02.end+0.1',-6),('Memory Lane','k05+0.2','k09-0.5',20,-1),('Healing','k09-0.5','k13:Un-0.2',300,0),('nora_k','k14-0.8','l03.end+0.1',0,-6),('nora_k','l03.end-0.5','l03.end+1.9','k14-0.8',2),('Wholesome','l04.end+1.0','l04.end+5.5',0,-4)]
AM=[('birds','b01-0.2','b09-0.3',-30),('chatter','a09-0.2','a11.end',-34),('chatter','b11-0.3','b14.end',-34),('crowd','c06-0.2','c14-0.2',-36),('cricket','d05-0.3','d08.end+0.3',-34),('cricket','i10-0.5','k01-0.6',-32),('wind','i10-0.5','j06.end+0.8',-36),('waves','k14-0.4','l04.end+5',-34),('chatter','k05','k09',-38),('crowd','k02-0.4','k02.end',-32)]
f=lambda o,i=.8,u=1.6:dict(zip(('name','from','to','offset','gain','in','out'),(*o,i,u)))
Q=[f(m) for m in M]
import sys; sys.path.insert(0,'anim')
from stage import when
for q in Q:
    if isinstance(q['offset'],str): q['offset']=round(when(q['from'])-when(q['offset']),3); q['in']=.5
    if q['name'][:6] in('nora_i','nora_k') and q['to'] in('i20-0.1',"i20:Et#2-0.2",'k03-0.05','l03.end+0.1'): q['out']=.5
    if q['from']=='i19:chanter': q['in']=.02
    if 'j01' in q['to']: q['out']=.12
    if q['name']=='nora_k' and q['from'][0]=='k' and 'k02' in q['from']: q['in']=.02
    if q['name']=='nora_d' and q['from'][:3]=='d05': q.update({'in':.3,'out':.25})
json.dump(dict(music=Q,ambience=[dict(zip(('name','from','to','gain'),a)) for a in AM],duck=-8,bed=-3),open('notes/cues.json','w'),indent=0,ensure_ascii=False)
def cv(m):
    b=subprocess.run(['ffmpeg','-v','error','-i',f'music/{m}.mp3','-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout; x=np.frombuffer(b,'f4'); r=20*np.log10(np.sqrt((x**2).mean())); subprocess.run(['ffmpeg','-v','error','-y','-i',f'music/{m}.mp3','-af',f'volume={-21-r:.1f}dB,alimiter=limit=0.9:level=disabled','-ar','48000',f'music/{m}.wav'],check=True)
import os
T=sorted({m[0] for m in M if not m[0].startswith('nora')}); T=[m for m in T if not os.path.exists(f'music/{m}.wav')]
with ThreadPoolExecutor(3) as e: list(e.map(cv,T))
print(len(T),'converted')
