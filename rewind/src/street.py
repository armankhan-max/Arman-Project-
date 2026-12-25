"""the night street seen through the restaurant window -> build/street.png"""
from engine import *;import shots1
E=Engine();f=dict(set='nyc_n',cam=((8.0,.4,2.0),(-11.5,.4,3.0),50,0),time=3.,actors=[],sprites=[],cars=[],dof=.0,fx=dict(vig=0))
im=Image.fromarray(E.frame(f).copy());im.crop((0,1080-576-170,1920,1080-170)).save(W+'/build/street.png')
