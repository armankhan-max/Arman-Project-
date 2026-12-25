"""The cast: colours, clothes and skeleton proportions."""
IV='fdf3ea'
SPEC={
'frank':dict(skin='f3cfb4',hair='slick',hc='8d8794',top='plaid',tc='a33a3a',under='f2ead8',leg='4a4a58',shoe='3a2a2a',belly=8,stache='8d8794',h=1.03),
'linda':dict(skin='e9b98e',hair='curly',hc='4a2c26',top='dress',tc='e08a3a',under='e08a3a',leg='e9b98e',shoe='7a3a5a',fem=1,ear='ffd35a',belly=9,h=.95),
'dogman':dict(skin='f6dcc4',hair='fedora',hc='6a6470',cap='7a5a3a',top='cardigan',tc='5a6a8a',under='f2ead8',leg='5a5048',shoe='3a2a2a',stache='6a6470',glasses='rd',h=.97),
'master':dict(skin='d9b08c',hair='beanie',hc='bdb8c4',cap='3f5f7a',top='cardigan',tc='7a4a5a',under='f2ead8',leg='4a4a58',shoe='3a2a2a',beard2='d8d4de',h=.96),
'you':dict(skin=IV,hair='quiff',hc='6b3a26',top='puffer',tc='d8322f',under='f7f4f2',leg='34406b',shoe='f4f1ee',beard=.27),
'you_n':dict(skin=IV,hair='quiff',hc='6b3a26',top='blazer',tc='b3273a',under='f7f4f2',leg='2b3050',shoe='4a2c26',beard=.27),
'you_s':dict(skin=IV,hair='quiff',hc='5a2f22',top='shirt',tc='f3f0f2',under='f7f4f2',leg='2b3050',shoe='4a2c26',beard=.27,wet=1),
'mia':dict(skin='fdefe4',hair='long',hc='b4472c',top='coat',tc='eaa52e',under='f6efe6',leg='3a2c52',shoe='6b3527',fem=1,scarf='1f8f8c',ear='ffd35a'),
'mia_n':dict(skin='fdefe4',hair='long',hc='b4472c',top='dress',tc='1c8583',under='f6efe6',leg='f3dfd4',shoe='b8324a',fem=1,ear='ffd35a'),
'boss':dict(skin='fbe9db',hair='tufts',hc='a9a3b0',top='suit',tc='4b4f78',under='f5f2ee',tie='c43a34',leg='3a3d60',shoe='2b2232',belly=9,glasses='sq',stache='8f8996',h=.97),
'kevin':dict(skin='f3d9c0',hair='side',hc='3a2a30',top='vest',tc='4f9a57',sl='dfeaf5',under='dfeaf5',tie='e0862f',leg='8a7358',shoe='5a3a2a',glasses='rd',h=.98,thin=1),
'sal':dict(skin='edc9a4',hair='cap',hc='4a3a44',cap='8a5a3a',top='plaid',tc='3f7f8a',under='f2ead8',leg='4a4a58',shoe='3a2a2a',belly=10,stache='4a3a44',h=.95),
'old':dict(skin='f8e6da',hair='white',hc='eeeaf2',top='cardigan',tc='6a7f4f',under='efe2c6',leg='6a5648',shoe='4a332a',beard2='eeeaf2',glasses='rd',h=.95),
'waiter':dict(skin='f6dcc4',hair='slick',hc='241c30',top='vest',tc='2d2740',sl='f7f4f2',under='f7f4f2',bow='241c30',leg='2d2740',shoe='1d1828',thinst='241c30',thin=1,h=1.02),
'harold':dict(skin='e7bd95',hair='side',hc='7a5a3a',top='suit',tc='7a6a50',under='f2ead8',tie='2f7f6a',leg='6a5a45',shoe='3a2a22',belly=4,stache='7a5a3a'),
'wife':dict(skin='fbe6d8',hair='bun',hc='e0b04a',top='dress',tc='d94f86',under='d94f86',leg='fbe6d8',shoe='d94f86',fem=1,ear='ffffff',h=.96),
'player':dict(skin='9a623e',hair='fade',hc='241a22',top='jersey',tc='7a3fc0',sl='9a623e',under='f4b52c',leg='7a3fc0',shoe='f4f1ee',band='f4b52c',h=1.04,short=1),
'hustler':dict(skin='efcfae',hair='fedora',hc='33263a',cap='3f3a5a',top='blazer',tc='6b5a86',under='e8c34a',leg='3f3a5a',shoe='2b2232',thinst='33263a',thin=1),
'lady':dict(skin='f8dccb',hair='bun',hc='8f8aa0',top='coat',tc='a03f6a',under='f6efe6',leg='4a3a5a',shoe='3a2a3a',fem=1,glasses='sq',scarf='e8c34a',h=.9),
'x1':dict(skin='b97c52',hair='curly',hc='2e2028',top='hoodie',tc='3f8f6a',under='f2ead8',leg='44506e',shoe='f2f2f2',fem=1,h=.94),
'x2':dict(skin='f6dcc4',hair='slick',hc='c48a3a',top='suit',tc='5a6a8a',under='f5f2ee',tie='7a3a5a',leg='4a5674',shoe='2b2232'),
'x3':dict(skin='8a5636',hair='fade',hc='241a22',top='hoodie',tc='e08a3a',under='f2ead8',leg='3a3f58',shoe='f2f2f2',beard=.5),
'x4':dict(skin='fbe6d8',hair='long',hc='2f2636',top='coat',tc='5a78b8',under='f6efe6',leg='332c44',shoe='332c44',fem=1,h=.95),
'x5':dict(skin='efcfae',hair='beanie',hc='7a4a2a',cap='c9473f',top='hoodie',tc='6a6f7f',under='f2ead8',leg='3f4a66',shoe='d9a441',beard=.6),
'x6':dict(skin='f8e6da',hair='bun',hc='7a3a2a',top='suit',tc='8a4a6a',under='f5f2ee',leg='6a3a54',shoe='3a2232',fem=1,h=.95),
'm1':dict(skin='d9a578',hair='sombrero',hc='241c26',cap='e8b43a',top='suit',tc='2c2438',under='f5f2ee',bow='c93a34',leg='2c2438',shoe='1c1626',stache='241c26'),
}
# ---- anatomy: cl = collarbone half width, rib / wa / hip = half widths of chest, waist, pelvis, mus = limb thickness, jaw 0 narrow..1 square, hw = skull width
_A={
'you':dict(cl=21,rib=17.4,wa=14.6,mus=1.0,jaw=.5,iris='6f9a55'),'mia':dict(cl=16,rib=13.2,wa=10.4,hip=15.4,jaw=.12,hw=.95,iris='3fae93',freck=1,lip='c9505a'),
'frank':dict(cl=26,rib=22,wa=20,mus=1.22,jaw=1.,hw=1.04,nk=15,nose=1.35,age=1),'victor':dict(cl=27,rib=21,wa=15.6,mus=1.12,jaw=.86,hw=.98,nk=13.5,nose=1.15,slope=.6,iris='5f8fb8'),
'rico':dict(cl=16.6,rib=13.6,wa=12,mus=.84,jaw=.1,hw=.92,nk=9.6,slope=4.5,nose=1.3,iris='6a4a2a'),'kevin':dict(cl=16,rib=14,wa=13,mus=.82,jaw=.2,hw=.96,nk=9,slope=5,iris='4a5a8a'),
'boss':dict(cl=19,rib=18.5,wa=17,mus=.95,jaw=.75,hw=1.06,nk=14,age=1,nose=1.35),'old':dict(cl=17.6,rib=15.4,wa=15,mus=.86,jaw=.4,nk=10,slope=5,age=2,nose=1.3,iris='5f8fb8'),
'linda':dict(cl=16.4,rib=16,wa=14,hip=18,mus=1.12,jaw=.5,hw=1.02,lip='b83a4a'),'dogman':dict(cl=18,rib=16,wa=16,mus=.9,jaw=.55,age=1,nose=1.3),'master':dict(cl=18,rib=16,wa=15,mus=.9,jaw=.5,age=2,nose=1.25),
'harold':dict(cl=19,rib=17,wa=16,jaw=.7,nose=1.2),'wife':dict(cl=15.4,rib=12.8,wa=10,hip=14.6,jaw=.2,hw=.95,lip='e0405a'),'player':dict(cl=25.5,rib=19,wa=14,mus=1.16,jaw=.6,nk=13.5,nose=1.25),'lady':dict(cl=15,rib=14.4,wa=13.6,hip=16,jaw=.4,age=2,lip='a8324a'),
'waiter':dict(cl=18.4,rib=15,wa=12.6,mus=.88,jaw=.35,nk=10,nose=1.1),'sal':dict(cl=21,rib=19,wa=18,mus=1.1,jaw=.8,age=1,nose=1.3),
'x1':dict(cl=15.6,rib=13.4,wa=11.4,jaw=.25,lip='a8424a'),'x2':dict(cl=22.6,rib=18,wa=15,jaw=.65),'x3':dict(cl=24,rib=19,wa=15.6,mus=1.12,jaw=.7,nk=13.4,nose=1.2),'x4':dict(cl=14.8,rib=12.8,wa=10.4,jaw=.15,lip='b8505a'),'x5':dict(cl=18,rib=15.4,wa=14,mus=.9,jaw=.3),'x6':dict(cl=17,rib=14,wa=11.4,jaw=.35,lip='b83a4a'),'m1':dict(cl=21,rib=18,wa=17,jaw=.7,nose=1.2)}
SPEC['victor']=dict(skin='f1dccb',hair='sleek',hc='2a2834',top='trench',tc='34314a',under='1f1c2c',sl='34314a',leg='26233a',shoe='15121e',h=1.07,scar=1,gaunt=1,thin=1,goatee='3a3644')
SPEC['rico']=dict(SPEC['hustler'],goatee='33263a')
SPEC['dad']=dict(SPEC['frank'],top='pyjama',tc='7f9ec4',under='7f9ec4',leg='7f9ec4',shoe='b8573a')
SPEC['mia_l']=dict(SPEC['mia'],top='shirt',tc='e8a0a8',under='e8a0a8',scarf=None,leg='4a6a9a',shoe='f4f1ee',hair='wavy',rolled=1)
SPEC['you_l']=dict(SPEC['you'],top='hoodie',tc='5f8a6a',under='f7f4f2',beard=.42,rolled=1)
SPEC['rico_l']=dict(SPEC['rico'],top='vest',tc='f3efe8',sl='e8c34a',under='e8c34a',cap='c9473f')
SPEC['kevin_l']=dict(SPEC['kevin'],top='suit',tc='4f7a9a',tie='e0862f',leg='3f5a74')
_A['dad']=_A['frank'];_A['hustler']=_A['rico'];_A['victor_l']=_A['victor']
for k,v in SPEC.items():
    for b in(k,k.split('_')[0]):
        if b in _A:v.update({q:w for q,w in _A[b].items() if q not in v or q in('jaw','hw')});break
