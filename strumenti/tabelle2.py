from tabelle import *
import guida
ETI="""Cura leggera
Cura media
Cura forte
Danni lievi
Danni medi
Danni forti
Avvelena
Confusione
Immobilizza
Rimanda i colpi
Ruba PV
Blocca oggetti
Doppio taglio
Cura gli stati
Annulla potenziam.
Attacco giù
Difesa giù
Velocità giù
Critici giù
Attacco su
Difesa su
Velocità su
Critici su
Antiveleno
Anticonfusione
Toglie riflesso
Toglie blocco
Azzera tutto""".split('\n')
def parti(s): return [x.replace('\1','//') for x in s.replace('//','\1').split('/')]
def carte(rom,cp):
    q='_Data/CardGame/dat/CardMessageList.dat';d=bytes(J[q]);n=d[0]
    H=struct.pack('<I',n);P=b'';base=8*n
    T={int(l.split('|')[0]):l.rstrip('\n').split('|')[1] for l in open('carte_msg.txt',encoding='utf-8')}
    for i in range(n):
        g,_=struct.unpack('<II',d[4+8*i:12+8*i]);r=parti(T[i])
        lung=max(len(re.sub('<u>','x'*14,re.sub('<[pewlad]>','x'*12,x))) for x in r)
        if len(r)>4 or lung>38: print('CARTE msg',i,len(r),lung)
        H+=struct.pack('<II',g,base+len(P));z=conv('\n'.join(r)).encode('cp932')+b'\0';P+=z+bytes(-len(z)%4)
    rom.r.files[J.id[q]]=H+P;print('messaggi carte',len(d),'->',len(H+P))
    q='_Data/CardGame/dat/CardData.dat';d=bytearray(rom.r.files[J.id[q]])
    for l in open('carte.txt',encoding='utf-8'):
        i,nm,t=l.rstrip('\n').split('|',2);i=int(i);o=4+216*i;r=(parti(t)+['','',''])[:3]
        if len(parti(t))>3: print('CARTA righe',i)
        z=conv(nm).encode('cp932')
        if len(z)>16: print('CARTA nome',nm)
        d[o+2:o+2+17]=z[:16].ljust(17,b'\0');metti(cp,d,o+0x16,8,nm)
        for j,x in enumerate(r):
            e=conv(x).encode('cp932')
            if len(e)>36: print('CARTA lunga',i,len(e),x)
            d[o+0x54+37*j:o+0x54+37*j+37]=e[:36].ljust(37,b'\0')
    for i,x in enumerate(ETI):
        e=conv(x).encode('cp932')
        if len(e)>18: print('ETI',x)
        d[0x7c14+25*i+1:0x7c14+25*i+25]=e.ljust(24,b'\0')
    rom.r.files[J.id[q]]=bytes(d)
SOLE=["...........",".....#.....",".#.......#.","....###....","...#####...",".#.#####.#.","...#####...","....###....",".#.......#.",".....#.....","..........."]
LUNA=["...........","....###....","...###.....","..###......","..###......","..###......","..####...#.","...######..","....####...","...........","..........."]
def tutto(rom,f):
    cp=tabelle(rom,f);carte(rom,cp)
    rom.r.files[J.id['_Data/GuideBook/dat/GuideData.dat']]=guida.costruisci(conv)
    for c,g in (('光',SOLE),('闇',LUNA)):
        b=c.encode('cp932');f.put(b[0]<<8|b[1],[[int(x=='#') for x in r] for r in g])
    print('coppie totali',len(cp.D))
import tut
def tutorial(rom,cp):
    T={};k=None
    for l in open('tut_it.txt',encoding='utf-8'):
        l=l.rstrip('\n')
        if l[0]=='#': k=l[1:];T[k]=[]
        else: T[k].append(l.split('/'))
    for f,t in T.items():
        q='_Data/Battle/Tutorial/%s.dat'%f;o,p=tut.leggi_t(J[q]);assert len(o)==len(t),(f,len(o),len(t))
        b=bytes([len(o)])
        for i,((h,L,R),r) in enumerate(zip(o,t)):
            b+=h+bytes([len(r)])
            for x in r:
                g=cp.glifi(x);m=18 if h[2]==8 else 10
                if len(g)>m: print('TUT',f,i,len(conv(x)),x)
                b+=bytes([len(g)])+struct.pack('<%dH'%len(g),*g)
            b+=b'\0'
        rom.r.files[J.id[q]]=b
def mosse(rom,cp):
    M=dict(l.rstrip('\n').split('=',1) for l in open('mosse.txt',encoding='utf-8'))
    for i in range(5):
        it={int(l.split('|')[0]):l.split('|')[1] for l in open('rec2/TEC%d.txt'%i,encoding='utf-8') if l.strip()}
        for n,a,*_ in leggi('TEC%d'%i): M.setdefault(a,it[n])
    q='_Data/Battle/Enemy/EnemyData.dat';d=bytearray(rom.r.files[J.id[q]]);J0=bytes(J[q])+bytes(99);n=0
    for i in range(248):
        for k in range(10):
            o=8+i*644+272+36*k;x=gl(J0[o:o+16])
            if x and '?' not in x: metti(cp,d,o,8,M[x]);n+=1
    rom.r.files[J.id[q]]=bytes(d);print('mosse dei nemici',n)
_t=tutto
def tutto(rom,f):
    global carte
    _c=carte
    def carte2(rom,cp): _c(rom,cp);tutorial(rom,cp);mosse(rom,cp)
    carte=carte2;_t(rom,f)
