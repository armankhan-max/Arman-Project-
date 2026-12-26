import skia as sk,rig,sys,os
W,H=2000,1500;s=sk.Surface(W,H);c=s.getCanvas();c.clear(0xffcfc6dd);rig.use(c)
def at(x,y,z,f,*a,**k):c.save();c.translate(x,y);c.scale(z*f,z);rig.draw(*a,**k);c.restore()
row=[('noah','idle','happy'),('june','hold1','sly'),('mum','talk','worried'),('nan','think','soft'),('thomas','wave','laugh'),('bruno','shock','wow'),('voss','hold1','sly'),('nurse','heart','sad'),('doctor','cover','sad'),('driver','hip','dry')]
for i,(w,p,m) in enumerate(row):at(100+i*200,430,2.15,1 if i%2==0 else -1,w,p,m,hold={'june':'note','voss':'case'}.get(w),t=1+i,talk=.7 if p=='talk' else 0)
row=[('oldman','walk','normal'),('oldnoah','sit','tear'),('oldmila','hold','soft'),('shopper','explain','laugh'),('dad2','point','angry'),('fishman','cross','angry'),('noah','reach','worried'),('noah','walk','normal'),('nan','sit','tear'),('noah','idle','normal')]
for i,(w,p,m) in enumerate(row):at(100+i*200,880,2.15,1,w,p,m,t=2.2+i,legs='sit' if p=='sit' else('walk' if p=='walk' else ('kneel' if i==6 else 'stand')),view='b' if i==9 else 'q',hold='tray' if w=='oldmila' else None,coat=(w=='nan'))
row=[('mila','sit','normal'),('mila','stand','serious'),('mila','foot','normal'),('mila','sleep','sleep'),('gbaby','point','happy'),('b1','talk','happy'),('b2','standpoint','dry'),('b3','sit','cry'),('b4','sock','angry'),('mila','bounce','laugh')]
for i,(w,p,m) in enumerate(row):at(100+i*200,1330,3.6,1,w,p,m,t=1.3+i,talk=.8 if i in(1,5) else 0,hold='sock' if p=='sock' else None,hat='wires' if i==6 else None,turn=0 if i in(2,3) else .35)
s.makeImageSnapshot().save(sys.argv[1])
