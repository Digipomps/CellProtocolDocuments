"""Lager kandidat-skjelettet og tilstandene for G1-GUI fra de ekte PDD-filene (leser bare).
Kjør fra CellProtocolDocuments: python3 Deliverables/PDD_formaalsspec-i-workbench_2026-11-19/skeleton/gen.py"""
import json,re,glob,os,hashlib,datetime
OUT=os.path.dirname(os.path.abspath(__file__)); ROOT='Deliverables'
# Formålsbasen fra origin/main (git show origin/main:Book/haven_purpose_knowledge_base_v0.json > $KB)
KB={n['purposeRef']:n for n in json.load(open(os.environ['KB']))['nodes']}
def chain(ref):
    out=[]
    while ref in KB and ref not in [r for r,_ in out]: out.append((ref,KB[ref].get('interests') or [])); ref=KB[ref]['parentRef']
    return out
GATES=['G1','G1-GUI','G2','G3']; DOC={'G1':'FORMAALSSPEC.md','G1-GUI':'images/','G2':'PLAN.md','G3':'ACCEPT.md'}
def clean(s): return re.sub(r'[`*]|~~','',s).strip()
def cells(l): return [clean(c.replace('\x00','|')) for c in l.replace(r'\|','\x00').strip().strip('|').split('|')]
def section(t,n):
    m=re.search(rf'^## {n}\..*?$(.*?)(?=^## \d|\Z)',t,re.S|re.M); return m.group(1) if m else None
def table(sec):
    blk=[]
    for l in (sec or '').split('\n'):
        if l.startswith('|'): blk.append(l)
        elif blk: break
    if len(blk)<2: return [],[]
    return cells(blk[0]),[cells(l) for l in blk[2:]]
def prose(sec): return '\n'.join(clean(l) for l in (sec or '').split('\n') if l.strip() and not l.startswith('|'))[:1800]
def status(d):
    t=open(d+'/STATUS.md').read() if os.path.exists(d+'/STATUS.md') else ''; r={}
    for g in GATES:
        m=re.search(rf'^- {re.escape(g)}:\s*(.*)$',t,re.M); r[g]=re.split(r'\s{2,}\(',m.group(1))[0].strip() if m else 'mangler i STATUS.md'
    return r
def short(v):
    m=re.match(r'(godkjent|venter|ikke relevant|avvist)(?:\s+(\d{4}-\d\d-\d\d))?',v); return ' '.join(x for x in m.groups() if x) if m else v[:40]
def ready(d,st):
    # Den første porten som venter; klar bare når dokumentet den gjelder finnes.
    g=next((g for g in GATES if st[g].startswith('venter')),None)
    if not g: return None,'Ingen port venter.'
    ok={'G1':True,'G1-GUI':bool(glob.glob(d+'/images/*.png')),'G2':os.path.exists(d+'/PLAN.md'),'G3':os.path.exists(d+'/ACCEPT.md')}[g]
    return (g,f'{g} er klar for deg. Den gjelder {DOC[g]}.') if ok else (None,f'{g} venter, men {DOC[g]} finnes ikke ennå. Ingenting å avgjøre nå.')
