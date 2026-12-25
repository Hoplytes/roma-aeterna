import sherpa_onnx as so,soundfile as sf,json,glob,re,unicodedata,difflib,subprocess,sys,numpy as np
from scipy.signal import resample_poly
src=open('lot.py').read();ns={};exec(src[src.index('L=['):src.index("if __name__")],ns);L=ns['L']
d=glob.glob('/home/claude/voix/asr/*')[0]+'/';f=lambda k:[x for x in glob.glob(d+f'*{k}*.onnx') if 'int8' in x][0];Rs={}
def rec(l):
    if l not in Rs:Rs[l]=so.OfflineRecognizer.from_whisper(encoder=f('encoder'),decoder=f('decoder'),tokens=glob.glob(d+'*tokens.txt')[0],language=l,task='transcribe',num_threads=2)
    return Rs[l]
nz=lambda t:re.sub(r'\W+',' ',''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('œ','oe')) if not unicodedata.combining(c))).strip()
def lit(x,sr,l):
    r=rec(l);s=r.create_stream();s.accept_waveform(16000,resample_poly(x,16000,sr).astype(np.float32));r.decode_stream(s);return s.result.text
def var(x,sr):
    p=[];n=int(sr*.05)
    for i in range(0,len(x)-2*n,n//2):
        w=x[i:i+n]
        if (w**2).mean()<2e-4:continue
        c=np.fft.irfft(abs(np.fft.rfft(w,2*n))**2)[:n];lo,hi=int(sr/420),int(sr/65);k=lo+c[lo:hi].argmax()
        if c[k]>.5*c[0]:p.append(sr/k)
    p=np.array(p);m=np.median(p);q=12*np.log2(p/m);return round(float(np.percentile(q,90)-np.percentile(q,10)),1)
def ancien(v,t,lg):
    b='/home/claude/nostos/out/voix/el/' if lg=='el' else '/home/claude/halogene/out/voix/';ix=json.load(open(b+'index.json'));k=v+'|'+t
    if k not in ix:return None
    o,n,_=ix[k];raw=open(b+v+'.mp3','rb').read()[o:o+n];y=subprocess.run(['ffmpeg','-v','error','-i','-','-f','f32le','-ar','24000','-ac','1','-'],input=raw,capture_output=True).stdout;return np.frombuffer(y,np.float32)
if __name__=='__main__':
    H=json.load(open('/home/claude/nostos/out/voix/el/index.json'))
    for n,la,v,t,_,ex,cf in L:
        lg={'it':'la'}.get(la,la);A=None
        if la=='fr':A=ancien(n,t,'fr')
        if la=='el':
            k=[k for k in H if k.startswith({'el_neree':'pecheur|Tu respires','el_ariane':'ariane|Je tisse'}[n])];A=ancien(*k[0].split('|',1),'el') if k else None
        if A is not None:sf.write(f'test/{n}_0.wav',A,24000);print(n,'AVANT variation',var(A,24000))
        for g in(1,2):
            x,sr=sf.read(f'test/{n}_{g}.wav',dtype='float32');s=lit(x,sr,lg);print(n,g,'mots',round(difflib.SequenceMatcher(None,nz(t),nz(s)).ratio(),2),'variation',var(x,sr),'|',s)
