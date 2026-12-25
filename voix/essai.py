import glob,time,numpy as np
from piper import PiperVoice,SynthesisConfig
D='/home/claude/voix/modeles/'
def voix(n):return PiperVoice.load(glob.glob(D+f'*{n}*/*/*.onnx')[0])
def dit(v,t,s=None,l=1.0,ns=.667,nw=.8):
    c=[a.audio_float_array for a in v.synthesize(t,SynthesisConfig(speaker_id=s,length_scale=l,noise_scale=ns,noise_w_scale=nw,normalize_audio=False))];return np.concatenate(c),v.config.sample_rate
def hauteur(x,sr):
    p=[]
    for i in range(0,len(x)-2048,1024):
        w=x[i:i+2048]
        if (w**2).mean()<1e-3:continue
        c=np.correlate(w,w,'full')[2047:];lo,hi=int(sr/400),int(sr/70);k=lo+c[lo:hi].argmax()
        if c[k]>.4*c[0]:p.append(sr/k)
    return round(float(np.median(p))) if p else 0
if __name__=='__main__':
    for n,sids in(('upmc',(0,1)),('siwis',(None,)),('gilles',(None,))):
        v=voix(n)
        for s in sids:
            t0=time.time();x,sr=dit(v,"Tu respires ! La mer t'a recraché avec les planches de ton navire. Moi, c'est Nérée, pêcheur.",s);print(n,s,sr,round(len(x)/sr,2),'s, calcul',round(time.time()-t0,2),'pic',abs(x).max().round(2),'hauteur',hauteur(x,sr))
