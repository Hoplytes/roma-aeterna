from tn import *
with sync_playwright() as p:
    b,g=ouvre(p,1280,720);errs=[];g.on('console',lambda m:errs.append(m.text) if m.type=='error' else None);g.on('pageerror',lambda e:errs.append(str(e)));req=[];g.on('response',lambda r:req.append((r.status,r.url.split('/')[-1])) if 'voix' in r.url or r.status>399 else None)
    g.evaluate("()=>{const o=AudioBufferSourceNode.prototype.start;window.__v=[];AudioBufferSourceNode.prototype.start=function(...a){if(a.length>2||(this.buffer&&this.buffer.duration>1&&!this.loop))window.__v.push([+(this.buffer?this.buffer.duration:0).toFixed(2),a.length]);return o.apply(this,a)}}")
    g.click('#go');g.wait_for_timeout(2500)
    for i in range(30):
        g.wait_for_timeout(1200)
        t=g.evaluate("(()=>{const d=[...document.querySelectorAll('div')].filter(x=>x.id&&/dial/.test(x.id)&&x.offsetParent!==null);return d.map(x=>x.innerText.slice(0,120))})()")
        if i%4==3:print(i,t,g.evaluate("window.__v.slice(-3)"))
        if i%6==5:g.keyboard.press('e')
    # vrai clavier/souris
    g.evaluate("()=>{const J=__n.J;J.cree('pirate',...J.libre(J.p.x+4,J.p.z+4,5),{garde:1,vu:1,laisse:60})}")
    g.keyboard.press('Tab');g.wait_for_timeout(500);print('vise',g.evaluate("[!!__n.J.p.vise,__n.E.zf]"))
    g.mouse.move(800,300);g.mouse.down(button='right');g.wait_for_timeout(1500);print('garde',g.evaluate("[__n.J.p.gv,__n.J.p.act&&__n.J.p.act.n,__n.J.p.en]"));g.mouse.up(button='right')
    g.mouse.down();g.wait_for_timeout(900);print('lourd',g.evaluate("__n.J.p.act&&__n.J.p.act.n"));g.mouse.up();g.wait_for_timeout(1500);g.keyboard.press(' ');g.wait_for_timeout(200);print('roule',g.evaluate("__n.J.p.act&&__n.J.p.act.n"));g.screenshot(path='/tmp/z.png')
    print(errs,sorted(set(req))[:20]);b.close()
