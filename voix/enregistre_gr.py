# voix grecques : mêmes personnages, même index (clé = texte français affiché)
import json,os,hashlib,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from enregistre import re_,N,IR,SR,mp3,CRIS
from essaigr import moteur,ditg
from grec import table
# numéro de voix (0-4 femmes, 5-9 hommes), taille, débit, écho, grain
CG={'pecheur':(9,1,1,0,0),'pretresse':(2,1,1.04,.10,0),'artemis':(3,.95,1.12,.40,0),'oracle':(4,.95,1.14,.30,0),'ariane':(0,1,1.05,0,0),'minotaure':(6,.80,1.2,.28,.15),'poseidon':(9,.86,1.12,.30,.1),'berger':(8,1.10,.95,0,0),'marchande':(1,1.02,.95,0,0),'taverniere':(4,1.03,.94,0,0),'acteur':(5,1.05,1.04,.12,0),'sphinx':(2,.84,1.14,.4,0),'ombre':(0,.88,1.18,.5,0),'forgeron':(6,.93,1,0,.1),'hoplite':(5,.98,.93,0,0),'paysan':(8,.94,1.04,0,0),'citoyen':(5,.93,.98,0,0),'philosophe':(9,1.05,1.12,0,0),'recit':(6,1.02,1.1,.14,0),'citoyenne':(3,1,.98,0,0),'porteuse':(1,.96,1,0,0),'enfant':(1,1.22,1,0,0),'fillette':(3,1.27,1.02,0,0),'marchand':(7,1.07,.92,0,0),'musicien':(8,1.18,1.04,0,0),'pirate':(7,.98,.93,0,.1),'capitaine':(7,.89,1.02,0,.12)}
nom=lambda v,g:'wav/gr_'+hashlib.md5((v+'|'+g+repr(CG[v])).encode()).hexdigest()+'.wav'
def fait(m,v,g):
    s,h,l,e,gr=CG[v];x,sr=ditg(m,g.replace('…','...'),s,1/(l*h),12);x=resample_poly(x,1,2).astype(np.float32);x=re_(x,h*(sr/2)/SR);k=np.where(abs(x)>.008)[0];x=x[max(0,k[0]-400):k[-1]+1200]
    if gr:x=(1-gr*.5)*x+gr*.5*np.tanh(x*5)*.35
    if e:n=len(x)+N;F=2**int(np.ceil(np.log2(n)));w=np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(IR,F),F)[:n]*.5;x=np.pad(x,(0,N))*(1-e*.35)+w*e;k=np.where(abs(x)>.004)[0];x=x[:k[-1]+200]
    x=x/(np.sqrt((x[abs(x)>.02]**2).mean())+1e-6)*.13;x=np.tanh(x*1.1)/1.1;f=min(200,len(x));x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);return x
if __name__=='__main__':
    O='/home/claude/nostos/out/voix/el/';os.makedirs(O,exist_ok=True);T=table();L=json.load(open('repliques.json'))+CRIS;ix={};pk={};S=0;m=None
    for v,t in L:
        w=nom(v,T[t])
        if os.path.exists(w):x=sf.read(w,dtype='float32')[0]
        else:m=m or moteur();x=fait(m,v,T[t]);sf.write(w,x,SR)
        b=mp3(x);p=pk.setdefault(v,bytearray());ix[v+'|'+t]=[len(p),len(b),round(len(x)/SR,2)];p+=b;S+=len(x)/SR
    for v,b in pk.items():open(O+v+'.mp3','wb').write(b)
    json.dump(ix,open(O+'index.json','w'),ensure_ascii=False,separators=(',',':'));print(len(L),'répliques',round(S/60,1),'min',round(sum(map(len,pk.values()))/1e6,2),'Mo')
