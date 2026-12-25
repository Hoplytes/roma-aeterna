import hashlib,json,re,subprocess,os,io,sys,numpy as np,cv2
import warnings;warnings.filterwarnings('ignore')
from essai import voix,dit
SR=22050;J,P,S=('upmc',0),('upmc',1),('siwis',None)
# voix, taille (hauteur et timbre), débit, effets
CAST={'ferraille':(P,.84,1.08,{'g':.1}),'luciole':(S,1.30,.98,{'e':.18}),'pixel':(J,1.03,.90,{}),'mamba':(J,.84,1.04,{'g':.12}),'vipere':(P,.95,.92,{'g':.14}),'vapeur':(J,.82,1.06,{'e':.10}),'seve':(S,.95,1.12,{}),'strobo':(P,1.05,.94,{'n':.85}),'goliath':(P,.72,1.25,{'e':.3,'g':.2}),'seraphin':(P,.93,1.10,{'e':.45}),'ohana':(S,.90,1.12,{}),'turbo':(P,1.12,.86,{}),'bouillon':(P,.86,.98,{}),'rivet':(J,.92,.94,{}),'lola':(S,.88,1.18,{'e':.5}),'androide':(S,.98,1.02,{'r':.4}),'salarie':(P,1.02,.98,{}),'salariee':(S,1.04,.97,{}),'punk':(P,1.09,.92,{}),'encapuche':(P,.94,1.02,{}),'imper':(J,1.04,1.02,{}),'moine':(P,.88,1.16,{'e':.2}),'vieux':(P,.83,1.14,{}),'habitue':(P,.86,1.12,{}),'cadre':(P,1.0,.96,{}),'fetarde':(J,1.10,.92,{}),'gamin':(J,1.27,1.0,{}),'gamine':(S,1.34,1.02,{}),'vigile':(P,.90,1.0,{'e':.08,'g':.1}),'recit':(P,.96,1.12,{'e':.14})}
CRIS=[['vipere',t] for t in('Fais-lui les poches !','Ça sent le coursier !','Mords-le !','Tu t’es trompé d’adresse !','Encore une livraison !')]+[['mamba',t] for t in('Personne ne touche à ma clé.','Mordez !')]+[['seraphin','J’augmente mes tarifs.']]
M={};mod=lambda n:M.setdefault(n,voix(n)) if n in M else M.setdefault(n,voix(n))
def prop(t):
    t=t.replace('’',"'").replace('«','').replace('»','').replace('…','...').replace(' cr.',' crédits').replace('QUOI ?','Quoi ?').replace('J\'ENTENDS RIEN','J\'entends rien').replace('OUI, MOI AUSSI','Oui, moi aussi').replace('Bzzt','bzit').replace('J.','J ')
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
    if fx.get('r'):x=x*(1-fx['r'])+x*np.sin(2*np.pi*92*np.arange(len(x))/SR)*fx['r']*1.6
    if fx.get('e'):n=len(x)+N;F=2**int(np.ceil(np.log2(n)));w=np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(IR,F),F)[:n]*.5;x=np.pad(x,(0,N))*(1-fx['e']*.35)+w*fx['e'];k=np.where(abs(x)>.004)[0];x=x[:k[-1]+200]
    x=x/ (np.sqrt((x[abs(x)>.02]**2).mean())+1e-6)*.13;x=np.tanh(x*1.1)/1.1;f=min(200,len(x));x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);return x
def mp3(x):return subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','40k','-f','mp3','-'],input=x.astype(np.float32).tobytes(),capture_output=True,check=True).stdout
if __name__=='__main__':
    O='/home/claude/halogene/out/voix/';os.makedirs(O,exist_ok=True);os.makedirs('wav',exist_ok=True);L=json.load(open('repliques_h.json'))+CRIS;ix={};pk={};T=0
    import soundfile as sf
    for i,(v,t) in enumerate(L):
        w=f'wav/'+hashlib.md5((v+'|'+t+repr(CAST[v])).encode()).hexdigest()+'.wav'
        if os.path.exists(w):x=sf.read(w,dtype='float32')[0]
        else:x=fait(v,t);sf.write(w,x,SR)
        b=mp3(x);p=pk.setdefault(v,bytearray());ix[v+'|'+t]=[len(p),len(b),round(len(x)/SR,2)];p+=b;T+=len(x)/SR
    for v,b in pk.items():open(O+v+'.mp3','wb').write(b)
    json.dump(ix,open(O+'index.json','w'),ensure_ascii=False,separators=(',',':'));json.dump(L,open('liste_h.json','w'));print(len(L),'répliques',round(T/60,1),'min',round(sum(map(len,pk.values()))/1e6,2),'Mo')
