# quêtes annexes, course, boutique, relais, sauvegarde
from t1 import *
D0="""async(c)=>{const J=__n.J;let n=0;const t0=performance.now();let q=[...c];while(performance.now()-t0<40000){__n.frame(performance.now(),.05);await new Promise(r=>setTimeout(r,6));if(J.dial){n=0;const b=document.getElementById('do').children;if(b.length){b[Math.min(b.length-1,q.length?q.shift():0)].click()}else J.dial.suite()}else if(!J.bloque&&++n>22)break}return JSON.stringify([J.S.co,J.S.max,J.S.dr,J.S.pv,J.bloque])}"""
F="async()=>{for(let t=0;t<120;t++){if(!__n.frame(performance.now(),.001))break;await new Promise(r=>setTimeout(r,25))}for(let i=0;i<10;i++)__n.frame(performance.now(),.033)}"
with sync_playwright() as p:
    b,g=ouvre(p,960,540);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:2,at:1})");g.click('#go');A=lambda c=[]:print(g.evaluate(AGIR),g.evaluate(D0,c),flush=True)
    def pnj(n):g.evaluate(f"()=>{{const J=__n.J,n=J.pnj.find(n=>n.n==='{n}');__n.E.ici=n.ici||null;if(n.ici)J.retour={{x:0,z:0}};J.ens=[];const c=n.ici?[n.x,n.z+1.6+(n.loin||0)]:J.libre(n.x+1,n.z+1,4);J.va(...c);if(n.ici)J.p.y=0}}");g.evaluate(F)
    pnj('Cornelia');A()
    print('chats',g.evaluate("""async()=>{const N=__n,J=N.J,o=[];J.triche=1;for(let i=0;i<4;i++){const c=J.pnj.filter(n=>n.n==='un enfant')[i];J.va(...J.libre(c.x+1.5,c.z,4));for(let t=0;t<20;t++)N.frame(performance.now(),.033);const ami=c.ami;let k=0;const E=J.pts.enclos;for(;k<2500&&!J.S.co.enfants.r.includes(i);k++){if(k%60==0){const d=Math.hypot(E[0]-J.p.x,E[1]-J.p.z);if(d>6)J.va(...J.libre(J.p.x+(E[0]-J.p.x)/d*8,J.p.z+(E[1]-J.p.z)/d*8,6))}N.frame(performance.now(),.033);if(k%30==29)await new Promise(r=>setTimeout(r,0))}o.push([i,!!ami,k,J.p.x|0,J.p.z|0,c.x|0,c.z|0,J.atteint(c.x,c.z)])}return JSON.stringify([o,J.S.co.enfants,J.pts.enclos])}"""))
    g.screenshot(path='/tmp/n1.png');g.evaluate("__n.J.S.co.enfants.r=[0,1,2,3]");pnj('Cornelia');A()
    pnj('Scorpus');print(g.evaluate(AGIR),g.evaluate(D0,[0]));g.wait_for_timeout(700)
    R=lambda lim:"""async()=>{const N=__n,J=N.J,P=N.E.monde.piste,n=P.length;let t=0;while(J.course&&!J.course.fin&&t<LIM){t++;const c=J.course,[x,z]=P[c.i%n],[x2,z2]=P[(c.i+1)%n],tx=x*.7+x2*.3,tz=z*.7+z2*.3,dx=tx-J.p.x,dz=tz-J.p.z,d=Math.hypot(dx,dz);N.stick.x=(dx+dz)*.707/d;N.stick.y=-(dx-dz)*.707/d;N.K.ShiftLeft=1;N.frame(performance.now(),.033);if(t%20==0)await new Promise(r=>setTimeout(r,0))}return [t,J.course&&J.course.i,n,document.getElementById('course').textContent]}""".replace('LIM',str(lim))
    print('course',g.evaluate(R(400)));g.wait_for_timeout(200);g.screenshot(path='/tmp/n2.png');print('course',g.evaluate(R(6000)));g.evaluate("()=>{__n.K.ShiftLeft=0;__n.stick.x=__n.stick.y=0}");g.wait_for_timeout(2800);print(g.evaluate(D0,[]))
    pnj('Tonio');A()
    print('champis',g.evaluate("""()=>{const J=__n.J,l=J.obj.filter(o=>o.act&&/Prendre :/.test(o.act()||''));return l.map(o=>{__n.E.ici=null;J.va(...J.libre(o.x+.6,o.z+.6,2));for(let i=0;i<8;i++)__n.frame(performance.now(),.033);const t=document.getElementById('act').textContent;J.agir();J.bloque=0;J.vueCam=null;return [t,o.x|0,o.z|0,J.atteint(o.x,o.z)]})}"""));g.screenshot(path='/tmp/n3.png');pnj('Tonio');A();pnj('Tonio');A()
    pnj('Vercin');A()
    print('disques',g.evaluate("""()=>{const J=__n.J,l=J.obj.filter(o=>o.act&&/Photographier/.test(o.act()||''));return l.map(o=>{__n.E.ici=null;J.va(...J.libre(o.x+.6,o.z+.6,2));for(let i=0;i<8;i++)__n.frame(performance.now(),.033);const t=document.getElementById('act').textContent;J.agir();return [t,o.x|0,o.z|0,J.atteint(o.x,o.z)]})}"""));g.wait_for_timeout(2500);pnj('Vercin');A()
    pnj('Pasquin');A([0,0,1,1])
    pnj('la vestale Aurelia');A();g.evaluate("()=>{const J=__n.J;J.va(...J.libre(J.pts.vesta[0]+3,J.pts.vesta[1]+3))}")
    for _ in range(3):print('vigiles',g.evaluate(TUE,60),g.evaluate("__n.J.S.co.vesta.n"))
    g.screenshot(path='/tmp/n4.png');pnj('la vestale Aurelia');A()
    g.evaluate("__n.J.S.dr=900");
    for _ in range(4):pnj('Vulca');A([_+1])
    print(g.evaluate("[__n.J.S.epee,__n.J.S.cuir,__n.J.S.dr]"))
    print('grues',g.evaluate("__n.J.obj.filter(o=>o.k==='grue').map(o=>[o.x|0,o.z|0,__n.J.atteint(o.x,o.z)])"),'\ncoffres',g.evaluate("__n.J.obj.filter(o=>/coffre/.test(o.k)&&o.x<1000).map(o=>[o.x|0,o.z|0,__n.J.atteint(o.x,o.z)])"),'\npnj',g.evaluate("__n.J.pnj.filter(n=>!n.ici&&!__n.J.atteint(n.x,n.z)).map(n=>[n.n,n.x|0,n.z|0])"))
    print('relais',g.evaluate("__n.J.HERMES.map(h=>{const[x,z]=__n.J.libre(...__n.J.pts['h_'+h.k]);return[h.k,h.n,__n.J.atteint(x,z)]})"))
    va(g,'h_marche');print(g.evaluate(AGIR));g.evaluate("__n.J.S.herm=['marche','port','colisee'];__n.J.sauve()");g.keyboard.press('m');g.wait_for_timeout(300);g.screenshot(path='/tmp/n5.png');print('carte',g.evaluate("[...document.querySelectorAll('#map button')].map(b=>b.textContent)"));g.keyboard.press('Escape')
    g.reload();g.wait_for_function("!document.getElementById('go').disabled",timeout=60000);g.wait_for_timeout(500);g.screenshot(path='/tmp/n6.png');print('reprise',g.evaluate("[document.getElementById('go').textContent,__n.J.S.q,__n.J.S.max,__n.J.S.herm]"));b.close()
grille(6,2,960,540)
