from shots3 import *
with sync_playwright() as p:
    b,g=open_(p);g.click('#go');g.wait_for_timeout(16000);print(g.evaluate("[document.getElementById('b-q').textContent,document.getElementById('toast').textContent]"))
    g.evaluate("window.__stop=1");g.click('#b-o')
    for _ in range(4):
        g.click('#b-h');print(g.evaluate("document.getElementById('b-h').textContent"))
        if 'passe' in g.evaluate("document.getElementById('b-h').textContent"):break
    r=[]
    for i in range(6):
        g.evaluate(GO,[None,0,0,3500,[]]) if i<0 else g.evaluate("()=>{for(let i=0;i<60;i++)__i.frame(performance.now(),1.2)}")
        g.wait_for_timeout(500);g.evaluate("__i.frame(performance.now(),.02)");g.screenshot(path=f'/tmp/w{i+1}.png')
    b.close()
grille(6)
