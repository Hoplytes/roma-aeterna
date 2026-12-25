import sys;sys.path.insert(0,'/home/claude/tools')
from isobake import *
O='/home/claude/iso/bake/'
with sync_playwright() as p:
    b,g=page(p);g.set_default_timeout(300000);print('pret',flush=True)
    for k,v in g.evaluate(open('/home/claude/tools/isosprites.js').read()).items(): save(v,O+f's_{k}.png')
    print('sprites',flush=True)
    d=g.evaluate(open('/home/claude/tools/isodata.js').read());save(d['img'],O+'grid.png');json.dump(d['json'],open(O+'data.json','w'),separators=(',',':'));print('data',flush=True)
    for m in (3,0,2,1):
        g.evaluate(f'()=>light({1 if m==1 else 0})')
        for j in range(5):
            for i in range(8):save(g.evaluate(f'()=>chunk({i},{j},8,5,{m})'),O+f'c{m}_{i}_{j}.png')
        print('couche',m,flush=True)
    b.close()
print('fini',flush=True)
