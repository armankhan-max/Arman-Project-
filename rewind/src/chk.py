import shots2,show,traceback
S=show.SH;print(len(S),show.TOTAL)
for i,(a,b) in enumerate(zip(S,S[1:])):
    if b['t']-a['t']<.35 or b['t']-a['t']>9:print(i,round(a['t'],2),round(b['t']-a['t'],2),a['set'],show.IDS[max(0,show.bisect.bisect_right(show.ST,a['t'])-1)])
n=0
for i in range(0,int(show.TOTAL*2)):
    try:show.at(i/2)
    except Exception as x:
        n+=1
        if n<6:print(i/2,repr(x),traceback.format_exc()[-260:])
print('err',n)
