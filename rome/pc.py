import sys
from tn import *
W,H=1280,800
def salles(noms,out,js=None):
    with sync_playwright() as p:
        b,g=ouvre(p,W,H);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7,fin:1,g:'heroine'})");g.click('#go');g.evaluate("document.getElementById('hud').style.visibility='hidden'")
        if js:g.evaluate(js)
        I=[]
        for n in noms:
            g.evaluate("""async(n)=>{const N=__n,J=N.J,s=N.E.SA[n];J.retour={x:0,z:0};N.E.ici=n;J.va(s.x,s.z+s.D/2-2.4,0);J.p.y=0;for(let i=0;i<30;i++)N.frame(performance.now(),.033);for(let i=0;i<160;i++){if(!N.frame(performance.now(),.001))break;await new Promise(r=>setTimeout(r,25))}for(let i=0;i<40;i++)N.frame(performance.now(),.033)}""",n);g.screenshot(path='/tmp/s.png');I.append(Image.open('/tmp/s.png').convert('RGB'))
        b.close()
    c=3;o=Image.new('RGB',(W*c,H*(-(-len(I)//c))));[o.paste(m,(i%c*W,i//c*H)) for i,m in enumerate(I)];o.resize((o.width//2,o.height//2)).save(out)
if __name__=='__main__':salles(sys.argv[1:] or ['banque','pantheon','hypogee','taverne','insula','metro','cachots','cinema','gare'],'/tmp/p.png')
