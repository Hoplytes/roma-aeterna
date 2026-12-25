import numpy as np,cv2,struct,io,sys
from PIL import Image
D='/home/claude/iso/out/data/'
def split(p):
    b=open(p,'rb').read();o=[];i=0
    while i<len(b):n=struct.unpack('<I',b[i+4:i+8])[0]+8;o.append(b[i:i+n]);i+=n
    return o
