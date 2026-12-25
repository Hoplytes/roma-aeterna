import io,numpy as np
from PIL import Image,ImageDraw,ImageFont
def lot(b):
    o=[];i=0
    while i<len(b):n=int.from_bytes(b[i+4:i+8],'little')+8;o.append(b[i:i+n]);i+=n
    return o
for nom,k in(('jour',4),('nuit',0)):
    M=Image.new('RGB',(9216,6144))
    for j in range(6):
        for i in range(9):M.paste(Image.open(io.BytesIO(lot(open(f'out/monde/c{i}_{j}.webp','rb').read())[k])).convert('RGB'),(i*1024,j*1024))
    # Halo doux sur les lumières de nuit
    m=M.crop((1500,330,7750,5330)).resize((2500,2000),Image.LANCZOS)
    if nom=='nuit':
        import cv2
        a=np.asarray(m).astype(np.float32)/255;h=np.clip(a-.45,0,1);g=sum(cv2.GaussianBlur(h,(0,0),s) for s in(3,9,26));a=a*1.12+g*.42;m=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
    m.save(f'/tmp/carte_{nom}.png')
