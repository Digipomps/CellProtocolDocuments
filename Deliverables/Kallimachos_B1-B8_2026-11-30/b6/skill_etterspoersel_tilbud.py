"""B6: skill etterspørsel fra tilbud. Leser originalene, skriver kandidatfiler. Endrer ikke Book 23."""
import json,copy,sys
side=json.load(open('kallimachos_purpose_tree_v0_original.json'));r3=json.load(open('R3_kandidatnoder_review_2026-10-15.json'))
def aliases(n):
    h=n.get('matchingHints') or {}
    return {a.lower().strip() for k in('aliases','aliasesNb','aliasesEn') for a in h.get(k) or []}
def coll(side):
    dem={a:n['purposeRef'] for n in r3['nodes'] for a in aliases(n)}
    return [(a,dem[a],n['purposeRef']) for n in side['nodes'] for a in sorted(aliases(n)) if a in dem]
before=coll(side); new=copy.deepcopy(side)
new['version']=str(side.get('version',''))+'+b6-kandidat'; new['status']='candidate-side-file-not-merged'
rem={x[0] for x in before}
for n in new['nodes']:
    n['demandSupply']={'side':'supply','rule':'Tilbudsnode: nås via eksplisitt kant, ikke på brukertekst.'}
    h=n.get('matchingHints') or {}
    for k in('aliases','aliasesNb','aliasesEn'):
        if k in h: h[k]=[a for a in h[k] if a.lower().strip() not in rem]
after=coll(new)
refs={n['purposeRef'] for n in new['nodes']}
bad=[(n['purposeRef'],x) for n in r3['nodes'] for x in n['demandSupply'].get('servedBy',[]) if x.startswith('purpose://librarian') and x not in refs]
sides={}
for n in r3['nodes']: sides[n['demandSupply']['side']]=sides.get(n['demandSupply']['side'],0)+1
noside=[n['purposeRef'] for n in r3['nodes'] if n['demandSupply'].get('side') not in('demand','demand-hub','capability')]
json.dump(new,open('kallimachos_purpose_tree_b6_kandidat.json','w'),ensure_ascii=False,indent=2)
print('kollisjoner før',len(before)); [print('  ',b) for b in before]
print('kollisjoner etter',len(after)); print('etterspørselssider',sides,'tilbudsnoder',len(new['nodes']))
print('servedBy som ikke løses',len(bad),bad); print('uten side',noside)
sys.exit(1 if after or bad or noside else 0)
