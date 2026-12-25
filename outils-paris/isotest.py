import http.server,threading,functools,sys
from playwright.sync_api import sync_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/iso/out');H.log_message=lambda *a:0
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a):super().__init__(*a,directory='/home/claude/iso/out')
    def log_message(s,*a):pass
def open_(p,w=1280,h=720,**k):
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':w,'height':h},**k);g=c.new_page()
    g.on('console',lambda m:print('C',m.text[:300]) if m.type in('error','warning') and 'ERR_' not in m.text and 'GPU stall' not in m.text else 0);g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
    g.route('**/fonts.g*/**',lambda r:r.abort());g.goto(f'http://127.0.0.1:{srv.server_port}/');g.wait_for_function("!document.getElementById('go').disabled",timeout=60000);return b,g
GO="""async([x,z,a,n,key])=>{const i=window.__i;if(x!==null){i.travel(x,z);i.p.a=a}for(let t=0;t<200;t++){const m=i.frame(performance.now(),.001);if(!m)break;await new Promise(r=>setTimeout(r,40))}for(const k of key||[])i.keys[k]=1;for(let t=0;t<n;t++)i.frame(performance.now(),.033);for(const k of key||[])i.keys[k]=0;return[i.p.x,i.p.z,i.p.y,i.p.v,i.cut,i.cars.length,i.peds.length]}"""
