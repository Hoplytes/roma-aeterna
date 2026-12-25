import sherpa_onnx as so,soundfile as sf,json,glob,re,unicodedata,hashlib,difflib,collections
from enregistre import CAST,SR
from scipy.signal import resample_poly
d=glob.glob('asr/*')[0]+'/';f=lambda k:[x for x in glob.glob(d+f'*{k}*.onnx') if 'int8' in x][0]
R=so.OfflineRecognizer.from_whisper(encoder=f('encoder'),decoder=f('decoder'),tokens=glob.glob(d+'*tokens.txt')[0],language='fr',task='transcribe',num_threads=2)
nz=lambda t:re.sub(r'[^a-z0-9 ]',' ',''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('œ','oe').replace('’',' ').replace("'",' ')) if not unicodedata.combining(c))).split()
S=collections.defaultdict(list);L=json.load(open('liste.json'))
import random;random.seed(1);random.shuffle(L);n=collections.Counter()
for v,t in L:
    if n[v]>=5 or len(t)<25:continue
    n[v]+=1;x,sr=sf.read('wav/'+hashlib.md5((v+'|'+t+repr(CAST[v])).encode()).hexdigest()+'.wav',dtype='float32');x=resample_poly(x,320,441);s=R.create_stream();s.accept_waveform(16000,x);R.decode_stream(s);a,b=nz(t),nz(s.result.text);k=difflib.SequenceMatcher(None,' '.join(a),' '.join(b)).ratio();S[v].append((k,t,s.result.text))
for v,l in sorted(S.items(),key=lambda e:sum(k for k,*_ in e[1])/len(e[1])):
    m=sum(k for k,*_ in l)/len(l);w=min(l);print(f'{v:12} {m:.2f}  pire {w[0]:.2f} : {w[1][:70]} -> {w[2][:70]}')
