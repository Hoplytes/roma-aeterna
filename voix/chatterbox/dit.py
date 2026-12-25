import sys,os,time,warnings,logging;warnings.filterwarnings('ignore');logging.disable(logging.INFO)
sys.path.insert(0,'/home/claude/voix2/gh/src')
import torch,soundfile as sf,numpy as np;torch.set_num_threads(2)
from pathlib import Path
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
import inspect
_l=torch.load
def charge():
    k={'t3_model':'v3'} if 't3_model' in inspect.signature(C.from_local).parameters else {}
    return C.from_local(Path('/home/claude/voix2/modele'),'cpu',**k)
def ref(n):
    import glob;return glob.glob(f'/home/claude/voix2/ref/{n}_*_enhanced.wav')[0]
def dit(m,t,lang,v,ex=.6,cfg=.5,temp=.8,graine=1):
    torch.manual_seed(graine);w=m.generate(t,language_id=lang,audio_prompt_path=ref(v),exaggeration=ex,cfg_weight=cfg,temperature=temp);return w.squeeze().numpy(),m.sr
if __name__=='__main__':
    t0=time.time();m=charge();print('chargé',round(time.time()-t0));t0=time.time()
    x,sr=dit(m,"Ah, ça respire ! Je t'avais rangé dans le bac à réparer. J'ai bien fait.",'fr','4193');sf.write('essai1.wav',x,sr);print('audio',round(len(x)/sr,1),'s, calcul',round(time.time()-t0),'s')
