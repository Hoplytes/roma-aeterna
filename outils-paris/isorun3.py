import sys;sys.path.insert(0,'/home/claude/tools')
import isobake
from isobake import *
from soirtest import LUM
O='/home/claude/iso/bake5/';os.makedirs(O,exist_ok=True)
R={'r0':(7,15,1,6),'r1':(0,8,0,5),'r2':(0,8,5,8),'r3':(8,16,3,8),'r4':(7,16,0,3)};q=.70710678;BASE=open('/home/claude/tools/isosetup.js').read()
JOUR=[15,262,45,5.5,'#ffeed2',.58,'#9fbcff','#8a7a66',.22,2.2,0];SOIR=[19.6,259,16.5,8.5,'#ffa050',.78,'#8a86e6','#6a4c62',.24,2.35,.5]
for name in sys.argv[1:]:
    i0,i1,j0,j1=R[name];a=((i0+i1)/2-11)*128;b=(3.5-(j0+j1)/2)*256;x=-20+(a+b)*q;z=-30+(a-b)*q;s=BASE
    for u,v in(('g.S.x=ISO.cx;g.S.z=ISO.cz',f'window.LX={x:.1f};window.LZ={z:.1f};g.S.x=LX;g.S.z=LZ'),('g.city.update(ISO.cx,ISO.cz,4)','g.city.update(LX,LZ,4)'),('if(!g.city.pending&&','if(i>300&&!g.city.pending&&'),('lampMap.update(g.city.tiles,ISO.cx,ISO.cz','lampMap.update(g.city.tiles,LX,LZ')):
        assert u in s,u;s=s.replace(u,v)
    isobake.SETUP=s;todo=[(i,j) for j in range(j0,j1) for i in range(i0,i1) if name=='r0' or not(7<=i<15 and 1<=j<6)]
    with sync_playwright() as p:
        t=time.time();br,g=page(p);g.set_default_timeout(400000);print(name,'pret',round(time.time()-t),g.evaluate('__g.city.tiles.size'),flush=True)
        for tag,L,m in(('s',SOIR,0),('d',JOUR,0),('g',JOUR,2)):
            g.evaluate(LUM,L)
            for i,j in todo:
                f=O+f'{tag}_{i}_{j}.png'
                if not os.path.exists(f):save(g.evaluate(f'()=>chunk({i-7},{j-1},8,5,{m})'),f)
            print(name,tag,round(time.time()-t),flush=True)
        br.close()
print('fini',flush=True)
