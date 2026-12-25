from tab import *
from ins import conv,avvolgi
import textwrap
RIGHE={k:(4,36) for k in TAB};RIGHE['SUPP']=(4,36);RIGHE['ABIL']=(2,16)
for i in range(5): RIGHE['TEC%d'%i]=(2,36)
RIGHE['STRAT']=(3,36)
MESI='Gennaio Febbraio Marzo Aprile Maggio Giugno Luglio Agosto Settembre Ottobre Novembre Dicembre'.split()
OP={'きどうせんし\nガンダム':'Mobile Suit\nGundam','きどうせんし\nＺガンダム':'Zeta Gundam','きどうせんし\nガンダム００８３\nＳＴＡＲＤＵＳＴ\nＭＥＭＯＲＹ':'Gundam 0083\nStardust\nMemory',
'きどうせんし\nガンダム\nだい\u3000０８\u3000ＭＳ\nしょうたい':'Mobile Suit\nGundam\n08th MS Team','ＴＶゲーム':'Videogioco','ガンダム・\nセンチネル':'Gundam Sentinel','きどうせんし\nＺＺガンダム':'Gundam ZZ',
'きどうせんし\nガンダム\nぎゃくしゅうの\nシャア':'Gundam:\nIl contrattacco\ndi Char','しょうせつばん\nきどうせんし\nガンダム':'Romanzo di\nGundam','きどうせんし\nガンダム００８０\nポケットの\nなかの\u3000せんそう':'Gundam 0080\nWar in the\nPocket',
'ガンダムがいでん\nそら、\nせんこうの\nはてに…':'Gundam Gaiden\n(videogioco)','まんが\n「プラモ\n\u3000きょうしろう」':'Manga\nPlamo-Kyoshiro','きどうせんし\nガンダム\nＭＳ\u3000ＩＧＬＯＯ':'Gundam\nMS IGLOO',
'ガンダム\nしんたいけん\n００８７グリーン\nダイバーズ':'Gundam\nGreen Divers','きどうせんし\nガンダムＦ９１':'Gundam F91','きどうせんし\nクロスボーン\nガンダム':'Crossbone\nGundam','∀ガンダム':'Turn A Gundam',
'ガンダム\u3000ぎゃく\nしゅうの\u3000シャア\u3000\nベルトーチカ・チ\nルドレン':"Beltorchika's\nChildren"}
class Coppie:
    """due lettere italiane in un glifo da 12 pixel, disegnate su kanji mai usati dal gioco"""
    def __init__(s,f,usati):
        s.f=f;s.D={};s.lib=[c for c in sorted(f.M) if 0x989f<=c<=0x9ffc and c not in usati and c&255!=0x7f]
        s.wd=f.wid(0x889f)
    def glifi(s,t):
        t=conv(t);t+=' '*(len(t)%2);o=[]
        for i in range(0,len(t),2):
            p=t[i:i+2]
            if p not in s.D:
                c=s.lib.pop(0);g=[[0]*s.f.w for _ in range(s.f.h)]
                for q,ch in enumerate(p):
                    if ch==' ': continue
                    a=s.f.get(ord(ch));l=s.f.wid(ord(ch))[0]
                    mx=max([x for r in a for x in range(6) if r[x]] or [0]);l=min(max(l,0),4-mx) if mx<=4 else 0
                    for y in range(s.f.h):
                        for x in range(6):
                            X=x+6*q+l
                            if a[y][x] and X<s.f.w: g[y][X]=1
                s.f.put(c,g,(0,11,12));s.D[p]=s.f.M[c]
            o.append(s.D[p])
        return o
def metti(cp,d,o,n,t):
    g=cp.glifi(t)
    if len(g)>n: print('NOME lungo',len(conv(t)),t);return
    d[o:o+2*n]=struct.pack('<%dH'%n,*(g+[0]*(n-len(g))))
def testo(t,cap,mr,w,cosa):
    r=avvolgi(t.replace('/','\\'),w);r=[x.replace('\\','/') for x in r];b=conv('\n'.join(r)).encode('cp932')
    if len(r)>mr or max(map(len,r))>w or len(b)>=cap: print('DESCR',cosa,len(r),'righe',r)
    return b[:cap-1].ljust(cap,b'\0')
