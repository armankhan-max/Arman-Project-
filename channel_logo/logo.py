import skia, math, numpy as np, cv2
WK='/tmp/claude-0/s/318970908325/scratchpad/work2'
S=1024
def font(name,sz,wght=None):
    tf=skia.Typeface.MakeFromFile(f'{WK}/fonts/{name}')
    if wght:
        coord=[skia.FontArguments.VariationPosition.Coordinate(0x77676874,float(wght))]
        pos=skia.FontArguments.VariationPosition(skia.FontArguments.VariationPosition.Coordinates(coord))
        a=skia.FontArguments(); a.setVariationDesignPosition(pos); tf=tf.makeClone(a)
    f=skia.Font(tf,sz); f.setEdging(skia.Font.Edging.kAntiAlias); return f
GOLD=skia.Color(222,178,82); GOLD2=skia.Color(247,222,150); GOLD3=skia.Color(150,106,36)
def make(out, circle=False):
    surf=skia.Surface(S,S); c=surf.getCanvas()
    # background radial
    p=skia.Paint(AntiAlias=True)
    p.setShader(skia.GradientShader.MakeRadial((S/2,S*0.42),S*0.75,[skia.Color(52,38,26),skia.Color(24,17,12),skia.Color(8,6,5)],[0,0.55,1]))
    c.drawRect(skia.Rect.MakeWH(S,S),p)
    def ring(r,w,col):
        c.drawCircle(S/2,S/2,r,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,Color=col))
    gp=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=14)
    gp.setShader(skia.GradientShader.MakeLinear([(0,0),(S,S)],[GOLD2,GOLD,GOLD3,GOLD2],[0,0.35,0.7,1]))
    c.drawCircle(S/2,S/2,452,gp)
    ring(425,3,GOLD)
    ring(300,2,skia.Color(222,178,82,120))
    # laurel-ish ticks between rings
    for k in range(72):
        a=k*math.pi*2/72; r1,r2=436,446
        c.drawLine(S/2+r1*math.cos(a),S/2+r1*math.sin(a),S/2+r2*math.cos(a),S/2+r2*math.sin(a),skia.Paint(AntiAlias=True,StrokeWidth=2,Color=skia.Color(222,178,82,150)))
    def centered(txt,f,y,paint,sp=0):
        ws=[f.measureText(ch) for ch in txt]; tw=sum(ws)+sp*(len(txt)-1); x=S/2-tw/2
        for ch,w in zip(txt,ws):
            c.drawString(ch,x,y,f,paint); x+=w+sp
    # monogram
    fm=font('Cinzel.ttf',330,800)
    sh=skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,200)); sh.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14))
    centered('AB',fm,S/2+95+8,sh,6)
    tp=skia.Paint(AntiAlias=True); tp.setShader(skia.GradientShader.MakeLinear([(0,S/2-170),(0,S/2+100)],[GOLD2,GOLD,GOLD3],[0,0.5,1]))
    centered('AB',fm,S/2+95,tp,6)
    # rule + name
    c.drawLine(S/2-200,S/2+150,S/2+200,S/2+150,skia.Paint(AntiAlias=True,StrokeWidth=3,Color=GOLD))
    c.drawCircle(S/2,S/2+150,7,skia.Paint(AntiAlias=True,Color=GOLD2))
    fn=font('Cinzel.ttf',58,700)
    centered('ARTHUR BANCROFT',fn,S/2+245,skia.Paint(AntiAlias=True,Color=GOLD2),5)
    fs=font('EBGaramondItalic.ttf',36,500)
    centered('Rise · Fall · Ruin',fs,S/2-215+8,skia.Paint(AntiAlias=True,Color=skia.Color(237,227,207,210)),4)
    img=surf.makeImageSnapshot().toarray()
    if circle:
        m=np.zeros((S,S),np.uint8); cv2.circle(m,(S//2,S//2),S//2-4,255,-1,cv2.LINE_AA); img[...,3]=m
    cv2.imwrite(out,img)
O='/home/user/Arman-Project-/channel_logo/'
make(O+'arthur_bancroft_logo.png'); make(O+'arthur_bancroft_logo_round.png',True)
