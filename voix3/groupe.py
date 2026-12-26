# génération groupée : plusieurs répliques avancent ensemble, les poids du modèle ne sont lus qu'une fois par pas
import torch,torch.nn.functional as F
from chatterbox.mtl_tts import punc_norm,drop_invalid_tokens,S3GEN_SR,S3_TOKEN_RATE
from transformers.generation.logits_process import RepetitionPenaltyLogitsProcessor
@torch.inference_mode()
def jetons(m,items,graine,mx=700):
    # items : (texte, langue, conds, cfg, température)
    t3=m.t3;hp=t3.hp;E=[]
    for t,lg,c,cf,te in items:
        x=m.tokenizer.text_to_tokens(punc_norm(t),language_id=lg);x=torch.cat([x,x]);x=F.pad(F.pad(x,(1,0),value=hp.start_text_token),(0,1),value=hp.stop_text_token).long()
        e,_=t3.prepare_input_embeds(t3_cond=c.t3,text_tokens=x,speech_tokens=torch.full((2,1),hp.start_speech_token),cfg_weight=.5)
        b=t3.speech_emb(torch.tensor([[hp.start_speech_token]]))+t3.speech_pos_emb.get_fixed_embedding(0);E.append(torch.cat([e,torch.cat([b,b])],1))
    B=len(items);L=max(e.shape[1] for e in E);D=E[0].shape[2];X=torch.zeros(2*B,L,D);A=torch.zeros(2*B,L,dtype=torch.long)
    for i,e in enumerate(E):n=e.shape[1];X[i,L-n:]=e[0];X[B+i,L-n:]=e[1];A[i,L-n:]=1;A[B+i,L-n:]=1
    P=(A.cumsum(1)-1).clamp(min=0);cf=torch.tensor([i[3] for i in items])[:,None];te=torch.tensor([i[4] for i in items])[:,None];G=torch.Generator().manual_seed(graine)
    rp=RepetitionPenaltyLogitsProcessor(penalty=1.2);ids=torch.full((B,1),hp.start_speech_token);fini=torch.zeros(B,dtype=torch.bool);past=None;pos=P;inp=X.to(torch.bfloat16);S=hp.stop_speech_token
    for k in range(mx):
        o=t3.tfmr(inputs_embeds=inp,past_key_values=past,attention_mask=A,position_ids=pos,use_cache=True,return_dict=True);past=o.past_key_values
        with torch.autocast('cpu',dtype=torch.bfloat16):lo=t3.speech_head(o.last_hidden_state[:,-1])
        lo=lo.float();l=lo[:B]+cf*(lo[:B]-lo[B:]);l=rp(ids,l)/te;p=torch.softmax(l,-1);p=p.masked_fill(p<.05*p.max(-1,keepdim=True).values,0);n=torch.multinomial(p,1,generator=G)
        n[fini]=S;ids=torch.cat([ids,n],1);fini|=n[:,0]==S
        if fini.all():break
        e=t3.speech_emb(n)+t3.speech_pos_emb.get_fixed_embedding(k+1);inp=torch.cat([e,e]).to(torch.bfloat16);A=torch.cat([A,torch.ones(2*B,1,dtype=torch.long)],1);pos=pos[:,-1:]+1
    R=[]
    for i in range(B):
        r=ids[i,1:];z=(r==S).nonzero();R.append(r[:z[0,0]+1] if len(z) else r)
    return R
@torch.inference_mode()
def son(m,tok,c):
    t=drop_invalid_tokens(tok);
    if t.numel()<3:return torch.zeros(2400).numpy()
    w,_=m.s3gen.inference(speech_tokens=t,ref_dict=c.gen);w=w.squeeze(0).float().numpy();return w[:max(1,int(t.shape[-1])-1)*(S3GEN_SR//S3_TOKEN_RATE)]
