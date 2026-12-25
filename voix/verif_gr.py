import json,re,unicodedata,difflib,collections,random,sherpa_onnx as so,soundfile as sf,glob
from scipy.signal import resample_poly
from enregistre_gr import nom,table,CRIS
d=glob.glob('asr/*')[0]+'/';f=lambda k:[x for x in glob.glob(d+f'*{k}*.onnx') if 'int8' in x][0]
R=so.OfflineRecognizer.from_whisper(encoder=f('encoder'),decoder=f('decoder'),tokens=glob.glob(d+'*tokens.txt')[0],language='el',task='transcribe',num_threads=2)
nz=lambda t:re.sub(r'[^α-ω]','',''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c))).replace('ς','σ').replace('ει','ι').replace('οι','ι').replace('η','ι').replace('υ','ι').replace('ω','ο').replace('αι','ε')
T=table();L=json.load(open('repliques.json'))+CRIS;random.seed(2);random.shuffle(L);S=collections.defaultdict(list);n=collections.Counter()
for v,t in L:
    g=T[t]
    if n[v]>=5 or not 25<len(g)<110:continue
    n[v]+=1;x=sf.read(nom(v,g),dtype='float32')[0];s=R.create_stream();s.accept_waveform(16000,resample_poly(x,320,441));R.decode_stream(s);S[v].append((difflib.SequenceMatcher(None,nz(g),nz(s.result.text),False).ratio(),g,s.result.text))
for v,l in sorted(S.items(),key=lambda e:sum(k for k,*_ in e[1])/len(e[1])):w=min(l);print(f'{v:12} {sum(k for k,*_ in l)/len(l):.2f} pire {w[0]:.2f} : {w[1][:80]} -> {w[2][:80]}')
