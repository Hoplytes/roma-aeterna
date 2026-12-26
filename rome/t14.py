from tn import *
import base64,numpy as np
with sync_playwright() as p:
    b,g=ouvre(p,900,560);g.evaluate("window.__stop=1")
    r=g.evaluate("""async()=>{const {Moteur}=await import('./js/auto.js');const S=48000,T=15,a=new OfflineAudioContext(1,S*T,S),mk=(L,f)=>{const b=a.createBuffer(1,S*L,S);f(b.getChannelData(0));return b};
const blanc=mk(2,d=>{for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1}),brun=mk(4,d=>{let l=0,p=0;for(let i=0;i<d.length;i++){l=l*.985+(Math.random()*2-1)*.06;d[i]=l;p=Math.max(p,Math.abs(l))}for(let i=0;i<d.length;i++)d[i]/=p});
const t0=performance.now(),m=new Moteur(a,a.destination,blanc,brun),ms=performance.now()-t0;let v=0;const L=[],dt=1/60;
for(let k=1;k<T*60;k++)a.suspend(k*dt).then(()=>{const t=k*dt;let gaz=0,gl=0,vm=0;if(t>2&&t<6){gaz=1;vm=16}else if(t>=6&&t<9){gaz=1;vm=23;if(t>7.5&&t<7.9)gl=14}v+=Math.max(-12*dt,Math.min(22*dt,vm-v));m.tick(dt,t<12.5?{v,gaz,gl,mou:0,g:1,pan:0,moi:1}:null,t>13?{g:.8,v:8,r:.9,pan:0}:null);if(k%30==0)L.push([t.toFixed(1),v.toFixed(0),m.r+1,m.tr|0]);a.resume()});
const o=(await a.startRendering()).getChannelData(0);const u=new Uint8Array(o.buffer);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));return [btoa(s),L,ms]}""");b.close()
print('fabrication',round(r[2]),'ms');print(' '.join(f"{t}s:v{v}/r{n}/{tr}" for t,v,n,tr in r[1]))
d=np.frombuffer(base64.b64decode(r[0]),'f4');np.save('/tmp/auto.npy',d);print('crête',abs(d).max())
for t in range(0,15):q=d[t*48000:(t+1)*48000];print(t,'rms %.3f'%np.sqrt((q**2).mean()),'saut max %.3f'%abs(np.diff(q)).max())
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
f,ax=plt.subplots(2,1,figsize=(14,8));ax[0].plot(np.arange(len(d))/48000,d,lw=.3);ax[1].specgram(d+1e-9,NFFT=4096,Fs=48000,noverlap=3072,vmin=-130,vmax=-40);ax[1].set_ylim(0,2500);plt.savefig('/tmp/spec.png',dpi=70)
