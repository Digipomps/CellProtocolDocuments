import re,json,math,sys
def words(t): return re.findall(r'[a-zæøå0-9]+',t.lower().replace('é','e').replace('è','e').replace('ô','o').replace('ò','o').replace('ü','u'))
def pw(w):
    w=w.replace('é','e'); 
    return w
def load(p='regler2.txt'):
    R=[]
    for l in open(p):
        l=l.strip()
        if not l: continue
        r,b=l.split(':',1); alts=[]
        for a in b.split(' / '):
            alts.append([[x for g0 in g.split() for x in re.split('-',g0) if x] for g in a.split('+')])
        R.append((r,alts))
    return R
def hit(t,w): return w.startswith(t[:-1]) if t.endswith('*') else w==t
R=load()
from collections import Counter
df=Counter(t for r,al in R for t in {t for a in al for g in a for t in g})
BG=json.load(open('bakgrunn.json'))   # word -> number of messages (of N), older sets only
N=BG.pop('#')
cache={}
def w_(t):
    if t not in cache:
        c=sum(v for k,v in BG.items() if hit(t,k))
        cache[t]=min(math.log(N/(1+c)), math.log(len(R)/df[t])+1.5)
    return cache[t]
WIN=12
def score(text):
    L=words(text); out=[]
    for i,(r,alts) in enumerate(R):
        best=0
        for a in alts:
            for st in range(0,max(1,len(L)-WIN+1)):
                win=set(L[st:st+WIN]); used=set(); tot=0; extra=0
                for g in a:
                    m={w:max((w_(t) for t in g if hit(t,w)),default=-9) for w in win if w not in used}
                    m={w:max(s,0) for w,s in m.items() if s>-9}
                    if not m: tot=0;break
                    b=max(m.values()); tot+=b; extra+=sum(m.values())-b; used.add(max(m,key=m.get))
                else: best=max(best,tot+0.3*extra)
        if best: out.append((best,-i,r))
    return sorted(out,reverse=True)
if __name__=='__main__':
    th=[0,3,4,5,6,7,8,9,10,12]
    for f in ['NH','H1','H2','H3']:
        d=json.load(open(f'/tmp/nat/n7/gen/{f}.json')); S=[(score(x['tekst']) or [(0,0,'')])[0] for x in d]
        print(f,len(d),{t:sum(s[0]>t for s in S) for t in th})
        if len(sys.argv)>1:
            for x,s in zip(d,S):
                if s[0]>float(sys.argv[1]): print('  ',round(s[0],1),s[2],'|',x['tekst'][:150])
