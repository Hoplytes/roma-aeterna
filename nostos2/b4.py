from tn import *
with sync_playwright() as p:
    b,g=ouvre(p,1280,720);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:2,at:1})");g.click('#go');g.evaluate("__n.J.quetes.tick=()=>{};__n.J.hFixe=12;__n.E.k=0;__n.J.meutes.length=0")
    g.evaluate("(async()=>{window.mm=await import('./js/moteur.js')})()")
    pt=g.evaluate("__n.J.pts.theatre")
    for i,(dx,dz) in enumerate(((-3,16),(-5,10),(-9,9),(-12,18))):
        g.evaluate(GO,[pt[0]+dx,pt[1]+dz,2.4,6,[]]);print(g.evaluate("""()=>{const J=__n.J,m=mm,p=J.p,X=m.px(p.x,p.z),Y=m.py(p.x,p.y,p.z);return [p.x,p.z,p.y,m.hAt(p.x,p.z),m.dep(p.x,p.y,p.z)]}"""));g.screenshot(path=f'/tmp/n{i+1}.png',clip={'x':400,'y':160,'width':480,'height':360})
    b.close()
o=Image.new('RGB',(1920,360));[o.paste(Image.open(f'/tmp/n{i+1}.png'),(i*480,0)) for i in range(4)];o.save('/tmp/g.png')
