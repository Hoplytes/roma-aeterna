from tn import *
with sync_playwright() as p:
    b,g=ouvre(p,1280,720);errs=[];g.on('pageerror',lambda e:errs.append(str(e)))
    g.evaluate("()=>{const o=AudioBufferSourceNode.prototype.start;window.__v=[];AudioBufferSourceNode.prototype.start=function(...a){if(this.buffer&&!this.loop)window.__v.push([+this.buffer.duration.toFixed(2),a.map(x=>+(x||0).toFixed(2))]);return o.apply(this,a)}}")
    g.click('#go');g.wait_for_timeout(4000)
    print('ctx',g.evaluate("[__n.son?.x?.state,Object.keys(__n)]"))
    g.evaluate("()=>{window.__v.length=0;window.__t=[];const f=(n,s,t)=>__n.J.dit(n,s,t).then(()=>window.__t.push(s));window.__d=f}")
    for n,s,like in(('Nérée','pecheur','pecheur|'),('Minotaure','minotaure','minotaure|'),('Artémis','','artemis|'),('La Pythie','oracle','oracle|')):
        t=g.evaluate("async k=>{const i=await(await fetch('voix/index.json')).json();const c=Object.keys(i).filter(x=>x.startsWith(k)).sort((a,b)=>i[b][2]-i[a][2])[0];return [c.slice(k.length),i[c]]}",like)
        g.evaluate("([n,s,t])=>{window.__v.length=0;window.__d(n,s,t)}",[n,s,t[0]]);g.wait_for_timeout(1500);mid=g.evaluate("document.querySelector('#dial').innerText.length");g.wait_for_timeout(300)
        print(s or n,t[0][:50],t[1],'joue',g.evaluate("window.__v.filter(x=>x[0]!=2.2)"),'affiche',mid,'/',len(t[0]))
        for _ in range(4):g.keyboard.press('e');g.wait_for_timeout(300)
    print(errs);b.close()
