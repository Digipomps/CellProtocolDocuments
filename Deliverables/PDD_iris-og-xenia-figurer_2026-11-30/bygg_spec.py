p='FORMAALSSPEC.md';s=open(p).read()
def sec(n,m,body):
    global s
    i=s.index(f'## {n}.'); j=s.index(f'## {m}.')
    h=s[i:s.index('\n',i)+1]; s=s[:i]+h+'\n'+body.strip()+'\n\n'+s[j:]
C='purpose://candidate.iris-og-xenia-figurer'
sec(0,1,'''> Lag også personer på Iris og Xenia slik at vi kan bruke dem som maler også.

Lest av Claude 2026-11-30. `P` = `Deliverables/Kallimachos_Bibliotekar_Persona_og_Funksjonsplan_2026-08-05.md`.

| Påstand / antatt kapabilitet | Audit | Kilde |
|---|---|---|
| Iris er reservert som navn for onboarding-AI-en («hjelper folk over»). P sier «etter Kallimachos v1». | retrieved | P, Navneregister og Beslutninger 5 |
| Xenia er klassenavn for tjeneste-concierger. Palazzo-conciergen er første instans. | retrieved | P, Beslutninger 4 |
| Persona endrer presentasjon, aldri autoritet. Cellen navngis etter rolle. | retrieved | P, Navneregister |
| HAVEN-figurer bruker `haven-figure-traits.v1` (fire trekk) og dåpes ikke av brukere. | retrieved | CellScaffold origin/main `Sources/ScaffoldKit/CommonsLibrarian/haven-figure-traits.v1.json`; P |
| Kallimachos har en maskinlesbar persona i `haven.commons-librarian-persona.v1` som lastes fra bundle. | retrieved | `commons_librarian_persona.v1.json`, `CommonsLibrarianModels.swift:73` |
| Dagens persona-struct er bare for Kallimachos. En generell mal finnes ikke. | retrieved | `CommonsLibrarianModels.swift:73-108`: feltene er for én figur, uten malfelt |
| Onboarding har skript og celle (`cell:///GuidedOnboarding`), men ingen figur. | retrieved | `Sources/App/Cells/PersonalCopilot/GuidedOnboardingCell.swift:8-30`, søk etter ordet Iris i CellScaffold ga ingen figurtreff |
| Palazzo-conciergen har regler for allergi og vin, men ingen persona. | retrieved | PalazzoScaffold `PalazzoConciergeCorpusCell.swift:15-60`, søk etter Xenia ga null treff |
| Palazzo har en egen gjestevendt stil som skal brukes. | recalled | Palazzo-stilguide i `PalazzoComunaleScaffold/docs/` (eksisterer; ikke lest i denne oppgaven) |''')
def r(k,t,par,o,v): return f'| {C}.{k} | {t} | {par} | {o} | {v} | candidate |'
rows='\n'.join([
 r('root','Iris og Xenia som personer og maler','purpose://human-agency','Kjetil kan bruke to godkjente figurer, og lage en ny instans ved å fylle inn en mal, uten å endre kode.','§3 er levert og §5 grønn'),
 r('mal','Felles mal for HAVEN-figurer',f'{C}.root','Én JSON-mal beskriver det alle figurer har til felles: rollenavn, egennavn, navnehistorie, trekk, talenormer, formål og harde grenser. Figuren gir aldri rettigheter.','test.mal.gyldig, test.mal.avviser'),
 r('iris','Iris hjelper nye over',f'{C}.root','En ny bruker vet hva HAVEN er, hva som er valgfritt og hva neste steg er. Iris gir seg når brukeren er over og overleverer til Butleren.','test.iris.dok, test.iris.instans'),
 r('iris.grenser','Iris presser ikke og lagrer ikke uten ja',f'{C}.iris','Iris krever aldri data eller samtykke for å hjelpe, og brukeren kan hoppe over eller avbryte alt. Ingen hastverk eller telling av fremdrift.','test.iris.grenser'),
 r('xenia','Xenia er vertskapet i en tjeneste',f'{C}.root','En gjest får svar på tjenestens eget, med kilde og ferskhet. Finnes det ikke, sier Xenia det og sender til et menneske.','test.xenia.dok, test.xenia.instans'),
 r('xenia.palazzo','Palazzo-conciergen er første instans',f'{C}.xenia','Malen fylt for Palazzo, uten å gjenta eller mykne opp Palazzos regler for allergi, alkohol og vin.','test.xenia.palazzo'),
 r('xenia.grenser','Xenia svarer aldri på alvorlig allergi og tar ingen betaling',f'{C}.xenia','Harde grenser er arvet av alle instanser og kan ikke slås av i malen.','test.xenia.grenser'),
 r('maler','Maler kan instansieres og kontrolleres',f'{C}.root','Et lite program lager en instans fra malen og avviser feil: manglende felt, ukjent trekk, svekkede grenser, tekst som påstår menneske.','test.mal.avviser'),
 r('ikke-kjoretid','Skal ikke endre kjøretid',f'{C}.root','polarity: prohibited. Ingen endring i CellScaffold eller PalazzoScaffold i denne oppgaven.','test.ingen-kode')])
