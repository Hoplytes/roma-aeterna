import sys,time,torch,numpy as np;sys.path.insert(0,'/home/claude/voix2');torch.set_num_threads(2)
from concurrent.futures import ThreadPoolExecutor
from dit import ref;from leger import charge_leger;from groupe import *
import leger
m=charge_leger();m.prepare_conditionals(ref('10177'),exaggeration=.55);c=m.conds;g=c.gen;n=110;g['prompt_token']=g['prompt_token'][:,-n:];g['prompt_feat']=g['prompt_feat'][:,-2*n:];g['prompt_token_len']=torch.tensor([n])
f0=m.s3gen.flow.decoder.forward;m.s3gen.flow.decoder.forward=lambda *a,**k:f0(*a,**{**k,'n_timesteps':8})
R=[torch.randint(0,6000,(150,)) for _ in range(4)]
son(m,R[0],c);t=time.time();[son(m,r,c) for r in R];print('2 fils, un a la fois',round(time.time()-t,1),flush=True)
def f(r):torch.set_num_threads(1);return son(m,r,c)
with ThreadPoolExecutor(2) as ex:t=time.time();list(ex.map(f,R));print('2 a la fois',round(time.time()-t,1),flush=True)
est=m.s3gen.flow.decoder.estimator;v=[k for k in est.__dict__ if k=='forward'];
if v:del est.__dict__['forward']
with ThreadPoolExecutor(2) as ex:t=time.time();list(ex.map(f,R));print('2 a la fois f32',round(time.time()-t,1),flush=True)
