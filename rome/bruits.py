# bruitages du combat : de vrais enregistrements du domaine public (CC0), découpés, superposés, puis rangés bout à bout dans out/son/combat.mp3 et combat.json.
# « python3 bruits.py » ; télécharge une fois les sources dans bake/bruits/. Chaque coup réunit une attaque brève, un corps, un grave, puis une traîne.
import json,os,subprocess,sys,urllib.request,wave
from concurrent.futures import ThreadPoolExecutor
import numpy as np
ICI=os.path.dirname(os.path.abspath(__file__));SRC=ICI+'/bake/bruits/';OUT=ICI+'/out/son/';HF='https://huggingface.co/datasets/Fhrozen/FSD50k/resolve/main/';SR=44100
os.makedirs(SRC,exist_ok=True);os.makedirs(OUT,exist_ok=True)
def prend(ch,f):
    if not os.path.exists(SRC+f):open(SRC+f,'wb').write(urllib.request.urlopen(HF+ch,timeout=90).read())
_c={}
def lit(k):
    if k not in _c:
        w=wave.open(SRC+k+'.wav');assert w.getframerate()==SR;_c[k]=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).mean(1)/32768
    return _c[k]
def filtre(x,hp=0,lp=0):
    n=len(x)+4096;F=np.fft.rfft(x,n);f=np.fft.rfftfreq(n,1/SR)+1e-9
    if hp:F*=1/np.sqrt(1+(hp/f)**4)
    if lp:F*=1/np.sqrt(1+(f/lp)**4)
    return np.fft.irfft(F,n)[:len(x)]
# un morceau : t instant approché dans la source, d durée, g niveau, r vitesse (moins de 1 : plus grave), q retard, cale : colle l'attaque à zéro
def c(k,t=0,d=.4,g=1,r=1,hp=0,lp=0,q=0,cale=1,fin=.6):
    x=lit(k);i=int(t*SR)
    if cale:
        v=np.abs(x[max(0,i-900):i+int(.12*SR)]);s=max(0,i-900)+int(np.argmax(v>.3*v.max()));i=max(0,s-60)
    y=x[i:i+int(d*r*SR)+1].copy();n=int(len(y)/r);y=np.interp(np.arange(n)*r,np.arange(len(y)),y);y=filtre(y,hp,lp);y/=np.abs(y).max()+1e-9
    m=int(n*fin);y[-m:]*=np.linspace(1,0,m)**2;y[:40]*=np.linspace(0,1,40);return int(q*SR),y*g
# le grave : un choc qui descend, un peu saturé pour s'entendre aussi sur de petites enceintes
def grave(f0,f1,d,g=1,q=0,sat=2.2):
    t=np.arange(int(d*SR))/SR;f=f1+(f0-f1)*np.exp(-t/(d*.16));y=np.tanh(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/(d*.30))*sat)/np.tanh(sat);y*=np.minimum(1,t/.0015)*np.linspace(1,0,len(t))**.5;return int(q*SR),y*g*.62
# équilibre : un peu moins de grave profond, qui mange la place, un peu plus de corps et de mordant
def egal(x):
    n=len(x)+4096;F=np.fft.rfft(x,n);f=np.fft.rfftfreq(n,1/SR)+1e-9;lf=np.log2(f);b=lambda m,w:np.exp(-((lf-np.log2(m))/w)**2);dB=-7/(1+(f/115)**4)+3.5*b(230,.9)+7*b(3000,1.3);return np.fft.irfft(F*10**(dB/20),n)[:len(x)]
def mele(*l,pic=.89,pousse=1.6,eq=1):
    n=max(q+len(y) for q,y in l);x=np.zeros(n)
    for q,y in l:x[q:q+len(y)]+=y
    x=egal(x)if eq else filtre(x,hp=130);x=np.tanh(x*pousse/np.abs(x).max())/np.tanh(pousse);return x*pic
