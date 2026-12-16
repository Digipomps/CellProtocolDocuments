exec(open('/private/tmp/claude-501/s/929040329163/scratchpad/les_dom.py').read().split("for k in (12,3):")[0])
def E2(I):  # BM25 med samme ordregel som C
    q=[t for i in I for t in tok(i) if t not in STOP]; r=collections.Counter()
    for t in set(q):
        f={x:sum(m1(t,w) for w in docs[x]) for x in ids}; n=sum(v>0 for v in f.values())
        if not n: continue
        idf=math.log(1+(len(ids)-n+.5)/(n+.5))
        for x,v in f.items():
            if v: r[x]+=idf*v*2.2/(v+1.2*(.25+.75*len(docs[x])/avg))
    return dict(r)
ja=u=tot=0
for p,I in enumerate(PR):
    for x in top(E2(I)):
        tot+=1; j=J.get((p,x)); u+=j is None; ja+=j==2
print('BM25 m/ordregel: passer',ja,'uvurdert',u,'plasser',len(PR)*12,'-> mellom',round(100*ja/192,1),'og',round(100*(ja+u)/192,1),'%')
