import sys,json,base64,io;from cuire import *;from PIL import Image
L=json.loads(sys.argv[1]);cell=int(sys.argv[2]);z=int(sys.argv[3])
with sync_playwright() as p:
    b,g=page(p,'galerie.html');u=g.evaluate('([l,c])=>G_.vue(l,c)',[L,cell]);b.close()
im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB');im.resize((im.width*z,im.height*z),0).save('/tmp/g.png')
