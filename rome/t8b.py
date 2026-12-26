from tn import *
with sync_playwright() as p:
    b,g=ouvre(p,1280,720);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7,fin:0,g:'heroine',dr:5000});for(const k in __n.J.S.armes||{})__n.J.S.armes[k]=1");g.click('#go')
    D=g.evaluate("__n.J.portes.map(d=>[d.r,d.n,+d.x.toFixed(1),+d.z.toFixed(1)])");print(D)
    N=[d for d in D if d[0] in('banque','pantheon','hypogee','taverne','insula','metro','cachots','cinema','gare')]
    for i,d in enumerate(N):
        g.evaluate(GO,[d[2],d[3],2.4,10,[]]);print(d[0],g.evaluate("(()=>{const c=__n.J.cherche?.();return [document.getElementById('act')?.textContent,document.querySelector('#agir,#action,#inv')?.textContent]})()"));g.screenshot(path=f'/tmp/n{i+1}.png')
    grille(9,3);Image.open('/tmp/n.png').resize((1920,1080)).save('/tmp/n.png')
    b.close()
