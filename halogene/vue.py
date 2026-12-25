import sys,os,numpy as np,cv2;from PIL import Image
q=sys.argv[1];z=int(sys.argv[2]) if len(sys.argv)>2 else 4;o=np.zeros((6*1024//z,9*1024//z,3),np.uint8);n=1024//z
for j in range(6):
    for i in range(9):
        f=f'bake/{q}_{i}_{j}'
        if os.path.exists(f):o[j*n:j*n+n,i*n:i*n+n]=cv2.resize(np.fromfile(f,np.uint8).reshape(1024,1024,4)[::-1,:,:3],(n,n),interpolation=cv2.INTER_AREA)
Image.fromarray(o).save('/tmp/vue.png')
