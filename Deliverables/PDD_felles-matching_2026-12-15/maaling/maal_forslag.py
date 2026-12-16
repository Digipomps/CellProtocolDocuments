exec(open('/private/tmp/claude-501/s/929040329163/scratchpad/maal_match.py').read().split("print('underkategorier'")[0])
stop=set("og eller men at som det den de en et ei er var har hadde vil skal kan ma bor blir jeg du vi dere han hun meg deg oss min mitt mine din ditt til for med pa i av om fra over under the and or to with of in on a an is are be please vaer sa na her der dette disse noe noen litt".split())
def idag(t):
    tk={x for x in re.split(r'[\W_]+',t.lower()) if len(x)>=3}
    r=[(sum(x in s['name'].lower() for x in tk),s) for s in subs]; r=[x for x in r if x[0]]
    r.sort(key=lambda x:(-x[0],-x[1]['session_count'])); return [(a,s['name']) for a,s in r[:5]]
def ordregel(t):   # CellBase normalisering, stoppord, ordregel. Samme sortering.
    tk={x for x in norm(t).split() if len(x)>=2 and x not in stop}
    r=[(sum(any(term(x,w) for w in norm(s['name']).split()) for x in tk),s) for s in subs]; r=[x for x in r if x[0]]
    r.sort(key=lambda x:(-x[0],-x[1]['session_count'])); return [(a,s['name']) for a,s in r[:5]]
for t in ["Jeg vil møte folk som jobber med personvern","Jeg vil lære om KI i skolen","Finne samarbeidspartnere for havvind","Jeg er ikke interessert i helse, men i klima","Treffe noen som jobber med digital identitet"]:
    print('\n'+t); print(' i dag   ',idag(t)); print(' ordregel',ordregel(t))
