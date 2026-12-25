import struct
class Font:
    def __init__(s,d):
        s.d=bytearray(d);i=d.find(b'PLGC');s.w,s.h,s.sz,s.base,s.mw,s.bpp,_=struct.unpack('<BBHbbBB',d[i+8:i+16]);s.g=i+16
        i=d.find(b'HDWC');s.wa,s.wb,_=struct.unpack('<HHI',d[i+8:i+16]);s.W=i+16
        s.M={};i=0
        while (i:=d.find(b'PAMC',i))>=0:
            z,a,b,t,_,_=struct.unpack('<IHHHHI',d[i+4:i+20]);q=d[i+20:i+4+z]
            if t==0:
                f=struct.unpack('<H',q[:2])[0];s.M.update({c:f+c-a for c in range(a,b+1)})
            elif t==1:
                for n,c in enumerate(range(a,b+1)):
                    g=struct.unpack('<H',q[2*n:2*n+2])[0]
                    if g!=65535:s.M[c]=g
            i+=4
    def wid(s,c): g=s.M[c];return struct.unpack('bBb',s.d[s.W+3*g:s.W+3*g+3])
    def px(s,b):
        t=i=0
        while i<len(b):
            c=b[i]
            if c==0x1b: i+=2;continue
            if 0x81<=c<=0x9f or c>=0xe0: c=c<<8|b[i+1];i+=1
            i+=1
            if c in s.M: t+=s.wid(c)[2]
        return t
    def get(s,c):
        o=s.g+s.M[c]*s.sz;b=int.from_bytes(s.d[o:o+s.sz],'big');n=s.sz*8
        return [[b>>(n-1-y*s.w-x)&1 for x in range(s.w)] for y in range(s.h)]
    def put(s,c,g,wd=None):
        o=s.g+s.M[c]*s.sz;n=s.sz*8;b=0
        for y in range(s.h):
            for x in range(s.w):
                if g[y][x]: b|=1<<(n-1-y*s.w-x)
        s.d[o:o+s.sz]=b.to_bytes(s.sz,'big')
        if wd: s.d[s.W+3*s.M[c]:s.W+3*s.M[c]+3]=struct.pack('bBb',*wd)
