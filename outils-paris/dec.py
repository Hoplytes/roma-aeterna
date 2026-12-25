import gzip,struct,numpy as np
def dec(p):
    b=gzip.open(p).read();o=4+8;t={}
    n,sp=struct.unpack_from('<Bf',b,o);o+=5
    t['h']=np.frombuffer(b,'<u2',n*n,o).reshape(n,n)/100;o+=n*n*2
    t['c']=np.frombuffer(b,'u1',n*n,o).reshape(n,n);o+=n*n
    c,=struct.unpack_from('<i',b,o);o+=4;t['pr']=[]
    for _ in range(c):
        k,z0,z1,nr=struct.unpack_from('<BHHB',b,o);o+=6;rs=[]
        for _ in range(nr):
            m,=struct.unpack_from('<H',b,o);o+=2
            rs.append(np.frombuffer(b,'<i2',m*2,o).reshape(m,2)/10);o+=m*4
        m,=struct.unpack_from('<H',b,o);o+=2+m*6
        t['pr'].append((k,z0/100,z1/100,rs))
    c,=struct.unpack_from('<i',b,o);o+=4;t['rd']=[]
    for _ in range(c):
        f,w,m=struct.unpack_from('<BHH',b,o);o+=5
        p_=np.frombuffer(b,'<i2',m*2,o).reshape(m,2)/10;o+=m*4;z=None
        if f&1: z=np.frombuffer(b,'<u2',m,o)/100;o+=m*2
        t['rd'].append((f&1,f>>1,w/10,p_,z))
    t['tail']=o
    return t,b
