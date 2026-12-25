from lib import *
import json
J=R('jp.nds')
def tok(b):
    """testo valido: cp932 a 2 byte, ascii stampabile, 0a, 1b xx"""
    i=0;o='';n=0
    while i<len(b):
        c=b[i]
        if c==0x1b and i+1<len(b) and b[i+1]<0x40: o+='{%02x}'%b[i+1];i+=2
        elif c==0x0a: o+='\n';i+=1
        elif 0x81<=c<=0x9f or 0xe0<=c<=0xfc:
            try: o+=b[i:i+2].decode('cp932')
            except Exception: return None
            i+=2;n+=1
        elif 0x20<=c<0x7f or 0xa1<=c<=0xdf: o+=bytes([c]).decode('cp932');i+=1
        else: return None
    return o if n>=1 else None
def messaggi(d):
    p=0
    while p+4<len(d):
        L=d[p]|d[p+1]<<8
        if 2<=L<=900 and p+2+L<=len(d):
            t=tok(d[p+2:p+2+L])
            if t and (d[p+2]==0x1b or (L>=6 and re.search('[ぁ-んァ-ヶ一-龥]{2}',t))): yield p,L,t;p+=2+L;continue
        p+=1
if __name__=='__main__':
    out=[];tot=0;F={}
    for k in J.id:
        if '/Script/' in k and k.lower().endswith('.dat'):
            d=J[k];m=list(messaggi(d))
            if m: F[k]=m
            cop=sum(L for _,L,_ in m);jp=sum(len(x[0]) for x in re.finditer(rb'(?:[\x81-\x83\x88-\x9f][\x40-\xfc]){4,}',d))
            rest=bytearray(d)
            for p,L,_ in m: rest[p:p+2+L]=bytes(2+L)
            r=[x[0].decode('cp932','ignore') for x in re.finditer(rb'(?:[\x81-\x83\x88-\x9f][\x40-\xfc]){4,}',rest)]
            if r and len(out)<14: out.append((k[-32:],len(r),r[:3]))
    pul=lambda t:re.sub(r'\{..\}','',t)
    print('file',len(F),'messaggi',sum(map(len,F.values())),'unici',len({t for m in F.values() for *_,t in m}),'caratteri unici',sum(len(pul(t)) for t in {t for m in F.values() for *_,t in m}))
    print('non presi',out)
    import collections
    c=collections.Counter()
    for k,m in F.items(): c[k.split('/')[3]]+=len(m) if len(k.split('/'))>3 else 0
    print(c.most_common(60))
    c=collections.Counter(x for m in F.values() for *_,t in m for x in re.findall(r'\{..\}',t));print(c)
    for k in list(F)[40:44]:
        print(k)
        for p,L,t in F[k][:6]: print('  ',p,L,repr(t))
