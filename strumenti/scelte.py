from tab import *
from ins import conv
RX=re.compile(b"[\x36\x6a\xb3]",re.S)
def scelte(d):
    """comando 36 n + n indici + n stringhe con lunghezza di 1 byte"""
    d=bytes(d);p=0
    while (m:=RX.search(d,p)):
        p=m.start()
        n=d[p+1] if p+1<len(d) else 0
        if 2<=n<=8:
            q=p+2+n;o=[]
            for _ in range(n):
                L=d[q] if q<len(d) else 0
                t=tok(d[q+1:q+1+L]) if 2<=L<=40 else None
                if not t: break
                o.append((q,L,t));q+=1+L
            if len(o)==n: yield from o;p=q;continue
        p+=1
def applica_scelte(rom):
    S_={}
    for l in open('scelte.txt',encoding='utf-8'):
        if l.strip(): a,b=l.rstrip('\n').split('=',1);S_[a]=b
    n=0;man={}
    for k in J.id:
        if '/Script/' in k and k.lower().endswith('.dat'):
            d=bytearray(rom.r.files[J.id[k]]);ch=0
            for q,L,t in scelte(J[k]):
                t=re.sub(r'\{..\}','',t)
                if t in S_:
                    b=conv(S_[t]).encode('cp932')
                    if len(b)>L: print('SCELTA lunga',L,S_[t]);continue
                    d[q+1:q+1+L]=b.ljust(L,b'\0');n+=1;ch=1
                else: man.setdefault(t,(k[-28:],q,L))
            if k.endswith('Dn_05/Idx_09/Event.dat'):
                for L,p,s in ((0x77,0x2a1,"...u...n...a......t...o...r...t...a...\n......f...r...a...g...o...l...e......"),(0x4b,0x676,"......a......h......i......")):
                    assert d[p]==L,(hex(p),d[p]);d[p+2:p+2+L]=s.encode().ljust(L,b'\0');ch=1
            if k.endswith('ScriptMovie/Script/000.dat'):
                d=d.replace(b'\x0c'+'アナウンサー'.encode('cp932'),b'\x0cAnnunciatore');ch=1
            if ch: rom.r.files[J.id[k]]=bytes(d)
    print('scelte',n,'mancano',man)
