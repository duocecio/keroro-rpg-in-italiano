import sys,glob,textwrap
from dump import *
from font import Font
AC=dict(zip('àèéìòùÈ','{|}~^`_'))
FF=Font(J['_Data/Font/Font.NFTR'])
BK=dict(zip('àèéìòùÈ',[('a','g'),('e','g'),('e','a'),('i','g'),('o','g'),('u','g'),('E','g')]))
def accenti(f):
    for c,(b,t) in BK.items():
        g=[r[:] for r in f.get(ord(b))]
        if c=='È':
            g=[[0]*11,[0]*11]+[[1]*5+[0]*6,[1]+[0]*10,[1]+[0]*10,[1]*5+[0]*6,[1]+[0]*10,[1]+[0]*10,[1]+[0]*10,[1]*5+[0]*6]+[[0]*11]
            g[0][1]=1;g[1][2]=1   # accento
            g[0]=[0,1,0]+[0]*8
        elif c=='ì':
            g=[[0]*11 for _ in range(11)]
            for y in range(4,10): g[y][1]=1
            g[1][0]=1;g[2][1]=1
        else:
            a=[(0,1),(1,2)] if t=='g' else [(0,3),(1,2)]
            for y,x in a: g[y][x]=1
        w=f.wid(ord(b))
        if c=='ì': w=(2,2,6)
        f.put(ord(AC[c]),g,w)
def conv(t):
    for a,b in (('À','A'),('Ì','I'),('Ò','O'),('Ù','U'),('É','E'),('ï','i'),('ö','o'),('ó','o'),('í','i'),('á','a'),('ú','u'),('ç','c'),('ü','u'),('’',"'"),('“','"'),('”','"'),('…','...'),('–','-'),('ê','e')): t=t.replace(a,b+"'" if a.isupper() else b)
    t=re.sub(r'\bPV\b','HP',re.sub(r'\bPM\b','MP',t))
    return re.sub(r'<(\d)>',lambda m:'\x1b\x12\x1b'+chr(int(m[1])),''.join(AC.get(c,c) for c in t))
def avvolgi(t,w=40):
    if '/' in t: return t.split('/')
    n=-(-len(t)//w)
    for k in range(w-12,w+1):          # righe bilanciate
        r=textwrap.wrap(t,k,break_long_words=False,break_on_hyphens=False)
        if len(r)<=max(n,1) : return r
    return textwrap.wrap(t,w,break_long_words=False,break_on_hyphens=False)
def _K(x):
    global _KK
    if not _KK: _KK={k[13:]:k for k in J.id if '/Script/' in k}
    return _KK[x]
_KK={}
def carica():
    import json,os
    RR=json.load(open('lotti.json')) if os.path.exists('lotti.json') else []
    T={}
    for f in sorted(glob.glob('it/*.txt')):
        k=None
        for l in open(f,encoding='utf-8'):
            l=l.rstrip('\n')
            if l.startswith('#'): k='_Data/'+l[1:]
            elif l and k is None:
                o,t=l.split('|',1);T[('_Data/'+('Field/Script/' if 0 else '')+RR[int(o)][0] if 0 else _K(RR[int(o)][0]),RR[int(o)][1])]=t
            elif l:
                o,t=l.split('|',1);T[(k,int(o))]=t
    return T
def applica(rom,T=None,verb=True):
    T=T or carica();err=[];mem={};usati=set();fatti=0;tot=0
    def codifica(t,L,capo,mr,w=38):
        r=avvolgi(t,w);s='\n'.join(r);b=conv(s).encode('cp932')
        if capo: b=b'\x1b\x13'+b
        if len(r)>mr: return None,'righe %d'%len(r)
        if max(map(len,r))>w: return None,'larga'
        if len(b)>L: return None,'lunga +%d'%(len(b)-L)
        return b+bytes(L-len(b)),''
    F={k:(bytearray(J[k]),list(messaggi(J[k]))) for k in J.id if '/Script/' in k and k.lower().endswith('.dat')}
    for k,(d,m) in F.items():
        for p,L,t in m:
            if (k,p) in T: mem.setdefault(t,T[(k,p)]);usati.add((k,p))
    for z in set(T)-usati: err.append((z,'offset inesistente'))
    for k,(d,m) in F.items():
        ch=0
        for p,L,t in m:
            tot+=1
            it=T.get((k,p),mem.get(t))
            if it is None: continue
            b,e=codifica(it,L,b'\x1b\x13' in d[p+2:p+2+L],4 if 'ScriptMovie' in k else max(2,t.count('\n')+1),40 if 'ScriptMovie' in k else 38)
            if b is None: err.append((k[13:],p,L-2,e,it));continue
            d[p+2:p+2+L]=b;ch=1;fatti+=1
        if ch: rom.r.files[J.id[k]]=bytes(d)
    NM=dict(l.rstrip('\n').split('=',1) for l in open('nomi.txt',encoding='utf-8'))
    q='_Data/ScriptMovie/Script/000.dat';d=bytearray(rom.r.files[J.id[q]])
    for a,b in NM.items():
        x=a.encode('cp932');y=b.encode()
        if len(y)<=len(x)and len(x)>3: d=d.replace(bytes([len(x)])+x,bytes([len(x)])+y.ljust(len(x)))
    rom.r.files[J.id[q]]=bytes(d)
    q='_Data/Field/System/CharaNameData/CharaName.dat';o=J[q];z=bytearray(o[:3])
    manc=[n for n in N if n not in NM];assert not manc,manc
    for n in N: y=NM[n].encode();z+=bytes([len(y)])+y
    print('nomi',len(o),'->',len(z));rom.r.files[J.id[q]]=bytes(z).ljust(len(o),b'\0')
    print('tradotte',fatti,'su',tot,'| errori',len(err))
    for e in err: print(e)
if __name__=='__main__':
    import ndspy.rom
    class O: pass
    rom=O();rom.r=ndspy.rom.NintendoDSRom.fromFile('jp.nds')
    applica(rom)
    from scelte import applica_scelte;applica_scelte(rom)
    f=Font(rom.r.files[J.id['_Data/Font/Font.NFTR']]);accenti(f)
    from tabelle2 import tutto;tutto(rom,f)
    rom.r.files[J.id['_Data/Font/Font.NFTR']]=bytes(f.d)
    from ins2 import extra;extra(rom)
    rom.r.saveToFile('it.nds')
