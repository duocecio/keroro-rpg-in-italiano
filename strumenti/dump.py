from estrai import *
import sys
from collections import Counter
pul=lambda t:re.sub(r'\{..\}','',t).replace('\n','/')
def nomi():
    d=J['_Data/Field/System/CharaNameData/CharaName.dat'];p=3;o=[]
    while p<len(d):
        L=d[p];o.append(d[p+1:p+1+L].decode('cp932','replace'));p+=1+L
    return o
N=nomi()
# ruby: conteggio di mezzi-larghezza e ascii gia' usati
if __name__=='__main__':
    print(len(N),list(enumerate(N)))
    C=Counter();sp=Counter();cap=[]
    for k in J.id:
        if '/Field/Script/' in k and k.endswith('.dat'):
            for p,L,t in messaggi(J[k]):
                C.update(c for c in pul(t) if ord(c)<128 or 0xff61<=ord(c)<=0xff9f)
                sp[int.from_bytes(J[k][p-4:p],'little') if 0 else (J[k][p-1],J[k][p-3:p-1].hex())]+=1
                cap.append((L-2)/max(1,len(pul(t))))
    print(C.most_common(80));print(sp.most_common(40))
    cap.sort();print('byte per carattere',cap[len(cap)//10],cap[len(cap)//2],cap[-len(cap)//10])
