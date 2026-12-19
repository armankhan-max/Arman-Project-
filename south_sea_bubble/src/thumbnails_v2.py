import sys, numpy as np, cv2, skia
WK="/tmp/claude-0/s/318970908325/scratchpad/work"
W,H=1280,720
def font(sz, wght=800):
    tf=skia.Typeface.MakeFromFile(f'{WK}/fonts/Cinzel.ttf')
    coord=[skia.FontArguments.VariationPosition.Coordinate(0x77676874, float(wght))]
    pos=skia.FontArguments.VariationPosition(skia.FontArguments.VariationPosition.Coordinates(coord))
    a=skia.FontArguments(); a.setVariationDesignPosition(pos)
    f=skia.Font(tf.makeClone(a), sz); f.setEdging(skia.Font.Edging.kAntiAlias); return f
def bg(path, fx=.5, fy=.5, zoom=1.0, sat=1.35, con=1.15, bright=1.0):
    im=cv2.imread(path)
    h,w=im.shape[:2]; s=max(W/w,H/h)*zoom
    im=cv2.resize(im,(int(w*s)+1,int(h*s)+1),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LANCZOS4)
    x=int((im.shape[1]-W)*fx); y=int((im.shape[0]-H)*fy); im=im[y:y+H,x:x+W]
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32); hsv[...,1]=np.clip(hsv[...,1]*sat,0,255)
    im=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)
    im=np.clip((im-128)*con+128,0,255)*bright
    if hsv[...,1].mean()<40: im=np.clip(im*np.array([0.62,0.86,1.12])[None,None,:]+np.array([0,6,18]),0,255)
    bl=cv2.GaussianBlur(im,(0,0),1.6); im=np.clip(im*1.7-bl*0.7,0,255)
    # bottom darkening so text pops
    g=np.linspace(0,1,H)[:,None,None]; dark=1-0.55*np.clip((g-0.55)/0.45,0,1)**1.3
    im=im*dark
    return cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2RGB)
def line(c,s,y,f,fill,maxw=1200):
    while f.measureText(s)>maxw: f.setSize(f.getSize()-2)
    x=(W-f.measureText(s))/2
    glow=skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,235)); glow.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14))
    c.drawString(s,x,y+4,f,glow)
    st=skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0),Style=skia.Paint.kStroke_Style,StrokeWidth=f.getSize()*0.11,StrokeJoin=skia.Paint.kRound_Join)
    c.drawString(s,x,y,f,st)
    c.drawString(s,x,y,f,skia.Paint(AntiAlias=True,Color=fill))
def badge(c,txt,x=44,y=44):
    f=font(54,800); tw=f.measureText(txt); pad=26
    r=skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,tw+pad*2,92),14,14)
    sh=skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,170)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,10))
    c.save(); c.translate(0,6); c.drawRRect(r,sh); c.restore()
    c.drawRRect(r,skia.Paint(AntiAlias=True,Color=skia.Color(212,22,22)))
    c.drawRRect(r,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=4,Color=skia.Color(255,255,255)))
    c.drawString(txt,x+pad,y+66,f,skia.Paint(AntiAlias=True,Color=skia.Color(255,255,255)))
def make(img, top, bottom, out, tag=None, **kw):
    a=bg(img,sat=1.5,con=1.28,**kw).astype(np.float32)
    yy,xx=np.mgrid[0:H,0:W]; d=np.sqrt(((xx-W/2)/(W/2))**2+((yy-H*0.42)/(H*0.7))**2)
    a=np.clip(a*(1-0.5*np.clip(d-0.55,0,1)**1.4)[...,None]*1.08,0,255).astype(np.uint8)
    rgba=np.ascontiguousarray(np.dstack([a,np.full((H,W),255,np.uint8)]))
    surf=skia.Surface(rgba,colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType)
    with surf as c:
        line(c,top,585,font(84,800),skia.Color(255,255,255),maxw=1180)
        line(c,bottom,696,font(124,900),skia.Color(255,236,0),maxw=1210)
        if tag: badge(c,tag)
    cv2.imwrite(out,cv2.cvtColor(rgba[...,:3],cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,95])
A='/tmp/claude-0/s/318970908325/scratchpad/work2/assets/img/'; B='/tmp/claude-0/s/318970908325/scratchpad/work/assets/img/'
O='/home/user/Arman-Project-/'
make(A+'l_ssb.jpg','THE BUBBLE THAT','BROKE BRITAIN',O+'south_sea_bubble/thumbnail_v2_1.jpg',tag='£1,000 TO £190',fx=.5,fy=.45,zoom=1.05)
make(A+'l_jonathans.jpg','NEWTON LOST A FORTUNE','SOUTH SEA BUBBLE',O+'south_sea_bubble/thumbnail_v2_2.jpg',tag='1720',fx=.5,fy=.5,zoom=1.08)
make(B+'ldn_bank.jpg','ONE MAN DESTROYED','BARINGS BANK',O+'barings_bank/thumbnail_v2_1.jpg',tag='233 YEARS. 1 MAN.',fx=.5,fy=.35,zoom=1.05)
make(B+'ldn_tower2.jpg','SOLD FOR JUST £1','BARINGS BANK',O+'barings_bank/thumbnail_v2_2.jpg',tag='£827M LOST',fx=.5,fy=.5,zoom=1.12)
