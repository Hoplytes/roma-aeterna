import sys,importlib.util
from playwright.sync_api import sync_playwright
for nom,q in(('nostos','agora'),('halogene','zenith')):
    sp=importlib.util.spec_from_file_location('tn_'+nom,f'/home/claude/{nom}/tn.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
    with sync_playwright() as p:
        b,g=m.ouvre(p,1280,720);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:2,at:1})");g.click('#go')
        for ql in(1,0):
            g.evaluate(f"__n.E.qual={ql};__n.E.rain=.5;__n.E.mou=1;__n.J.hFixe=23;__n.E.k=1");pt=g.evaluate(f"__n.J.pts['{q}']||__n.J.pts.h_agora");g.evaluate(m.GO,[pt[0],pt[1],2.4,20,[]])
            print(nom,'qual',ql,g.evaluate("()=>{const gl=__n.E.canvas.getContext('webgl2'),px=new Uint8Array(4);const f=()=>{__n.frame(performance.now(),.016);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px)};f();const t=performance.now();for(let i=0;i<12;i++)f();return (performance.now()-t)/12}"),flush=True)
        b.close()
