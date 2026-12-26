from tn import *
with sync_playwright() as p:
    b,g=ouvre(p,1280,720);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:4,fin:0,g:'heroine',dr:300,herm:[]})");g.click('#go')
    g.evaluate("async()=>{for(let i=0;i<60;i++){__n.frame(performance.now(),.033);__n.J.dial?.suite();await new Promise(r=>setTimeout(r,10))}}")
    # chouette
    print('nox',g.evaluate("""()=>{const J=__n.J,f=n=>{for(let i=0;i<n;i++)__n.frame(performance.now(),.033)};f(5);const a=!!J.luc;J.monte('moto',null);f(5);const b=!!J.luc,v=__n.J.son?1:0;J.descend();f(5);return [a,b,!!J.luc]}"""))
    g.keyboard.press('m');g.wait_for_timeout(300);print('bloque',g.evaluate("[__n.J.bloque,document.getElementById('map').hidden]"))
    print(g.evaluate("[...document.querySelectorAll('#ml h3,#ml button')].map(e=>e.tagName=='H3'?'## '+e.textContent:e.textContent).join(' | ')"));g.keyboard.press('ArrowDown');g.keyboard.press('ArrowDown');g.wait_for_timeout(100);g.screenshot(path='/tmp/n1.png')
    N=g.evaluate("document.querySelectorAll('#ml button').length")
    for i in range(N):
        r=g.evaluate("""async(i)=>{const J=__n.J,w=t=>new Promise(r=>setTimeout(r,t));J.carte(false);J.ens=[];J.rech.n=0;J.bloque=0;if(i%2)J.monte('moto',null);J.carte(true);const b=document.querySelectorAll('#ml button')[i],n=b.textContent;b.click();await w(620);for(let k=0;k<4;k++)__n.frame(performance.now(),.033);const p=J.p;return [n,p.x.toFixed(0),p.z.toFixed(0),J.atteint(p.x,p.z),p.mode,J.bloque,__n.cherche()?.l||'']}""",i);print(r)
    g.evaluate("__n.J.carte(true)");g.set_viewport_size({'width':390,'height':780});g.evaluate("__n.J.carte(false);__n.J.carte(true)");g.wait_for_timeout(200);g.screenshot(path='/tmp/n2.png');print('erreurs',er);b.close()
