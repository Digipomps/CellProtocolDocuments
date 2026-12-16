exec(open('/private/tmp/claude-501/s/929040329163/scratchpad/lag_dom.py').read())
random.seed(15122026); items=list(pool); random.shuffle(items)
key={}; 
with open('/private/tmp/claude-501/s/929040329163/scratchpad/dom/inn.tsv','w') as o:
    for n,(p,x) in enumerate(sorted(items,key=lambda a:(a[0],random.random()))):
        i=f'q{n:04d}'; key[i]=[p,x]; s=P[x]; o.write('\t'.join([i,' + '.join(PR[p]),s['title'].replace('\t',' '),(s.get('description') or '').replace('\t',' ').replace('\n',' '),s.get('organizer') or ''])+'\n')
json.dump(key,open('/private/tmp/claude-501/s/929040329163/scratchpad/noekkel_dom.json','w')); print(len(items)); 
for p,I in enumerate(PR): print(I,{n:len(f(I)) for n,f in V.items()})
