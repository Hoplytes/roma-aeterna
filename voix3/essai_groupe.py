import sys,time,torch,soundfile as sf;sys.path.insert(0,'/home/claude/voix2');torch.set_num_threads(2)
from dit import ref;from leger import charge_leger;from groupe import *
m=charge_leger();C={}
for v,x in(('10177',.55),('4193',.75)):m.prepare_conditionals(ref(v),exaggeration=x);C[v]=m.conds
T=["Le préfet veut l'éteindre. Économies d'énergie. Il envoie ses prétoriens avec des extincteurs et des formulaires.","Cette flamme brûle depuis la fondation de Rome. Vingt-sept siècles. J'ai fait le calcul du gaz, je n'en dors plus.","Une chouette qui parle. J'ai pris un coup de trop, ou c'est normal ?","Garde ton bouclier levé. Les loups de bronze de la voirie mordent les passants, en ce moment."]
for B in(4,8):
    it=[(T[i%4],'fr',C['10177' if i%4<2 else '4193'],.45,.8) for i in range(B)];t0=time.time();R=jetons(m,it,1);t1=time.time();print('lot',B,[len(r) for r in R],'jetons en',round(t1-t0,1),'soit par pas',round((t1-t0)/max(map(len,R)),3),flush=True)
    if B==4:
        for i,r in enumerate(R):t2=time.time();w=son(m,r,it[i][2]);sf.write(f'/tmp/g{i}.wav',w,24000);print('son',round(len(w)/24000,1),'s en',round(time.time()-t2,1),flush=True)
