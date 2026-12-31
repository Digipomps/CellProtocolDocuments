#!/usr/bin/env python3
"""Setter biblioteket inn i mal.html og lager trærne til siden Formålstrær."""
import json
from pathlib import Path
H=Path(__file__).resolve().parent;L=json.loads((H.parent/'bibliotek/uloste_formaal_v0.json').read_text())
P=[dict(i=n['purposeRef'][10:],t=n['title'],h=n['summary'],u=n['goal']['outcome'],g=n['goal']['successSignals'][0],m=n['realization']['theme'],l=n['realization']['level'],s=n['realization']['firstStep'],b=n['realization']['buildingBlocks'],r=n['realization']['rolesWanted'],v=n['realization']['safeguards']) for n in L['nodes']]
D=dict(p=P,t={t['id']:t['navn'] for t in L['themes']},l={k:[v['label'],v['meaning']] for k,v in L['levels'].items()},r=L['roles'],v=L['safeguards'],b={k:v['label'] for k,v in L['buildingBlocks'].items()})
(H/'index.html').write_text((H/'mal.html').read_text().replace('/*DATA*/',json.dumps(D,ensure_ascii=False).replace('</','<\\/')))
rot='purpose://unsolved-purposes.library'
N=[dict(ref=rot,parentRef=None,title='Formål HAVEN ikke løser i dag',code='',outcome='Hvert formål er merket som uløst, med første steg og måter å bidra på.',signals=[],verifier='bibliotek/bygg.py uten feil',status='candidate',reused=False)]
for t in L['themes']: N.append(dict(ref='tema:'+t['id'],parentRef=rot,title=t['navn'],code='Tema',outcome='Gruppering i visningen, ikke et formål i Book 23.',signals=[],verifier='',status='candidate',reused=False))
for n in L['nodes']: N.append(dict(ref=n['purposeRef'],parentRef='tema:'+n['realization']['theme'],title=n['title'],code={'bygg':'B','kobling':'K','forskning':'F'}[n['realization']['level']],outcome=n['goal']['outcome'],signals=n['goal']['successSignals'],verifier='Forelder i Book 23: '+n['parentRef'],status='candidate',reused=False))
(H/'tre-bibliotek.json').write_text(json.dumps(dict(title='Uløste formål: biblioteket',pdd=H.parent.name,source=f'Deliverables/{H.parent.name}/bibliotek/uloste_formaal_v0.json',anchorRef='purpose://capability.request-new-functionality',anchorNote='B = byggesteinene finnes, K = trenger en kobling utenfra, F = må undersøkes først.',rootRef=rot,nodes=N,updatedAt='2026-12-31T15:00:00Z',updatedBy='Claude'),ensure_ascii=False))
