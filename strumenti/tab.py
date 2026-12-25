from dump import *
from font import Font
import struct
f0=Font(J['_Data/Font/Font.NFTR']);INV={}
for c,g in f0.M.items(): INV[g]=(bytes([c>>8,c&255]) if c>255 else bytes([c])).decode('cp932','replace')
S='_Data/System/'
# info: file, dim record, dim desc, offset nome (o None) ; data: file, dim record, offset nome
TAB={'ITEM':('ItemData/ItemInfo',236,200,200,'ItemData/ItemData',36,0),'ARMI':('WeaponData/WeaponInfo',236,200,200,'WeaponData/WeaponData',32,0),
'EVENTI':('EventItemData/EventItemInfo',236,200,200,'EventItemData/EventItemData',28,0),'MATER':('MaterialData/MaterialInfo',236,200,200,'MaterialData/MaterialData',24,0),
'RICETTE':('RecipeData/RecipeInfo',236,200,200,'RecipeData/RecipeData',52,0),'SUPP':('SupportData/SupportInfo',236,200,200,'SupportData/SupportData',28,0),
'CODICI':('CodeNameData/CodeNameInfo',236,200,200,'CodeNameData/CodeNameData',40,0),'GUARD':('GuardianData/GuardianInfo',492,236,None,'GuardianData/GuardianData',44,0),
'ABIL':('GuardianExSkillData/GuardianExSkillInfo',120,120,None,'GuardianExSkillData/GuardianExSkillData',24,0)}
for i in range(5): TAB['TEC%d'%i]=('SkillData/SkillInfo0%d'%i,156,156,None,'SkillData/SkillData0%d'%i,38,6)
def gl(b): return ''.join(INV.get(x,'?') for x in struct.unpack('<8H',b[:16]) if x)
def leggi(k):
    a,n,dn,no,b,m,o=TAB[k];A=J[S+a+'.dat'];B=J[S+b+'.dat'];O=[]
    for i in range(len(A)//n):
        r=A[i*n:i*n+n];q=B[2+i*m:2+i*m+m]
        ds=r[:dn].split(b'\0')[0].decode('cp932','replace')
        ex=r[dn:].split(b'\0')[0].decode('cp932','replace') if k=='GUARD' else (r[no:no+36].split(b'\0')[0].decode('cp932') if no else '')
        O.append((i,gl(q[o:]),ex,ds))
    return O
if __name__=='__main__':
    o=[]
    for k in sys.argv[1:]:
        o.append('#'+k)
        for i,a,b,c in leggi(k):
            if k=='GUARD': b=b.replace('\n','/').replace('■','').replace('はつばい/','').replace('とうじょう/','')
            o.append(f"{i}|{a}|{b if k=='GUARD' else ''}|{c}".replace('||','|').replace('\n','').replace('\u3000','').replace('。',''))
    open('L.txt','w').write('\n'.join(o));print(len('\n'.join(o)))
