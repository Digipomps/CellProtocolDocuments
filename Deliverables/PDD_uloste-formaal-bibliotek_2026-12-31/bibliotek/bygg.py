#!/usr/bin/env python3
"""Bygger og kontrollerer biblioteket over uløste formål.
  bygg.py [--kode ROT]   ROT = mappe med cellscaffold/ og digipomps/cellprotocol/ (for byggesteinsjekk)
Kilde: kilde.txt. Ut: uloste_formaal_v0.json, OVERSIKT.md, KONTROLL.md. Ren stdlib."""
import collections, json, re, subprocess, sys
from pathlib import Path
H=Path(__file__).resolve().parent; R=H.parents[2]
sys.path.insert(0,str(R/'Tools/PurposePackages'))
import purpose_notation as pn
NIVAA={'bygg':('Byggesteinene finnes','Vi har deler å starte fra. Selve løsningen er ikke laget.'),
 'kobling':('Trenger en kobling utenfra','Vi må hente data fra eller avtale noe med andre før det kan virke.'),
 'forskning':('Må undersøkes først','Vi vet ikke ennå om dette lar seg lage slik vi vil.')}
ROLLER={'b':'Fortelle hvordan jeg løser det i dag','t':'Prøve en tidlig utgave','f':'Bidra med fagkunnskap','l':'Lage en flate','k':'Skrive en celle','s':'Skrive eller oversette','p':'Åpne en dør hos noen vi trenger','d':'Finne en åpen datakilde'}
VERN={'helse':'Gir ikke medisinske råd. Helseopplysninger blir hos deg.','barn':'Foresatte godkjenner. Barn skal forstå hva de er med på.','penger':'Flytter ikke penger og gir ikke økonomiske råd.','juss':'Forklarer med kilde. Erstatter ikke juridisk hjelp.','sted':'Viser aldri nøyaktig posisjon uten at du velger det.','andre':'Gjelder også andre mennesker. De må få si ja eller nei selv.','nod':'Erstatter ikke nødnumrene 110, 112 og 113.'}
CS,CP='cellscaffold/Sources/','digipomps/cellprotocol/Sources/'
STEIN={'lister':('Lister med avkryssing',CP+'CellBase/Cells/Lists/ListsCell.swift'),'varsel':('Varsler',CS+'App/Cells/ConferenceMVP/Notifications/NotificationOutboxCell.swift'),'avtale':('Avtaler om tilgang',CS+'App/Cells/AgreementWorkbench/AgreementWorkbenchCell.swift'),'skjema':('Spørreskjema',CS+'App/Cells/QuestionnaireCampaign/QuestionnaireCampaignCell.swift'),'graf':('Notater med lenker',CP+'CellBase/Cells/Vault/GraphIndexCell.swift'),'hvelv':('Eget hvelv',CP+'CellBase/Cells/Vault/VaultCell.swift'),'chat':('Samtaler',CP+'CellBase/Cells/Chat/ChatCell.swift'),'samtykke':('Samtykkekvittering',CS+'App/Cells/LeadVault/ConsentReceiptCell.swift'),'match':('Formål og interesser som finner hverandre',CS+'App/Cells/Perspective/PerspectiveCell.swift'),'kart':('Kart',CS+'App/Cells/Spatial/SpatialCells.swift'),'media':('Delte samlinger med bilder og lyd',CS+'CreatorCells/MediaCollection/MediaCollectionCell.swift'),'publ':('Egne sider og publisering',CS+'CreatorCells/Publication/PublicationCell.swift'),'modell':('Språkmodell med godkjenning',CS+'ScaffoldKit/AIGateway/AIGatewayCell.swift'),'rag':('Oppslag i kilder',CS+'App/Cells/RAG/RAGGatewayCell.swift'),'argument':('Argumentkart',CS+'App/Cells/DocumentAnalysis/ArgumentMapCell.swift'),'attest':('Attester som kan kontrolleres',CP+'CellBase/VerifiableCredentials/IssuerCell.swift'),'signert':('Signerte utsagn',CP+'CellBase/VerifiableCredentials/IssuerCell.swift'),'relasjon':('Relasjoner mellom personer',CS+'App/Services/CorrespondenceRelationshipHost.swift'),'poll':('Avstemning',CS+'App/Cells/ConferenceMVP/Cells/ConferenceSessionPollingCell.swift'),'flowtap':('Innsyn i datastrømmer',CS+'App/Cells/FlowDebugProbe/FlowDebugProbeCell.swift'),'reserv':('Bestilling av tid og plass',CS+'App/Cells/Restaurant/BookingCell.swift'),'organisasjon':('Medlemskap og roller',CP+'CellBase/Organization/OrganizationRoles.swift'),'spill':('Spillverksted',CS+'CreatorCells/GameWorkshop/GameProjectCell.swift'),'meldonske':('Meld feil eller ønske',CS+'App/Cells/MeldFeil/MeldFeilCell.swift'),'ordbok':('Norsk ordbok',CS+'App/Cells/Lexicon/OrdbankLexiconCell.swift'),'simulering':('Simulering',CS+'UserSimulationScaffoldCore/SimulationCoordinator.swift')}
feil=[]; tema=[]; poster=[]
for nr,l in enumerate((H/'kilde.txt').read_text().splitlines(),1):
    if l.startswith('## '): tema.append(dict(zip(('id','navn'),[x.strip() for x in l[3:].split('|')]))); continue
    if not l.strip() or l.startswith('#'): continue
    f=[x.strip() for x in l.split('|')]
    if len(f)!=11: feil.append(f'linje {nr}: {len(f)} felt'); continue
    ref,par,niv,tit,hv,ut,tegn,steg,st,ro,ve=f
    for navn,koder,lov in(('nivå',[niv],NIVAA),('byggestein',st.split(),STEIN),('rolle',ro.split(),ROLLER),('vern',ve.split(),VERN)):
        for k in koder:
            if k not in lov: feil.append(f'{ref}: ukjent {navn} {k}')
    if not all((tit,hv,ut,tegn,steg,ro)): feil.append(f'{ref}: tomt felt')
    ref='purpose://'+ref
    poster.append({'purposeRef':ref,'parentRef':'purpose://'+par,'title':tit,'summary':hv,'status':'candidate','scope':'commons',
     'goal':{'goalRef':'goal.'+ref[10:],'lifecycle':'continuous','outcome':ut,'successSignals':[tegn],'verifier':'Prøvd av brukerne som meldte seg på formålet. Resultatet føres i ACCEPT.md for oppgaven som løser det.'},
     'matchingHints':{'aliases':[tit],'tokens':[]},
     'realization':{'state':'unsolved','level':niv,'theme':tema[-1]['id'],'firstStep':steg,'buildingBlocks':st.split(),'rolesWanted':ro.split(),'safeguards':ve.split()},
     'provenance':{'source':'Forslag fra Claude 2026-12-31, ikke hentet fra brukere','pdd':H.parent.name}})
