import time,os,shutil
from huggingface_hub import hf_hub_download,list_repo_files
def pr(r,f,**k):
    for n in range(8):
        try:return hf_hub_download(r,f,**k)
        except Exception as e:print('attente',f[-40:],str(e)[:80],flush=True);time.sleep(20*(n+1))
for f in ['ve.pt','t3_mtl23ls_v3.safetensors','t3_mtl23ls_v2.safetensors','s3gen.pt','s3gen_v3.pt','grapheme_mtl_merged_expanded_v1.json','conds.pt','Cangjie5_TC.json']:
    print(f,pr('ResembleAI/chatterbox',f,local_dir='modele'),flush=True)
for f in [f for f in list_repo_files('kyutai/tts-voices') if f.startswith('cml-tts/fr/') and f.endswith('_enhanced.wav')]:
    d='ref/'+os.path.basename(f)
    if not os.path.exists(d):shutil.copy(pr('kyutai/tts-voices',f),d);time.sleep(1.5)
print('FINI',flush=True)
