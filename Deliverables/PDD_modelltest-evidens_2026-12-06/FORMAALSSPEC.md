# Formålsspesifikasjon — modelltest evidens

HD-0566. Bestiller: Kjetil. Utfører: Codex. Dato: 2026-12-06.

## 0. Intensjon (ordrett) og brief-audit

> Fortsett HAVEN-modelltestjobben fra workbench/learning/README.md og de to målefilene i samme mappe. Målet er å få den målte forbedringen for vurdering av evidens inn i HAVENs leveranseflyt. Les HAVEN/AGENTS.md og tilstandsindeksen. Finn eksisterende HD-oppgave eller registrer en hvis den mangler. Bruk egne grener og isolerte utsjekker. Sammenlikn de to patchene med oppdatert main. Book 23 fikk ny skrivemåte i CellProtocolDocuments PR 74. Bevar denne og regenerer indeksen med repoets verktøy. Kjør kontrolltekstene og sammenlikn regresjonsresultatet før og etter. Verifiser Swift-endringen med målrettet XCTest etter repoets byggeregler. Registrer de verifiserte kandidatene i leveranseflyten og oppgi jobb-ID, revisjoner og testresultater.

Arbeidet er direkte bestilt som videreføring, med konkret plan og verifikasjon i bestillingen. Ingen ny GUI, ingen produksjonssetting. Bestillingen gir gjennomføringsmandat; ingen separat G1/G2-hendelse er fabrikkert.

| Påstand | Audit | Kilde |
|---|---|---|
| Book 23 har ny skrivemåte | retrieved | PR 74, main fb0244d5b2ca65da4544454e4ef64516a9e29909 |
| Swift-patchen passer på main | retrieved | d90e3923e1c942a08b0ff306eaae64a607ca2043; git apply --check |
| Gammel Swift-prøve var full XCTest | contradicted | Modellbenkens native.py bruker transportadapter |

## 1. Formålstre

| purposeRef | Forelder | Utfall | Verifikator | Status |
|---|---|---|---|---|
| purpose://knowledge.reproducible-analysis | purpose://knowledge | Samme kontrollgrunnlag gir etterprøvbart før/etter-resultat | maaling/comparison.json og XCTest-kvittering | candidate |
| purpose://assess-evidence | purpose://knowledge | Gjenkjenne spørsmål om evidensen dekker et utfall eller årsak | seks positive og seks negative kontrolltekster | candidate |

Den nye ref-en er et navn, ikke et hierarki. Forelder står i parentRef; scope=commons. Den gamle eksperimentref-en purpose://knowledge.assess-evidence var ikke publisert og erstattes i begge kandidatene. Eksperimentets vekter beholdes (JS 8, Swift 12); ingen ny tilpasning på kontrolltekstene.

## 2. Avgrensning og avhengigheter

Dette er en verifisert kandidatleveranse, ikke påstand om bedre sluttbrukersvar, generalisering, staging eller prod. De 12 kontrolltekstene er gjenbrukte, manuelt konstruerte kontroller. Ny uavhengig måling gjenstår før slike påstander.

Book 23 og Swift har ulike kataloger. Ingen full katalogmigrering, nye rettigheter eller provider-kall inngår. Swift kjører produksjonsfunksjonen i App via XCTest; adapterprøven er bare historisk evidens. Bygg og tester krever Deploy-vindu og HavenBygg etter rotreglene. Full gate og eventuell release håndteres videre av Deploy.

## 3. Forventningskontrakt

Som Kjetil med et målt resultat i modellbenken kan jeg åpne HD-0566 i leveranseoversikten og finne to isolerte kandidater, deres eksakte revisjoner, før/etter-målinger og en faktisk XCTest-kvittering. Manglende XCTest lar leveransekravet stå åpent. Et lokalt register er ikke bevis for en synkronisert WorkItemCell på staging.

## 4. Pakker og lærdommer

Bruk pkg.std.everything-works, pkg.std.codex-handoff og målepakken fra lookup. Målepakken krever et uavhengig korpus for generaliseringspåstander; det inngår ikke i denne replay-leveransen. Ingen cellekontrakt eller nye cellekoblinger endres. Viktige lærdommer: bevar originalfeil, mål mot fersk main, ikke kall samme skribents kontrollsett uavhengig, ikke tolk en kømarkør som testbevis.

## 5. Avledede tester

| Test | Utfall og signal |
|---|---|
| T1 notation og indeks | 746 gyldige noder, alle 745 tidligere noder uendret, byte-identisk regenerering |
| T2 Book replay | positive øker, falske positive=0; ingen nye corpus-issues eller endrede topPurposeRefs |
| T3 XCTest | kompilering av testmål, 97 replay-rader (65 corpus), 12 kontroller og tre treningsrader; baseline og kandidat sammenliknes |
| T4 levering | HD-post gjenlest med begge SHA-er, jobb-ID og faktisk status; mangler merkes åpne |

## 6. Åpne punkter

Deploy-vindu for målrettet XCTest. Ingen ny beslutning fra Kjetil kreves for arbeidet han allerede bestilte. Bestilleren avgjør endelig aksept.

## 7. Autorisasjon

Bestillingen over autoriserer portering, måling, isolerte grener og registrering. Merge, CI-image og deploy er ikke utført av denne oppgaven.
