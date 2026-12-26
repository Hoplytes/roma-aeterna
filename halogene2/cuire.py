# lance la photographie : python3 cuire.py quoi[,quoi] i0 i1 j0 j1 | grille
import sys,os,time,threading,http.server
from playwright.sync_api import sync_playwright
R='/home/claude/halogene2/';O=R+'bake/';os.makedirs(O,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    extensions_map={**http.server.SimpleHTTPRequestHandler.extensions_map,'.mjs':'text/javascript'}
    def __init__(s,*a):super().__init__(*a,directory=R)
    def log_message(s,*a):pass
    def do_POST(s):
        d=s.rfile.read(int(s.headers['Content-Length']));n=os.path.basename(s.path);open(O+n,'wb').write(d);s.send_response(200);s.send_header('Content-Length','0');s.end_headers()
def page(p,url='cuisson.html'):
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--js-flags=--max-old-space-size=6000']);g=b.new_page();g.set_default_timeout(600000)
    g.on('console',lambda m:print('C',m.text[:400],flush=True) if m.type in('error','warning') and 'GPU stall' not in m.text else 0);g.on('pageerror',lambda e:print('ERR',str(e)[:900],flush=True))
    g.goto(f'http://127.0.0.1:{srv.server_port}/{url}');g.wait_for_function('window.pret');return b,g
if __name__=='__main__':
    with sync_playwright() as p:
        t=time.time();b,g=page(p);print(g.evaluate('C.prepare()'),round(time.time()-t,1),flush=True)
        if sys.argv[1]=='grille':g.evaluate('C.grille()')
        else:
            i0,i1,j0,j1=map(int,sys.argv[2:6])
            L=[(i,j) for j in range(j0,j1) for i in range(i0,i1) if i<40 or i%4==0 or i==57]
            for n,(i,j) in enumerate(L):
                for q in sys.argv[1].split(','):g.evaluate(f"C.envoie({i},{j},'{q}')")
                if n%7==6 or n==len(L)-1:print(n+1,'/',len(L),round(time.time()-t,1),flush=True)
        b.close()