def tree(t):
    hdr,rows=table(section(t,1))
    if not any('purposeRef' in h for h in hdr): return None,['Fant ingen tabell med kolonnen purposeRef i §1']
    idx=lambda *n: next((i for i,h in enumerate(hdr) if any(x.lower() in h.lower() for x in n)),None)
    ci,ti,oi,vi,pi,ri,ii=idx('kode'),idx('tittel'),idx('goal','outcome'),idx('verifi'),idx('forelder'),idx('purposeRef'),idx('interess')
    out=[];warn=[];byref={}
    for k,r in enumerate(rows):
        g=lambda i:r[i] if i is not None and i<len(r) else ''
        n=dict(code=g(ci),title=g(ti),outcome=g(oi),verifier=g(vi),ref=g(ri),interests=[x.strip() for x in g(ii).split(',') if x.strip() and x.strip()!='—']); n['id']=f'n{k}'
        if k==0: n['parent']=None; n['code']='R' if n['code'] in ('','—') else n['code']; m=re.search(r'purpose://[\w.-]+',g(pi)); n['anchor']=m.group(0) if m else ''
        else:
            par=None; p=g(pi)
            if p: par=next((m['id'] for m in out if m['ref'] and (m['ref']==p or m['ref'].endswith('.'+p.split('.')[-1]))),None)
            elif re.match(r'^[A-Z]+\d',n['code']): par=next((m['id'] for m in out if m['code']==re.match(r'[A-Z]+',n['code']).group(0)),None)
            elif re.match(r'^[A-Z]+$',n['code']): par=out[0]['id']
            if par is None: warn.append(f"{n['code'] or n['ref']}: ingen forelder funnet i §1; vist under roten"); par=out[0]['id']
            n['parent']=par
        out.append(n)
    ordered=[]
    def walk(p,l):
        for n in out:
            if n['parent']==p:
                kids=any(m['parent']==n['id'] for m in out)
                ordered.append(dict(nodeID=n['id'],parentID=p or '',level=l,leadingInset=(l-1)*22,hasChildren=kids,expanded=kids,label=(n['code']+'  ' if n['code'] else '')+n['title'],**{k:n[k] for k in('code','title','outcome','verifier','ref','interests')},anchor=n.get('anchor',''))); walk(n['id'],l+1)
    walk(None,1); return ordered,warn
def tgraph(tr,ch,inh):
    # Ovenfra og ned: blad får x etter tur, forelder midt over barna, y = nivå. Ankeret og interessene står over roten.
    kids={};x={};nodes=[];edges=[];c=[0]
    for n in tr: kids.setdefault(n['parentID'],[]).append(n['nodeID'])
    def place(i):
        k=kids.get(i,[])
        if not k: x[i]=c[0]; c[0]+=1
        else:
            for j in k: place(j)
            x[i]=(x[k[0]]+x[k[-1]])/2
    for r in kids.get('',[]): place(r)
    off=1 if ch else 0; by={n['nodeID']:n for n in tr}
    for n in tr:
        nodes.append(dict(id=n['nodeID'],label=(n['code'] if n['code'] and not n['hasChildren'] else ((n['code']+' ' if n['code'] else '')+n['title'][:40])),subtitle=n['title'][:34],kind='rot' if n['level']==1 else ('gren' if n['hasChildren'] else 'blad'),x=x[n['nodeID']]+1,y=n['level']+off))
        if n['parentID']: edges.append(dict(source=n['parentID'],target=n['nodeID']))
    if ch:
        root=tr[0]['nodeID']; a=ch[0][0]
        nodes.append(dict(id='anchor',label=a.split('//')[1],subtitle='anker i formålsbasen',kind='anker',x=x[root]+1,y=1)); edges.append(dict(source='anchor',target=root))
        for k,(i,src) in enumerate(inh[:8]):
            nodes.append(dict(id='i-'+i,label=i,subtitle='interesse · '+src.split('//')[1],kind='interesse',x=x[root]+3+k*1.2,y=1)); edges.append(dict(source='anchor',target='i-'+i))
    if not nodes: return dict(title='Ingen formål å tegne',nodes=[],edges=[],selectedID='')
    mx=max(n['x'] for n in nodes)+1; my=max(n['y'] for n in nodes)+1.6
    for n in nodes: n['x']=round(n['x']/mx,4); n['y']=round(n['y']/my,4)
    return dict(labels='all',title=f"{len(tr)} formål"+(f" · {len(inh)} interesser" if inh else ''),nodes=nodes,edges=edges,selectedID=tr[0]['nodeID'] if tr else '')
def vtab(sec,maxc=4):
    h,r=table(sec); n=min(len(h),maxc)
    return {'columns':[{'key':f'c{i}','label':h[i]} for i in range(n)],'rows':[{'id':f'r{k}',**{f'c{i}':(x[i] if i<len(x) else '') for i in range(n)}} for k,x in enumerate(r)]}
