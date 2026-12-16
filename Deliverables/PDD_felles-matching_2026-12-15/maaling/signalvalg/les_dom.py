exec(open('/private/tmp/claude-501/s/929040329163/scratchpad/lag_dom.py').read())
key=json.load(open('/private/tmp/claude-501/s/929040329163/scratchpad/noekkel_dom.json'))
J={}
for l in open('/private/tmp/claude-501/s/929040329163/scratchpad/dom/ut.tsv'):
    i,d=l.split(); p,x=key[i]; J[(p,x)]=int(d)
assert len(J)==438
def res(k):
    R={}
    for n,f in V.items():
        R[n]=[sum(J[(p,x)]==2 for x in top(f(I),k))/k for p,I in enumerate(PR)]
    return R
for k in (12,3):
    R=res(k); print('== topp',k,'andel passer (tomme plasser teller som nei)')
    for n,v in R.items(): print(f'{n:26s} {100*sum(v)/len(v):5.1f} %')
    base=R['A i dag']; bm=R['D tekststatistikk']; random.seed(1)
    for n in V:
        for m,b in (('mot i dag',base),('mot tekststat.',bm)):
            d=[a-c for a,c in zip(R[n],b)]; bs=sorted(sum(random.choices(d,k=len(d)))/len(d) for _ in range(5000))
            print(f'   {n:26s}{m:15s} {100*sum(d)/len(d):+5.1f} pp  [{100*bs[125]:+.1f}, {100*bs[4874]:+.1f}]')
print('== per profil topp 12'); R=res(12)
for p,I in enumerate(PR): print(f'{" + ".join(I):26s}',' '.join(f'{n[0]}={round(R[n][p]*12)}' for n in V), '| tomme i dag',12-min(12,len(A(I))))
