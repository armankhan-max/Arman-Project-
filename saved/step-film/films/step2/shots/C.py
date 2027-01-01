import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _new import *
from A import V,at

carry('C',V,post=dict(C03b=lambda s:dropf(s,'f')))
