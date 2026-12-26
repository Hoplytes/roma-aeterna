from tn import *
with sync_playwright() as p:
    b,g=ouvre(p,1280,720);F=lambda:g.evaluate("[document.getElementById('fps').hidden,document.getElementById('fps').textContent,localStorage.getItem('halogene-fps')]")
    print('départ',F());g.click('#i-opt');g.wait_for_timeout(200);g.click('#o-f button:nth-child(2)');g.wait_for_timeout(2500);print('options',F());g.screenshot(path='/tmp/n1.png');g.keyboard.press('Escape')
    g.evaluate("Object.assign(__n.J.S,{q:2,at:1})");g.click('#go');g.wait_for_timeout(6000);print('jeu',F());g.screenshot(path='/tmp/n2.png');g.keyboard.press('i');g.wait_for_timeout(100);print('touche I',F(),g.evaluate("[...document.querySelectorAll('#o-f button')].map(b=>b.getAttribute('aria-pressed')||b.className)"));g.keyboard.press('i');g.wait_for_timeout(100);g.reload();g.wait_for_timeout(1500);print('rechargé',F());b.close()
    b,g=ouvre(p,390,844,has_touch=True,is_mobile=True,device_scale_factor=2);g.evaluate("Object.assign(__n.J.S,{q:2,at:1});__n.J.fpsTouche()");g.tap('#go');g.wait_for_timeout(4000);g.screenshot(path='/tmp/n3.png');b.close()
o=Image.new('RGB',(1280+1280+332,720))
for i,(f,s) in enumerate((('n1',(1280,720)),('n2',(1280,720)),('n3',(332,720)))):o.paste(Image.open(f'/tmp/{f}.png').convert('RGB').resize(s),(i*1280,0))
o.save('/tmp/n.png')
