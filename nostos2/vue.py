# assemble des tuiles brutes : vue.py quoi i0 i1 j0 j1 [x y w h]
import sys,numpy as np;from PIL import Image
q,i0,i1,j0,j1=sys.argv[1],*map(int,sys.argv[2:6]);o=Image.new('RGB',((i1-i0)*1024,(j1-j0)*1024))
for j in range(j0,j1):
  for i in range(i0,i1):o.paste(Image.fromarray(np.fromfile(f'/home/claude/nostos2/bake/{q}_{i}_{j}',np.uint8).reshape(1024,1024,4)[::-1,:,:3].copy()),((i-i0)*1024,(j-j0)*1024))
if len(sys.argv)>6:x,y,w,h=map(int,sys.argv[6:10]);o=o.crop((x,y,x+w,y+h))
if o.width>2100:o=o.resize((2048,2048*o.height//o.width),1)
o.save('/tmp/b2.png')
