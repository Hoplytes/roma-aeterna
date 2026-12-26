from tn import *
with sync_playwright() as p:
    b,g=ouvre(p,1280,720);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7,fin:0,g:'heroine',dr:300,herm:['colisee','termini']});for(let i=0;i<60;i++){__n.frame(performance.now(),.033);__n.J.dial?.suite()}");g.click('#go')
    print(g.evaluate("""async()=>{const N=__n,J=N.J,E=N.E,s=E.SA.metro;J.bloque=0;J.retour={x:-90,z:-121};E.ici='metro';J.va(s.x-7.6,s.z-1.4,0);J.p.y=0;for(let i=0;i<160;i++){if(!N.frame(performance.now(),.001))break;await new Promise(t=>setTimeout(t,25))}for(let i=0;i<30;i++)N.frame(performance.now(),.033);const c=N.cherche();c.f();return [c.l,document.getElementById('mini').style.visibility,J.HERMES.map(h=>h.k)]}"""));g.wait_for_timeout(300)
    r=g.evaluate("(()=>{const r=document.getElementById('mapc').getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()");print(r)
    # survol d'une porte puis clic sur la station du Colisée : on balaie pour les trouver
    g.evaluate("window.__c=[]");
    pos=g.evaluate("""()=>{const mc=document.getElementById('mapc'),r=mc.getBoundingClientRect(),d=mc.getContext('2d').getImageData(0,0,mc.width,mc.height).data,W=mc.width;const f=(R,G,B)=>{for(let y=2;y<mc.height;y++)for(let x=2;x<W;x++){const i=(y*W+x)*4;if(d[i]==R&&d[i+1]==G&&d[i+2]==B&&d[i+12]==R&&d[i+13]==G&&d[i+14]==B)return[r.left+x+2,r.top+y+3]}};return [f(255,240,160),f(255,176,64)]}""");print(pos)
    g.mouse.move(*pos[0]);print(g.inner_text('#mh'));g.screenshot(path='/tmp/n1.png');g.mouse.click(*pos[1]);g.wait_for_timeout(900)
    print(g.evaluate("""async()=>{const N=__n,p=N.J.p;for(let i=0;i<200;i++){if(!N.frame(performance.now(),.001))break;await new Promise(t=>setTimeout(t,25))}for(let i=0;i<30;i++)N.frame(performance.now(),.033);return [N.E.ici,p.x,p.z,N.J.bloque,document.getElementById('mini').style.visibility]}"""));g.screenshot(path='/tmp/n2.png');b.close()
grille(2,2);Image.open('/tmp/n.png').resize((1800,506)).save('/tmp/n.png')
