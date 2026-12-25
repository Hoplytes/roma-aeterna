import hashlib,json,re,subprocess,os,io,sys,numpy as np,cv2
import warnings;warnings.filterwarnings('ignore')
from essai import voix,dit
SR=22050;J,P,S=('upmc',0),('upmc',1),('siwis',None)
# voix, taille (hauteur et timbre), débit, effets
CAST={'pecheur':(P,.90,1.06,{}),'pretresse':(S,.97,1.06,{'e':.10}),'artemis':(S,.93,1.12,{'e':.42}),'oracle':(J,.90,1.14,{'e':.30}),'ariane':(J,1.0,1.06,{}),'minotaure':(P,.79,1.22,{'e':.28,'g':.15}),'poseidon':(P,.83,1.14,{'e':.30,'g':.1}),'berger':(P,1.13,.95,{}),'marchande':(S,1.07,.95,{}),'taverniere':(J,.95,.95,{}),'acteur':(P,1.06,1.05,{'n':.85,'e':.12}),'sphinx':(J,.80,1.15,{'e':.4}),'ombre':(S,.86,1.2,{'e':.55}),'forgeron':(P,.82,1.0,{'g':.12}),'hoplite':(P,.96,.92,{}),'paysan':(P,.87,1.05,{}),'citoyen':(P,1.03,.98,{}),'philosophe':(P,.86,1.14,{}),'recit':(P,.98,1.12,{'e':.14}),'citoyenne':(S,1.03,.98,{}),'porteuse':(J,1.05,1.0,{}),'enfant':(J,1.27,1.0,{}),'fillette':(S,1.34,1.02,{}),'marchand':(P,.93,.92,{}),'musicien':(P,1.16,1.04,{}),'pirate':(P,.94,.95,{'g':.1}),'capitaine':(P,.87,1.04,{'g':.12})}
CRIS=[['pirate',t] for t in("À l'abordage !","Attrapez-le !","Par ici la monnaie !","Tu vas nourrir les poissons !","Encore un héros !")]+[['capitaine',t] for t in("Personne ne touche à ma chouette !","À moi, les gars !","Bien joué, moussaillon.")]
M={};mod=lambda n:M.setdefault(n,voix(n)) if n in M else M.setdefault(n,voix(n))
def prop(t):
    t=t.replace('’',"'").replace('«','').replace('»','').replace('…','...').replace(' dr.',' drachmes').replace('J.','J ')
    t=re.sub(r'\bMA\b','ma',t).replace('RENDRE','rendre').replace('QUI OSE ?','Qui ose ?').replace("Aïe","aille");return re.sub(r'\s+',' ',t).strip()
rng=np.random.default_rng(3);N=int(SR*1.6);IR=rng.standard_normal(N)*np.exp(-np.arange(N)/SR*3.4);IR=np.convolve(IR,np.ones(6)/6,'same');IR[:int(.02*SR)]=0;IR/=np.sqrt((IR**2).sum())
def re_(x,f):n=int(len(x)/f);return np.interp(np.arange(n)*f,np.arange(len(x)),x).astype(np.float32)
def fait(v,t):
    (m,s),h,l,fx=CAST[v];out=[]
    for ph in re.split(r'(?<=[.!?])\s+(?=[A-ZÀÉÔÊ«L])',prop(t)):
        if not re.search(r'\w',ph):continue
        x,sr=dit(mod(m),ph,s,l*h,fx.get('n',.667));x=re_(x,h*sr/SR);k=np.where(abs(x)>.012)[0]
        if len(k):x=x[max(0,k[0]-400):k[-1]+900]
        out+= [x,np.zeros(int(SR*(.24 if ph[-1] in'.!?' else .14)),np.float32)]
    x=np.concatenate(out)
    if fx.get('g'):g=fx['g'];y=re_(x,.5)[:len(x)] if 0 else x;x=(1-g*.5)*x+g*.5*np.tanh(y*5)*.35
    if fx.get('e'):n=len(x)+N;F=2**int(np.ceil(np.log2(n)));w=np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(IR,F),F)[:n]*.5;x=np.pad(x,(0,N))*(1-fx['e']*.35)+w*fx['e'];k=np.where(abs(x)>.004)[0];x=x[:k[-1]+200]
    x=x/ (np.sqrt((x[abs(x)>.02]**2).mean())+1e-6)*.13;x=np.tanh(x*1.1)/1.1;f=min(200,len(x));x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);return x
def mp3(x):return subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','40k','-f','mp3','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout
if __name__=='__main__':
    O='/home/claude/nostos/out/voix/';os.makedirs(O,exist_ok=True);os.makedirs('wav',exist_ok=True);L=json.load(open('repliques.json'))+CRIS;ix={};pk={};T=0
    import soundfile as sf
    for i,(v,t) in enumerate(L):
        w=f'wav/'+hashlib.md5((v+'|'+t+repr(CAST[v])).encode()).hexdigest()+'.wav'
        if os.path.exists(w):x=sf.read(w,dtype='float32')[0]
        else:x=fait(v,t);sf.write(w,x,SR)
        b=mp3(x);p=pk.setdefault(v,bytearray());ix[v+'|'+t]=[len(p),len(b),round(len(x)/SR,2)];p+=b;T+=len(x)/SR
    for v,b in pk.items():open(O+v+'.mp3','wb').write(b)
    json.dump(ix,open(O+'index.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(L,open('liste.json','w'));print(len(L),'répliques',round(T/60,1),'min',round(sum(map(len,pk.values()))/1e6,2),'Mo')
