import base64,numpy as np
from isotest import *
import isotest
class Q2(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a):super().__init__(*a,directory='/home/claude/iso/out2')
    def log_message(s,*a):pass
JS="""async([kind,name,sec])=>{const S=44100,a=new OfflineAudioContext(2,S*sec,S),{son}=await import('/js/son.js'),M=await import('/js/musique.js');
 if(kind==='mus'){const g=a.createGain();g.connect(a.destination);const m=new M.Musique(a,g,null);m.solo=name==='marcel';const k=m.solo?'musette':name;m.k=k;m.rnd=7;m.tour=0;m.out.gain.value=.5;const T=M.GRILLES[k],q=60/T.bpm;let t=.05,b=0;while(t<sec-.1){m.mesure(k,b,t,q);t+=q*T.t;if(++b>=T.ch.length){b=0;m.tour++}}}
 else{const o=Object.create(son);o.x=null;o.on=true;o.monte(a);o.ex=0;o.ez=0;const f=new Function('o','with(o){'+name+'}');f(o)}
 const r=await a.startRendering(),L=r.getChannelData(0),R=r.getChannelData(1);const n=new Int16Array(L.length);for(let i=0;i<n.length;i++)n[i]=Math.max(-1,Math.min(1,(L[i]+R[i])/2))*32767;let s='';const u=new Uint8Array(n.buffer);for(let i=0;i<u.length;i+=8192)s+=String.fromCharCode(...u.subarray(i,i+8192));let c=0;for(let i=0;i<L.length;i++)if(Math.abs(L[i])>.99)c++;return[btoa(s),c]}"""
def an(b,n):
    x=np.frombuffer(base64.b64decode(b),np.int16)/32768;X=np.abs(np.fft.rfft(x))**2;f=np.fft.rfftfreq(len(x),1/44100);T=X.sum()+1e-12
    env=np.sqrt(np.convolve(x**2,np.ones(2205)/2205,'same'));return f"{n:34s} crete {np.abs(x).max():.2f} rms {20*np.log10(np.sqrt((x**2).mean())+1e-9):6.1f} dB  max50ms {20*np.log10(env.max()+1e-9):6.1f}  centroide {int((f*X).sum()/T):5d}  <150Hz {X[f<150].sum()/T:.2f} >4k {X[f>4000].sum()/T:.2f}"
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q2);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print('C',m.text) if m.type=='error' else 0);g.goto(f'http://127.0.0.1:{srv.server_port}/LICENSE.txt')
    for k in('musette','swing','jazz','electro','marcel'):
        r,c=g.evaluate(JS,['mus',k,34 if k!='electro' else 40]);print(an(r,k),'clip',c);open(f'/tmp/m_{k}.raw','wb').write(base64.b64decode(r))
    for n,e in(('pistolet',"tir('pistolet',0,0)"),('pistolet loin',"tir('pistolet',30,0)"),('mitraillette x5',"tir('mitraillette',0,0)"),('pompe',"tir('pompe',0,0)"),('explosion',"boum(5,0)"),('choc',"choc(12,0,0)"),('ecrase',"ecrase(0,0)"),('cri',"cri(0,0)"),('klaxon',"klaxon(0,0)"),('cloche',"cloche(.8)"),('sonnette',"sonnette()"),('argent',"argent()"),('metro',"metro()"),('oiseau',"oiseau();oiseau()"),('miaou',"miaou()"),('perdu',"perdu()"),
      ('ambiance rue',"for(let i=0;i<3;i++)tick(.02,{x:0,z:0,v:0,m:'pied',eau:0,foule:.2,nuit:0,vert:0})"),('moteur a fond',"tick(.02,{x:0,z:0,v:18,m:'auto',pousse:1,eau:0,foule:0,nuit:0})"),('derapage',"tick(.02,{x:0,z:0,v:14,m:'auto',derape:1,eau:0,foule:0,nuit:0})"),('sirene',"tick(.02,{x:0,z:0,v:0,m:'pied',police:[12,0],eau:0,foule:0,nuit:0})"),('pluie',"tick(.02,{x:0,z:0,v:0,m:'pied',pluie:1,eau:0,foule:0,nuit:0})"),('foule cafe',"tick(.02,{x:0,z:0,v:0,m:'pied',eau:0,foule:.7,interieur:'cafe',nuit:0})")):
        r,c=g.evaluate(JS,['bruit',e,3]);print(an(r,n),'clip',c)
    b.close()
