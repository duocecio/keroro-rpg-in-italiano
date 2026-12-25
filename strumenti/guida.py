from tab import *
GD=bytes(J['_Data/GuideBook/dat/GuideData.dat'])
def zs(b): return b.split(b'\0')[0].decode('cp932','replace')
def voci():
    o=[]
    for i in range(60):
        a,n,t,p=struct.unpack('<HH32sI',GD[4+40*i-0:44+40*i]) if 0 else struct.unpack('<HH32sI',GD[4+40*i:44+40*i])
        pg=[]
        for j in range(n):
            c,q=struct.unpack('<II',GD[p+8*j:p+8*j+8])
            pg.append([(struct.unpack('<HH',GD[q+132*r:q+132*r+4]),zs(GD[q+132*r+4:q+132*r+132])) for r in range(c)])
        o.append((a,zs(t),pg))
    return o
if __name__=='__main__':
    m=0;L=set()
    out=[]
    for a,t,pg in voci():
        out.append(f'#{a}|{t}')
        for g in pg:
            L|={x[0][1] for x in g};m=max(m,max(x[0][0] for x in g),0)
            y=-1;s=''
            for (yy,_),x in g:
                s+=('¶' if yy>y+1 else '')+('/' if s else '')+x;y=yy
            out.append(s.replace('\u3000','').replace('<default>','</>').replace('。',''))
    print(m,L,max(len(re.sub('<.*?>','',x).encode('cp932')) for *_,pg in voci() for g in pg for _,x in g))
    print(sorted({z for *_,pg in voci() for g in pg for _,x in g for z in re.findall('<.*?>',x)}))
    open('L.txt','w').write('\n'.join(out))
def avv(s,w=36):
    """a capo contando le icone come 2 caratteri; i tag di colore non contano"""
    lung=lambda x:len(re.sub(r'<(?:red|blue|default)>','',re.sub(r'<(?:pad|arrow|icon|reg|fly|main|mania)[^>]*>','##',x)).encode('cp932','replace'))
    r=[]
    for par in s.replace('</>','<default>').split('/'):
        if not par: r.append('');continue
        a=''
        for w1 in re.split(' ',par):
            if a and lung(a+' '+w1)>w: r.append(a);a=w1
            else: a=a+' '+w1 if a else w1
        r.append(a)
    # chiude il colore a fine riga
    o=[];c=''
    for x in r:
        y=c+x
        t=re.findall('<(red|blue|default)>',y);c='<%s>'%t[-1] if t and t[-1]!='default' else ''
        o.append(y+('<default>' if c else ''))
    return o
def costruisci(conv):
    V=voci();T=[]
    for l in open('guida_it.txt',encoding='utf-8'):
        l=l.rstrip('\n')
        if l.startswith('#'): T.append([l[1:],[]])
        elif l: T[-1][1].append(l)
    assert len(T)==60
    b=bytearray(GD[:4]);tit=b'';p1=4+40*60;pag=[]
    NP=[]
    for (a,t,pg),(ti,ip) in zip(V,T):
        x=[];im=None
        for s in ip:
            if s[0]=='@': im=s[1:];continue
            r=avv(s);R=[]
            if im: R=[(0,0,im)]+[(4+i,1,y) for i,y in enumerate(r)];im=None
            else: R=[(i,1,y) for i,y in enumerate(r) if y]
            if R[-1][0]>7: print('GUIDA righe',ti,R[-1][0]+1,s[:40])
            x.append(R)
        if len(x)!=len(pg): print('GUIDA pagine',ti,len(pg),len(x))
        NP.append(x)
    n=sum(map(len,NP));pr=p1;pl=p1+8*n;H=b'';P=b'';L=b''
    for (a,t,pg),(ti,_),x in zip(V,T,NP):
        z=conv(ti).encode('cp932')
        if len(z)>23: print('GUIDA titolo',ti,len(z))
        H+=struct.pack('<HH32sI',a,len(x),z,pr);pr+=8*len(x)
        for R in x:
            P+=struct.pack('<II',len(R),pl)
            for y,f,s in R:
                e=conv(s).encode('cp932')
                if len(e)>126: print('GUIDA riga lunga',len(e),s)
                L+=struct.pack('<HH128s',y,f,e);pl+=132
    return bytes(b)+H+P+L
