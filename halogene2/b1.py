from tn import *
import sys
# b1.py "[('nom',dx,dz),...]" ; @salle ; prépare l'état avec ET
def prises(L,w=1600,h=900,etat="{q:2,at:1,arc:1,egide:1,lum:1}",apres="",n=40,mode=''):
  with sync_playwright() as p:
    b,g=ouvre(p,w,h);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate(f"Object.assign(__n.J.S,{etat})");g.click('#go');g.evaluate("__n.J.quetes.tick=()=>{};__n.E.qual=1;__n.J.meutes.length=0;"+apres)
    for i,(x,dx,dz) in enumerate(L):
        if x.startswith('@'):g.evaluate("async([x,dx,dz])=>{const N=__n,s=N.E.SA[x];N.J.retour={x:0,z:0};N.E.ici=x;N.J.ens=[];N.J.va(s.x+dx,s.z+dz,0);N.J.p.y=0}",[x[1:],dx,dz]);g.evaluate(GO,[None,0,0,n,[]])
        else:pt=g.evaluate("k=>__n.J.pts[k]",x) if x else [0,0];g.evaluate(GO,[pt[0]+dx,pt[1]+dz,2.4,n,[]])
        g.screenshot(path=f'/tmp/n{i+1}.png')
    print(g.evaluate("[__n.E.Z,__n.E.VW,__n.E.nbHerbe,__n.J.nAtt]"));b.close()
if __name__=='__main__':
  L=eval(sys.argv[1]);prises(L);grille(len(L),2,1600,900)
