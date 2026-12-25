import ndspy.rom,re,struct
def names(f,p=''):
    r={f.firstID+i:p+n for i,n in enumerate(f.files)}
    for n,s in f.folders: r.update(names(s,p+n+'/'))
    return r
class R:
    def __init__(s,p):
        s.rom=ndspy.rom.NintendoDSRom.fromFile(p);s.n=names(s.rom.filenames);s.id={v:k for k,v in s.n.items()}
    def __getitem__(s,k): return s.rom.files[s.id[k]]
def hx(d,a=0,n=256):
    for o in range(a,min(len(d),a+n),16):
        b=d[o:o+16];print('%05x'%o,b.hex(' '),b.decode('cp932','replace').translate({i:46 for i in range(32)}))
