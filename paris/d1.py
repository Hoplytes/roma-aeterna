from tn import *
import os;os.environ['SEC']='1'
with sync_playwright() as p:
    b,g=ouvre(p,960,540);g.evaluate("window.__stop=1");g.click('#go')
    print(g.evaluate("()=>{const J=__n.J,h=(x,z)=>{J.va(x,z);return [x,z,+J.p.y.toFixed(2),!!J.atteint(x,z)]};return [h(52,-126),h(52,126),h(52,157),h(60,157.4),h(64,157.4),h(66,157),h(52,-157),h(72,0),h(-100,0),h(-98,-29),h(-98,74),h(-113,0),h(-122,40),h(-156,0),h(-140,90),h(127,146),h(-128,147),h(94,-19),h(68,128)]}"))
    print('atteint',g.evaluate("__n.J.nAtt"));print(g.evaluate("Object.entries(__n.J.pts).filter(([k,[x,z]])=>!__n.J.atteint(x,z)).map(e=>e[0]+JSON.stringify(e[1])+'→'+__n.J.libre(...e[1]))"))
    print('piste',g.evaluate("__n.E.monde.piste.filter(([x,z])=>!__n.J.atteint(x,z))"),g.evaluate("__n.E.monde.piste.length"));b.close()
