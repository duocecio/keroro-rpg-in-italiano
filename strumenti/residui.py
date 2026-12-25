from lib import *
import collections
I=R('it.nds')
rx=re.compile(rb'(?:[\x81-\x84\x88-\x97][\x40-\xfc]|\x1b[\x00-\x3f]|[0-9A-Za-z!?]){2,}')
def res(k):
    d=bytes(I[k])
    for m in rx.finditer(d):
        t=m[0].decode('cp932','ignore')
        if len(re.findall('[ぁ-んァ-ヶ]',t))>=2 or len(re.findall('[一-龥]',t))>=3 and re.search('[ぁ-ん]',t): yield m.start(),len(m[0]),re.sub('\x1b.','~',t),d[max(0,m.start()-6):m.start()]
if __name__=='__main__':
    C=collections.defaultdict(list)
    for k in sorted(I.id):
        if k.startswith('_Data') and '/Script/' in k and k.lower().endswith('.dat'):
            for p,L,t,pre in res(k): C[t].append((k[13:],p,L,pre.hex(' ')))
    print(len(C))
    for t,v in sorted(C.items(),key=lambda x:-len(x[1])): print(len(v),v[0][2],t[:70],v[0][0][-30:],v[0][1],v[0][3])
