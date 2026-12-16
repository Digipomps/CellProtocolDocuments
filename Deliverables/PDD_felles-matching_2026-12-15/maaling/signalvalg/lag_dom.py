exec(open('/private/tmp/claude-501/s/929040329163/scratchpad/signal.py').read())
V['T tema+tittel']=lambda I:C(I,dict(c=.6,t=.6,g=0,d=0))
V['S tema+tittel+stikkord']=lambda I:C(I,dict(c=.6,t=.6,g=.4,d=0))
PR=[['helse'],['KI'],['klima'],['havvind','kraftnett'],['psykisk helse','skole'],['personvern','KI'],['EU','forsvar'],['landbruk','matsikkerhet'],['bolig'],['frivillighet','ungdom'],['sykehus','fastlege'],['kultur','film'],['innvandring','integrering'],['havbruk'],['demokrati','ytringsfrihet'],['barnehage','utdanning']]
pool={}
for p,I in enumerate(PR):
    for n,f in V.items():
        for k,x in enumerate(top(f(I))): pool.setdefault((p,x),{})[n]=k
