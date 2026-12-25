from tn import *
with sync_playwright() as p:
    b,g=ouvre(p,1280,720);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:2,at:1})");g.click('#go');pt=g.evaluate("__n.J.pts.zenith");g.evaluate(GO,[pt[0],pt[1],2.4,20,[]])
    T="()=>{const gl=__n.E.canvas.getContext('webgl2'),px=new Uint8Array(4);const f=()=>{%s;__n.frame(performance.now(),.016);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px)};f();const t=performance.now();for(let i=0;i<10;i++)f();return Math.round((performance.now()-t)/10)}"
    print('tout',g.evaluate(T%""));print('sec',g.evaluate(T%"__n.E.mou=0"),g.evaluate("__n.E.mou"));print('nb lampes',g.evaluate("__n.E.nl||0"));b.close()