SPEC['baby']=dict(skin='fdf0e4',hair='bun',hc='b4472c',top='dress',tc='f4b52c',under='f4b52c',leg='fdf0e4',shoe='e0343f',fem=1,h=.47,hs=1.95,cl=13.5,rib=13,wa=13,hip=14,mus=1.25,jaw=.8,hw=1.02,iris='6f9a55',freck=1,sleeve=1,hnd=1.1)

# broad collarbones for almost everyone, a few narrow ones kept for contrast
for k,v in dict(you=26,you_n=26,you_s=26,you_l=26,mia=19.4,mia_n=19.4,mia_l=19.4,victor=29.5,frank=28,dad=28,kevin=20,kevin_l=21,rico=21,rico_l=21,hustler=21,boss=23.5,old=21,harold=23.4,wife=18.2,player=28,lady=17.8,waiter=22.5,sal=24,dogman=22,master=22,linda=19.6,x1=18.6,x2=25.6,x3=27,x4=18,x5=22,x6=20,m1=23).items():
    if k in SPEC:
        o=SPEC[k].get('cl',21);SPEC[k]['cl']=v;SPEC[k]['rib']=SPEC[k].get('rib',16)+(v-o)*.42;SPEC[k]['wa']=SPEC[k].get('wa',14)+(v-o)*.12;SPEC[k]['slope']=min(SPEC[k].get('slope',2.2),2.8)
SPEC['baby'].update(kid=1,h=.5,hs=2.0,mus=1.75,cl=16,rib=15.5,wa=16,hip=17)
