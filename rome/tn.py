import http.server,threading,sys
from playwright.sync_api import sync_playwright
from PIL import Image
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a):super().__init__(*a,directory=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'out'))
    def log_message(s,*a):pass
def ouvre(p,w=1280,h=720,**k):
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':w,'height':h},**k);g=c.new_page()
    g.on('console',lambda m:print('C',m.text[:400]) if m.type in('error','warning') and 'GPU stall' not in m.text and 'AudioContext' not in m.text else 0);g.on('pageerror',lambda e:print('ERR',str(e)[:300],(e.stack or '')[:500]))
    g.goto(f'http://127.0.0.1:{srv.server_port}/');g.wait_for_function("!document.getElementById('go').disabled",timeout=90000);
    if __import__('os').environ.get('SEC'):g.evaluate('window.__sec=1')
    return b,g
# avance de n images de .033 s, touches tenues ; attend le chargement des tuiles
GO="""async([x,z,a,n,ks])=>{const N=window.__n,J=N.J;if(x!==null){N.E.ici=null;J.va(...J.libre(x,z),a??2.4)}for(let t=0;t<250;t++){if(!N.frame(performance.now(),.001))break;await new Promise(r=>setTimeout(r,30))}for(const k of ks||[])N.K[k]=1;for(let t=0;t<n;t++){N.frame(performance.now(),.033);if(t%20==19)await new Promise(r=>setTimeout(r,1))}for(const k of ks||[])N.K[k]=0;const p=J.p;return[+p.x.toFixed(1),+p.z.toFixed(1),+p.y.toFixed(1),J.ens.length,J.pnj.length,J.S.pv]}"""
def grille(n,cols=2,w=1280,h=720):
    r=-(-n//cols);o=Image.new('RGB',(w*cols,h*r))
    for i in range(n):o.paste(Image.open(f'/tmp/n{i+1}.png').convert('RGB'),(i%cols*w,i//cols*h))
    o.save('/tmp/n.png')
