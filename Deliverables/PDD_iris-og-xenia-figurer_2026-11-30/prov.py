import sys,os,json,copy
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'maler'))
import lag_figur as m
P=m.lag({'SERVICE_ID':'palazzo','SERVICE_NAME':'Palazzo Comunale','HOST_ROLE_NB':'betjeningen','HOST_ROLE_EN':'the staff','SERVICE_TOPICS':'meny, åpningstider, huset og opplevelsen','NEVER_TOPICS':'alvorlig allergi, krysskontakt, medisinske råd, vintilgjengelighet og betaling','VERSION':'2026-11-30'})
json.dump(P,open(os.path.join(m.D,'xenia.palazzo.v1.json'),'w'),ensure_ascii=False,indent=2)
I=m.L('iris.v1.json')
def bad(name,f,fn):
    g=copy.deepcopy(f);fn(g);e=m.check(g);print('AVVIST' if e else 'IKKE AVVIST',name,e[:2]);return bool(e)
ok=[]
for n,f in(('iris',I),('xenia.palazzo',P)):
    e=m.check(f);print('OK' if not e else 'FEIL',n,e);ok.append(not e)
def rm(k):
    def fn(g): del g[k]
    return fn
def addt(g): g['traits'].append('sarcastic')
def weak(g): g['hardLimits'].remove('L-ALLERGY-HUMAN')
def human(g): g['rolePresentation']['nb']='Jeg er et menneske'
def press(g): g['speechNorms'].append('Skynd deg')
def unev(g): g['purposes'][0]['evidence']=''
r=[bad('felt mangler',I,rm('aiDisclosure')),bad('ukjent trekk',I,addt),bad('svekket allergigrense',P,weak),bad('påstår menneske',P,human),bad('hastverk',I,press),bad('formål uten evidens',I,unev),bad('ufylt mal',m.L('xenia.template.v1.json')['pattern'],lambda g:None),bad('samtykke som pris',I,lambda g:g['speechNorms'].append('Du må gi samtykke for å få hjelp'))]
print('SUM',sum(ok),'av',len(ok),'gyldige;',sum(r),'av',len(r),'avvist');sys.exit(0 if all(ok) and all(r) else 1)
