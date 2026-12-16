import json,collections
exec(open('/private/tmp/claude-501/s/929040329163/scratchpad/maal_match.py').read().split("print('underkategorier'")[0])
st=json.load(open(base+'taxonomy_generation_status.json'))
print('økter i status',len(st),'uten tema',sum(x['subcategory_count']==0 for x in st))
cnt={s['subcategory_id']:s['session_count'] for s in subs}; name={s['subcategory_id']:s['name'] for s in subs}
bys=collections.defaultdict(list)
for l in links: bys[l['session_id']].append(l['subcategory_id'])
def rank(interests):
    m={s['subcategory_id']:1/max(1,s['session_count']) for s in subs if any(konferanse(i,s['name']) for i in interests)}
    sc={x:sum(m[c] for c in cs if c in m) for x,cs in bys.items()}; sc={k:v for k,v in sc.items() if v}
    return sorted(sc.items(),key=lambda x:-x[1]),m
for q in (['helse'],['klima'],['KI'],['skole'],['demokrati'],['helse','KI']):
    r,m=rank(q); cut=r[11][1] if len(r)>=12 else 0
    tie=sum(abs(v-cut)<1e-9 for _,v in r); single=sum(any(c in m and cnt[c]==1 for c in bys[x]) for x,_ in r[:12])
    falske=sum(all(not any(cell(i,name[c]) for i in q) for c in bys[x] if c in m) for x,_ in r[:12])
    print(q,'treff',len(r),'| poeng på plass 12:',round(cut,3),'| møter med akkurat den poengsummen:',tie,'| topp 12 med engangstema:',single,'| topp 12 bare via delord som ordregelen avviser:',falske)