STAB=[('e411743',t) for t in(.28,.48,.70,.94)];KUNG=[('d209392',.33),('d209490',.33),('d209627',.33),('d210897',.39)];SPLAT=['d402402','d360942','e159663','d361030'];TETE=[('d416886',.08),('d416889',.03),('d416890',.09)];OS=[('e403642',.13),('e403643',.05),('e403644',.16),('e403645',.13)]
CLASH=['d326841','d326838','d326848','d326782'];TONNEAU=[('d340496',t) for t in(.52,1.08,3.42,6.54)];ACIER=[('d340493',t) for t in(.8,2.58,3.14,6.48)];BOIS=[('d386222',t) for t in(3.0,8.92,12.04,15.0)]
E=[('d427972',.62,.28,1.0),('d427972',11.76,.24,1.0),('d427972',9.22,.34,1.0),('d218894',2.32,.28,1.0),('d218895',9.74,.30,.96),('d218895',5.76,.34,.96)]
def recettes():
    R={}
    # tranchant dans la chair : la pointe de l'attaque, le corps du coup, la chair, le grave
    R['lame']=[mele(c(*STAB[i],d=.12,g=.85,hp=900),c(*KUNG[i],d=.22,g=1,lp=5200),c(SPLAT[i],.03,d=.26,g=.42,hp=350,q=.012),c('d326800',0,d=.10,g=.13,hp=3200),grave(150,56,.19,1.2)) for i in range(4)]
    R['lameL']=[mele(c(*STAB[i],d=.14,g=.9,hp=700),c(*KUNG[i+1],d=.34,g=1,r=.84),c('d348243',.02,d=.34,g=.7,r=.9),c(*OS[i],d=.24,g=.42,hp=500,q=.018),c(SPLAT[(i+1)%4],.03,d=.5,g=.6,r=.86,q=.022),grave(130,38,.42,1.05),pousse=2.1) for i in range(3)]
    # contondant : sourd, court, avec l'os qui cède
    R['masse']=[mele(c(*TETE[i],d=.2,g=1),c('d348243' if i%2 else 'd348244',.02,d=.3,g=.95,r=.92),c(['d346695','d346692','d187136'][i],[.65,.49,.37][i],d=.26,g=.55,lp=1800),c(*OS[i+1],d=.16,g=.30,hp=700,q=.014),grave(125,44,.30,1.05),pousse=1.9) for i in range(3)]
    R['masseL']=[mele(c(*TETE[i],d=.22,g=1,r=.85),c('d71274',.10,d=.5,g=.9,r=.86),c('d348243',.02,d=.45,g=.8,r=.78),c(*OS[i],d=.34,g=.72,r=.88,hp=300,q=.016),c(SPLAT[(i+2)%4],.03,d=.4,g=.38,r=.8,q=.03),grave(115,31,.62,1.25),pousse=2.4) for i in range(3)]
    # par-dessus, quand la cible porte une armure
    R['armure']=[mele(c(*ACIER[i],d=.26,g=1,hp=260),c('d164561',.24,d=.3,g=.5,r=.9),c('d386213',.05,d=.3,g=.35,q=.02),pic=.7) for i in range(4)]
    # lame arrêtée par une lame, coup arrêté par le bouclier de Livia
    R['bloc']=[mele(c(CLASH[i],0,d=.42,g=.75,r=.9),c(*TONNEAU[i],d=.24,g=.7,lp=2600),c(*KUNG[i],d=.14,g=.5,lp=1500),grave(170,70,.16,.6)) for i in range(4)]
    R['blocL']=[mele(c(CLASH[i+1],0,d=.7,g=.7,r=.74),c(*TONNEAU[i],d=.4,g=1,r=.78,lp=3200),c('d348243',.02,d=.3,g=.8,r=.85),grave(130,42,.42,1.1),pousse=2.0) for i in range(3)]
    R['ecu']=[mele(c(*BOIS[i],d=.22,g=1,r=.8,lp=4200),c(*TONNEAU[i],d=.34,g=.8,r=.86,lp=3000),c(*ACIER[i],d=.18,g=.28,hp=900),grave(150,58,.24,.95),pousse=1.8) for i in range(4)]
    R['ecuL']=[mele(c(*BOIS[i],d=.3,g=1,r=.64),c(*TONNEAU[i+1],d=.5,g=1,r=.66),c('d71274',.10,d=.4,g=.7,r=.9),grave(120,34,.55,1.25),pousse=2.3) for i in range(2)]
    # parade : claire, longue, au-dessus de tout le reste, avec un choc net dessous
    R['parade']=[mele(c(a,0,d=1.15,g=1,fin=.9),c('d319529',.02,d=1.6,g=.42,r=b,fin=.95),c('d386109',0,d=.7,g=.5,r=1.1,fin=.9),c(*KUNG[i],d=.16,g=.55),grave(190,52,.34,.9)) for i,(a,b) in enumerate([('d326795',1.0),('d326851',1.06)])]
    R['brise']=[mele(c(*TONNEAU[i+1],d=.6,g=1,r=.62),c(['d183451','d183453'][i],[.63,1.0][i],d=.4,g=.8,r=.85),c('d386213',.05,d=.6,g=.6,r=.8,q=.03),c('d71274',.1,d=.45,g=.8,r=.8),grave(120,30,.7,1.3),pousse=2.2) for i in range(2)]
    # coup critique en deux temps : la lame entre, puis ressort
    R['perce']=[mele(c(*STAB[i],d=.16,g=1,hp=500),c('d259559',[.2,1.06][i],d=.1,g=.35,hp=1500),c(*KUNG[i+2],d=.36,g=1,r=.72),c(SPLAT[1+2*i],.03,d=.5,g=.6,r=.72,q=.015),c(*OS[i],d=.3,g=.4,q=.03),grave(115,30,.75,1.35),pousse=2.4) for i in range(2)]
    R['arrache']=[mele(c('d402402',.03,d=.5,g=1,r=.9),c('e403646',.27,d=.4,g=.6,r=.85),c('d361030',.03,d=.6,g=.8,r=[.95,.84][i],q=.03),grave(100,45,.25,.5),pic=.75) for i in range(2)]
    R['ecrase']=[mele(c(*TETE[i],d=.25,g=1,r=.7),c('e403646',.27,d=.5,g=1,r=.78,q=.01),c(*OS[i],d=.4,g=.8,r=.72,q=.05),c('d71274',.1,d=.6,g=1,r=.7),c('e159663',.12,d=.5,g=.7,r=.7,q=.02),grave(105,27,.85,1.5),pousse=2.6) for i in range(2)]
    # l'air fendu, avant le choc
    R['air']=[mele(c(k,0,d=d,g=1,r=r,cale=0,fin=.5),pic=.5,pousse=1,eq=0) for k,d,r in(('d395266',.40,1),('d395265',.45,1),('d60024',.45,1.05))]
    R['airL']=[mele(c(k,t,d=.6,g=1,r=r,cale=0,fin=.4),pic=.62,pousse=1.2,eq=0) for k,t,r in(('d380488',2.4,.8),('d380488',5.0,.76))]
    R['airM']=[mele(c(k,0,d=.55,g=1,r=r,lp=2600,cale=0,fin=.45),pic=.62,pousse=1.2,eq=0) for k,r in(('d395264',.70),('d192054',.62),('d395265',.66))]
    # le corps tombe
    R['corps']=[mele(c(k,t,d=.6,g=1,r=.9),grave(110,42,.25,.6),pic=.8) for k,t in(('d346695',.65),('d346693',.8),('d187136',.37))]
    R['mailles']=[mele(c('d386213',.05,d=.7,g=1,r=r),pic=.6) for r in(.82,.92)]
    # voix : courtes
    R['cri']=[mele(c(k,t,d=d,g=1,r=r,cale=0,fin=.3),pic=.62,pousse=1.2,eq=0) for k,t,d,r in E]
    R['agonie']=[mele(c('d345450',.10,d=.85,g=1,r=.9,cale=0,fin=.6),pic=.6,pousse=1.2),mele(c('d256603',3.64,d=.5,g=1,r=.88,cale=0,fin=.4),pic=.62,pousse=1.2),mele(c('d256603',6.98,d=.5,g=1,r=.84,cale=0,fin=.4),pic=.62,pousse=1.2)]
    R['livia']=[mele(c(k,.06,d=.34,g=1,cale=0,fin=.35),pic=.62,pousse=1.2) for k in('d242622','d242623')]
    R['corde']=[mele(c('e394185',.11,d=.3,g=1),c(*BOIS[0],d=.12,g=.5,hp=300),grave(200,80,.12,.5),pic=.8)]
    return R
