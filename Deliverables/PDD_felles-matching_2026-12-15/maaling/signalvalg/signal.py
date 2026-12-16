import re,math,json,random,collections
exec(open('/private/tmp/claude-501/s/929040329163/scratchpad/les_program.py').read())
B='/private/tmp/claude-501/s/929040329163/scratchpad/conf/Sources/ConferenceApp/Resources/ArendalsukaTaxonomy/'
subs={s['subcategory_id']:s for s in json.load(open(B+'taxonomy_subcategory.json'))}
by=collections.defaultdict(list)
for l in json.load(open(B+'session_subcategory.json')): by[l['session_id']].append(l['subcategory_id'])
tok=lambda t: re.findall(r'[0-9a-zæøåéü]+',t.lower())
def m1(term,t):
    if term==t: return True
    if len(term)<3: return t==term+'s'             # EU -> EUs, KI -> KIs
    if len(term)<4: return t in (term+'s',term+'en',term+'et',term+'er')
    if t.startswith(term): return True             # helse -> helsehjelp, havvind -> havvindutbygging
    return len(term)>=5 and t.endswith(term) and len(t)-len(term)>=3   # folkehelse, digitalhelse
def hit(i,text):
    T=tok(text); return all(any(m1(a,t) for t in T) for a in tok(i) if a not in STOP) 
STOP={'og','i','for','til','av','på','med','en','et','the'}
def tags(s): return ' ; '.join(t[8:] for t in s['interests'] if t.startswith('tag=tag=') and t[8:] not in ('norsk','engelsk'))
ids=sorted(P)
D={x:dict(t=P[x]['title'],d=P[x].get('description') or '',g=tags(P[x]),c=[subs[c] for c in by.get(x,[]) if c in subs]) for x in ids}
def A(I):   # dagens regel
    r={}
    for x in ids:
        s=sum(1/max(1,c['session_count']) for c in D[x]['c'] if any(i.lower() in c['name'].lower() or c['name'].lower() in i.lower() for i in I))
        if s: r[x]=s
    return r
def Bv(I):  # bare ordregelen, samme vekt
    r={}
    for x in ids:
        s=sum(1/max(1,c['session_count']) for c in D[x]['c'] if any(hit(i,c['name']) for i in I))
        if s: r[x]=s
    return r
W=dict(c=.6,t=.6,g=.4,d=.3)
def C(I,W=W):   # per interesse: hvor mange uavhengige steder ordet staar; summeres over interesser
    r={}
    for x in ids:
        s=0
        for i in I:
            q=1
            if any(hit(i,c['name']) for c in D[x]['c']): q*=1-W['c']
            for f in 'tgd':
                if W[f] and hit(i,D[x][f]): q*=1-W[f]
            s+=1-q
        if s: r[x]=s
    return r
docs={x:tok(' '.join([D[x]['t'],D[x]['d'],D[x]['g']]+[c['name'] for c in D[x]['c']])) for x in ids}; avg=sum(map(len,docs.values()))/len(docs)
def E(I):   # enkel tekststatistikk (BM25) med eksakte ord
    q=[t for i in I for t in tok(i) if t not in STOP]; r=collections.Counter()
    for t in set(q):
        f={x:docs[x].count(t) for x in ids}; n=sum(v>0 for v in f.values())
        if not n: continue
        idf=math.log(1+(len(ids)-n+.5)/(n+.5))
        for x,v in f.items():
            if v: r[x]+=idf*v*2.2/(v+1.2*(.25+.75*len(docs[x])/avg))
    return dict(r)
def top(r,n=12): return sorted(r,key=lambda x:(-round(r[x],9),x))[:n]
V={'A i dag':A,'B ordregel':Bv,'C flere felt':C,'D tekststatistikk':E}
