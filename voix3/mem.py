import sys,os,resource,time,ctypes;sys.path.insert(0,'/home/claude/voix2');import torch;torch.set_num_threads(2)
def r(n):
    d=dict(l.split(':') for l in open('/proc/self/status') if ':' in l);print(n,'RSS',d['VmRSS'].strip(),'anon',d['RssAnon'].strip(),'pic',d['VmHWM'].strip(),flush=True)
r('debut')
from dit import ref;from leger import charge_leger;from groupe import *
r('imports');m=charge_leger();r('modele');ctypes.CDLL('libc.so.6').malloc_trim(0);r('trim');C=[]
for v in('10177','4193','12080'):m.prepare_conditionals(ref(v),exaggeration=.6);C.append(m.conds);r('voix '+v)
it=[("Allez-y. Annoncez-leur que le trône est vide.",'fr',C[i%3],.45,.8) for i in range(8)];R=jetons(m,it,1,mx=200);r('jetons');
for i in range(4):son(m,R[i],C[i%3]);r('son')