sec(1,2,f'''| purposeRef | Tittel | Forelder | Goal (outcome) | Verifier | Status |
|---|---|---|---|---|---|
{rows}

`purpose://human-agency` er gjenbrukt fra Book 23. Resten er kandidater, navngitt her.''')
sec(2,3,'''Hva dette IKKE er:
- Ingen nye celler, keypaths eller flater. Iris kobles ikke til `GuidedOnboarding`, og Xenia kobles ikke til Palazzo-cellen, i denne oppgaven.
- Ingen endring av `haven-figure-traits.v1`. Nye trekk (se §6) er forslag til `v2`.
- Ingen publisering og ingen offentlig tekst. Claim-review kommer før offentlig bruk.

| Kapabilitet | Kilde (fil) | Avgrensning | Må virke før test? |
|---|---|---|---|
| Kallimachos-personaen som forbilde | `commons_librarian_persona.v1.json` | Dekker navn og trekk, ikke formål, grenser eller maler | nei |
| Trekkvokabular | `haven-figure-traits.v1.json` | Fire trekk | nei |
| Palazzos regler | `PalazzoConciergeCorpusCell.swift` | Gjelder Palazzo; Xenia-klassen arver dem bare som gulv | nei |
| Onboarding-skript | `GuidedOnboardingCell.swift` | Iris beskriver figuren, ikke flyten | nei |''')
sec(3,4,'''| Leveranse | Type | Hvor | Referanse | Godkjent |
|---|---|---|---|---|
| Iris: persondokument | fil | denne mappen, `IRIS_PERSONA.md` | samme struktur som P | nei |
| Xenia: persondokument | fil | `XENIA_PERSONA.md` | samme struktur som P | nei |
| Felles mal | fil | `maler/haven-figure-template.v1.json` | utvider feltene i `commons_librarian_persona.v1.json` | nei |
| Iris-instans | fil | `maler/iris.v1.json` | malen fylt | nei |
| Xenia-klassemal og Palazzo-instans | filer | `maler/xenia.template.v1.json`, `maler/xenia.palazzo.v1.json` | malen fylt | nei |
| Instansieringsprogram med prøver | testutdata | `maler/lag_figur.py`, `TESTRESULT.md` | 0 feil på gyldige, avvisning på ugyldige | nei |''')
i=s.index('## 5.');j=s.index('## 6.');seg=s[i:j]
add='\n'.join(f'| {t} | {C}.{k} | {h} | {e} | venter |' for t,k,h,e in [
 ('test.mal.gyldig','mal','`lag_figur.py` validerer malen og begge klasser','TESTRESULT.md#mal'),
 ('test.mal.avviser','maler','Prøv: felt mangler, ukjent trekk, svekket grense, «jeg er et menneske». Alle skal avvises','TESTRESULT.md#avviser'),
 ('test.iris.dok','iris','Les mot sjekkliste: rolle, formål, talenormer, overlevering, grenser','ACCEPT.md#iris'),
 ('test.iris.instans','iris','Lag Iris fra malen','TESTRESULT.md#iris'),
 ('test.iris.grenser','iris.grenser','Søk etter hastverksord og samtykke som krav i instansen','TESTRESULT.md#iris-grenser'),
 ('test.xenia.dok','xenia','Les mot samme sjekkliste','ACCEPT.md#xenia'),
 ('test.xenia.instans','xenia','Lag Palazzo fra klassemalen','TESTRESULT.md#xenia'),
 ('test.xenia.palazzo','xenia.palazzo','Sammenlign harde grenser med `PalazzoConciergeCorpusCell.swift`','ACCEPT.md#palazzo'),
 ('test.xenia.grenser','xenia.grenser','Instans som fjerner allergigrensen skal avvises','TESTRESULT.md#xenia-grenser'),
 ('test.ingen-kode','ikke-kjoretid','`git status` i CellScaffold og PalazzoScaffold viser ingen nye endringer fra denne oppgaven','TESTRESULT.md#kode')])
for t in ['test.build','test.regression','test.rule-change-updates-tests','test.no-time-only-waits','test.no-hidden-skips','test.no-access-bypass','test.unstable-repeated']:
    seg='\n'.join((l.replace('| venter |','| ikke relevant: ingen kode endres |') if l.startswith(f'| {t} ') else l) for l in seg.split('\n'))
seg=seg.rstrip()+'\n'+add+'\n\n';s=s[:i]+seg+s[j:]
sec(6,7,'''1. **Iris:** skal Iris være en kort hjelper som gir seg når brukeren er over (anbefalt), eller en figur man kan hente igjen senere?
2. **Trekk:** Kallimachos-vokabularet har fire trekk og mangler «tålmodig» og «gjestfri». Skal jeg foreslå `haven-figure-traits.v2` med dem (anbefalt), eller bruke bare de fire?''')
s=s.replace('| 0 | 2026-11-30 | Opprettet | Losen |','| 0 | 2026-11-30 | Opprettet | Claude |\n| 1 | 2026-11-30 | §0–§3, §5 og §6 fylt ut | Claude |')
open(p,'w').write(s)
