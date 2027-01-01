import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from stage import when as at
def V(T): return 0 if T<at('d06.end') else -1
def rd(s,a=.16): s.prop(lambda c,t:c.drawRect(SCREEN,fill('ff3b4e',a*max(0,math.sin(t*9)))),'screen')
def n0(s): cnum(s,'kitchen_floor',lambda t:0,1.0,1.18,red='ff3b4e',blink=lambda t:1 if (t*2.4)%1>.5 else 0); rd(s); [s.sfx(.05+i*.42,'beep_low',3) for i in range(4)]
carry('A',V,over=dict(A06=n0))
import _new as _N
famly=_N._shots(f'{W}/old/A.py')[0]['fn'].__globals__['famly']
