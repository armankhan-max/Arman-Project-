import sys,json,os
from PIL import Image,ImageDraw
ids=[k for k in json.load(open('all.json'))] if isinstance(json.load(open('all.json')),dict) else [x['id'] for x in json.load(open('all.json'))]
a,b=int(sys.argv[1]),int(sys.argv[2]); d=sys.argv[3] if len(sys.argv)>3 else 'img'
ids=[i for i in ids[a:b] if os.path.exists(f'{d}/{i}.png')]
W,H=480,270;c=4;r=-(-len(ids)//c)
S=Image.new('RGB',(W*c,(H+16)*r))
D=ImageDraw.Draw(S)
for n,i in enumerate(ids):
  x,y=n%c*W,n//c*(H+16);S.paste(Image.open(f'{d}/{i}.png').convert('RGB').resize((W,H)),(x,y+16));D.text((x+4,y+2),i,fill='white')
S.save('sheet.jpg',quality=88)
