import sys,time,torch,soundfile as sf,numpy as np;sys.path.insert(0,'/home/claude/voix2');torch.set_num_threads(2)
from dit import ref;from leger import charge_leger;from groupe import *
m=charge_leger();m.prepare_conditionals(ref('10177'),exaggeration=.55);c=m.conds
Tm={}
def chrono(o,n,a):
    f=getattr(o,a)
    def g(*x,**k):
        t=time.time();r=f(*x,**k);Tm[n]=Tm.get(n,0)+time.time()-t;return r
    setattr(o,a,g)
s=m.s3gen;chrono(s.flow.decoder.estimator,'estim','forward');chrono(s.flow,'flow','inference');chrono(s.mel2wav,'hifi','inference')
R=torch.randint(0,6000,(160,));print({k:getattr(v,'shape',v) for k,v in c.gen.items()})
for h in('autocast','f32'):
    Tm.clear();t=time.time()
    if h=='f32':
        import contextlib;
    son(m,R,c);print(h,round(time.time()-t,1),{k:round(v,1) for k,v in Tm.items()},flush=True)
with torch.autocast('cpu',dtype=torch.bfloat16):
    pass
