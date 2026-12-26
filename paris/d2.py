from tn import *
import sys,json
with sync_playwright() as p:
    b,g=ouvre(p,960,540);g.evaluate("window.__stop=1");g.click('#go')
    print(g.evaluate("([x0,x1,z0,z1,s])=>{const J=__n.J,o=[];for(let z=z0;z<=z1;z+=s){let l=String(z).padStart(6)+' ';for(let x=x0;x<=x1;x+=s){const f=__n.E.fl?0:0;l+=J.atteint(x,z)?'.':(window.__fl(x,z)&1?'#':window.__fl(x,z)&2?'~':Math.round(window.__h(x,z)).toString(36))}o.push(l)}return o.join('\\n')}",[float(v) for v in sys.argv[1:6]]));b.close()
