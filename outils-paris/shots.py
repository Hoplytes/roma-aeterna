import sys;sys.path.insert(0,'/home/claude/tools')
import isotest,http.server
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a):super().__init__(*a,directory='/home/claude/iso/out2')
    def log_message(s,*a):pass
isotest.Q=Q
from isotest import *
from PIL import Image
def grille(n,cols=2,w=1280,h=720,pre='/tmp/w'):
    r=-(-n//cols);o=Image.new('RGB',(w*cols,h*r))
    for i in range(n):o.paste(Image.open(f'{pre}{i+1}.png').convert('RGB'),(i%cols*w,i//cols*h))
    o.save('/tmp/s.png')