def tabelle(rom,font):
    usati=set()
    for k in J.id:
        if k.startswith('_Data') and k.endswith('.dat') and len(J[k])<3000000:
            d=J[k]
            for m in re.finditer(rb'[\x98-\x9f][\x40-\xfc]',bytes(d)): usati.add(m[0][0]<<8|m[0][1])
    # il filtro sui byte e' prudente: se restano pochi posti si usa quello sui messaggi
    cp=Coppie(font,usati)
    if len(cp.lib)<600:
        u=set()
        for k in J.id:
            if '/Script/' in k and k.lower().endswith('.dat'):
                for p,L,t in messaggi(J[k]):
                    for c in t:
                        try: b=c.encode('cp932')
                        except: continue
                        if len(b)==2: u.add(b[0]<<8|b[1])
        cp=Coppie(font,u)
    F={}
    def f(k):
        if k not in F: F[k]=bytearray(rom.r.files[J.id[k]])
        return F[k]
    lib=len(cp.lib)
    for k in TAB:
        a,n,dn,no,b,m,o=TAB[k];A=f(S+a+'.dat');B=f(S+b+'.dat');vis=set();jp={x[0]:x for x in leggi(k)}
        for l in open('rec2/%s.txt'%k,encoding='utf-8'):
            if not l.strip(): continue
            i,nome,t=l.rstrip('\n').split('|');i=int(i);vis.add(i);q=i*n
            mr,w=RIGHE[k];z=testo(t,dn,mr,w,(k,i));A[q:q+dn]=z
            if no: A[q+no:q+no+36]=conv(nome).encode('cp932').ljust(36,b'\0')
            if k=='GUARD':
                g=jp[i][2];an,me=re.search('(\\d+)年(\\d+)月',g.translate({0xff10+x:48+x for x in range(10)})).groups();op=OP[g.split('とうじょう\n')[1]]
                A[q+dn:q+dn+256]=testo(f"Uscita:/{MESI[int(me)-1]} {an}//Appare in:/".replace('/','\n')+op,256,9,18,(k,i,'b')) if 0 else conv(f"Uscita:\n{MESI[int(me)-1]} {an}\n\nAppare in:\n{op}").encode('cp932').ljust(256,b'\0')
            metti(cp,B,2+i*m+o,8,nome)
        if len(vis)!=len(jp): print(k,'mancano',set(jp)-vis)
    A=f(S+'StrategyData/StrategyInfo.dat');B=f(S+'StrategyData/StrategyData.dat')
    for l in open('rec2/STRAT.txt',encoding='utf-8'):
        i,nome,t=l.rstrip('\n').split('|');i=int(i);q=i*236
        A[q:q+200]=testo(t,200,3,36,('STRAT',i))
        if i: A[q+200:q+236]=conv(nome).encode('cp932').ljust(36,b'\0')
        metti(cp,B,2+48*i if i<5 else 244+36*(i-5),17,nome)
    N=dict(l.rstrip('\n').split('=',1) for l in open('nemici.txt',encoding='utf-8') if l.strip())
    E=f('_Data/Battle/Enemy/EnemyData.dat')
    for i in range(len(E)//644):
        q=8+i*644;n=gl(E[q:])
        if n in N: metti(cp,E,q,8,N[n])
        else: print('nemico senza nome',i,n)
    M=dict(l.rstrip('\n').split('=',1) for l in open('mappe.txt',encoding='utf-8') if l.strip())
    for x in ('DungeonID','EventID','TownID'):
        d=f('_Data/Field/System/MapID/%s.dat'%x);p=4
        for i in range(d[0]):
            L=d[p]|d[p+1]<<8;t=bytes(d[p+2:p+2+L]).split(b'\0')[0].decode('cp932')
            if t in M:
                b=conv(M[t]).encode('cp932')
                if len(b)>L: print('MAPPA lunga',L,M[t])
                else: d[p+2:p+2+L]=b.ljust(L,b'\0')
            else: print('mappa?',t)
            p+=2+L
    for k,d in F.items(): rom.r.files[J.id[k]]=bytes(d)
    print('tabelle: coppie disegnate',len(cp.D),'su',lib)
    return cp
