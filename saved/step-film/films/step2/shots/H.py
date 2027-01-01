import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import V,at

def nice(s):   # the smile that is not one
    z=zc(s,'gym_bl',yaw=-8,emo='grin',look=(-.3,0),z0=1.16,z1=1.34,cy=.48); D=s.dur; k=s.T('h06:friend')-.1; z.do(-1,dur=.01,smile=.9); z.do(k,dur=.5,smile=-.2,emo='worried',look=(-.3,-.7)); mq(z); s.sfx(k,'gulp',-3)
carry('H',V,over=dict(H06=nice),post=dict(H05c=lambda s:dropf(s,'f')))
