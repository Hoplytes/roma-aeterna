# charge Chatterbox en gardant la mémoire basse : poids projetés depuis le disque, transformeur en bfloat16
import torch,functools
from pathlib import Path
import chatterbox.mtl_tts as X
def charge_leger(d='/home/claude/voix2/modele'):
    d=Path(d);tl=functools.partial(torch.load,map_location='cpu',weights_only=True,mmap=True)
    ve=X.VoiceEncoder();ve.load_state_dict(tl(d/'ve.pt'));ve.eval()
    with torch.device('meta'):t3=X.T3(X.T3Config.multilingual())
    from safetensors import safe_open;st={}
    with safe_open(str(d/'t3_mtl23ls_v3.safetensors'),'pt') as f:
        for k in f.keys():v=f.get_tensor(k);st[k]=v.to(torch.bfloat16) if v.is_floating_point() and k.startswith('tfmr.') else v.clone();del v
    m=t3.load_state_dict(st,strict=False,assign=True);print('t3',m,flush=True)
    # tampons calculés à la construction (positions tournantes) : à refaire hors meta
    from transformers.models.llama.modeling_llama import LlamaRotaryEmbedding as R
    for n,p in list(t3.named_modules()):
        if isinstance(p,R):
            r=R(config=t3.tfmr.config);par=t3.get_submodule(n.rsplit('.',1)[0]);setattr(par,n.rsplit('.',1)[1],r)
    reste=[n for n,b in list(t3.named_buffers())+list(t3.named_parameters()) if b.is_meta];print('meta',reste,flush=True)
    t3.eval()
    with torch.no_grad():s3=X.S3Gen();s3.load_state_dict(tl(d/'s3gen.pt'));s3.eval()
    for p in list(t3.parameters())+list(s3.parameters())+list(ve.parameters()):p.requires_grad_(False)
    import gc;gc.collect()
    def auto(f):
        def g(*a,**k):
            with torch.autocast('cpu',dtype=torch.bfloat16):return f(*a,**k)
        return g
    t3.inference=auto(t3.inference);est=s3.flow.decoder.estimator;est.forward=auto(est.forward)
    return X.ChatterboxMultilingualTTS(t3,s3,ve,X.MTLTokenizer(str(d/'grapheme_mtl_merged_expanded_v1.json')),'cpu',conds=X.Conditionals.load(d/'conds.pt',map_location='cpu'))