bok=json.loads((R/'Book/haven_purpose_knowledge_base_v0.json').read_text())['nodes']; reg={n['purposeRef']:n for n in bok}
no=pn.Notation(nodes=bok); sc=no.scopes
seen=set()
for p in poster:
    r=p['purposeRef']
    if r in seen or r in reg or r in no.alias: feil.append('duplikat '+r)
    seen.add(r)
    try: no.check_syntax(r)
    except pn.NotationError as e: feil.append(str(e))
    q=reg.get(p['parentRef'])
    if not q: feil.append(f"{r}: forelder {p['parentRef']} finnes ikke")
    elif q['status']=='retired': feil.append(f'{r}: utgått forelder')
    elif sc.index(q['scope'])>0: feil.append(f"{r}: forelder har smalere scope {q['scope']}")
tt=collections.Counter(p['title'] for p in poster); feil+=[f'lik tittel: {k}' for k,v in tt.items() if v>1]
feil+=[f'tema {t["id"]} er tomt' for t in tema if not any(p['realization']['theme']==t['id'] for p in poster)]
kode=''
if '--kode' in sys.argv:
    K=Path(sys.argv[sys.argv.index('--kode')+1])
    for k,(n,f) in STEIN.items():
        if not (K/f).is_file(): feil.append(f'byggestein {k}: {f} finnes ikke')
    kode=' · '.join(d+' '+subprocess.run(['git','-C',str(K/d),'rev-parse','--short','HEAD'],capture_output=True,text=True).stdout.strip() for d in('cellscaffold','digipomps/cellprotocol'))
STOPP=set('jeg meg min mitt mine som for med til den det de en et ei og i på av fra å er at har kan om uten eller når noe noen få finne vite lage ha se være selv the and of to a in sin'.split())
def ord_(s): return {w[:6] for w in re.findall(r'[a-zæøå]{3,}',s.lower()) if w not in STOPP}
naer=[]
for p in poster:
    a=ord_(p['title'])
    for n in bok:
        if n['status']=='retired': continue
        for s in [n['title']]+(n.get('matchingHints',{}).get('aliases') or []):
            b=ord_(s)
            if len(a&b)>=2 and len(a&b)/len(a|b)>=.4: naer.append((p['purposeRef'],p['title'],n['purposeRef'],s)); break
ut={'schema':'haven.unsolved-purpose-library.v0','status':'forslag, ikke godkjent','createdAt':'2026-12-31','rule':'Et formål her er ikke løst. Ingen flate, celle eller Butler får vise det som noe HAVEN kan i dag. Et formål gir aldri en rettighet.','checkedAgainst':kode or None,
 'levels':{k:{'label':v[0],'meaning':v[1]} for k,v in NIVAA.items()},'roles':ROLLER,'safeguards':VERN,'buildingBlocks':{k:{'label':v[0],'source':v[1]} for k,v in STEIN.items()},'themes':tema,'nodes':poster}
(H/'uloste_formaal_v0.json').write_text(json.dumps(ut,ensure_ascii=False,indent=1)+'\n')
nv=collections.Counter(p['realization']['level'] for p in poster)
o=[f'# Uløste formål: {len(poster)} forslag i {len(tema)} temaer','','Generert av `bygg.py` fra `kilde.txt`. Rediger kilden, ikke denne fila.','']
for t in tema:
    o+=['## '+t['navn'],'','| Formål | Nivå | Første steg | Forelder |','|---|---|---|---|']
    o+=[f"| {p['title']} | {NIVAA[p['realization']['level']][0]} | {p['realization']['firstStep']} | `{p['parentRef']}` |" for p in poster if p['realization']['theme']==t['id']]+['']
(H/'OVERSIKT.md').write_text('\n'.join(o))
k=[f'# Kontroll av biblioteket','',f'- Formål: {len(poster)}, temaer: {len(tema)}',f'- Nivå: '+', '.join(f'{NIVAA[a][0]} {nv[a]}' for a in NIVAA),f'- Kodegrunnlag for byggesteinene: {kode or "ikke kontrollert"}',f'- Feil: {len(feil)}']+['  - '+x for x in feil]+['',f'## Nær et formål som alt står i Book 23 ({len(naer)})','','Ordlikhet på tittel og alias. Må vurderes av et menneske.','']+[f'- «{b}» (`{a}`) ligner «{d}» (`{c}`)' for a,b,c,d in naer]
(H/'KONTROLL.md').write_text('\n'.join(k)+'\n'); print('\n'.join(k)); sys.exit(bool(feil))
