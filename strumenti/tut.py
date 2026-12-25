from tab import *
def leggi_t(d):
    p=1;o=[]
    for _ in range(d[0]):
        h=bytes(d[p:p+8]);p+=8;n=d[p];p+=1;L=[]
        for _ in range(n):
            c=d[p];p+=1;L.append(struct.unpack('<%dH'%c,d[p:p+2*c]));p+=2*c
        r=d[p];p+=1;R=[]
        for _ in range(r):
            x,y,c=d[p:p+3];p+=3+2*c;R.append((x,y,c))
        o.append((h,L,R))
    return o,p
if __name__=='__main__':
    for f in ('01','02','03'):
        d=J['_Data/Battle/Tutorial/%s.dat'%f];o,p=leggi_t(d);print('#',f,len(o),p,len(d))
        for i,(h,L,R) in enumerate(o): print(i,h.hex(),[len(x) for x in L],'/'.join(''.join(INV.get(g,'?') for g in x) for x in L))
