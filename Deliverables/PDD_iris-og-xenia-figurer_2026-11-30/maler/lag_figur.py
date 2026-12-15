"""Lager og kontrollerer HAVEN-figurer fra malene. Bare standardbiblioteket. Skriver bare til denne mappen."""
import json,sys,os
D=os.path.dirname(os.path.abspath(__file__))
L=lambda n:json.load(open(os.path.join(D,n)))
T=L('haven-figure-template.v1.json');V={t['id'] for t in L('haven-figure-traits.v2.forslag.json')['traits']}
def texts(o):
    if isinstance(o,str): yield o
    elif isinstance(o,dict):
        for v in o.values(): yield from texts(v)
    elif isinstance(o,list):
        for v in o: yield from texts(v)
def check(f):
    e=[]
    for k in T['requiredFields']:
        if k not in f: e.append(f'mangler felt {k}')
    if e: return e
    c=T['classes'].get(f['class'])
    if not c: return [f'ukjent klasse {f["class"]}']
    for k in T['localizedFields']:
        for l in('nb','en'):
            if not (isinstance(f[k],dict) and f[k].get(l)): e.append(f'{k}.{l} mangler')
    if f['traitVocabulary']!=T['fixedSeed']['traitVocabulary']: e.append('feil trekkvokabular')
    bad=[t for t in f['traits'] if t not in V]
    if bad: e.append(f'ukjente trekk {bad}')
    for x in c['mustKeepLimits']:
        if x not in f['hardLimits']: e.append(f'hard grense {x} er fjernet')
    for x in f['hardLimits']:
        if x not in T['limits']: e.append(f'ukjent grense {x}')
    for p in f['purposes']:
        if not p.get('evidence'): e.append(f'formål {p.get("id")} uten observerbar evidens')
    blob=' '.join(texts(f)).lower()
    for p in T['forbiddenPhrases']:
        if p in blob: e.append(f'forbudt formulering «{p}»')
    if '<<' in json.dumps(f): e.append('ufylt plassholder')
    return e
def fill(o,v):
    if isinstance(o,str):
        for k,x in v.items(): o=o.replace(f'<<{k}>>',x)
        return o
    if isinstance(o,list): return [fill(x,v) for x in o]
    if isinstance(o,dict): return {k:fill(x,v) for k,x in o.items()}
    return o
def lag(v): return fill(L('xenia.template.v1.json')['pattern'],v)
if __name__=='__main__':
    for a in sys.argv[1:]:
        e=check(L(a)); print(a,'OK' if not e else e); 
        if e: sys.exit(1)
