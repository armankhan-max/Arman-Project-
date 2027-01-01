import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import V,at

def phone_(s): W0=s.T; n=W0('b06:Two')-.05; phonenum(s,lambda t:237,'oak_lkm'); s.sfx(n,'beep',-2); s.sfx(W0('b06:left')-.1,'dong_low',-2)
carry('B',V,over=dict(B06b=phone_),post=dict(B02b=lambda s:s.plate('oak_lkm',blur=10)))
