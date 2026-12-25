import sys;from PIL import Image
o,*l=sys.argv[1:];im=Image.new('RGB',(2000,580*((len(l)+1)//2)))
for i,n in enumerate(l): im.paste(Image.open(f'/tmp/{n}.png').convert('RGB').resize((1000,580)),(i%2*1000,i//2*580))
im.save(o,quality=90)