if __name__=='__main__':
    src=open(__file__).read();import re;ids=sorted(set(re.findall(r"'([de]\d{4,6})'",src)));info={}
    for s in('dev','eval'):prend(f'metadata/{s}_clips_info_FSD50K.json',s+'.json');d=json.load(open(SRC+s+'.json'));info.update({s[0]+k:v for k,v in d.items()})
    for k in ids:assert 'publicdomain/zero' in info[k]['license'],k
    with ThreadPoolExecutor(8) as x:list(x.map(lambda k:prend(f"clips/{'dev' if k[0]=='d' else 'eval'}/{k[1:]}.wav",k+'.wav'),ids))
    R=recettes();T=np.zeros(int(.25*SR));T[int(.1*SR):int(.1*SR)+30]=.95;L=[T];n=len(T)-int(.1*SR);ix={}
    for k,l in R.items():
        ix[k]=[]
        for x in l:ix[k].append([round(n/SR,5),round(len(x)/SR,4)]);z=np.zeros(int(.05*SR));L+=[x,z];n+=len(x)+len(z)
    x=(np.clip(np.concatenate(L),-1,1)*32767).astype('<i2');w=wave.open(SRC+'combat_.wav','w');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(x.tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',SRC+'combat_.wav','-c:a','libmp3lame','-b:a','160k',OUT+'combat.mp3'],check=True);json.dump(ix,open(OUT+'combat.json','w'),separators=(',',':'))
    open(OUT+'SOURCES.txt','w').write("Bruitages du combat : montages d'enregistrements places dans le domaine public (CC0 1.0) par leurs auteurs sur freesound.org,\nobtenus par le jeu de donnees FSD50K.\n\n"+''.join(f"{info[k]['title'].strip()} - {info[k]['uploader']} - https://freesound.org/s/{k[1:]}/\n" for k in ids))
    print(len(ids),'sources',sum(map(len,R.values())),'sons',round(n/SR,1),'s',os.path.getsize(OUT+'combat.mp3')//1024,'Ko')
    for k,l in R.items():
        for y in l:
            F=np.abs(np.fft.rfft(y,1<<17))**2;f=np.fft.rfftfreq(1<<17,1/SR);b=[F[(f>=a)&(f<z)].sum()/F.sum() for a,z in((0,120),(120,500),(500,2500),(2500,20000))];p=np.abs(y);print(f'{k:8}',f'{len(y)/SR:.2f}s attaque {np.argmax(p>.7*p.max())/SR*1000:5.1f} ms  grave/bas/milieu/aigu',[round(float(q),2) for q in b],'rms50',round(float(np.sqrt((y[:2205]**2).mean())),2))
