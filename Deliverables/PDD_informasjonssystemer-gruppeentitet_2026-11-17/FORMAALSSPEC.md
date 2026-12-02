# Formålsspesifikasjon — Informasjonssystemer som gruppeentitet

Oppgavemappe: `PDD_informasjonssystemer-gruppeentitet_2026-11-17` · Opprettet 2026-11-17 · Iterasjon 4 (G1 godkjent 2026-11-18 for iterasjon 4) · Iterasjon 5 (2026-12-02): kandidat, venter på Kjetils godkjenning

> Regel: ingen plan før G1 er godkjent av Kjetil. For GUI: ingen implementering før G1-GUI (rendret bilde) er godkjent.
> Et dokument om leveransen teller aldri som leveransen.

## 0. Intensjon (ordrett) og brief-audit

Kjetil, 2026-11-17 08:46Z:

> Vi bør opprette Informasjons sytemer gruppa på Ifi som egent entitet. Det er en gruppe entitet, i likhet med Digipomps og DiMy, som i  denne sammenhengen er administrert av Petter (Nielsen) og meg. Vi må altså være i eiergruppa til Informasjons Systemer.

Kjetil, 2026-11-18 19:29Z (i tråden om forskningsdataverktøy):

> Ja jeg bekrefter at gruppeentiteten Informasjonssystemer (eid av meg og Petter Nielsen) også skal utstede forskerrollen til studentene. Det er den korrekte eierskapsmodellen. Den som eier hardwaren eier sansynligvis scaffoldet men andre kan eie sine egne celler også.

Kjetil, 2026-11-18 20:03Z (svar på §6):

> 1. gjør forslaget men det må være konfigurerbart for å støtte ulike eierskapsavtaler. 2. Start meg meg alene. 4. Gå for den 5. Nøkkel på staging.

Kjetil, 2026-12-01 22:38Z (grunnlaget for iterasjon 5):

> Dette er svært sentral funksjonalitet som må være helt generell og være en del av CellBase …

Iterasjon 5 følger `GRUPPEENTITET-I-CELLBASE-DESIGN.md` §14 (kopi i mappen). Endrede og nye formål er merket
kandidat og venter på Kjetils godkjenning.

