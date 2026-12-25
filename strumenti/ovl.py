from lib import *
import ndspy.codeCompression as cc
J=R('jp.nds')
def seg():
    y={'arm9':cc.decompress(J.rom.arm9)}
    for i,o in J.rom.loadArm9Overlays().items(): y[i]=o.data
    return y
def stringhe(d,lo=0):
    """stringhe C allineate a 4, con spazio disponibile"""
    i=lo
    while i<len(d):
        if d[i] and (i==0 or d[i-1]==0):
            e=d.find(b'\0',i)
            if e<0: break
            b=bytes(d[i:e])
            try: t=b.decode('cp932')
            except Exception: t=None
            if t and i%4==0 and re.search('[ぁ-んァ-ヶ一-龥Ａ-Ｚ]',t) and all(c>='\x20' or c in'\n\x1b' for c in t) and not re.search('[\uff61-\uff9f]',t) and len(b)>=4:
                z=e
                while z<len(d) and d[z]==0 and z%4: z+=1
                cap=(e//4+1)*4-1-i
                yield i,cap,t
            i=e+1
        else: i+=1
if __name__=='__main__':
    for n,d in seg().items():
        l=[x for x in stringhe(d) if re.search('[ぁ-んァ-ヶ]{2}|[一-龥]{2}',x[2])]
        print('##',n,len(l))
        for x in l: print(*x[:2],x[2].replace('\n','/').replace('\x1b','{'),sep='|')
