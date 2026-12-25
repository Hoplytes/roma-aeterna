import numpy as np,sys;from PIL import Image
m,i0,i1,j=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);a=[np.fromfile(f'bake/{m}_{i}_{j}',np.uint8).reshape(1024,1024,4)[::-1,:,:3] for i in range(i0,i1)];im=Image.fromarray(np.hstack(a))
if len(sys.argv)>5:im=im.crop(tuple(map(int,sys.argv[5:9])));im=im.resize((im.width*2,im.height*2),0)
im.save('/tmp/b.png')