Sammenheng fra prosjektet (ikke Kjetils ord): gruppa er en naturlig utsteder av forskerrollen i
`PDD_forskningsdata-verktoy_2026-11-17` (CPD #45, spørsmål 2 «hvem utsteder forskerrollen»), en naturlig
eier av N2-samlecellen der (spørsmål 4), og en naturlig mottaker/vilkår for studentenes modellkilder i
`PDD_formal-velger-modellkilde_2026-11-16` (CPD #44) og for «hvem er student» i Mistral-kvote-PDD-en.

Kodestand som er lest: CellProtocol `14fd9dc` (main, 12.11), CellScaffold `57ce8c0` (main, 17.11),
PyCellProtocol `251314c` (main, 13.11), GoCellProtocol `9ea5cc9` (main, 28.10), CellProtocolDocuments main 17.11.

| Påstand i intensjonen / antatt kapabilitet | Audit | Kilde |
|---|---|---|
| Digipomps er en gruppeentitet i HAVEN | **delvis — contradicted som entitet.** `entity:digipomps` er en *referansestreng* registrert som administrator av scaffolden (staging 2026-09-23, prod 2026-09-24, representanter via `ScaffoldMandate` signert av scaffold-eier). Den har ingen nøkkel, ingen medlemsliste og ingen styringsregel. Book 07 sier selv: «an organization name is not proof of legal status or signing power» | `CellScaffold/Sources/App/Cells/Admin/ScaffoldAdministratorRegistryCell.swift`, `ScaffoldMandate.swift`; `CellProtocolDocuments/Book/07_Scaffold_Runtime.md` (administrator-avsnittet); `Gap_Analysis.md` SAD-04 |
| DiMy er en gruppeentitet i HAVEN | **contradicted.** «`entity:dimy` er ikke opprettet noe sted» (Gap_Analysis SAD-04, rettet 2026-09-25); ingen senere kode endrer det. DiMy finnes bare som navn/slug (betalingsmottaker `dimy`, konferanse-`actorSlug`) | `Gap_Analysis.md` SAD-04; grep `entity:dimy` i CellScaffold `Sources/` gir 0 treff |
| Det finnes en modell for gruppe-/selskapsentitet med eiere | **retrieved, delvis.** `CellBase/Organization/`: `EntityKind.organization`, `GovernancePolicy` (medlemmer med roller, signeringsregler, `amendmentRuleID`), `OrganizationActionProposal`, `OrganizationApproval`, `ApprovalBundle`, `GovernancePolicyEvaluator` + 17 tester. Dette er PR 1 av fem i planen Kjetil besluttet 2026-10-08. PR 2 (organisasjonsgenesis, policykjede, sperre mot `same_entity`), PR 3 (hvelvet `OrganizationVaultCell`), PR 4 (fullmaktsbevis + verifikator) og PR 5 (Brreg) finnes **ikke** | `CellProtocol/Sources/CellBase/Organization/*.swift`; `CellProtocol/Tests/CellBaseTests/GovernancePolicyEvaluatorTests.swift`; `CellProtocol/Docs/Organization_Entities_and_Group_Signing_NO.md` (G1 besluttet 2026-10-08, G2 «venter») |
| Modellen finnes i Python og Go | **contradicted.** grep `governance|OrganizationMember|EntityKind` i PyCellProtocol og GoCellProtocol: 0 treff | PyCellProtocol `251314c`, GoCellProtocol `9ea5cc9` |
| Et Agreement-vilkår kan kreve «har en rolle utstedt av gruppa» | **retrieved i Swift, contradicted i Py/Go.** Swift `ProvedClaimCondition` krever VC, subjekt = requester, gyldig bevis og at utsteder er godkjent av TrustedIssuer-runtime. Py/Go har ingen `ProvedClaimCondition` (grep 0 treff). Py/Go har VC-kjeden fra identity_link-fixturene og `LookupCondition` for invitasjon/medlem i chat | `CellProtocol/Sources/CellBase/Agreement/Condition/Implementation/ProvedClaimCondition.swift:68–140`; minne om interop-fixtures (CellProtocol #75, Py #2, Go #36) — **recalled**, ikke lest på nytt i denne runden |
| «Student» eller «kull» finnes som begrep | **contradicted** (målt i Mistral-PDD-en 15.11, ikke målt på nytt) | `masterhaven26/pdd-mistral-kvote/FORMAALSSPEC.md` §0 |
| Scaffold-administratorregisteret kan ha Informasjonssystemer i tillegg | **contradicted.** Registeret har nøyaktig én `administratorEntityRef` per scaffold; et annet navn krever `administrator.transfer`. Staging har `entity:digipomps` | `ScaffoldAdministratorRegistryCell.swift:91–128,223–253` |
| Petter Nielsen har en identitet i HAVEN | **unavailable.** Ikke målt. Kjetil sender selv invitasjon når staging er stabil (prosjektminne 12.11) | — |
| Informasjonssystemer er en juridisk enhet | **recalled: nei.** Det er en forskningsgruppe ved Institutt for informatikk, UiO. UiO er den juridiske enheten. Ikke verifisert mot Brønnøysund i denne runden | uio.no-siden for oppgavene (prosjektets tema) |

**Hovedfunn:** «i likhet med Digipomps og DiMy» finnes ikke som et ferdig mønster å kopiere. Digipomps er en
navnelapp med representant-fullmakter for én scaffold, og DiMy er ikke opprettet. Den modellen Kjetil besluttet
8. oktober (selskapsentitet forseglet til en signert styringspolicy, der personer godkjenner *bruk* av
gruppenøkkelen) er riktig grunnlag, men bare regelmotoren er bygd, og bare i Swift. Denne PDD-en foreslår å
gjøre Informasjonssystemer til den **første ekte gruppeentiteten** etter den modellen, i den smale formen
studentene trenger, og samtidig bygge det samme i Python og Go.

## 1. Formålstre

| purposeRef | Tittel | Forelder | Goal (outcome) | Success signals | Verifier | Status |
|---|---|---|---|---|---|---|
| purpose://candidate.informasjonssystemer-gruppeentitet.root | Informasjonssystemer finnes som egen gruppeentitet, styrt av Kjetil og Petter | purpose://governance | Gruppa har egen nøkkel og egen styringspolicy der Kjetil og Petter er eiere. Den kan gi og trekke tilbake roller som andre celler sjekker gjennom Agreement-vilkår, likt i Swift, Python og Go | Kjetil ser gruppa med to eiere i Binding og på web; en student får rollen «MasterHAVEN26-student», og en celle med vilkåret slipper studenten inn og nekter en fremmed, i alle tre språk | test.ge.e2e | candidate |
| purpose://candidate.informasjonssystemer-gruppeentitet.genesis | Gruppa blir født med en signert styringspolicy | root | Én `OrganizationGenesisSeal` signert av grunnleggerne peker på `GovernancePolicy` v1. Gruppenøkkelen lages av hvelvet og forlater det aldri. Ingen person blir `same_entity` med gruppa. En gruppe kan også erklæres av nodens eier eller opprettes fra en flate mens noden kjører; begge står på nivået «nodens register» (signert av noden) til en definisjonsfil fester dem | Seglet verifiseres av en tredjepart; et forsøk på å lenke Kjetils person-identitet som `same_entity` med gruppa avvises | test.ge.genesis, test.ge.no-same-entity | candidate (= organisasjonsplanens PR 2). **Endret 2026-12-02: kandidat, venter på Kjetils godkjenning.** |
| purpose://candidate.informasjonssystemer-gruppeentitet.owners | Kjetil og Petter er eiergruppa | genesis | Policyen har to medlemmer med rollen `owner`. Regelen «roller» (gi/trekke rolle) krever én eier. Regelen «styring» (endre policy, legge til eller fjerne eier) krever begge, med distinkte personer | En eier alene kan gi en studentrolle; en eier alene kan **ikke** legge til en tredje eier; begge sammen kan | test.ge.owners-rules | candidate (spm. 1 besvart 18.11: forslaget, konfigurerbart) |
| purpose://candidate.informasjonssystemer-gruppeentitet.ownership-agreement | Eierskapsavtalen er konfigurerbar | owners | Hvilke handlinger som krever én eier, flere eiere eller alle, er data i policyen (`SigningRule.anyOf` per `actionClass`), ikke kode. Gruppa starter med malen «roller: én eier; styring: alle eiere», og kan bytte til en annen avtale (f.eks. «alt krever to», «én eier alene», «to av tre») som en ny policyversjon godkjent etter gjeldende styringsregel | Tre maler gir hver sitt forventede utfall på samme forslag uten kodeendring; et bytte av mal uten godkjenning etter gjeldende regel avvises; Swift, Py og Go gir samme utfall | test.ge.ownership-templates | candidate (Kjetil 18.11) |
| purpose://candidate.informasjonssystemer-gruppeentitet.owner-onboarding | Petter kommer inn uten at Kjetil må vente | owners | Gruppa kan starte med Kjetil som eneste eier (v1) og få Petter som eier i v2 når han har en identitet. Overgangen er en ny policyversjon, ikke en ny nøkkel | v1 → v2 ligger i policykjeden med `previousPolicyHash`; roller utstedt under v1 er fortsatt gyldige | test.ge.policy-chain | candidate (spm. 2 besvart 18.11: start med Kjetil alene) |
| purpose://candidate.informasjonssystemer-gruppeentitet.vault | Gruppenøkkelen brukes bare etter godkjenning | genesis | `OrganizationVaultCell` signerer nøyaktig et forslag som `GovernancePolicyEvaluator` har godtatt, og fører forslag, godkjenninger og signatur i gruppas journal. Nøkkelen kan ikke eksporteres | Signering uten bundle, med brukt nonce, med utløpt forslag eller med fremmed godkjenner avvises; journalen viser hvem som godkjente | test.ge.vault-negative, test.ge.journal | candidate (= organisasjonsplanens PR 3, smalt: CellVapor-hvelv med programvarenøkkel på staging, merket testnøkkel; spm. 5 besvart 18.11) |
| purpose://candidate.informasjonssystemer-gruppeentitet.approve | Eier godkjenner med egen nøkkel | vault | Eieren ser hva som skal signeres (sammendrag laget av hvelvet fra payloaden), og godkjenner i Binding med Face ID eller på web med passkey | Godkjenning fra Binding og fra web gir samme bundle-format; et sammendrag som ikke svarer til payloaden avvises | test.ge.approve-binding, test.ge.approve-web | candidate |
| purpose://candidate.informasjonssystemer-gruppeentitet.roles | Gruppa gir roller som VC | vault | Gruppa utsteder rolle-VC-er (`InformasjonssystemerRoleCredential` med `role` = `student`, `researcher`, `supervisor`, kull og gyldighet) til en persons domene-identitet. Utstederen er gruppas nøkkel. Forskerrollen til studentene utstedes av gruppa (bekreftet av Kjetil 18.11) | En utstedt VC verifiseres mot gruppas nøkkel i Swift, Python og Go fra samme fixture | test.ge.role-vc-fixture | candidate (`researcher` bekreftet 18.11; øvrige rollenavn: §6 spm. 3) |
| purpose://candidate.informasjonssystemer-gruppeentitet.revoke | Roller kan trekkes tilbake | roles | Gruppa fører en statusliste. En tilbaketrukket rolle slutter å oppfylle vilkår ved neste tilgang, ikke ved neste innlogging | Etter tilbaketrekking avvises neste kall i en celle som allerede har gitt kontrakt | test.ge.revoke-next-access | candidate |
| purpose://candidate.informasjonssystemer-gruppeentitet.status-offline | Rollen sjekkes per kall uten å spørre gruppa | revoke | Statuslisten er signert av gruppa og speiles til noden ved hver endring. Vilkåret sjekker VC og status lokalt per kall. Er speilet eldre enn en fast grense (forslag 10 min) eller utilgjengelig, feiler vilkåret lukket med en egen grunn («rollestatus ukjent»), ikke som «ingen rolle» | Med gruppas side nede: gyldig rolle slippes inn mens speilet er ferskt; etter grensen avvises kallet med grunnen «rollestatus ukjent»; ingen nettverkskall til gruppa per kall | test.ge.status-offline | candidate |
| purpose://candidate.informasjonssystemer-gruppeentitet.condition | Celler sjekker rollen gjennom Agreement-vilkår, likt i tre språk | roles | Ett vilkår «har rolle R fra Informasjonssystemer» (`ProvedClaimCondition` med `requiredCredentialType`, utsteder godkjent i TrustedIssuer). Samme vilkår gir samme svar i Swift, Python og Go. Ingen språkspesifikk snarvei. Status når andre noder gjennom en åpen, signert liste (`status.list`) | Én positiv og fire negative (fremmed, feil rolle, tilbaketrukket, utløpt) gir likt utfall i 3 × 5 kjøringer | test.ge.condition-interop | candidate. **Endret 2026-12-02: kandidat, venter på Kjetils godkjenning.** |
| purpose://candidate.informasjonssystemer-gruppeentitet.trust-anchor | Gruppa er en godkjent utsteder bare der noden sier det | condition | Nodens eier (staging: Digipomps-administratoren) legger gruppas nøkkel inn som godkjent utsteder for rollene, med formål. Å finnes som gruppe gir ingen tillit i seg selv: å grunnlegge eller erklære en gruppe gir ingen tillit, og oppføring er en egen handling fra nodens eier per forbrukerkontekst (`trust.list`) | Uten oppføring i TrustedIssuer avvises en ellers gyldig rolle-VC | test.ge.issuer-not-trusted | candidate. **Endret 2026-12-02: kandidat, venter på Kjetils godkjenning.** |
| purpose://candidate.informasjonssystemer-gruppeentitet.not-uio | Gruppa later ikke som den er UiO | root | Profilen sier «forskningsgruppe ved Institutt for informatikk, UiO», `legalIdentifier` er tom, og evidensen er en lenke til gruppas side. Ingen flate viser gruppa som UiO eller som juridisk enhet | Inspeksjon av profil og flater; ingen `legalIdentifier`, ingen UiO-logo | test.ge.profile-honest | candidate |
| purpose://candidate.informasjonssystemer-gruppeentitet.owns-cells | Gruppa eier sine egne celler på en scaffold den ikke eier | root | Den som eier maskinvaren eier scaffolden (staging: Digipomps). Gruppa kan likevel eie egne celler der, blant annet hvelvet sitt, rollecellen og senere N2-samlecellen. Gruppa har to identiteter: cellenes eier og hvelvets nøkkelforvalter. Ingen av dem er scaffold-eieren eller en enkeltperson, og nøkkelforvalteren eier aldri en celle. Scaffold-eieren kan drifte, stoppe og gjenoppta cellen, men kan ikke signere som gruppa eller gi roller. Stopp og gjenopptak er kall mens noden kjører, ført i nodens signerte register; bare operatøren kan oppheve en operatørstopp | Gruppecellenes `owner` er gruppas eieridentitet, ikke nøkkelforvalteren; scaffold-eierens kall til `role.issue` avvises; scaffold-eieren kan stoppe og gjenoppta cellen; en gjenopprettet cellefil fra før stoppen er fortsatt stoppet | test.ge.owns-cells | candidate (Kjetil 18.11). **Endret 2026-12-02: kandidat, venter på Kjetils godkjenning.** |
| purpose://candidate.informasjonssystemer-gruppeentitet.owner-surface | Eierne ser og styrer gruppa | root | En flate «Informasjonssystemer» viser eiere, policyversjon, utstedte roller og ventende forslag, med handlingene gi rolle, trekke rolle, godkjenne og avvise. Finnes i Binding og på web | Bildene i `images/` godkjent (G1-GUI); handlingene finnes i `reachableActionKeypaths` | test.gui.parity, test.skeleton.purpose-actions-reachable | candidate |
| purpose://candidate.informasjonssystemer-gruppeentitet.member-view | Studenten ser sin rolle | roles | Studenten ser «Du er MasterHAVEN26-student i Informasjonssystemer, gyldig til …» og hvem som utstedte den, i Binding og på web | Bilde godkjent; teksten kommer fra VC-en, ikke fra en lokal etikett | test.gui.parity | candidate |
| purpose://candidate.informasjonssystemer-gruppeentitet.consumers | De andre student-PDD-ene kan bruke gruppa | condition | Forskerrollen (CPD #45), studentkullet for modellkvote (Mistral-PDD) og «hvem ser Kjetils laptopmodell» (CPD #44) kan peke på dette vilkåret i stedet for å lage egne | Hver av de tre spesifikasjonene har en rad som peker hit, eller sier hvorfor ikke | test.ge.consumers-linked | candidate |
| purpose://candidate.informasjonssystemer-gruppeentitet.many-groups | Mange grupper per node, isolert fra hverandre | root | Mange grupper kjører i én prosess, hver med egen eieridentitet, organisasjonsnøkkel, lagring, nektingstilstand og stopp. En annen gruppe på noden kan ikke lese, signere for, nekte eller sulte gruppa. Ingenting i lagringen velger gruppa; cellen finner seg selv ved sin beviste eiernøkkel. En nektet gjenoppretting feiler lukket og skriver ingenting, per gruppe | To grupper på én node: én nektet og én klar; duplikat anker, eiernøkkel, forvalternøkkel eller cellenavn nektes; lagret anker-ID for feil gruppe gir `group_binding_mismatch` | test.ge.many-groups | kandidat (ny 2026-12-02), venter på Kjetils godkjenning |
| purpose://candidate.informasjonssystemer-gruppeentitet.cellbase-feature | Gruppeentiteten er en del av CellBase | root | `import CellBase`, ett vertsobjekt per resolver, ingen gruppespesifikk Swift. Ingen WebAuthn, Vapor eller Fluent i CellBase; CellScaffold beholder bare vertsoppgaver (Vapor-kobling, WebAuthn, kontooppslag, identitetsmanifest) | Gruppesuitene i CellProtocol er grønne på Linux med Swift 6.1 og 6.4 og i macOS-workflowen; CellBase avhenger ikke av Vapor; CellScaffolds `Sources/App` kompilerer mot det | test.ge.cellbase-build | kandidat (ny 2026-12-02), venter på Kjetils godkjenning |
| purpose://candidate.informasjonssystemer-gruppeentitet.generic-consumer | En forbruker bruker en gruppe uten gruppespesifikk kode | consumers | En forbruker (medlemsbevis, studentkvote, Palazzo) fører opp en gruppe for sin egen tillitskontekst med ett kall og leser status fra en annen node. Å opprette eller erklære en gruppe gir ingen tillit | En ny gruppes VC feiler `ProvedClaimCondition` til gruppa er ført opp, og godtas etterpå; to kontekster lever side om side; status leses over to resolvere | test.ge.generic-consumer | kandidat (ny 2026-12-02), venter på Kjetils godkjenning |

Regler: nye noder er `purpose://candidate.informasjonssystemer-gruppeentitet.*` og er navngitt her. Forelder for
roten er Book 23 `purpose://governance`. Organisasjonsmodellens eget formål
`purpose://candidate.entitetsdata.organization-acts-through-mandated-persons` er overordnet designkilde; denne
PDD-en leverer den første bruken av den.

## 2. Avgrensning og avhengigheter

Hva dette **ikke** er:
- Ikke et scaffold-administratorbytte. Digipomps forblir administrator av staging-scaffolden. Informasjonssystemer
  administrerer ingen scaffold.
- Ikke UiO. Gruppa signerer ingenting på vegne av UiO eller Ifi, og har ingen `legalIdentifier`.
- Ikke Brreg-attest (organisasjonsplanens PR 5) og ikke FROST (fase 2).
- Ikke fullmaktsbevis for personer som handler *for* gruppa overfor tredjepart (PR 4). Her signerer gruppa selv
  etter godkjenning. PR 4 kan komme senere uten å endre dette.
- Ikke DiMy. DiMy kan nå opprettes på samme måte, uten gruppespesifikk kode: med en definisjonsfil eller gjennom katalogcellen (`GroupDirectoryCell`), se designet §7. Selve opprettelsen er ikke en del av denne oppgaven. *(Endret 2026-12-02: kandidat, venter på Kjetils godkjenning.)*
- Ingen kontakt med Petter og ingen invitasjoner. Kjetil inviterer Petter når staging er stabil.
- Ingen merge, tag eller deploy. Staging går via HAVEN-Deploy-toget.

Kapabiliteter og avhengigheter oppgaven bygger på:

| Kapabilitet | Kilde (fil) | Avgrensning | Må virke før test? |
|---|---|---|---|
| `GovernancePolicy` + `GovernancePolicyEvaluator` | `CellProtocol/Sources/CellBase/Organization/` | Bare Swift. Ingen rolle `member`/`student`; roller er en åpen streng, så nye roller kan bæres uten kodeendring. Rollekatalogen er tilstand per gruppe, endret ved eierbeslutning og ikke signert av hvelvet (designet §8, beslutning 6; kandidat 2026-12-02, venter på Kjetils godkjenning). Ikke målt i denne runden (17 tester finnes, ikke kjørt) | Ja — kjøres som baseline i WP0 |
| `ProvedClaimCondition` med TrustedIssuer | `CellBase/Agreement/Condition/Implementation/ProvedClaimCondition.swift` | Bare Swift. Ikke målt med en organisasjonsutsteder | Ja |
| VC-kjede i Py/Go | interop-fixtures (CellProtocol #75, PyCellProtocol #2, GoCellProtocol #36) | **recalled**, ikke målt på main i denne runden | Ja — mål i WP0 |
| `EntityAuthorityJournal` | `CellBase/PersistingCells/EntityAuthorityCommit.swift` | Ikke lest i denne runden | Ja, for journal-formålet |
| Kjetils identitet på staging | staging | Finnes (Sara-demoen 12.11). Petters: ikke målt | Kjetil: ja. Petter: nei (owner-onboarding) |
| Godkjenning med Face ID i Binding | `Identity.sign(data:)` i CellApple | Ingen godkjenningsflate for organisasjonsforslag finnes | Bygges her |

## 3. Forventningskontrakt — «Det du kommer til å se»

| Leveranse | Type | Hvor | Referanse | Godkjent |
|---|---|---|---|---|
| Eierflaten «Informasjonssystemer», fylt (to eiere, tre roller utstedt) | bilde | images/ | `gruppe-eier-fylt-{laptop,iphone}-v1.png` | nei (rendret 18.11, G1-GUI spurt) |
| Eierflaten med ventende forslag («Petter som eier — trenger din godkjenning») | bilde | images/ | `gruppe-forslag-{laptop,iphone}-v1.png` | nei (rendret 18.11) |
| Gi rolle til en student | bilde | images/ | `gi-rolle-{laptop,iphone}-v1.png` | nei (rendret 18.11) |
| Studentens visning av egen rolle, gyldig og tilbaketrukket | bilde | images/ | `min-rolle-{gyldig,trukket}-{laptop,iphone}-v1.png` | nei (rendret 18.11) |
| Gruppa finnes på staging med policy v1 (Kjetil) og v2 (Kjetil + Petter) | kjørende flate + testutdata | staging, TESTRESULT.md#e2e | — | nei |
| Samme vilkår, samme svar i Swift, Python og Go (3 × 5) | testutdata | TESTRESULT.md#condition-interop | — | nei |
| PR-er: CellProtocol (genesis, hvelv, rolle-VC, vilkår), CellScaffold (hvelv på staging, flater), Binding (godkjenning), PyCellProtocol og GoCellProtocol (policy, evaluator, vilkår) | PR | GitHub | lenker i PLAN.md | nei |

## 4. Tilknyttede formålspakker og lærdommer

Lærdommer som former dette treet (sitert fra `purpose_dev.py lookup`):

- **lesson.purpose-never-grants-rights** — et formål eller et gruppenavn gir aldri tilgang. Derfor
  `trust-anchor`: gruppa er ikke en godkjent utsteder før nodens eier sier det, og `ProvedClaimCondition` er
  eneste vei inn.
- **lesson.bridge-inferred-architecture-from-one-use** — «i likhet med Digipomps» ble lest i kode før treet ble
  skrevet; Digipomps-mønsteret er et annet (scaffold-administrator) enn det oppgaven trenger.
- **lesson.planned-documented-as-implemented** — organisasjonsdokumentet sier «G2 venter» og «ingen kode er
  endret» selv om PR 1 er bygd; `test.docs-updated` retter det i samme endring.
- **lesson.text-ux-is-not-design** — eier- og studentflatene får bilder før G1-GUI (§3).
- **lesson.corr-approval-surfaces-timed-out** — Petters identitet og Face ID-godkjenning er egne rader i §2,
  og `owner-onboarding` gjør at arbeidet ikke står og venter på dem.


## Formålspakker som festes
- **pkg.std.everything-works** — Alt skal virke (standard kvalitetsport)
    - purpose://quality.build-and-regression: Alle berørte mål bygger og eksisterende tester passerer uten at tester er fjernet eller svekket.
        - test test.build [command]: Bygg alle berørte mål. → TESTRESULT.md#build
        - test test.regression [command]: Kjør hele eksisterende testmengde. → TESTRESULT.md#regression
    - purpose://quality.docs-in-same-change: Alle dokumenter som beskriver endret oppførsel er oppdatert og datert 'Last verified against code'.
        - test test.docs-updated [inspection]: Hver endret kontrakt/atferd har tilsvarende doc-diff. → ACCEPT.md#docs
    - purpose://quality.work-is-visible: Oppgavemappen har oppdatert STATUS.md med gate-tilstand, og et eventuelt planbytte er datert og begrunnet.
        - test test.status-current [inspection]: STATUS.md speiler faktisk tilstand. → ACCEPT.md#status
    - artefakt FORMAALSSPEC.md (port G1): Godkjent formålsspesifikasjon.
    - artefakt PLAN.md (port G2): Arbeidspakker 1:1 mot bladformål.
    - artefakt TESTRESULT.md (port G3): Utdata fra alle avledede tester.
    - artefakt ACCEPT.md (port G3): Forventning mot faktisk, per leveranse.
    - artefakt STATUS.md (port G3): Gate-tilstand og planbytter.
- **pkg.std.gui-surface** — GUI-flate (bilde før kode)
    - purpose://gui.expectation-agreed-before-build: Et rendret bilde per flate/tilstand er godkjent av Kjetil og lagret som referanse i oppgavemappen.
        - test test.gui.reference-image-exists [artifact]: Godkjent referansebilde finnes for hver flate og hver viktig tilstand (tom, fylt, feil). → images/
    - purpose://gui.parity-with-approved-image: Screenshot av faktisk flate ligger side om side med referansebildet i ACCEPT.md, og alle avvik er enten rettet eller godkjent av Kjetil med begrunnelse.
        - test test.gui.parity [inspection]: Side-om-side referanse/faktisk per flate. → ACCEPT.md#parity
    - purpose://gui.surface-loads-in-time: Flaten er synlig innen terskelen angitt i FORMAALSSPEC.md (standard 5 s) på det avtalte miljøet.
        - test test.gui.load-time [measurement]: Lastetid ≤ terskel, tre forsøk. → TESTRESULT.md#load-time
    - purpose://gui.ways-in-are-reachable: SkeletonReachabilityAudit rapporterer ingen elementer som aldri kan sees, og handlingene FORMAALSSPEC §3 navngir finnes i reachableActionKeypaths.
        - test test.skeleton.no-unreachable-elements [command]: Ingen flate har elementer som aldri kan sees; funn navngir handlingene som gaar tapt. → TESTRESULT.md#reachability
        - test test.skeleton.purpose-actions-reachable [inspection]: Hver handling forventningskontrakten (§3) navngir finnes i flatens reachableActionKeypaths. → ACCEPT.md#ways-in
    - artefakt images/ (port G1-GUI): Godkjente referansebilder, ett per flate og tilstand.
    - artefakt skeleton/ (port G1-GUI): CellConfiguration/skeleton-JSON som bildet er rendret fra. Er bildet en mockup i stedet for Porthole-preview, kreves i stedet en renderingserklæring i images/README.md som lister hva skjelettet ikke kan rendre.
- **pkg.std.cell-contract** — Cellekontrakt
    - purpose://cell.contract-explicit: Book/<celle>_contract_v<n>.json finnes, og en validator kjører grønt på alle fixtures.
        - test test.cell.contract-fixtures [command]: Kjør kontraktvalidator mot positive/negative fixtures. → TESTRESULT.md#contract
    - purpose://cell.authorization-honours-keypath: Negative tester viser at feil requester, feil keypath og purpose://prompt.unknown alle avvises.
        - test test.cell.auth-negative [command]: Feil requester / feil keypath / ukjent formål avvises. → TESTRESULT.md#auth
    - purpose://cell.no-empty-stubs: Ingen endepunkt i kontrakten er implementert som no-op uten status 'not-implemented'.
        - test test.cell.stub-scan [inspection]: Liste alle no-op-handlere og avstem mot Gap_Analysis.md. → ACCEPT.md#stubs
    - artefakt contract/ (port G2): Kontrakt-JSON + fixtures (kan være lenke til Book/).
- **pkg.std.cell-combination** — Cellekombinasjon og dataflyt
    - purpose://cells.dataflow-declared: dataflow.md (eller .graffle/.json) finnes med alle kanter navngitt med endepunkt/event.
        - test test.cells.dataflow-matches-contracts [inspection]: Hver kant i dataflow finnes i en kontrakt. → PLAN.md#dataflow
    - purpose://cells.capabilities-declared-with-boundary: FORMAALSSPEC.md §2 lister hver antatt kapabilitet med kildefil og hva den ikke dekker.
        - test test.cells.capability-audit [inspection]: Alle kapabilitetspåstander har audit-status retrieved. → FORMAALSSPEC.md#audit
    - artefakt dataflow.md (port G2): Diagram + kant-tabell.

## Lærdommer du må lese før dekomponering
- **lesson.text-ux-is-not-design** (2026-05-06, major): Kjetil forventet en helt annen flate enn den som ble vist; den tekstlige UX-beskrivelsen var godkjent, bildet var det ikke.
    - forebygging: Rendret bilde (Porthole-preview eller mockup) godkjennes før implementering; bildet er akseptansereferanse.
- **lesson.parity-was-correctness-not-decoration** (2026-05-06, major): Parity-audit mellom Porthole og Binding viste at problemet ikke var manglende dekorasjon, men produktkorrekthet (feil oppførsel).
    - forebygging: Akseptanse sammenligner både bilde og oppførsel (knapper trigger keypaths, felt tar input) — begge i ACCEPT.md.
- **lesson.surface-load-alias-miss** (2026-08-24, blocker): Flatelasting tok 46 541 ms (klientens 45 s-timeout) ved bom, 5 000 ms ved treff; målingen 10.08 målte en mislykket lasting.
    - forebygging: Mål lastetid tre ganger og sjekk logg for navnebom før en flate erklæres ferdig; aliaser må løses server-side eller ikke brukes.
- **lesson.plan-instead-of-delivery** (2026-08-21, major): Kjetil ba om en leveranse flere ganger og fikk planer/dokumenter om leveransen i stedet.
    - forebygging: G1 godkjenner formål, ikke arbeid; etter G2 telles bare artefakter listet i §3 'Det du kommer til å se' som fremdrift. Et dokument om leveransen teller aldri som leveransen.
- **lesson.undocumented-plan-switch** (2026-08-24, major): Tre produktive døgn (22.–24.08) så tomme ut i alle statusdokumenter fordi planbyttet fra bølge 1–3 til deploy-seremonien aldri ble skrevet ned.
    - forebygging: STATUS.md i oppgavemappen oppdateres ved hvert planbytte med dato og hvorfor; sjekkes i test.status-current.
- **lesson.planned-documented-as-implemented** (2026-08-24, major): Book/05_Flows_Lifecycle.md beskrev sekvensnummer, signatur og replay som ikke finnes i structen.
    - forebygging: Docs-diff i samme endring, med 'Last verified against code'-dato; planlagt oppførsel merkes eksplisitt.
- **lesson.bridge-inferred-architecture-from-one-use** (2026-08-09, major): En kodeassistent sluttet fra én observert bruksmåte av bridge til en egenskap ved arkitekturen og konkluderte feil.
    - forebygging: Erklær hver kapabilitet oppgaven bygger på som eget formål med kilde og Avgrensning (pkg.std.cell-combination).
- **lesson.cellscaffold-two-holes** (2026-09-01, blocker): CellScaffold har tomme booking-/concierge-stubber og autorisasjon som kaster nøkkelstien og bare sjekker eierskap.
    - forebygging: Ikke porter celler fra CellScaffold til PalazzoScaffold uten å lukke begge hullene; test.cell.auth-negative og test.cell.stub-scan må være grønne.
- **lesson.purpose-never-grants-rights** (2026-08-03, blocker): Risiko for at formålsmatch tolkes som tilgang.
    - forebygging: Et formål kan innsnevre en rettighet, aldri opprette, utvide eller arve en; exact match; purpose://prompt.unknown feiler lukket.
- **lesson.corr-approval-surfaces-timed-out** (2026-08-30, major): Corr-godkjenningen (Vegar) er utestet fordi flater/godkjenninger timet ut før testing rakk å skje.
    - forebygging: FORMAALSSPEC.md §2 lister avhengigheter som egne formål med verifier; pkg.std.everything-works og gui.surface-loads-in-time må være grønne før den egentlige testen kjøres.
- **lesson.unresolvable-condition-is-invisible** (2026-09-05, blocker): Relasjoner-flaten viste tittel og ingen vei inn: ingen filopplasting, ingen knapper. Alle tester gronne.
    - forebygging: SkeletonReachabilityAudit kjores over hver flate; test.skeleton.no-unreachable-elements feiler med elementene som aldri kan sees og handlingene som gaar tapt med dem. Betingelser hoerer hjemme inne i List/Grid/Reference-rader, der radens verdi sendes videre; ellers skal cellen avgjore og innhold bindes.
- **lesson.test-corpus-is-not-shipped-corpus** (2026-09-05, major): Rot-probe-testen, lastetidstesten og finnbarhetsauditen var gronne i to uker mens Relasjoner-flaten var tom.
    - forebygging: Enhver flate-test skal bygge korpuset fra det som faktisk sendes ut (menykonfigurasjoner + navigasjonsdestinasjoner + verifiseringshjelperen), dedupliseres, og feile hvis korpuset er mindre enn appens egen meny.
- **lesson.tested-a-different-path-than-production** (2026-09-05, major): Rot-probene leste relations.state.* gjennom porthole.get og var gronne, mens rendereren aldri fikk de samme dataene.
    - forebygging: Naar en test skal si noe om hva brukeren ser, maa den bruke produksjonens egen kodevei - helst produksjonens egen funksjon med produksjonens egne inndata (SkeletonReachabilityAudit kaller condition.evaluate(root: nil, ...) nettopp derfor).
- **lesson.findability-is-not-usability** (2026-09-05, major): Flatene ble kalt validert fordi de bestod en beskrivelsesaudit; de var samtidig ubrukelige.
    - forebygging: En formaalssjekk maa navngi handlingene eieren skal kunne utfore, og testes mot SkeletonReachabilityAudit.reachableActionKeypaths - ikke mot hvor godt formaalet er formulert.
- **lesson.paste-command-instead-of-queue** (2026-09-07, major): Kjetil fikk et innlimingsskript for å starte Codex; flagget --full-auto finnes ikke på `codex exec`, og kjøringen feilet ved første linje.
    - forebygging: Før enhver Codex-kjøring fra Cowork: `ls HAVEN/_losen-queue/inbox running; tail logs/runner.log`, legg jobben som <id>.job + <id>.prompt.md. Aldri gi Kjetil kommandoer å lime inn. Gyldige `codex exec`-flagg: --sandbox, --skip-git-repo-check, -C.
- **lesson.baseline-count-from-report-not-run** (2026-09-07, minor): PLAN.md sa «48 tester grønne»; baseline-kjøringen viste 68 tester med 3 røde.
    - forebygging: WP0/S0 baseline er alltid en ekte kjøring før endring; PLAN oppgir testtall som «forventet ≈ N (fra <kilde, dato>)», og et rødt baseline stopper ikke arbeidet men registreres som eget avvik med årsak.
- **lesson.codex-sandbox-cannot-reach-docker** (2026-09-07, major): S10 (docker compose build/up) endte i `permission denied … docker.sock` i Codex-sandkassen; deploy-slicen ble blocked.
    - forebygging: Deploy-/image-steg planlegges aldri som Codex-slice; de registreres som HAVEN-Deploy-post med eier Kjetil (eller en dispatcher-adapter med eksplisitt docker-rettighet når arbeidskø-PDD-en er levert). Se HD-0012.
- **lesson.scaffold-without-porthole-host-has-no-preview** (2026-09-07, minor): G1-GUI måtte bruke mockups rendret fra skeleton-JSON; ekte Porthole-preview var umulig.
    - forebygging: For scaffolds uten Porthole-vert: (1) images/README.md må si eksplisitt at bildene er mockups og hva skeleton ikke kan rendre, (2) paritet (test.gui.parity) planlegges som egen slice med kjørende scaffold + Binding/Porthole via bridge, ikke som del av implementeringsjobben.
- **lesson.codex-workspace-write-cannot-build-cellscaffold** (2026-09-09, major): WP0-baselinen i køen ble blocked: `sandbox-exec: sandbox_apply: Operation not permitted`. Testkommandoen brukte 1 604 sekunder uten at én eneste test startet.
    - forebygging: Lange bygg og testkjøringer legges ikke som `workspace-write`-køjobb. De kjøres som detached skript startet via Codex med `danger-full-access` og python Popen(start_new_session=True), med logg i en montert mappe som Cowork kan polle — samme mønster som produserte den notariserte HavenAgentD-pakken 2026-09-08. Køjobber brukes til analyse, kontrakter, dokumentasjon og korte kommandoer.
- **lesson.baseline-measured-another-pdds-branch** (2026-09-09, major): WP0 målte `pdd/tillitspakke-agentflaate` med 181 skitne oppføringer, ikke et rent utgangspunkt for sin egen PDD. En regresjonsbaseline derfra sier ingenting om hva denne PDD-en endrer.
    - forebygging: WP0 måler en ren eksport av den revisjonen arbeidet skal gå ut fra (`git archive <rev> | tar -x -C <scratch>`), ikke det delte arbeidstreet. Er arbeidstreet opptatt av en annen PDD, er det en planopplysning som hører i STATUS, ikke noe implementeringen skal jobbe rundt.
- **lesson.worktree-created-from-vm-has-unusable-gitdir** (2026-09-09, major): WP1 ble blocked etter ett minutt: `fatal: not a git repository: /sessions/<sesjon>/mnt/CellScaffold/.git/worktrees/_wt-sad-20260909`, exit 128. Branch og HEAD kunne ikke bekreftes.
    - forebygging: Opprett worktrees fra macOS (Codex), ikke fra VM-en. Er det allerede gjort fra VM-en: skriv om begge pekerfilene til macOS-stien og verifiser `branch --show-current` + `rev-parse HEAD` **fra macOS** før noen jobb legges i køen. En jobb skal aldri være første stedet en sti blir prøvd.
- **lesson.cellbase-decodingerror-shadows-swift** (2026-09-09, minor): WP1s nye celle ga 50 kompileringsfeil: `type 'DecodingError' has no member 'dataCorruptedError'` og `cannot infer contextual base in reference to member 'registry'`, alle fra én linje.
    - forebygging: I App-modulen: skriv `Swift.DecodingError` når du vil ha standardbibliotekets. Gjelder generelt for typenavn CellBase også definerer — sjekk med `grep -rn "enum <Navn>" CellProtocol::Sources/CellBase` før du antar at et kjent Foundation-navn er Foundations.
- **lesson.valuetype-equality-false-for-objects** (2026-09-09, major): Fire av sju WP1-tester feilet på `XCTAssertEqual` mellom to `ValueType.object` som hadde identisk innhold. Feilmeldingen viste samme nøkler og verdier på begge sider, i ulik rekkefølge.
    - forebygging: Aldri assert på hele sammensatte `ValueType`-verdier. Sammenlign kanonisk JSON (`JSONEncoder` med `.sortedKeys`) eller pakk ut og sammenlign felt for felt. Skalarer (`.string`, `.integer`, `.bool`, `.null`) sammenlignes trygt. Merk: dette er et funn i CellBase, ikke bare en testregel — App-kildene destrukturerer riktignok før sammenligning, men en fremtidig `==` på hele verdier vil stille behandle like verdier som ulike. Ikke revidert utover App-kildene.
- **lesson.syntax-check-reported-as-delivered** (2026-09-09, major): WP1 ble rapportert som «kode og 7 tester levert, syntakssjekken bestod». Et faktisk bygg ga 50 kompileringsfeil, og testene feilet 4 av 7 da de først kunne kjøre.
    - forebygging: En implementeringsslice er ikke levert før et detached bygg med `danger-full-access` er kjørt mot arbeidstreet og både bygg og de nye testene er grønne. Legg byggejobben klar FØR slicen kjøres, og skriv i prompten at slicen skal rapportere «skrevet, ikke verifisert» — ikke «levert».
- **lesson.cellbase-internal-members-look-public** (2026-09-09, minor): WP2 stoppet på `'fullPermissionString' is inaccessible due to 'internal' protection level`. Medlemmet finnes og brukes i CellBase selv, så det så ut som et gyldig API.
    - forebygging: Sjekk tilgangsnivå og faktisk returverdi før du bruker et CellBase-medlem fra App: `grep -n "var <navn>" CellProtocol::Sources/CellBase/...`. Et medlem som brukes internt i CellBase er ikke automatisk en del av API-et, og navnelikhet betyr ikke verdilikhet.
- **lesson.entityanchor-keypaths-are-registered** (2026-09-09, minor): WP2-testen skrev en sentinel til `profile` på abonnentens EntityAnchor og fikk `notFound` ved gjenlesing. Skrivingen ga ingen feil.
    - forebygging: Skriv aldri testdata til en oppdiktet keypath på en celle. Finn en keypath cellen faktisk registrerer, helst en annen test som allerede bruker den. At et `set` går gjennom er ikke bevis på at keypathen finnes.
- **lesson.new-cell-must-declare-its-provisioning-mode** (2026-09-09, major): To nye celler i CellScaffold ga tre nye regresjoner: `OrchestratorPersistenceTests testRequireExistingModeRejectsFreshStorageWithoutCreatingBootstrapCells` (opprettet en celle i require-existing-modus mot fersk lagring) og to `TopUpCheckoutTests` som teller celler i provision-only-modus (5 mot forventet 4).
    - forebygging: Enhver ny persistert celle i CellScaffold må eksplisitt svare på tre spørsmål før den registreres: (1) skal den opprettes i require-existing mot fersk lagring? Nei, med mindre den er kanonisk bootstrap. (2) Er den en av de kanoniske eager-bootstrap-cellene som provision-only skal lage? Nesten alltid nei — TopUpCheckoutTests teller dem eksplisitt. (3) Er den en Porthole-publisert flate? Bare da hører den i `reconcilePortholePublishedCellResolves`. Scaffold-intern tilstand registreres i egen funksjon, gated på policy OG provisionOnly, med gjenkjenning av eksisterende mapping.
- **lesson.branch-is-empty-after-eight-work-packages** (2026-09-09, major): Åtte arbeidspakker rapportert utført og verifisert, ACCEPT.md skrevet — men `git branch -v` viste at `pdd/scaffold-admin-delegering` fortsatt pekte på samme commit som `main` (`e1f3e22f`). All koden lå ucommittet i et worktree som bare finnes på én maskin. Ett tapt worktree = 2 750 linjer kode og test borte, med full dokumentasjon på at arbeidet var «levert».
    - forebygging: Skill «filene finnes» fra «branchen har dem». Sjekk `git rev-parse <branch>` mot `git rev-parse <base>` som del av hver verifikasjon som påstår at noe ligger på en branch; er de like, er branchen tom. Legg en commit-pakke inn i planen etter første grønne bygg, ikke etter siste arbeidspakke. Når worktreet bare kan leses fra macOS, kjør sjekken der — ikke hopp over den fordi verktøyet svarer feil.
- **lesson.ciphertext-field-held-plaintext-hash** (2026-09-10, blocker): Losen fortalte Kjetil at lyd allerede var kryptert i lagring. Det var feil: filene i prod begynner med ID3 og er vanlig MP3. To ting forte dit. (1) Krypteringskoden som ble lest tilhorer MusicIngestCell paa /mvp/ingest/local, mens Butterpop publiserer gjennom MusicAssetStoreCell.storeLocalAsset, som skriver bytene slik de kommer. (2) storeLocalAsset setter ciphertextSHA256 = plaintextSHA256 = sha256(data), saa manifestet ser kryptert ut selv naar encryptionPolicy er none.
    - forebygging: En paastand om at noe er kryptert, signert eller verifisert skal bekreftes paa artefaktet - les bytene, ikke feltet. Et felt som heter ciphertext* skal ikke settes naar encryptionPolicy er none; enten utelates det, eller navnet sier hva det er. Kan bli derivedTest: manifest med encryptionPolicy none har ingen ciphertext-verdi.
- **lesson.local-main-is-not-main** (2026-09-11, major): WP0-baselinen var rød og ble meldt som «main bygger ikke». Det var feil. Den commiten baselinen ble målt mot, `ba14895`, lå bare på den LOKALE main-grenen og var aldri pushet; den avhang av CellBase-kode som heller ikke var pushet. origin/main lå fire commits lenger fram, pinnet CellProtocol til en revisjon som ER på CellProtocol sin main, og hadde grønn CI hele tiden. Et helt døgns arbeid ble bygget oppå den lokale commiten.
    - forebygging: Før du måler en baseline eller sier at main er rød: `git fetch origin main` og sammenlign. Er lokal main foran origin/main, er de commitene ikke main for andre — bygg aldri videre på dem. Se på CI for origin/main før du konkluderer. `swift package edit` skal aldri være på når noe måles eller meldes verifisert. Og den eneste sjekken som virkelig avgjør: klon fra GitHub til en tom katalog og bygg der. HavenAgentD::Scripts/preflight_before_landing.sh stiller alle fire spørsmålene.
- **lesson.a-new-red-test-needs-a-repeated-baseline** (2026-09-10, minor): Første fulle kjøring med nye endringer viste to røde i stedet for baselinens én, og den nye lå i en fil jeg hadde endret. Det så ut som en regresjon jeg hadde innført.
    - forebygging: Når en ny rød dukker opp: kjør basen på nytt, i et eget rent worktree, **flere ganger** (tre holder som regel), før du enten tar på deg feilen eller avfeier den. Skriv resultatet av gjentakelsen i TESTRESULT — «2 av 3 på ren base» er et svar, «den er nok flaky» er ikke. Det koster ti minutter og avgjør om du bruker natten på å jage din egen feil eller andres.
- **lesson.swift-test-exit-code-lies-in-havenagentd** (2026-09-10, minor): `swift test` i HavenAgentD avslutter med 1 selv når samtlige 212 tester passerer. Et skript som leser `$?` melder rødt på et helt grønt tre.
    - forebygging: Les resultatet fra linjen `Test run with N tests in M suites passed/failed`, ikke fra exitkoden, i alle skript og køjobber for dette repoet. Og fjern det tomme XCTest-målet, eller bygg det for riktig arkitektur, før noen setter opp CI her — ellers vil CI være rød uansett hva som gjøres.
- **lesson.pin-must-be-on-their-main** (2026-09-11, major): En revisjonspin i Package.swift pekte på en CellProtocol-revisjon som ikke lå på CellProtocol sin main. Koden bygde bare på den ene maskinen som hadde revisjonen liggende lokalt.
    - forebygging: Å pinne er riktig — det er det som gjør bygget reproduserbart. Kravet er at revisjonen er en forfar av avhengighetens egen main. Da er «bygg fra andres main» og «reproduserbart bygg» samme krav. HavenAgentD::Scripts/assert_dependencies_are_on_their_main.sh håndhever det, og CI kjører den. Lander du en klient før cellen den bruker er på den andres main, har du laget et repo som bare bygger hos deg.
- **lesson.a-red-baseline-is-a-question-not-an-answer** (2026-09-11, major): En rød baseline ble behandlet som en opplysning om prosjektet, og arbeidet gikk videre med et tiltak som gjorde den grønn. Tiltaket skjulte årsaken i stedet for å fjerne den.
    - forebygging: Svar på tre spørsmål før du gjør noe med en rød baseline: er utsjekket mitt likt origin? er CI grønn på origin/main? hvilken commit gjorde den rød, og hvem eier den? Først når svaret er «prosjektet er faktisk rødt» er det riktig å jobbe rundt det — og da som en egen, navngitt sak, ikke som en stille lokal omgåelse.
- **lesson.a-conditional-artifact-must-still-cost-something** (2026-09-18, minor): purpose_dev.py validate ble rød på PDD_entitetsdata-egen-kontroll fordi artefaktet 'skeleton/' manglet, selv om G1-GUI var godkjent på bilder Kjetil faktisk hadde sett. Pakken beskrev artefaktet som påkrevd «når Porthole-preview er brukt»; validatoren krevde det alltid.
    - forebygging: Et betinget krav oppfylles av et *annet krav*, aldri av et fravær. Feltet 'satisfiedByDeclaration' peker på en fil og en overskrift og krever minst ett punkt under den: enten viser du skjelett-JSON-en bildet er rendret fra, eller du skriver ned hva skjelettet ikke kan rendre. Begge tvinger frem spørsmålet «kan flaten dette?». Feilmeldingen navngir begge veier ut. Sjekket begge veier: rød uten erklæring, grønn med.
- **lesson.location-is-not-ownership** (2026-09-22, major): dataflow.md begrunnet at AIGateway matte ligge i appen med at «en gateway utenfor entiteten gjor prompten til noen andres data». Kjetil: en celle i skyen som eies av meg er pr definisjon innenfor min entitet.
    - forebygging: Regelen er uniform og gjelder alle scaffolds likt: ingen andre, scaffold-admin inkludert, nar data ELLER funksjonalitet i en celle jeg eier uten en Agreement som sier det. Et vern som bare gjelder skyen er et tegn pa at grensen er tegnet feil. Negative tester skal kjores i begge oppsett, lokalt og sky, og gi samme svar — og de skal dekke handlinger, ikke bare felter. Den positive motsatsen ma ogsa testes: en Agreement apner nayktig sitt eget omfang.
- **lesson.read-origin-main-before-writing-a-mechanism** (2026-09-22, major): Runde 1 av PDD_entitetsdata skrev en egen resolver for lenkede identiteter (EntityLinkAuthorizer, ny CellAuthorizationPath.linkedIdentity, ny hook pa GeneralCell). Da patchen ble lagt mot origin/main viste det seg at IdentityLinkRegistry og GeneralCell.authorizationEvidence allerede gjorde det samme, landet av en annen oppgave (purpose://candidate.entity-link.resolver-honours-link). Hele resolveren ble forkastet.
    - forebygging: Brief-audit skal si HVILKEN revisjon noe ble lest fra, og for et formal som skal endre en mekanisme skal kilden vaere origin/main (git show origin/main:<fil>), ikke utsjekket. Preflight-skriptet sjekker na at patchen passer mot origin/main i et eget worktree for noe legges pa. Og: for du skriver en mekanisme, grep pa main etter navnet pa det den skal gjore (her: sameEntity, linkedIdentity) - ikke bare etter typen du planlegger a lage.
- **lesson.method-lived-only-on-one-machine** (2026-09-24, major): Metoden selv — Book 35 (PDD-arbeidsflyten), Book 36, lærdomsregisteret med 50 lærdommer, formålspakkene, purpose_dev.py — lå bare i ett utsjekk på Kjetils Mac på grenen codex/docs-cleanup-20260810, aldri på main; derfor verken i HAVEN eller hos andre utviklere.
    - forebygging: Metodeartefakter landes som kode: PR til main og pin-oppdatering i HAVEN. Test: git cat-file -e origin/main:<fil> for hver metodefil.
- **lesson.downstream-pin-must-come-from-the-consumer** (2026-09-24, major): Nedstrøms-baselinen for CellScaffold var rød 22.09 («cellprotocol krever swift-crypto 4.5.2, dimymint krever 3.x») og ble rapportert som prosjektets blokkering. CellScaffold main pinnet DiMyMint af41630, som løser swift-crypto 4.x; skriptet hadde hardkodet en eldre revisjon (1718fda).
    - forebygging: Et nedstrøms-skript leser alle transitive pinner fra forbrukerens egen Package.swift/Package.resolved på origin/main ved kjøring, og logger dem. En rød avhengighetsoppløsning i et skript med hardkodede pinner er ikke et funn før pinnene er bekreftet mot forbrukerens resolved.
- **lesson.disposable-worktree-must-be-reset-before-checkout** (2026-09-24, minor): pdd-check/Binding ble stående på 72f6a6c9 i to kjøringer selv om skriptet ba om origin/main: «Your local changes to project.pbxproj would be overwritten by checkout». Baselinen målte feil Binding-revisjon uten å si fra.
    - forebygging: Engangs-worktrees resettes hardt (`git reset --hard` + fjern Package.resolved) før hver utsjekk, og skriptet skriver ut revisjonen den faktisk står på — en avvikende revisjon skal stoppe kjøringen, ikke logges forbi.
- **lesson.report-the-commit-you-pushed-not-the-one-you-planned** (2026-09-24, minor): TESTRESULT og PLAN sa «commit ebb0b7f». Branchen sto på e66b7f1 — commit.sh hadde laget en ny hash — og var ikke pushet. Push-skriptets EXPECT måtte rettes før det kunne kjøre.
    - forebygging: Etter hver commit/push: les `git rev-parse --short HEAD` og `git ls-remote --heads origin <branch>` og lim inn utdataene i STATUS/TESTRESULT. Sjekk også for remote-tracking ref før du sier «pushet» (lesson.branch-is-empty-after-eight-work-packages, samme familie).
- **lesson.lookup-again-when-a-surface-is-added** (2026-09-24, major): De nye seksjonene i «Utvid entiteten» (B10) var portet på synlighet med rot-scope, og listen med verktøyets forespørsel forsvant — samme feil som lesson.unresolvable-condition-is-invisible fra 05.09.
    - forebygging: For hver ny eller endret skjelettflate: kjør `purpose_dev.py lookup --tags skeleton gui` før utformingen, og `BindingTests/CellConfigurationVerifierXCTest/testNoLocalSurfaceHidesItsOwnWaysIn` + `testPersonalCopilotLocalSurfacesLoadWithoutReferenceFailures` før flaten vises eller committes.
- **lesson.picker-state-keypath-is-read-and-written** (2026-09-24, minor): Velgeren «Verktøy» i «Gi tilgang» sto på «Velg verktøy» selv om cellen hadde valgt verktøyet.
    - forebygging: `selectionStateKeypath` skal være en nøkkel cellen både leser (`{selected}`) og skriver; test rundturen (`pickerSelectionRoundTrips`).
- **lesson.pairing-can-outlive-the-identity** (2026-09-24, major): Agenten var paret med en HAVEN-identitet fra 4. mai («Binding Local Session», nøkkel 13BF…), mens HAVEN brukte en annen privat identitet (D362…, identitetsfilen skrevet 18.09). Svar fra HAVEN ville blitt avvist; ingen test i noen av endene kunne se det.
    - forebygging: En flate som ber eieren signere for agenten sammenligner egen nøkkel med agentens forankring og viser forskjellen før signering, med vei til ny paring (test: `offerIsRefusedHereWhenThisHavenHoldsAnotherKey`, `theOwnerNeverSignsWhatFailedTheCheck`). Sjekk nøkkelkontinuitet før live-test av noe som signeres.
- **lesson.screencapture-from-runner-can-fail** (2026-09-24, minor): `screencapture -l <vindu>` fra jobbløperen ga «could not create image from window» for HAVEN-vinduet, med samme vindus-ID som computer use så.
    - forebygging: Ta bilder av flater med computer use (eller be Kjetil), og ikke planlegg bevis som avhenger av `screencapture` fra løperen før det er målt at det virker den dagen.
- **lesson.sketch-assumed-a-renderer-it-did-not-have** (2026-09-25, major): Skissen v2 (HTML) var venstrestilt, men «Utvid entiteten» i HAVEN viste all tekst sentrert, også etter at hAlignment «leading» var satt.
    - forebygging: Før en skisse godkjennes: finn CellProtocol-committen HAVEN-bygget bruker, les hvordan Text/VStack/HStack rendres der, og list i §3 hva den ikke kan (her: venstrestilt tekst). Et HTML-bilde er ikke bevis for at rendreren kan det samme.
- **lesson.maxwidthinfinity-also-stretches-height** (2026-09-25, minor): En tekst i en listerad ble kuttet med «…» etter fem linjer når en HStack med wrap og maxWidthInfinity sto i samme rad; uten maxWidthInfinity ble teksten hel.
    - forebygging: Ikke sett maxWidthInfinity på elementer i listerader. Se etter «…» i skjermbildet av hver rad med lang tekst, i et smalt vindu.
- **lesson.wrap-gives-each-item-its-ideal-width** (2026-09-25, minor): Knappen «Par agenten med denne HAVEN-en» gikk ut over kortet og ble klippet i et smalt vindu.
    - forebygging: Knapper i vanlig HStack, som kan krympe og bryte teksten; wrap bare for korte merkelapper. Se på flaten i et smalt vindu før den vises fram.
- **lesson.empty-list-keeps-its-slot** (2026-09-25, minor): Tomme lister og tomme tekster ga store hull i «Utvid entiteten».
    - forebygging: Én liste per kort, der cellen bestemmer radene (`kind`) og en rad med en kort linje står der det ellers ville vært tomt. Ingen faste høyder på lister, og ingen tekst på toppnivå som kan bli tom.
- **lesson.pgrep-pattern-must-allow-arguments** (2026-09-25, minor): Byggejobben avsluttet ikke HAVEN, og `open` hentet bare fram det gamle bygget (startet 24.09 17:29) i stedet for å starte det nye.
    - forebygging: Bruk 'HAVEN( |$)' i mønsteret, og skriv ut prosessens starttid etter omstart og sammenlign den med byggetiden før noe vises fram.
- **lesson.computer-use-image-is-not-a-file** (2026-09-25, minor): Skjermbildene av den nye flaten kunne ikke sendes til Kjetil som fil; vinduet var i tillegg på et annet skrivebord og kunne ikke gjøres større i bakgrunnen.
    - forebygging: Planlegg bildebeviset med en vei som gir en fil (Kjetils eget skjermbilde, eller skjermopptakstilgang for løperen), og si det før arbeidet, ikke etter.
- **lesson.text-field-sends-a-string** (2026-09-25, major): Adressefeltet i «Utvid entiteten» kunne aldri starte en forespørsel: Enter ga alltid «Si hvilket scaffold dette gjelder — `audience` …».
    - forebygging: For hvert tekstfelt: en kontraktstest som sender feltets egen payload (.string) til targetKeypath og venter et svar som ikke er feil.
- **lesson.green-gate-must-read-the-last-summary-line** (2026-09-26, major): runde2.sh committet og pushet 399f6d2 med 4 røde tester. Porten grep'et «Executed … with 0 failures» i hele loggen og traff en grønn suites linje lenger opp; siste linje sa «1262 tests, with 2 tests skipped and 8 failures».
    - forebygging: En grønn-port leser bare den siste «Executed»-linjen (tail -1) og krever « 0 failures (0 unexpected)». Sammenligningen gjøres uten pipe (POSIX case), fordi `echo | grep -q` under pipefail kan gi rødt på grønt (SIGPIPE). Porten skriver ut nøyaktig hva den sammenlignet.
- **lesson.module-and-type-share-a-name-in-cellprotocol** (2026-09-26, minor): `CellApple.EntityAnchorCell` og `CellVapor.EntityAnchorCell` kompilerte ikke: «type 'CellApple' has no member 'EntityAnchorCell'». Begge modulene har en type med samme navn som modulen.
    - forebygging: Én fil per modul som importerer bare den ene og gir typen et unikt typealias (TestSupport/AppleEntityAnchorAlias.swift, VaporEntityAnchorAlias.swift). Testfilen importerer ingen av modulene direkte.
- **lesson.corr-grant-expired-without-renewal-path** (2026-09-30, major): 30.09 fikk Vegar `recipient_not_allowed` da han sendte til `kjetil-vegar-codex-d`, Kjetils klient avviste sitt eget bevis, og meldingen til Victoria ble avvist på samme måte; korrespondansen sto stille i over ett døgn.
    - forebygging: En tilgang eller et bevis med utløpstid tas ikke i bruk før fornyelsesveien er testet ende til ende (utløpt tilgang → fersk invitasjon → eiergodkjenning → ny frist → sending virker), og fristen står i pilotens STATUS med en påminnelse minst sju dager før.
- **lesson.renewal-invite-must-carry-device-id** (2026-09-30, major): Gjennomgangen av korrespondanseklienten 30.09 viste at `setup` gjenbruker `identity.json`, men tar enhets-ID-en fra invitasjonen (`invite.deviceID ?? tilfeldig`); en fornyelsesinvitasjon uten profilens `deviceID` ville gitt ny enhet og `principal_already_enrolled` i stedet for fornyelse.
    - forebygging: En fornyelsesinvitasjon lages bare med `deviceID` hentet fra deltakergrafen eller profilen (`haven-correspondence-mcp identity`), og generatoren nekter uten; test: fornyelsesinvitasjonens `deviceID` er lik profilens, og `setup` gir `pending_approval` med `renewsGrantID`.
- **lesson.host-mutation-without-reading-the-coordination-file** (2026-10-02, major): 30.09 satte en Claude-tråd ut en gren-commit på staging og byttet invitasjonene, med Kjetils ja, men uten claim. En Codex-tråd hadde claim på samme container (HD-0141), staging var reservert for 2026.9.4, og deploykøen trodde i to døgn at staging kjørte forrige utgivelse.
    - forebygging: Før enhver vertsmutasjon: les `_losen-queue/KOORDINERING.md`, kjør `hd coord status`, ta egen claim på en HD-oppgave, og før utsettingen inn i køen etterpå. Test: jobbloggen for utsettingen viser `hd coord status` uten annen claim på samme tjeneste, og egen claim, før første kommando mot verten. Eierens ja til å sette ut erstatter ikke sjekken.
- **lesson.remembered-install-state-is-not-measured** (2026-10-02, minor): En plan sa at agenten på Macen var bygget fra en bestemt gren, og bygde grenvalg og et åpent spørsmål til eieren på det. Agenten var installert på nytt fra `main` av en annen tråd seks dager tidligere.
    - forebygging: Hva som er installert, måles før en plan bygger på det: dato og navn på binærene og sikkerhetskopiene i `bin/`, `launchctl print`, og om commiten er på `origin/main`. Test: påstandstabellen merker installasjonstilstand som hentet med måletidspunkt, aldri som husket.
- **lesson.own-committed-tests-changed-without-asking** (2026-10-03, major): Ti tester tråden selv hadde committet tidligere samme dag, ble endret uten å spørre: tretten endringer, og sju av dem snudde eller fjernet noe en test krevde godtatt.
    - forebygging: En committet test er eksisterende, uansett hvem som skrev den og når. Før hver commit leses testendringene rett fra git; en endring i en committet test er et spørsmål til eieren. Test: skriptet som lister testendringer fra git, viser ingen endring i en committet test uten en godkjenning ført i STATUS.md.
- **lesson.accept-written-from-memory-had-27-errors** (2026-10-03, major): Første utkast til ACCEPT.md og TESTRESULT.md hadde 27 feil da en uavhengig tråd holdt det mot bevisfilene; ett av dem var påstanden om at hver frosset utgave ble angrepet etter at den var satt ut.
    - forebygging: Tall, klokkeslett, commit-numre og sitater i ACCEPT.md og TESTRESULT.md fylles inn fra bevisfilene av kode, og en uavhengig tråd holder hver påstand mot bevisene før eieren får dokumentene. Test: rapporten fra kontrollen ligger blant bevisene, med en dom per påstand.
- **lesson.red-first-claimed-for-tests-that-were-not** (2026-10-04, minor): TESTRESULT.md sa at hver ny eller endret test var kjørt rød først. Tolv endringer i tester som alt fantes, og ti av de 24 nye i første runde, kom inn sammen med koden og var aldri kjørt røde.
    - forebygging: En påstand om alle tester føres per test: «rød først» listes med hvilke tester som fantes i den røde kjøringen, og hvilke som kom til etterpå. Test: antall tester i den røde og i den grønne kjøringen står i TESTRESULT.md, og differansen er forklart.
- **lesson.estimate-assumed-one-attack-round** (2026-10-04, minor): Planen sa «rundt tre og en halv time etter G1». Den siste utgaven var målt på nett 34 timer og 50 minutter etter.
    - forebygging: Et anslag for arbeid som skal angripes av en uavhengig tråd, oppgis per runde, og sier at antall runder er ukjent til første angrep er målt. Test: planen har tid per runde, ikke en sluttid.
- **lesson.full-path-rule-broken-in-short-references** (2026-10-05, major): Kjetil måtte for tredje gang si at filer skal stå med hele stien («Du må legge med hele banen til filer som dette: ACCEPT.md»): meldingene og spørsmålene ved G3 hadde bare filnavnet.
    - forebygging: Hver melding til eieren kontrolleres maskinelt før den sendes: et ord som ender på en filendelse og ikke begynner med en rot, stopper sendingen. Det gjelder hver gang en fil nevnes, også i spørsmål. Test: skriptet som kontrollerer meldinger, gir null funn på hver melding som ber om en port.
- **lesson.stand-in-shared-the-callers-assumption** (2026-10-05, major): Første tørrkjøring på Macen stoppet fordi korrespondanseklienten svarte «No enrolled correspondence profile exists», mens 42 tester og 126 selvkontroller var grønne i skyen.
    - forebygging: Før kode skrives mot et eksternt program, måles kontrakten der programmet kjører: argumentene, avslutningskodene og den ordrette teksten når det nekter. Stedfortrederen i testene skal nekte på samme måte. Test: én test kjører stedfortrederen med inndataene det ekte programmet nektet, og krever samme kode og tekst; og når det gamle kallet settes tilbake i en kopi, blir testene røde.
- **lesson.file-copied-to-the-mac-was-the-previous-version** (2026-10-05, major): En commit gikk ut med testen, men uten endringen den prøvde: filkopien fra skyøkten til Macen meldte «written», og fila på Macen var forrige utgave. To skript mistet dessuten kjørbar-biten på veien.
    - forebygging: Hver utgave som skal til Macen, legges under et nytt filnavn i utdatamappen. Sjekksummen på Macen sammenlignes med den i skyen i et eget steg, og neste steg (commit eller køjobb) startes ikke i samme kommando. Test: commit-jobben viser «git diff --cached --stat --summary» før commit, og lista over filer og moduser sammenlignes med det som skulle med.
- **lesson.pr-opened-without-reading-the-base-branch-ci** (2026-10-05, minor): PR #30 ble opprettet uten at CI-tilstanden på main var lest: løpet sto til tidsgrensen på 25 minutter av en grunn som hadde stått på main i seks dager, og den første lesningen av loggen, at det stoppet før PR-ens tester hadde startet, ble felt av den uavhengige kontrollen.
    - forebygging: Før en PR opprettes, listes løpene for basisgrenen; har hodet ikke noe grønt løp med samme testskript, rettes det først, eller rettelsen tas med. Før en årsak skrives ned for et rødt løp, leses avsnittet om CI i skillen, og siste linje i en logg kalles ikke stedet det stoppet. Test: skriptet som oppretter en PR, viser siste løp på basisgrenen og stopper når det er rødt.
- **lesson.the-scripts-own-python-was-newer-in-the-tests-than-on-the-mac** (2026-10-06, minor): Testene av bytteskriptet kjørte skriptets egne Python-blokker med 3.11, mens Macen har 3.9.6, som avviser datoformer 3.11 tar.
    - forebygging: Testene bytter stien til tolken, i kopien av skriptet de kjører, til utgaven målmaskinen har, og én test krever at ingen annen tolk står igjen i kopien. Datoer tolkes uten funksjoner som oppfører seg ulikt mellom utgavene.
- **lesson.status-message-sent-before-the-documents-were-checked** (2026-10-06, minor): Dokumentene og meldingen til eieren 06.10 om kvelden skrev slutninger som målinger («haven-deploy ville blitt kjørt med umask 077», «skallet ventet fem sekunder: målt»), gjenga kontrollenes merknader som «en feil» og «alle rettet», utelot ett av fire svar der en vakt ble beskrevet, og ga et klokkeslett for når en kjøring ville være ferdig, uten grunnlag. Meldingen var sendt et kvarter før kontrollen av dokumentene.
    - forebygging: Dokumenter, LES-MEG ved siden av et skript og meldingen til eieren kontrolleres mot kildene av en som ikke har skrevet dem, før meldingen sendes. Ved hver påstand står det om den er målt, lest eller sluttet, og et tidsanslag gis som et spenn med grunnlaget. Test: kontrollrapporten er eldre enn meldingen, og rettelser gjort etter kontrollen er merket som ukontrollert.
- **lesson.commit-file-built-on-a-stale-copy-and-the-check-got-the-same-copy** (2026-10-06, major): README.md i commiten `c5058f49` fikk 172 endrede linjer (104 ut, 68 inn) der rundt 50 nye var ventet: tekst fra tre tidligere commiter falt ut.
    - forebygging: Hver fil i en commit-pakke bygges på git-objektet i foreldercommiten, og skriptet som committer, krever ventet antall linjer inn og ut per fil og stopper ellers. Kontrolltråden får commiten og finner grunnlaget selv. Test: skriptet stopper når forskjellen mot forelderen ikke er den ventede.
- **lesson.brake-file-written-after-the-chain-had-passed-the-brake** (2026-10-06, minor): Bremsefilen ble lagt 13 sekunder etter at kjedeskriptet hadde passert bremsesjekken foran pushen, så en commit med en kjent feil ble pushet.
    - forebygging: Et tall et menneske må lese før neste steg som ikke kan angres, deler kjeden i to jobber, eller skriptet krever tallet selv. Test: kjeden stopper foran pushen når commitens linjetall avviker fra det ventede.
- **lesson.check-ran-before-the-last-numbers-and-did-not-read-the-message** (2026-10-06, minor): Kontrollen av akseptdokumentet ble gjort før de 27 siste kallene var målt, og meldingen til eieren var ikke med. En ny kontroll rett før sending fant åtte ting, blant annet at meldingen la en svakhet til angrepet alene der råsvarene fra nett viste det samme.
    - forebygging: Den siste uavhengige kontrollen kommer etter at siste tall er ført inn, regner tallene på nytt fra råfilene og leser meldingen eieren får. Test: kontrollrapporten er yngre enn siste bevisfil og eldre enn meldingen.
- **lesson.approved-image-had-no-way-to-be-photographed-on-the-live-page** (2026-10-06, minor): Telefonbildet som ble godkjent ved G1-GUI, kunne ikke få et skjermbilde fra nett ved siden av seg ved G3: nettleserverktøyet holder vinduet på 1280 punkter, og siden nekter å bli vist i en ramme.
    - forebygging: Ved G1-GUI står det for hvert bilde hvordan motstykket på nett skal tas ved G3, og veien er prøvd én gang mot siden slik den står. Kan et bilde ikke tas, sies det ved G1-GUI. Test: hvert godkjent bilde har en navngitt opptaksvei som har gitt en fil.
- **lesson.early-return-rule-changed-what-happens-when-the-lookup-is-down** (2026-10-06, minor): Et spørsmål med et ord fra ordlisten får henvisningen (HTTP 200) også når oppslaget ikke kan nås, der andre spørsmål får 503 eller 403. Det sto verken i spesifikasjonen eller i en test.
    - forebygging: For hver regel som svarer før en avhengighet spørres, sier spesifikasjonen hva som skjer når avhengigheten er nede, og en test holder det fast. Test: en test der avhengigheten er tatt bort, med ventet svar for begge grener.
- **lesson.way-back-was-called-a-way-back-after-dry-runs-only** (2026-10-06, minor): Veien tilbake fra utsettingen er tørrkjørt to ganger, men selve byttet tilbake er aldri kjørt, der spesifikasjonen krever en vei som virker også når siden er nede.
    - forebygging: En vei tilbake er vist når byttet er kjørt, for eksempel mot en egen container med samme image. Ellers står den som «ikke vist» i planen eieren godkjenner. Test: bevis for et gjennomført bytte, eller linjen «ikke vist» i planen.
- **lesson.order-of-steps-changed-to-keep-a-promised-time** (2026-10-06, minor): Utgaven ble satt ut før rettelsen av README.md var committet, mot planen, fordi kontrollen av rettelsen tok 28 minutter der 15 var ventet.
    - forebygging: Planen sier hvilke steg som kan bytte plass når noe tar lengre tid, og kontroller får en hard tidsgrense. Test: hvert planbytte har en linje i STATUS.md med hva som tapes.
- **lesson.correction-to-a-list-removed-words-it-already-caught** (2026-10-06, minor): To rettelser i ordlisten ga nye hull: et unntak som ble sammenlignet etter at ø var brettet til o, tok bort «nøtte», og en innsnevring tok bort «tolererer».
    - forebygging: Hver utgave av en liste kjøres mot alle tidligere eksempler, både ord som skal treffe og ord som ikke skal, og eksemplene ligger som fikstur. Test: en fikstur med ett eksempelord per oppføring og en liste med ord som ikke skal treffe.
- **lesson.rewritten-draft-got-new-errors-where-it-was-rewritten** (2026-10-06, minor): Seks utkast til spesifikasjonen ble lest i fem kontrollrunder som fant 110 ting til sammen. Hver runde fant feil i det som var skrevet om etter den forrige.
    - forebygging: Etter en omskriving kontrolleres det omskrevne på nytt, og eieren får vite når siste utgave ikke er kontrollert. Tall fylles inn av kode. Test: dokumentet sier hvilken utgave kontrollen leste.
- **lesson.known-pitfall-repeated-in-a-small-follow-up-without-lookup** (2026-10-06, minor): Testen for avvik 4 sammenlignet to like svarkonvolutter med `XCTAssertEqual` og var rød mot riktig kode. Den grønne kjøringen fanget det før commit.
    - forebygging: `lookup` kjøres for hvert steg som skriver kode eller tester, også små oppfølginger, og oppgaven til kontrolltråden ber den holde testen mot lærdommene for taggene. Test: commit-trinnet stopper uten grønt bevis for nettopp filene som committes.
- **lesson.full-path-rule-passed-the-checker-in-descriptions-and-file-cards** (2026-10-06, minor): Meldingen som ba om G3, gikk gjennom kontrollskriptet for hele banen, men fem filer ble sendt som kort uten bane i sendingen, og dokumenter ble nevnt med en beskrivelse («akseptdokumentet») før banen sto.
    - forebygging: Hver fil som leveres i samtalen, står med hele banen i meldingen som følger med, og en beskrivelse av en fil får banen ved første nevning. Test: antall leverte filer er lik antall baner i meldingen.
- **lesson.status-did-not-say-status-or-what-to-do** (2026-10-06, major): Eieren 06.10 om statusen han fikk: «Dette sier meg ingenting om hva status er eller hva jeg skal gjøre.» Han skrev selv formålet og spurte hva som gjensto for å få prøvd med de to mottakerne.
    - forebygging: En statusmelding åpner med hvor formålet står for dem det gjelder, så det eieren skal gjøre i nummererte punkter, så leddene som gjenstår. Arbeid på et sidespor kalles et sidespor. Test: kontrolløren får eierens ord fra §0 og svarer på om første avsnitt sier hva mottakerne har fått.
- **lesson.few-steps-was-counted-for-the-recipient-and-not-for-the-owner** (2026-10-07, minor): Utkastet til G1 talte tre håndgrep for mottakeren og skrev «én gang per person» for eieren («ett trykk» i spesifikasjonen bak). Bildet viste to Touch ID per person og en kode å sammenligne, og rekkefølgen på eierens steg sto feil. Kontrollen før framlegget fant det.
    - forebygging: Der «få håndgrep» er et formål, telles håndgrepene for hver part, eieren først, per person og per runde, fra bildene og i rekkefølgen de skjer. Et steg som følger av et forslag, merkes som forslag. Test: et opptak på en ren maskin der håndgrepene er telt.
- **lesson.a-second-safeguard-hid-that-the-first-had-no-test** (2026-10-06, major): Én av 145 innsatte feil, kalt nr. 100 i filnavnene for omkjøringen («fila legges tilbake mens haven-deploy kanskje går»), ble ikke fanget, og alle 133 testene var grønne med den.
    - forebygging: To vern foran samme handling får hver sin test der det andre ikke kan svare. En innsatt feil som ingen test fanger, leses i utskriften før den regnes som ufarlig. Test: for hvert vern finnes et tilfelle der bare det vernet står mellom skriptet og handlingen.
- **lesson.deadline-request-left-out-what-follows-when-it-passes** (2026-10-06, minor): Utkastet til meldingen etter byttet ba eieren godkjenne to forespørsler innen 24 timer, uten å si at invitasjonen da er brukt opp og at en ny trengs (etter kontrollørens lesning: nytt bytte og ny omstart av staging), og uten steget etter: hans godkjenning av mottakernes egne forespørsler. Kontrollen før sending fant det.
    - forebygging: En forespørsel med frist sier hva som skjer når fristen går ut, og nevner hvert senere steg som er eierens. Test: kontrolløren spør for hver frist i meldingen «hva følger hvis den ikke holdes?» og «hva er hans neste steg etter dette?».
- **lesson.question-used-the-repos-words-and-came-back-as-a-question** (2026-10-07, minor): To av fem nummererte punkter til eieren kom tilbake som spørsmål: «Hva gjør assistentidentiteten?» og «Hva mener du med at vedlegg kan gå til main? Vi skal ikke lagre vedlegg i git så forklar hva du mener.»
    - forebygging: Et spørsmål til eieren bruker hans ord og sier hva en ting gjør før det spør om den. Test: kontrolløren leser hvert spørsmål, slik det blir sendt, som en som ikke kjenner repoet, og sier hvilke ord som må forklares.
- **lesson.render-candidate-skeleton-with-the-web-renderer-before-g1-gui** (2026-10-02, major): G1-GUI-bilder har vært mockups (butler-PDD-en) eller krevd en kjørende CellScaffold med Porthole-preview. Begge gir enten feil piksler eller en byggerunde før Kjetil får se noe.
    - forebygging: For en ny flate: eksporter de to filene fra CellScaffold origin/main (md5 i images/README.md), rendre kandidat-skjelett-JSON med eksempeldata i Playwright/Chromium (images/render.js i PDD_lister), lagre bildene som G1-GUI-referanse og mål oppførsel (onAction-payloads) i samme kjøring. Etter implementering: en test som krever at Swift-fabrikken gir kanonisk byte-lik JSON som fixturen bildet ble rendret fra, og en ny render fra cellens ekte state med pikseldiff mot referansen. PDD_lister: 0 piksler avvik på tre flater.
- **lesson.shared-swiftpm-cache-lost-its-ownership-marker** (2026-10-08, minor): Første bygg i et nytt CellProtocol-arbeidstre stoppet etter 4 s: haven-swiftpm.sh exit 64, «existing cache lacks the required ownership marker: …/T/haven-swiftpm-bounded/caches/90c10549…».
    - forebygging: Byggeskript for en PDD setter HAVEN_SWIFTPM_CACHE_KEY=<pdd-slug> (egen cache) i stedet for å reparere den delte; koster ett kaldt bygg (6 min for CellProtocol). Test: skriptet skriver cache-key i rapporten.
- **lesson.xctest-stdout-export-interleaves-with-its-own-log** (2026-10-08, minor): En test printet 49 kB JSON til stdout mellom markører for at byggeskriptet skulle klippe den ut; fila ble ugyldig ved byte 49156 — XCTests egen «Test Case '…' passed»-linje lå midt inne i JSON-en.
    - forebygging: En test som skal levere data til et skript, skriver til en fil (NSTemporaryDirectory()) og printer bare stien; skriptet validerer JSON før det kopierer. Og: /usr/local/bin/python3 på Kjetils Mac er en x86-binær («Bad CPU type in executable») under launchd — bruk /usr/bin/python3 eller node i skript.
- **lesson.textfield-cannot-carry-instance-identity-in-a-mount** (2026-10-08, major): Inne i en ComponentSurface-montering kan Button si hvilken liste den gjelder (payload fra raden), men TextField sender bare en string til en fast targetKeypath — «Legg til …» i montering nr. 2 ville havnet i aktiv liste.
    - forebygging: Kjetil valgte A (2026-10-08): SkeletonComponentActionContext (struct + @TaskLocal) i CellBase; cellen leser mount.instanceID; CellScaffold bytter ScaffoldKit-typen til en typealias i integrasjonspakken. Regel for nye komponenter: alt som skal vite instansen går via Button-payload eller monteringskonteksten — aldri via aktiv-tilstand i cellen. Test: ListsCellTests.testMountedComponentContextTargetsTheMountedListNotTheActiveOne.
- **lesson.capability-based-layout-variant-replaces-client-checks** (2026-10-08, minor): Flytting av punkter trengte piler i appen og dra-og-slipp på web, uten to skjeletter eller klientnavn.
    - forebygging: layoutVariants: [{requiresCapability: [drag], hidden: true}] på pilene: web erklærer drag (porthole-webo.js), Binding erklærer pointer/hover/keyboard eller touch (PortholeView.swift) — pilene forsvinner av seg selv den dagen appen får drag-adapteren. Test: layoutVariant(in:) med begge kapabilitetssett (ListsConfigurationTests) + web-harness variants (render-report-wp5.json).
- **lesson.explore-requiredkeys-match-codable** (2026-10-12, major): Schema-gyldig konfigurasjon kunne mangle felt som Codable krever.
    - forebygging: Sammenlign requiredKeys med avvisning ved fjerning av hvert required felt; ta med nested visibility/privacy og recursive kind/all/any.
- **lesson.context-startup-independent-task-cycle** (2026-10-12, major): TaskLocal vernet samme kallkjede, men kildekontroll fant mulig motsatt gate-rekkefølge for to oppstarts-Tasks.
    - forebygging: Serialiser uavhengige røtter før lokale gates og bevar nested scope; test to samtidige røtter i en allerede syklisk fixture.
- **lesson.shared-cellresolver-fixture-unique-names** (2026-10-12, minor): Integrasjon kunne treffe en tidligere emitter selv om nytt registerkall ikke kastet.
    - forebygging: Bruk unike registreringsnavn i sharedInstance-fixtures, og mål actual loadCell/flow mot den nye cellen.


## 5. Avledede tester (samlet)

| testRef | Formål | Hvordan | Evidens | Status |
|---|---|---|---|---|
| test.ge.e2e | root | På staging: Kjetil oppretter gruppa, gir en testkonto rollen `student` (MasterHAVEN26), testkontoen åpner en celle med vilkåret og kommer inn; en fremmed konto nektes. Web og Binding | TESTRESULT.md#e2e | venter |
| test.ge.genesis | genesis | XCTest + pytest + go test fra samme fixture: seglet signert av grunnleggerne verifiseres; manipulert policyhash avvises | TESTRESULT.md#genesis | venter |
| test.ge.no-same-entity | genesis | XCTest: `IdentityLinkRegistry.sameEntityLink` fra person til organisasjonsanker feiler lukket | TESTRESULT.md#genesis | venter |
| test.ge.owners-rules | owners | XCTest + Py + Go: én eier gir rolle (godtatt); én eier legger til eier (avvist `clauseNotSatisfied`); begge legger til eier (godtatt); samme person to ganger (avvist) | TESTRESULT.md#owners | venter |
| test.ge.ownership-templates | ownership-agreement | XCTest + Py + Go fra samme fixture: malene «roller én / styring alle», «alt krever to» og «én eier alene» på samme forslag gir forventet godtatt/avvist; malbytte uten gyldig amendment avvises | TESTRESULT.md#ownership | venter |
| test.ge.policy-chain | owner-onboarding | v1 (Kjetil) → v2 (Kjetil + Petter-testidentitet) med `previousPolicyHash`; rolle utstedt under v1 verifiseres etter v2; v2 uten gyldig amendment avvises | TESTRESULT.md#policy-chain | venter |
| test.ge.vault-negative | vault | Signering uten bundle, gjenbrukt nonce, utløpt forslag, fremmed godkjenner, endret payload: alle avvist, ingen signatur ut | TESTRESULT.md#vault | venter |
| test.ge.journal | vault | Journalen etter tre handlinger har tre poster med forslag, godkjennere og regel; hashkjeden verifiseres | TESTRESULT.md#vault | venter |
| test.ge.approve-binding | approve | BindingTests: godkjenning signert via `Identity.sign(data:)` gir bundle som evaluatoren godtar | TESTRESULT.md#approve | venter |
| test.ge.approve-web | approve | Web: passkey-godkjenning gir samme bundle-format (fixture-likhet) | TESTRESULT.md#approve | venter |
| test.ge.role-vc-fixture | roles | Én rolle-VC i `fixtures/interop/v1` verifiseres byte-likt i Swift, Py, Go | TESTRESULT.md#roles | venter |
| test.ge.revoke-next-access | revoke | Celle har gitt kontrakt; rolle trekkes; neste `get` avvises i alle tre språk | TESTRESULT.md#revoke | venter |
| test.ge.status-offline | status-offline | Swift, Py, Go: speil ferskt → godtatt; speil eldre enn grensen → avvist med `role_status_unknown`; tell nettverkskall til gruppa = 0 per vilkårssjekk | TESTRESULT.md#status-offline | venter |
| test.ge.condition-interop | condition | Matrise 3 språk × {positiv, fremmed, feil rolle, tilbaketrukket, utløpt}: 15 rader, likt utfall | TESTRESULT.md#condition-interop | venter |
| test.ge.issuer-not-trusted | trust-anchor | Gyldig rolle-VC fra gruppa uten TrustedIssuer-oppføring: avvist i alle tre | TESTRESULT.md#condition-interop | venter |
| test.ge.owns-cells | owns-cells | XCTest (hvelvet vertes bare i Swift; Py og Go etter paritetstrinn A–C i PLAN-TILLEGG): gruppecellen har gruppas eieridentitet, ikke nøkkelforvalteren, som eier på en scaffold med annen eier; scaffold-eierens `role.issue` avvises; stopp og gjenopptak fra scaffold-eier lykkes; en gjenopprettet cellefil fra før stoppen er fortsatt stoppet *(endret 2026-12-02: kandidat, venter på Kjetils godkjenning)* | TESTRESULT.md#owns-cells | venter |
| test.ge.many-groups | many-groups | CellProtocol `GroupCoexistenceTests`, `GroupBindingTests` og den migrerte herdingssuiten: to grupper, én nektet og én klar; duplikater nektes; feil binding gir `group_binding_mismatch` | TESTRESULT.md#many-groups | venter (kandidat) |
| test.ge.cellbase-build | cellbase-feature | Linux-CI for CellProtocol med Swift 6.1 og 6.4, macOS-workflowen, ingen Vapor-import i CellBase, CellScaffold `Sources/App` kompilerer | TESTRESULT.md#build | venter (kandidat) |
| test.ge.generic-consumer | generic-consumer | `GroupTrustListingTests`, `GroupStatusMirrorTests`: feiler til gruppa er ført opp, så godtatt; to kontekster; status over to resolvere | TESTRESULT.md#condition-interop | venter (kandidat) |
| test.ge.profile-honest | not-uio | Inspeksjon av profil-JSON og flatebilder | ACCEPT.md#profil | venter |
| test.ge.consumers-linked | consumers | Inspeksjon: CPD #44, #45 og Mistral-spesifikasjonen har en rad som peker hit, eller en begrunnelse | ACCEPT.md#consumers | venter |
| test.build | quality.build-and-regression | `swift build` (CellProtocol, CellScaffold), xcodebuild (Binding), pytest, go test | TESTRESULT.md#build | venter |
| test.regression | quality.build-and-regression | Full testmengde før/etter; «ingen nye feil» og «grønn» rapporteres hver for seg | TESTRESULT.md#regression | venter |
| test.docs-updated | quality.docs-in-same-change | `Docs/Organization_Entities_and_Group_Signing_NO.md` oppdatert med hva som er bygd; Book 07 sier at Informasjonssystemer er en organisasjonsentitet og ikke scaffold-administrator | ACCEPT.md#docs | venter |
| test.status-current | quality.work-is-visible | STATUS.md mot mappen | ACCEPT.md#status | venter |
| test.gui.reference-image-exists | gui.expectation-agreed-before-build | `purpose_dev.py validate` | images/ | venter |
| test.gui.parity | gui.parity-with-approved-image | Side om side, Binding og web | ACCEPT.md#parity | venter |
| test.gui.load-time | gui.surface-loads-in-time | Tre målinger ≤ 5 s | TESTRESULT.md#load-time | venter |
| test.skeleton.no-unreachable-elements | gui.ways-in-are-reachable | `CellConfigurationVerifierXCTest/testNoLocalSurfaceHidesItsOwnWaysIn` | TESTRESULT.md#reachability | venter |
| test.skeleton.purpose-actions-reachable | gui.ways-in-are-reachable | Gi rolle, trekk rolle, godkjenn, avvis finnes i `reachableActionKeypaths` | ACCEPT.md#ways-in | venter |
| test.cell.contract-fixtures | cell.contract-explicit | Kontrakt for `OrganizationVaultCell` og gruppecellen med positive/negative fixtures | TESTRESULT.md#contract | venter |
| test.cell.auth-negative | cell.authorization-honours-keypath | Feil requester, feil keypath, `purpose://prompt.unknown` avvist | TESTRESULT.md#auth | venter |
| test.cell.stub-scan | cell.no-empty-stubs | Ingen no-op-handlere | ACCEPT.md#stubs | venter |
| test.cells.dataflow-matches-contracts | cells.dataflow-declared | dataflow.md: eier → forslag → hvelv → rolle-VC → student → celle med vilkår | PLAN.md#dataflow | venter |
| test.cells.capability-audit | cells.capabilities-declared-with-boundary | §0 og §2 | FORMAALSSPEC.md#audit | venter |

## 6. Åpne spørsmål til Kjetil

Besvart 18.11 (sitert i §0):

1. Hva krever begge eierne? → Forslaget (roller: én eier; styring: alle eiere), **gjort konfigurerbart** for ulike eierskapsavtaler (nytt formål ownership-agreement).
2. Start med deg alene? → **Ja.** v1 har Kjetil som eneste eier; Petter legges til i v2.
3. Hvilke roller? → `researcher` bekreftet. `student` (med kull) og `supervisor` er forslag som står til G1.
4. Navn og referanse → **Forslaget**: «Informasjonssystemer (Ifi, UiO)», undertittel «forskningsgruppe ved Institutt for informatikk», `entity:ifi-informasjonssystemer`, ingen organisasjonsnummer.
5. Hvelvet på staging → **Programvarenøkkel på staging**, merket testnøkkel, til KMS finnes.

Ingen åpne spørsmål som endrer treet. G1 venter på Kjetils uttrykkelige ord.

2026-12-02: iterasjon 5 venter på Kjetils godkjenning, sammen med seks eierbeslutninger (designet §13, oppsummert i STATUS.md).

## 7. Revisjonslogg

| Iterasjon | Dato | Hva endret seg | Hvem |
|---|---|---|---|
| 0 | 2026-11-17 | Opprettet | Claude |
| 1 | 2026-11-17 | Brief-audit mot kode (Digipomps er bare en registrert referanse, DiMy finnes ikke, organisasjonsmodellen har bare PR 1 i Swift, ingen Py/Go), 14 formål, 29 tester, 5 spørsmål | Claude |
| 2 | 2026-11-17 | Nytt formål status-offline etter krav fra Mistral-kvote-tråden: sjekk per kall uten nettverk til gruppa, kjent oppførsel når status er ukjent | Claude |
| 3 | 2026-11-18 | Kjetils bekreftelse 18.11 sitert i §0: gruppa utsteder forskerrollen; nytt formål owns-cells (maskinvareeier eier scaffolden, gruppa eier egne celler); spm. 3 delvis besvart | Claude |
| 4 | 2026-11-18 | Svar på spm. 1, 2, 4, 5 innarbeidet; nytt formål ownership-agreement (konfigurerbar eierskapsavtale) med test | Claude |
| 5 | 2026-12-02 | Etter Kjetils ord 1.12 (gruppeentiteten skal være generell og i CellBase), fra designet §14: erklæring og opprettelse mens noden kjører (genesis), to identiteter og gjenopptak (owns-cells), oppføring per kontekst og `status.list` (condition, trust-anchor), rollekatalog som gruppetilstand, DiMy-setningen; nye formål many-groups, cellbase-feature, generic-consumer med tre tester. Alt er kandidat, venter på Kjetils godkjenning | Claude |