def spec(name,gate,sel='A1'):
    d=f'{ROOT}/{name}'; raw=open(d+'/FORMAALSSPEC.md','rb').read(); t=raw.decode(); st=status(d); tr,w=tree(t)
    title=re.search(r'^# (.*)$',t,re.M).group(1); node=next((n for n in tr or [] if n['code']==sel),(tr or [None])[0])
    rg,rtext=ready(d,st); wait=[rg] if rg else []
    anchor=(tr or [{}])[0].get('anchor',''); ch=chain(anchor); inh=[]
    for r,i in ch: inh+=[(x,r) for x in i if x not in [y for y,_ in inh]]
    if not anchor: itext='Ingen interesser: §1 oppgir ikke hvilket formål i formålsbasen roten henger under.'
    elif not ch: itext=f'Ingen interesser: ankeret {anchor} finnes ikke i formålsbasen.'
    else: itext='Interesser arvet fra formålsbasen: '+' · '.join(f"{r.split('//')[1]}: {', '.join(i)}" for r,i in ch if i)
    for n in tr or []:
        own=n['interests'] or (KB.get(n['ref'],{}).get('interests') or [])
        n['interestText']=('Egne interesser: '+', '.join(own)) if own else (('Ingen egne. Arvet: '+', '.join(x for x,_ in inh)) if inh else 'Ingen interesser oppgitt.')
    graph=tgraph(tr or [],ch,inh)
    secs={f's{n}':vtab(section(t,n)) for n in (0,2,3,5,7)}
    return dict(title=title,folder=f'CellProtocolDocuments/{d}/FORMAALSSPEC.md',version=f"sha256 {hashlib.sha256(raw).hexdigest()[:12]} · endret {datetime.datetime.fromtimestamp(os.path.getmtime(d+'/FORMAALSSPEC.md')):%Y-%m-%d %H:%M} · revisjon 1",
      gatesText='   '.join(f'{g}: {short(st[g])}' for g in GATES),tree=tr or [],selectedID=node['nodeID'] if node else '',node=node or {},warnText='\n'.join(w),hasWarn=bool(w),
      intent=prose(section(t,0)),boundary=prose(section(t,2)),questions=prose(section(t,6)) or 'Ingen åpne spørsmål i fila.',questionsTable=vtab(section(t,6)),hasQuestionsTable=bool(table(section(t,6))[1]),
      counts=f"{len(tr or [])} formål · {len(secs['s3']['rows'])} leveranser i §3 · {len(secs['s5']['rows'])} tester i §5",**secs,
      hasNode=bool(node),readyText=rtext,graph=graph,interestText=itext,gate=dict(options=[{'id':g,'label':f'{g} · {DOC[g]}'} for g in wait],selected=rg or '',doc=rtext,comment='',canDecide=bool(wait)))
pdds=[]
for f in sorted(glob.glob(ROOT+'/PDD_*/FORMAALSSPEC.md')):
    d=os.path.dirname(f); st=status(d); n=os.path.basename(d); rg,rtext=ready(d,st)
    pdds.append(dict(ready=bool(rg),readyText=rtext,id=n,title=n[4:].rsplit('_',1)[0].replace('-',' '),date=n.rsplit('_',1)[-1],gates=' · '.join(f'{g} {short(st[g])}' for g in GATES)))
