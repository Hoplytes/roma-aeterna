from tn import *
with sync_playwright() as p:
    b,g=ouvre(p,1280,720);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7,fin:0,g:'heroine',dr:5000});for(const k in __n.J.S.armes||{})__n.J.S.armes[k]=1");g.click('#go')
    D=g.evaluate("__n.J.portes.map(d=>[d.r,d.n,+d.x.toFixed(1),+d.z.toFixed(1)])");print(D)
    N=[d for d in D if d[0] in('banque','pantheon','hypogee','taverne','insula','metro','cachots','cinema','gare')]
    for i,d in enumerate(N):
        g.evaluate(GO,[d[2],d[3],2.4,10,[]]);print(d[0],g.evaluate("(()=>{const c=__n.J.cherche?.();return [document.getElementById('act')?.textContent,document.querySelector('#agir,#action,#inv')?.textContent]})()"));g.screenshot(path=f'/tmp/n{i+1}.png')
    grille(9,3);Image.open('/tmp/n.png').resize((1920,1080)).save('/tmp/n.png')
    # accessibilité : parcours en largeur depuis l'entrée
    print(g.evaluate("""()=>{const {J,E,bloque}=__n,out=[];for(const r of ['banque','pantheon','hypogee','taverne','insula','metro','cachots','cinema','gare']){const s=E.SA[r];E.ici=r;const P=.3,key=(a,b)=>a+','+b,vu=new Set(),q=[[0,Math.round((s.D/2-1.8)/P)]];vu.add(key(...q[0]));while(q.length){const[a,b]=q.shift();for(const[i,j]of[[1,0],[-1,0],[0,1],[0,-1]]){const k=key(a+i,b+j);if(vu.has(k))continue;if(Math.abs((a+i)*P)>s.W/2-.3||Math.abs((b+j)*P)>s.D/2-.3)continue;if(bloque(s.x+(a+i)*P,s.z+(b+j)*P,0))continue;vu.add(k);q.push([a+i,b+j])}}const pts=[...vu].map(k=>k.split(',').map(v=>v*P));const L=[...J.obj.filter(o=>o.x>1000&&Math.abs(o.x-s.x)<s.W/2+1&&o.act).map(o=>[typeof o.act==='function'?o.act(o)||'(caché)':o.act,o.x-s.x,o.z-s.z,o.ra||2.4]),...J.pnj.filter(n=>n.ici===r).map(n=>[n.n,n.x-s.x,n.z-s.z,3+(n.loin||0)])];out.push(r+' cases '+pts.length+' : '+L.map(([l,x,z,ra])=>{const d=Math.min(...pts.map(q=>Math.hypot(q[0]-x,q[1]-z)));return (d<ra-.2?'':'!!! ')+l+' '+d.toFixed(1)+'/'+ra}).join(' | '))}E.ici=null;return out.join('\\n')}"""))
    b.close()
