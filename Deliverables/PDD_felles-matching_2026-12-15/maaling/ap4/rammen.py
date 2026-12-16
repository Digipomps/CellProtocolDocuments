"""Frosset 2026-12-15, før profilene ble lest: dagens regel og enkel tekststatistikk (BM25) for AP4.
Dagens regel er kontrollert mot staging: samme 12 forslag og samme poeng for «KI» (maaling/staging-foer)."""
import re,math,json,collections
def last(program,tema,kobling):
    P={s['id']:s for s in json.load(open(program))};subs={s['subcategory_id']:s for s in json.load(open(tema))}
    by=collections.defaultdict(list)
    for l in json.load(open(kobling)): by[l['session_id']].append(l['subcategory_id'])
    return P,{x:[subs[c] for c in by.get(x,[]) if c in subs] for x in P}
tok=lambda t:re.findall(r'[0-9a-zæøåéü]+',t.lower())
STOP={'og','i','for','til','av','på','med','en','et','the'}
topp=lambda r,n=12:sorted(r,key=lambda x:(-round(r[x],9),x))[:n]
def dagens(I,P,T):
    r={}
    for x in P:
        s=sum(1/max(1,c['session_count']) for c in T[x] if any(i.lower() in c['name'].lower() or c['name'].lower() in i.lower() for i in I))
        if s:r[x]=s
    return topp(r)
def statistikk(P,T):
    g=lambda s:' ; '.join(t[8:] for t in s['interests'] if t.startswith('tag=tag=') and t[8:] not in('norsk','engelsk'))
    d={x:tok(' '.join([P[x]['title'],P[x].get('description') or '',g(P[x])]+[c['name'] for c in T[x]])) for x in P};avg=sum(map(len,d.values()))/len(d)
    def f(I):
        r=collections.Counter()
        for t in {t for i in I for t in tok(i) if t not in STOP}:
            v={x:d[x].count(t) for x in d};n=sum(k>0 for k in v.values())
            if not n:continue
            idf=math.log(1+(len(d)-n+.5)/(n+.5))
            for x,k in v.items():
                if k:r[x]+=idf*k*2.2/(k+1.2*(.25+.75*len(d[x])/avg))
        return topp(r)
    return f