pdds.sort(key=lambda p:p['date'],reverse=True); pdds.sort(key=lambda p:not p['ready'])
T=lambda k=None,text=None,**m:{'Text':{**({'keypath':k} if k else {'text':text}),**({'modifiers':m} if m else {})}}
SUB=dict(fontStyle='footnote'); H=dict(fontStyle='headline')
B='formaalsspec.spec.'; ST=B+'state.'
vis=lambda kp,**c:{'visibility':{'when':{'keypath':kp,'equals':True,'scope':'root'}}}
def vt(k): return {'Visualization':{'kind':'table','keypath':ST+'selected.'+k}}
treeEl={'Tree':dict(keypath=ST+'selected.tree',idKeypath='nodeID',parentIDKeypath='parentID',levelKeypath='level',leadingInsetKeypath='leadingInset',hasChildrenKeypath='hasChildren',expandedKeypath='expanded',selectedIDStateKeypath=ST+'selected.selectedID',selectionActionKeypath=B+'selectPurpose',expansionActionKeypath=B+'expandPurpose',disclosureModifiers={'foregroundColor':'#7fb8b5'},rowSkeleton={'VStack':[T('label')]})}
purpose=[treeEl,{'VStack':{'spacing':4,'modifiers':vis(ST+'selected.hasNode'),'elements':[{'Divider':{}},T(ST+'selected.node.label',**H),T(text='Mål',**SUB),T(ST+'selected.node.outcome'),T(text='Slik sjekkes det',**SUB),T(ST+'selected.node.verifier'),T(text='Interesser',**SUB),T(ST+'selected.node.interestText'),T(ST+'selected.node.ref',**SUB)]}}]
graphEl=[T(ST+'selected.interestText',**SUB),{'Visualization':{'kind':'graph','keypath':ST+'selected.graph','actionKeypath':B+'selectPurpose'}}]
panels=[('formaal','Formål',purpose),('formaalstre','Formålstre',graphEl),('leveranser','Det du får se',[vt('s3')]),('tester','Tester',[vt('s5')]),('avgrensning','Avgrensning',[T(ST+'selected.boundary'),vt('s2')]),('intensjon','Intensjon',[T(ST+'selected.intent'),vt('s0')]),('spoersmaal','Spørsmål',[T(ST+'selected.questions')]),('endringer','Endringer',[vt('s7')])]
HD=dict(fontStyle='title3',fontWeight='semibold')
sec=lambda title,content,m=None:{'Section':{'header':T(text=title,**HD),'content':content,**({'modifiers':m} if m else {})}}
skel={'VStack':{'spacing':12,'elements':[
 sec('Formålsspesifikasjoner',[T(ST+'listText',**SUB),{'List':{'keypath':ST+'items','flowElementSkeleton':{'VStack':{'spacing':2,'elements':[{'HStack':{'spacing':8,'elements':[T('title',**H),{'Spacer':{}},T('date',**SUB)]}},T('gates',**SUB),{'HStack':{'spacing':8,'elements':[{'Button':{'keypath':B+'open','label':'Åpne','payloadKeypath':'openPayload'}},T('readyText'),{'Spacer':{}}]}}]}}}}],vis(ST+'showList')),
 {'VStack':{'spacing':8,'modifiers':vis(ST+'showSpec'),'elements':[
  {'HStack':{'elements':[{'Button':{'keypath':B+'close','label':'Til lista'}},{'Spacer':{}}]}},T(ST+'selected.title',**HD),T(ST+'selected.folder',**SUB),T(ST+'selected.version',**SUB),T(ST+'selected.gatesText'),T(ST+'selected.counts',**SUB),
  sec('Dette kunne ikke leses helt',[T(ST+'selected.warnText'),T(text='Les hele fila på stien over.')],vis(ST+'selected.hasWarn')),
  sec('Endret etter godkjenning',[T(ST+'selected.staleText')],vis(ST+'selected.isStale')),
  {'Tabs':{'tabsKeypath':ST+'tabs','activeTabStateKeypath':ST+'activeTab','selectionActionKeypath':B+'selectTab','idKeypath':'id','labelKeypath':'title','panels':[{'id':i,'content':c} for i,_,c in panels]}},
  sec('Din beslutning',[T(ST+'selected.readyText'),{'VStack':{'spacing':8,'modifiers':vis(ST+'selected.gate.canDecide'),'elements':[
   {'Picker':{'label':'Port','keypath':ST+'selected.gate.options','optionLabelKeypath':'label','selectionValueKeypath':'id','selectionStateKeypath':ST+'selected.gate.selected','selectionActionKeypath':B+'selectGate','allowsEmptySelection':False}},
   {'TextArea':{'placeholder':'Kommentar (valgfri). Vis til et formål med [A2].','sourceKeypath':ST+'selected.gate.comment','targetKeypath':B+'setDraftComment','minLines':3}},
   {'HStack':{'spacing':8,'elements':[{'Button':{'keypath':B+'approve','label':'Godta'}},{'Button':{'keypath':B+'reject','label':'Avvis'}}]}}]}},
   T(ST+'selected.decisionText'),{'List':{'keypath':ST+'selected.decisions','flowElementSkeleton':{'VStack':{'elements':[T('head',**H),T('comment'),T('meta',**SUB)]}}}}])]}}]}}
