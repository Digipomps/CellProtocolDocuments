import json,sys,re,collections
base='/private/tmp/claude-501/s/929040329163/scratchpad/conf/Sources/ConferenceApp/Resources/ArendalsukaTaxonomy/'
subs=json.load(open(base+'taxonomy_subcategory.json')); links=json.load(open(base+'session_subcategory.json'))
ses=collections.defaultdict(set)
for l in links: ses[l['subcategory_id']].add(l['session_id'])
def norm(t):
    t=t.lower()
    for a,b in [("ø","o"),("æ","ae"),("å","a"),("ö","o"),("ä","a"),("ü","u"),("é","e")]: t=t.replace(a,b)
    return re.sub(r'[^a-z0-9]+',' ',t).strip()
def konferanse(i,name):
    i=i.lower().strip(); n=name.lower(); return bool(i) and (n==i or i in n or n in i)
def term(t,tok):   # TextSignalMatcher.termMatchesToken, objektrolle
    if t==tok: return True
    tail=7 if len(t)>=5 else 3
    if len(t)>=3 and tok.startswith(t) and len(tok)<=len(t)+tail: return True
    return len(t)>=5 and t in tok
def cell(i,name):
    i=norm(i); toks=norm(name).split()
    if ' ' in i: return i in norm(name)
    return any(term(i,t) for t in toks)
print('underkategorier',len(subs),'koblinger',len(links),'session_count=1:',sum(s['session_count']==1 for s in subs))
for i in sys.argv[1:]:
    v=[s for s in subs if konferanse(i,s['name'])]; c=[s for s in subs if cell(i,s['name'])]
    vn={s['name'] for s in v}; cn={s['name'] for s in c}
    sv=set().union(*[ses[s['subcategory_id']] for s in v]) if v else set(); sc=set().union(*[ses[s['subcategory_id']] for s in c]) if c else set()
    print(f"\n«{i}»: i dag {len(v)} tema/{len(sv)} møter; ordregel {len(c)} tema/{len(sc)} møter")
    print('  bare i dag:',sorted(vn-cn)[:9]); print('  bare ordregel:',sorted(cn-vn)[:6])
