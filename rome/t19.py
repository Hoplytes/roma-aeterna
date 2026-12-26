from tn import *
with sync_playwright() as p:
    b,g=ouvre(p,900,640);H="[document.getElementById('hint').style.opacity,document.getElementById('hint').textContent.slice(0,25)]"
    g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:4,fin:0})");g.click('#go');print('nouvelle partie',g.evaluate(H))
    T="""async(i)=>{const J=__n.J,w=t=>new Promise(r=>setTimeout(r,t));for(let k=0;k<50;k++){__n.frame(performance.now(),.033);J.dial?.suite();await w(5)}J.ens=[];J.bloque=0;J.carte(true);document.querySelectorAll('#ml button')[i].click();await w(700);return J.p.x|0}"""
    g.evaluate("document.getElementById('hint').style.opacity=0");
    for i in(3,9,20):print(g.evaluate(T,i),g.evaluate(H))
    g.evaluate("__n.J.S.joue=1;__n.J.sauve();localStorage.removeItem(Object.keys(localStorage).find(k=>/aides/.test(k)))");print(g.evaluate("Object.keys(localStorage)"));g.reload();g.wait_for_function("!document.getElementById('go').disabled",timeout=90000);g.click('#go');g.wait_for_timeout(300);print('reprise',g.evaluate(H),g.evaluate("document.getElementById('go').textContent"));b.close()
