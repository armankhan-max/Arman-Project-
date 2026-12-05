import sys; sys.path.insert(0,'/tmp/claude-0/s/564541579254/scratchpad/code')
import render as R
from PIL import Image, ImageDraw
b=R.bg('red')
for nm,x,rot,sc in [('dew',420,-6,1.0),('radithor',1500,6,1.0),('loko',960,0,1.12)]:
    c=R.photo_card(nm,520,600,0,1,kb=False)
    R.paste(b,c,x,640,rot=rot,scale=sc)
R.paste(b,R.text_img('poisoned.','anton',260,R.WHITE,stroke=4),960,190)
for txt,x,y,r in [('banned',250,330,8),('toxic?',1700,330,-8),('radioactive',1650,980,6),('lethal',260,980,-6)]:
    R.paste(b,R.stamp_img(txt.upper(),R.RED,70),x,y,rot=r,alpha=0.85)
d=ImageDraw.Draw(b); d.line((1210,330,1090,430),fill=R.RED,width=16); d.polygon([(1070,455),(1080,400),(1120,440)],fill=R.RED)
Image.fromarray(R.post(b,3,grain=6)).save(sys.argv[1],quality=92)