json.dump({'name':'Formålsspesifikasjoner','endpoint':'cell:///DeveloperWorkbench','purposeRef':'purpose://candidate.formaalsspec-i-workbench.root','skeleton':skel},open(OUT+'/formaalsspec.cellconfiguration.json','w'),ensure_ascii=False,indent=1)
tabs=[{'id':i,'title':t} for i,t,_ in panels]
def state(name,**k):
    if os.environ.get('ONLY') and name not in os.environ['ONLY'].split(','): return
    s=dict(showList=False,showSpec=False,items=[],listText='',tabs=tabs,activeTab='formaal',selected={}); s.update(k)
    if s['selected']: s['selected']={'isStale':False,'staleText':'','decisions':[],'decisionText':'Ingen beslutning tatt her ennå.',**s['selected']}
    json.dump({'formaalsspec':{'spec':{'state':s}}},open(f'{OUT}/state-{name}.json','w'),ensure_ascii=False,indent=1)
ex=('PDD_formaalsspec-i-workbench_2026-11-19','PDD_dokumentverktoy_2026-11-18','PDD_argumentkart-native-analyse_2026-11-18')
wait=[p for p in pdds if p['ready']]
top=[p for p in pdds if p['id'] in ex]+[p for p in wait if p['id'] not in ex][:5]; top.sort(key=lambda p:not p['ready'])
for p in top: p['openPayload']={'id':p['id']}
state('liste-fylt',showList=True,items=top,listText=f'Utvalg av {len(top)} av {len(pdds)} spesifikasjoner, vist som eksempel. {len(wait)} har en port som er klar for deg.')
state('liste-tom',showList=True,listText='Ingen formålsspesifikasjoner er publisert hit ennå.')
dv=spec(ex[1],'G3'); ak=spec(ex[2],'G3')
state('spes-dokumentverktoy',showSpec=True,selected=dv)
state('leveranser-dokumentverktoy',showSpec=True,selected=dv,activeTab='leveranser')
state('tre-argumentkart',showSpec=True,selected=ak)
state('formaalstre-dokumentverktoy',showSpec=True,selected=dv,activeTab='formaalstre')
state('formaalstre-argumentkart',showSpec=True,selected=ak,activeTab='formaalstre')
me=spec(ex[0],'G1-GUI'); state('formaalstre-formaalsspec',showSpec=True,selected=me,activeTab='formaalstre'); state('formaal-formaalsspec',showSpec=True,selected=me); state('beslutning',showSpec=True,selected=me,activeTab='spoersmaal')
state('beslutning-tatt',showSpec=True,activeTab='spoersmaal',selected={**me,'decisionText':'Eksempeldata, ikke ekte beslutninger:','decisions':[dict(head='G1-GUI · avvist',comment='(uten kommentar)',meta='Eksempel · eier · revisjon 1'),dict(head='G1-GUI · godtatt',comment='[B1] Bra, men vis målet øverst.',meta='Eksempel · eier · revisjon 2')]})
state('endret-etter-beslutning',showSpec=True,activeTab='spoersmaal',selected={**me,'isStale':True,'staleText':'G1 gjelder en tidligere versjon av fila (eksempel).'})
bad=next(p['id'] for p in pdds if (tree(open(f"{ROOT}/{p['id']}/FORMAALSSPEC.md").read())[0] is None))
state('feil-parse',showSpec=True,selected=spec(bad,'G1'))
print(len(pdds),len(wait),bad,[ (n,len(x['tree']),x['warnText'][:200],x['gatesText']) for n,x in (('dv',dv),('ak',ak),('me',me))])
