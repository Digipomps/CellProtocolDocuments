import json,sys
from m import *
F={int(l.split()[0]):l.split()[1:] for l in open('fasit.txt')}
ids={r for r,_ in R}; assert all(x in ids for v in F.values() for x in v)
D=json.load(open('/mnt/project-files/uloste-formaal/maaling/ferske-meldinger.json'))
S={int(x['id'][1:]):(score(x['tekst']) or [(0,0,'')])[0] for x in D}; T={int(x['id'][1:]):x for x in D}
neg=[i for i in S if i not in F]
print('har formål',len(F),'har ikke',len(neg),'hvorav annet',sum(T[i]['type']=='annet' for i in neg))
for t in (0,5,6,7,8,9):
    r=sum(S[i][0]>t and S[i][2] in F[i] for i in F); w=sum(S[i][0]>t and S[i][2] not in F[i] for i in F); f=sum(S[i][0]>t for i in neg); fa=sum(S[i][0]>t for i in neg if T[i]['type']=='annet')
    print(f'terskel {t}: riktig {r}/{len(F)} feil formål {w} ; falske {f}/{len(neg)} = {f/len(neg):.1%} (annet {fa})')
if len(sys.argv)>1:
    for i in S:
        if S[i][0]>7 and S[i][2] not in F.get(i,[]): print(i,round(S[i][0],1),S[i][2],F.get(i,'-'),'|',T[i]['tekst'][:100])
