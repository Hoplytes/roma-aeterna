from tn import *
with sync_playwright() as p:
    b,g=ouvre(p);P=lambda n:g.screenshot(path=f'/tmp/n{n}.png');vis="(()=>[document.querySelector('#menu').hidden,document.querySelector('#m-t').textContent,document.activeElement.id||document.activeElement.textContent,__n.J.pause])()"
    g.click('#i-opt');g.wait_for_timeout(300);P(1);g.keyboard.press('Escape');print('accueil',g.evaluate(vis))
    g.evaluate('Object.assign(__n.J.S,{q:2,at:1,arc:1,egide:1})');g.click('#go');g.wait_for_timeout(4500);P(2);g.keyboard.press('Escape');g.wait_for_timeout(200);print(g.evaluate(vis));P(3)
    t0=g.evaluate("__n.J.T");g.keyboard.press('ArrowDown');g.keyboard.press('Enter');g.wait_for_timeout(200);print('carte',g.evaluate("!document.querySelector('#map').hidden"));g.keyboard.press('Escape');print(g.evaluate(vis))
    g.keyboard.press('ArrowDown');g.keyboard.press('Enter');g.wait_for_timeout(200);print('carnet',g.evaluate("!document.querySelector('#carnet').hidden"));g.keyboard.press('Enter');print(g.evaluate(vis))
    g.keyboard.press('ArrowDown');g.keyboard.press('Enter');print(g.evaluate(vis));
    g.fill('#volg','40');g.fill('#vole','0');g.fill('#volv','70');g.click('#o-q button:nth-child(2)');g.click('#o-h button:nth-child(4)');g.click('#o-z button:nth-child(2)');g.wait_for_timeout(700);P(4);print('reglages',g.evaluate("[__n.E.qual,__n.J.hFixe,__n.E.Z,{...localStorage}]"))
    g.click('#m-tou');g.wait_for_timeout(200);P(5);g.keyboard.press('ArrowDown');[g.keyboard.press('ArrowDown') for _ in range(9)];g.wait_for_timeout(200);P(6)
    for i in range(3):g.keyboard.press('Escape');print(g.evaluate(vis))
    g.keyboard.press('KeyZ');g.keyboard.down('d');g.wait_for_timeout(600);g.keyboard.up('d');print('bouge',g.evaluate("[__n.J.p.x,__n.J.p.v]"))
    # menu pendant un dialogue
    g.evaluate("()=>{__n.J.dit('Nérée','pecheur','Bonjour toi.')}");g.keyboard.press('Escape');print('dialogue',g.evaluate(vis),g.evaluate("[document.querySelector('#m-map').disabled,!!__n.J.dial]"));g.keyboard.press('Escape');g.keyboard.press('e');g.wait_for_timeout(400);g.keyboard.press('e');g.wait_for_timeout(400);print(g.evaluate("[!!__n.J.dial,__n.J.bloque]"))
    g.reload();g.wait_for_function("!document.getElementById('go').disabled",timeout=90000);print('garde',g.evaluate("['volg','volm','volv','vole'].map(i=>document.getElementById(i).value)"));b.close()
    for n,(w,h) in((7,(390,844)),(9,(844,390))):
        b,g=ouvre(p,w,h,has_touch=True,is_mobile=True,device_scale_factor=2);g.evaluate('Object.assign(__n.J.S,{q:2,at:1,arc:1,egide:1})');g.tap('#go');g.wait_for_timeout(4500);P(n);g.tap('#b-menu');g.tap('#m-opt');g.wait_for_timeout(200);P(n+1) if n==7 else 0;g.tap('#m-tou');g.wait_for_timeout(200);P(11 if n==7 else 10);print('larg',g.evaluate("[document.querySelector('#menu').scrollWidth,innerWidth]"));b.close()
grille(6,3)
o=Image.new('RGB',(780*3,1688));[o.paste(Image.open(f'/tmp/n{k}.png').convert('RGB'),(i*780,0)) for i,k in enumerate((7,8,11))];o.save('/tmp/m1.png')
o=Image.new('RGB',(1688*2,780));[o.paste(Image.open(f'/tmp/n{k}.png').convert('RGB'),(i*1688,0)) for i,k in enumerate((9,10))];o.save('/tmp/m2.png')
