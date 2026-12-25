import sherpa_onnx as so,glob,numpy as np,time,soundfile as sf,sys
from essai import hauteur
B=glob.glob('/tmp/sup/*/')[0]
def moteur(th=2):
    c=so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=B+'duration_predictor.int8.onnx',text_encoder=B+'text_encoder.int8.onnx',vector_estimator=B+'vector_estimator.int8.onnx',vocoder=B+'vocoder.int8.onnx',tts_json=B+'tts.json',unicode_indexer=B+'unicode_indexer.bin',voice_style=B+'voice.bin'),num_threads=th))
    return so.OfflineTts(c)
def ditg(m,t,sid,speed=1.0,pas=10):
    g=so.GenerationConfig();g.sid=sid;g.speed=speed;g.num_steps=pas;g.extra={'lang':'el'}
    a=m.generate(t,g);return np.asarray(a.samples,np.float32),a.sample_rate
if __name__=='__main__':
    m=moteur();print(m.num_speakers,m.sample_rate)
    for s in range(m.num_speakers):
        t0=time.time();x,sr=ditg(m,"Αναπνέεις! Η θάλασσα σε ξέβρασε μαζί με τις σανίδες του καραβιού σου. Εγώ είμαι ο Νηρέας, ψαράς.",s);sf.write(f'/tmp/g{s}.wav',x,sr);print(s,round(len(x)/sr,2),'s calcul',round(time.time()-t0,2),'hauteur',hauteur(x[::2],sr//2),'pic',abs(x).max().round(2))
