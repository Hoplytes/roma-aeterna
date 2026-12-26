# monte les prises en paquets mp3 : monte.py jeu langue dossier_sortie
import sys,os,json,subprocess,numpy as np,soundfile as sf
import prend as P
from prend import *
JEU,LG=sys.argv[1:3];O=sys.argv[3];SR=24000
FEM=set('jeanne tailleur estivale nonna ado jeanne2 estivale2 jeanne3 matrona mariniere chic velo robe mamie etud salariee punk imper fetarde gamine citoyenne porteuse fillette marchande androide'.split())
PASS={'rome':'jean jeanne costume tailleur estivale touriste supporter livreur nonna ado jean2 jeanne2 costume2 estivale2 jean3 jeanne3 toge matrona enfant_r legion','paris2':'mariniere beret trench chic velo robe dandy bobo mamie etud flic jean2 jeanne3 costume touriste estivale2 enfant_r','halogene':'salarie salariee punk encapuche imper androide moine vieux fetarde gamin gamine habitue cadre','nostos':'hoplite paysan citoyen philosophe citoyenne porteuse enfant fillette marchand musicien marchande'}[JEU].split()
rng=np.random.default_rng(3);N=int(SR*1.5);IR=rng.standard_normal(N)*np.exp(-np.arange(N)/SR*3.6);IR=np.convolve(IR,np.ones(6)/6,'same');IR[:int(.02*SR)]=0;IR/=np.sqrt((IR**2).sum())
def haut(x,f):
    if f==1:return x
    y=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'asetrate={int(SR*f)},aresample={SR},atempo={1/f if f<1 else 1/f:.4f}','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout;return np.frombuffer(y,np.float32).copy()
def fini(x,c):
    x=haut(x,c[3]);e=c[4]
    if e:n=len(x)+N;F=2**int(np.ceil(np.log2(n)));w=np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(IR,F),F)[:n]*.5;x=np.pad(x,(0,N))*(1-e*.35)+w*e;k=np.where(abs(x)>.004)[0];x=x[:k[-1]+200]
    a=abs(x)>.02;x=x/(np.sqrt((x[a]**2).mean())+1e-6)*.13;x=np.tanh(x*1.1)/1.1;f=240;x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);return x
def mp3(x):return subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a',os.environ.get('DEBIT','48k'),'-f','mp3','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout
W,F2=travail();ix={};pk={};T=0;manque=0;fait={}
def met(v,t,k,c):
    global T,manque
    p=f'wav/{k}.wav'
    if not os.path.exists(p):manque+=1;return
    if (k,c) not in fait:x=fini(sf.read(p,dtype='float32')[0],c);fait[(k,c)]=(mp3(x),round(len(x)/SR,2))
    b,d=fait[(k,c)];q=pk.setdefault(v,{});
    if (k,c) not in q:q[(k,c)]=(sum(len(z[1]) for z in q.values()),b)
    ix[v+'|'+t]=[q[(k,c)][0],len(b),d];T+=d
for t,v,lg,q in W:c=perso(v);met(v,t,cle(v,lg,q,c),c)
for t,s,lg,q in F2:
    c=(HOMME if s=='H' else FEMME,.65,.5,1,0);k=cle(s,lg,q,c)
    for v in PASS:
        if (v in FEM)==(s=='F') and v+'|'+t not in ix:met(v,t,k,c)
os.makedirs(O,exist_ok=True)
for v,q in pk.items():open(f'{O}/{v}.mp3','wb').write(b''.join(z[1] for z in q.values()))
json.dump(ix,open(f'{O}/index.json','w'),ensure_ascii=False,separators=(',',':'));print(JEU,LG,len(ix),'répliques, manque',manque,'|',round(T/60,1),'min',round(sum(os.path.getsize(f'{O}/{v}.mp3') for v in pk)/1e6,2),'Mo')
