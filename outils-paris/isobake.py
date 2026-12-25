import sys,json,time,threading,http.server,base64,os
from playwright.sync_api import sync_playwright
ROOT='/home/claude/paris'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def __init__(s,*a,**k):super().__init__(*a,directory=ROOT,**k)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
def cdn(r):
    r.fulfill(path='/home/claude/tools/node_modules/three/'+r.request.url.split('three@0.187.0/')[1],content_type='text/javascript',headers={'access-control-allow-origin':'*'})
def patch(name,subs):
    s=open(ROOT+'/js/'+name).read()
    for a,b in subs:
        assert a in s,(name,a); s=s.replace(a,b)
    return s
P={
 'post.js':patch('post.js',[('c*=1.-dot(q,q)*.32;','')]),
 'city.js':patch('city.js',[('d < 95 &&','d < 700 &&'),('d > 230 ||','d > 5000 ||'),('d < 210;','d < 5000;'),('const h = d < 70;','const h = true;')]),
 'materials.js':patch('materials.js',[('uTime: { value: 0 }, uWet','uTime: { value: 0 }, uHide: { value: 0 }, uWet'),('uniform float uNight,uAA,uWet','uniform float uHide,uNight,uAA,uWet'),('int bs=int(L+.5);','if(uHide>.5&&!(st==12||st==13||st==15||st==16||st==18))discard;int bs=int(L+.5);')]),
}
SETUP=open('/home/claude/tools/isosetup.js').read()
def page(p):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_context(viewport={'width':400,'height':300}).new_page()
    g.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and 'ERR_FAILED' not in m.text and print('LOG',m.text[:700],flush=True));g.on('pageerror',lambda e:print('ERR',e,flush=True))
    g.route('**/cdn.jsdelivr.net/**',cdn);g.route('**/fonts.g*/**',lambda r:r.abort())
    mk=lambda s:(lambda r:r.fulfill(body=s,content_type='text/javascript'))
    for n,s in P.items(): g.route('**/js/'+n,mk(s))
    g.add_init_script('window.__stop=1');g.goto(f'http://127.0.0.1:{srv.server_port}/index.html');g.wait_for_function('window.__g&&__g.city.names',timeout=60000)
    g.evaluate(SETUP);return b,g
def save(d,path): open(path,'wb').write(base64.b64decode(d.split(',')[1]))
