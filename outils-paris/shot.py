import sys,json,time,threading,http.server,functools,os
from playwright.sync_api import sync_playwright
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='/home/claude/paris')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def __init__(s,*a,**k):super().__init__(*a,directory='/home/claude/paris',**k)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
def cdn(r):
    p='/home/claude/tools/node_modules/three/'+r.request.url.split('three@0.187.0/')[1]
    r.fulfill(path=p,content_type='text/javascript',headers={'access-control-allow-origin':'*'})
def run(shots,w=1000,h=580,pre='',mobile=False):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=b.new_context(viewport={'width':w,'height':h},has_touch=mobile,is_mobile=mobile);g=c.new_page()
        g.on('console',lambda m:m.type in('error','warning') and 'GPU stall' not in m.text and print('LOG',m.text[:900]));g.on('pageerror',lambda e:print('ERR',e,(e.stack or '')[:500]))
        g.route('**/cdn.jsdelivr.net/**',cdn);g.route('**/fonts.g*/**',lambda r:r.abort())
        g.add_init_script('window.__stop=1;addEventListener("DOMContentLoaded",()=>document.head.insertAdjacentHTML("beforeend","<style>#veil{transition:none!important}#intro.off{display:none}</style>"))');g.goto(f'http://127.0.0.1:{srv.server_port}/index.html')
        g.wait_for_function('window.__g&&__g.city.names',timeout=60000)
        LOAD='''async()=>{const c=__g.city;for(let i=0;i<900;i++){c.update(__g.S.x,__g.S.z,4);if(!c.pending&&c.tiles.size)break;await new Promise(r=>setTimeout(r,40))}return c.tiles.size}'''
        for name,js in shots:
            t=time.time();n=g.evaluate(LOAD);r=g.evaluate(js) if js else None;g.evaluate(LOAD)
            r2=g.evaluate('()=>{for(let i=0;i<7;i++)__g.frame(performance.now(),.05);return [__g.S.x|0,+__g.S.y.toFixed(1),__g.S.z|0,__g.life.cars.length,__g.life.peds.length,__g.post.info.t,__g.post.info.c]}')
            g.screenshot(path=f'/tmp/{name}.png',timeout=120000);print(name,n,r,r2,round(time.time()-t,1),'s',flush=True)
        b.close()
if __name__=='__main__':
    run(json.load(open(sys.argv[1])))
