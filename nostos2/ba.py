import tn,sys
from tn import *
def prend(d,nom):
    tn.Q.__init__=lambda s,*a:http.server.SimpleHTTPRequestHandler.__init__(s,*a,directory='/home/claude/nostos2/'+d)
    with sync_playwright() as p:
        b,g=ouvre(p,1600,900);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:2,at:1})");g.click('#go');g.evaluate("__n.J.quetes.tick=()=>{};__n.E.qual=1;__n.J.meutes.length=0;document.querySelector('#hud').style.display='none'")
        for i,(h,k,dx,dz) in enumerate(((12,'h_agora',2,2),(18.8,'naos',0,2))):
            g.evaluate("h=>{__n.J.hFixe=h;__n.E.k=__n.J.kDe(h)}",h);pt=g.evaluate("k=>__n.J.pts[k]",k);g.evaluate(GO,[pt[0]+dx,pt[1]+dz,2.4,45,[]]);g.screenshot(path=f'/tmp/{nom}{i}.png')
        b.close()
prend('out_v4','av');prend('out','ap')
from PIL import ImageDraw,ImageFont
o=Image.new('RGB',(3200,1800))
for i in(0,1):
    for j,n in enumerate(('av','ap')):o.paste(Image.open(f'/tmp/{n}{i}.png').convert('RGB'),(j*1600,i*900))
d=ImageDraw.Draw(o);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',44)
for j,t in enumerate(('Avant','Après')):d.rectangle((j*1600+24,24,j*1600+224,92),fill='#1c1410');d.text((j*1600+44,30),t,font=f,fill='#f8ead0')
o.save('/home/claude/nostos2/avant-apres.png')
