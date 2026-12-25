import sys;sys.path.insert(0,'/home/claude/tools')
import isobake
from isobake import *
O='/home/claude/iso/bake2/';os.makedirs(O,exist_ok=True)
R={'r1':(0,8,0,5),'r2':(0,8,5,8),'r3':(8,16,3,8),'r4':(7,16,0,3)}
q=.70710678
def have(i,j):return 7<=i<15 and 1<=j<6
E=open('/home/claude/tools/isodata2.js').read()
for name in sys.argv[1:]:
    i0,i1,j0,j1=R[name];a=((i0+i1)/2-11)*128;b=(3.5-(j0+j1)/2)*256;x=-20+(a+b)*q;z=-30+(a-b)*q
    s=open('/home/claude/tools/isosetup.js').read()
    for u,v in(('g.S.x=ISO.cx;g.S.z=ISO.cz',f'g.S.x={x:.1f};g.S.z={z:.1f}'),('g.city.update(ISO.cx,ISO.cz,4)',f'g.city.update({x:.1f},{z:.1f},4)'),('lampMap.update(g.city.tiles,ISO.cx,ISO.cz',f'lampMap.update(g.city.tiles,{x:.1f},{z:.1f}')):
        assert u in s,u;s=s.replace(u,v)
    isobake.SETUP=s
    with sync_playwright() as p:
        t=time.time();br,g=page(p);g.set_default_timeout(400000);print(name,'pret',round(time.time()-t),flush=True)
        d=g.evaluate(E,[i0,i1,j0,j1]);save(d['img'],O+f'grid_{name}.png');json.dump(d['json'],open(O+f'data_{name}.json','w'),separators=(',',':'));print('data',flush=True)
        for m in(3,0,2,1):
            g.evaluate(f'()=>light({1 if m==1 else 0})')
            for j in range(j0,j1):
                for i in range(i0,i1):
                    f=O+f'c{m}_{i}_{j}.png'
                    if have(i,j) or os.path.exists(f):continue
                    save(g.evaluate(f'()=>chunk({i-7},{j-1},8,5,{m})'),f)
            print(name,'couche',m,round(time.time()-t),flush=True)
        br.close()
print('fini',flush=True)
