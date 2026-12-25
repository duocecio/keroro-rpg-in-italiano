import ndspy.codeCompression as cc,glob,textwrap
from ovl import *
from ins import conv,avvolgi
def extra(rom):
    r=rom.r;D={}
    for l in open('ovl_it.txt',encoding='utf-8'):
        l=l.rstrip('\n')
        if l: a,b=l.split('=',1);D[a.replace('/','\n') if '[' not in a else a]=b
    import re as _r
    D={(_r.sub(r'(?<!\[)/(?![^\[\]]*\])','\n',k) if '[' in k else k):v.replace('/','\n') for k,v in D.items()}
    usate=set();n=0
    def fai(d):
        nonlocal n
        d=bytearray(d)
        for p,cap,t in list(stringhe(d)):
            if t in D:
                usate.add(t);b=conv(D[t]).encode('cp932')
                if len(b)>cap: print('OVL lunga',len(b)-cap,D[t]);continue
                d[p:p+cap]=b.ljust(cap,b'\0');n+=1
        # stringhe che il primo passaggio salta
        for t,it in D.items():
            x=t.encode('cp932')+b'\0';p=-1
            if len(x)<8: continue
            while (p:=d.find(x,p+1))>=0:
                if p%4: continue
                cap=(p+len(x)+3)//4*4-p-1;b=conv(it).encode('cp932');usate.add(t)
                if len(b)>cap: print('OVL lunga',len(b)-cap,it);continue
                d[p:p+cap]=b.ljust(cap,b'\0');n+=1
        return bytes(d)
    a=cc.decompress(r.arm9);
    # arm9: codice prima, dati dopo 0x64000
    import ndspy.code
    m=r.loadArm9()
    for s in m.sections:
        s.data=fai(s.data)
    r.arm9=m.save(compress=True)
    ov=r.loadArm9Overlays()
    for i,o in ov.items():
        x=fai(o.data)
        if x!=bytes(o.data):
            o.data=x;r.files[o.fileID]=o.save(compress=o.compressed)
    from ndspy.code import saveOverlayTable
    r.arm9OverlayTable=saveOverlayTable(ov)
    print('stringhe di menu',n,'non usate',[k for k in D if k not in usate])
