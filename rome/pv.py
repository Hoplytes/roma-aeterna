from cuire import *;from PIL import Image;import numpy as np
with sync_playwright() as p:
    b,g=page(p,'sprites.html');o=Image.new('RGB',(1300,620),(38,34,52));x=10
    for n,z in(('nox',4),('nox_p',4)):
        r=g.evaluate("(n)=>{const d=DEFS()[n],K=20/12,o=[];const w=Math.ceil(d.w*K),h=Math.ceil(d.h*K);for(const [i,a] of n==='nox'?[[0,3],[2,3],[0,4],[0,2],[0,7]]:[[0,0]]){o.push([w,h,Array.from(PHOTO(G=>d.f(G,i,a),w,h,Math.ceil(d.ax*K),Math.ceil(d.ay*K)))])}return o}",n)
        for k,(w,h,a) in enumerate(r):im=Image.fromarray(np.array(a,np.uint8).reshape(h,w,4)).resize((w*z//(1 if n=='nox_p' else 2),h*z//(1 if n=='nox_p' else 2)),0);o.paste(im,(x,20),im);x+=im.width+6
    o.save('/tmp/s.png');b.close()
