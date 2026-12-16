# inspections: profil, forbrukere, tomme handlere, PR-utkast og I6-8

Bare lesing i kodene. Ingen kode er endret, ingenting er committet eller pushet. Kodestand lest 4.12: CP `4b8d851`, PY `b8bcfe1`, GO `a292e24`, CS `b40958ed` (over `5e172462`); alle lik origin (`git ls-remote`). CP-, PY- og GO-arbeidstrærne har endringer som ikke er committet fra andre agenter; alt under er lest fra commitene (`git grep`, `git show`) eller fra filer som ikke er endret.

Én fil utenfor kodene er endret: forbrukernotatet `/mnt/project-files/masterhaven26/pdd-informasjonssystemer/iterasjon6-forbrukernotat.md` (vårt eget notat; se «Forbrukere»).

## Profil (test.ge.profile-honest) → ACCEPT.md#profil

Krav (FORMAALSSPEC.md:103, formålet `not-uio`): profilen sier forskningsgruppe ved Ifi, `legalIdentifier` er tom, evidensen er en lenke til gruppas side, ingen flate viser gruppa som UiO eller som juridisk enhet, ingen UiO-logo.

| Punkt | Funn | Bevis | Vurdering |
|---|---|---|---|
| `legalIdentifier` tom | Definisjonsformatet har ikke feltet (`FileKey`, CP `GroupDefinition.swift:519-537`). Ukjente nøkler avvises (`:596`, testet i `GroupDefinitionTests.swift:135-171`). Seglet lages uten feltet (`unsignedSeal()`, `:747`), så det er alltid nil. | CP `4b8d851` | oppfylt |
| Om-teksten | «Forskningsgruppe ved Institutt for informatikk. Gruppa er ikke UiO og har ikke organisasjonsnummer.» (CS-malen `informasjonssystemer.group.json.template:130`), vist på eierflaten via `{{owner.about}}` (CP `GroupSurfaceConfiguration.swift:195`) og i `images/accept/tilstander/skeleton-owner.faktisk.json`. Sier mer enn kravet (at gruppa ikke er UiO). | CS `b40958ed`, CP `4b8d851` | oppfylt |
| Evidens: lenke til gruppas side | Finnes ikke. Første policy lages med `evidence: []` (CP `GroupDefinition.swift:740`), og definisjonsformatet har ikke noe felt for en lenke. | CP `4b8d851` | ikke oppfylt |
| Ingen UiO-logo | 0 bildeelementer i `skeleton/*.v2.json` og i `images/accept/tilstander/skeleton-*.faktisk.json` (`grep -c -i -E '"image"|logo'` gir 0 i alle 9 filer). | PDD-mappen | oppfylt |
| Ingen flate viser gruppa som UiO | Visningsnavnet er «Informasjonssystemer (Ifi, UiO)» (malen `:7`). Det står i tittelen på eierflaten (`skeleton/gruppe.v2.json:11`), i «Utstedt av Informasjonssystemer (Ifi, UiO), …» på Mine roller (`images/accept/tilstander/min-rolle-tilstander.faktisk.json`), og som `displayName` når noden fører gruppa opp som utsteder (CP `GroupEntityHost+Directory.swift:671-677`, med `issuerKind` = `organization`). Navnet er det samme som i de godkjente v2-bildene. | se kolonnen | delvis: navnet er godkjent i v2, men «UiO» i utstedernavnet kan leses som tilhørighet; Kjetil avgjør |

Ikke inspisert: pikslene i PNG-bildene (bare skjelett og tilstand som JSON), Binding og en kjørende flate.

Forslag til status i ACCEPT §4: **Delvis**. Mangler: evidenslenken. Spørsmål til Kjetil (forslag, ny rad «trenger ditt ja»): skal «(Ifi, UiO)» stå i navnet gruppa utsteder roller under?

## Forbrukere (test.ge.consumers-linked) → ACCEPT.md#consumers

Krav (FORMAALSSPEC.md:107 og :434): CPD #44, #45 og Mistral-spesifikasjonen har en rad som peker hit, eller en begrunnelse. PR-numrene er lest med `gh api repos/Digipomps/CellProtocolDocuments/pulls/<n>` 4.12: #42 Mistral (flettet), #44 formal-velger-modellkilde (åpen), #45 forskningsdata-verktoy (åpen), #46 denne PDD-en (åpen). CellScaffold #527 (`claude/dimy-modeller-studentrolle`, `866d549e`) er åpen.

| Forbruker | Rad som peker hit | Funn |
|---|---|---|
| CPD #44 | Ingen | `/mnt/project-files/masterhaven26/pdd-formal-velger-modellkilde/FORMAALSSPEC.md` og grenen `claude/pdd-formal-velger-modellkilde` (`3fe0212`): 0 treff på «Informasjonssystemer» og «gruppeentitet». Ingen begrunnelse heller. |
| CPD #45 | `forskningsdata-verktoy.researcher-role` (linje 78, samme på grenen `82b2f5d`) og §6 spm. 2 (linje 362) | Peker hit. Sier fortsatt «`role` med verdien `researcher`»; etter iterasjon 6 er Forsker id-en `y3w7e1u9i4of` (CS-malen). |
| Mistral (CPD #42) | `mistral-studentkvote.hvem` (`pdd-mistral-kvote/FORMAALSSPEC.md:66`) | Peker hit. Sier `role="student"` og `role_status_unknown`; koden i CellBase er `revocation_status_unknown` (CP `fixtures/interop/v1/org.access-matrix.json`, 1 treff). |
| Mistral #527 (kode) | patch og README i `pdd-informasjonssystemer/` | `git apply --check iterasjon6-pr527.patch` mot `866d549e` gir exit 0 (uttrekk av `Sources/App/Services` og `Tests/AppTests` i scratch). 2 filer, 246 inn, 19 ut. Ikke kjørt (App bygger ikke på Linux). |
| Medlemsbevis (#120, Py #6, Go #39) | dato-linja står i `pdd-medlemsbevis/STATUS.md:18` | Notatet §3 dekker det. |
| Palazzo House | notatet §4 | Om House-kode finnes, er fortsatt ikke verifisert. |

**Greppen i ACCEPT:** `grep -c -E "#44|#45|Mistral"` på forbrukernotatet ga 0. Det manglet en del for I6-7 punkt 1 (Mistral #527) og enhver omtale av CPD #44 og #45. Lagt inn i notatet: seksjonen «Forbrukerne og radene som peker hit (test.ge.consumers-linked)» med tabellen over og et forslag til dato-linje for #45 og Mistral-PDD-en, og seksjonen «1. Mistral #527 (M527)» med lenke til patch og README. Tittelen sier nå «punkt 1, 3 og 4», og setningen «Ingen ekte genesis har skjedd» har fått «(ikke verifisert: porten I6-8 er ikke kjørt)». Etter endringen gir greppen 6.

**STATUS.md:** planen (I6-7, «Artefakt: … lenker i STATUS.md») krever lenker. `grep -n -E "527|Mistral|medlemsbevis|Palazzo|House|forbrukernotat|#44|#45" STATUS.md` gir bare linje 28 (#120 flettet inn i CP). Ikke endret her (orkestratoren eier STATUS). Forslag til linje under «Logg»:

> 2026-12-04: Forbrukere (I6-7): notatet `/mnt/project-files/masterhaven26/pdd-informasjonssystemer/iterasjon6-forbrukernotat.md` (Mistral #527 som patch `iterasjon6-pr527.patch` med `iterasjon6-pr527-README.md`; medlemsbevis, CP #120, Py #6, Go #39; Palazzo House). CPD #45 og Mistral-PDD-en peker hit; CPD #44 har ingen rad.

Forslag til status i ACCEPT §4: **Delvis**. Mangler: rad eller begrunnelse i CPD #44 (andre tråd), og at #45 og Mistral-PDD-en skriver rolle-id i stedet for ord (andre tråder).

## Tomme handlere (test.cell.stub-scan) → ACCEPT.md#stubs

Krav (FORMAALSSPEC.md:207-208 og :446): ingen endepunkt i kontrakten er en no-op uten status «not-implemented»; list alle no-op-handlere og avstem mot `Gap_Analysis.md`.

Slik er det gjort:
1. Alle registreringer av handlere i CP `Sources/CellBase/Organization` er listet med et skript som finner hvert kall og måler kroppen (`registerRead`, `registerMutation`, `registerOwnerMutation`, `addInterceptForGet/Set`; skriptet ligger i scratch). Det ga 42 steder, av dem 6 felles innpakninger. I tillegg er de 16 kallene til `registerGet`/`registerSet` i `GroupDirectoryCell+Access.swift:265-563` og de 4 kallene til `registerDraftField` i `GroupEntityCell+Proposals.swift:600-637` lest for hånd. I alt 56 registreringssteder i fire celler (`GroupEntityCell`, `OrganizationVaultCell`, `GroupDirectoryCell`, `GroupMembershipCell`).
2. Hver kropp kaller en funksjon som gjør noe (lager forslag, avgjør, signerer, leser journal, endrer utkast, fører opp utsteder) eller avviser. Ingen kropp returnerer en fast verdi uten virkning.
3. Søk etter `TODO|FIXME|not.?implemented|notImplemented|stub|fatalError|unimplemented` i CP `Sources/CellBase/Organization`, CS `Sources/GroupEntityWebHost` og `Sources/App/Support/GroupEntity*`: 0 treff som er stubber (treffene på «placeholder» er feltet for plassholdertekst i skjemaene).
4. PY og GO, gruppefilene: to `pass` er tomme unntaksklasser (`src/cellprotocol/interop/group.py:1442-1443`, `:2215-2216`), og én `panic` gjelder feil fra `crypto/rand` (`interop/organization.go:119`). Ingen stubber.

Merknader (ikke no-op-handlere):
- `GroupRoleCondition.resolve(context:)` er tom (CP `GroupRoleCondition.swift:243`), som i fire andre vilkår i CellBase. Det er en metode i `Condition`-protokollen, ikke et endepunkt; vilkåret henter ikke noe bevis selv, og `isMet` avgjør. Det feiler lukket.
- Skrive-innpakningene svarer `.null` uten virkning bare hvis cellen er borte (`guard let self else { return .null }`: `GroupEntityCell.swift:1371`, `GroupMembershipCell.swift:266`, `GroupDirectoryCell+Access.swift:258`, `OrganizationVaultCell.swift:981, 1036, 1058`). Lese-innpakningen i `GroupEntityCell` svarer `"failure"` i samme tilfelle (`:1332`). Ingenting skrives, men et kall til en celle som er borte, ser ikke ut som en feil for den som skrev.
- `GroupDirectoryCell` har ingen kontraktfil og ingen kontraktfixturtest (`contract/` har fem filer, ingen for katalogen); de tre andre cellene har det.

`Gap_Analysis.md` (rot i CellProtocolDocuments, sist endret `e7808fe`) har ingen rad om grupper; med 0 no-op-handlere er det ingenting å avstemme.

Forslag til status i ACCEPT §4: **Oppfylt (Linux, inspeksjon)**, med merknadene over.

## PR-utkast (ikke åpnet)

`pr-utkast/CellProtocol.md`, `PyCellProtocol.md`, `GoCellProtocol.md`, `CellScaffold.md`. Bare CellScaffold har PR-mal (`.github/pull_request_template.md`); utkastet følger den. Tall er tatt fra TESTRESULT.md:475-484 og `accept-updates/cs-invitation.md`.

Funn som gjelder fletting:
- **DCO:** ingen commit på noen av de fire grenene har `Signed-off-by` (CP 0 av 181, PY 0 av 12, GO 0 av 11, CS 0 av 32, talt fra merge-basen med `origin/main`). CP og CS sin `CONTRIBUTING.md` sier at PR-er uten DCO kanskje ikke flettes.
- Bak `origin/main`: CP 2 (`256ea62`), PY 1 (`f4b830d`), GO 0 (`c57f14d`), CS 19 (`fdee6785`).
- CS pinner CP på revisjon `4b8d851` på en ikke-flettet gren (`Package.swift:134`, `Package.resolved:44`).

## I6-8-sjekkliste

`I6-8-sjekkliste.md` i PDD-mappen. Adresser og nøkler er lest i koden: `/health/build` (uten innlogging, finnes også på CS `main`), `/browserhead/cells/Groups/operate.state` og `/browserhead/cells/Groups/groups.mine` (katalogcellen heter `Groups`, CP `GroupAnchor.swift:105`). Noder: `staging.haven.digipomps.org`, `admin.staging.haven.digipomps.org` (egen node, ikke nevnt i planen), `haven.digipomps.org` (produksjon). House-adressen er ikke verifisert.

**Funn som endrer planen:** planen I6-8 sier at Kjetil leser `operate.state` «i sin egen nettleserøkt som nodeeier». Med koden som den er, går ikke det på en node som kjører gruppeverten. Nodeeieren er scaffoldens eieridentitet i serverens hvelv (CS `configure.swift:2438-2450`, `:2664`). Nettleseren bruker passkey-kontoens identitet (CS `VaporBrowserhead.swift:538-557`). `operate.state` avviser en koblet identitet (`linked_identity_proof`, CP `GroupDirectoryCell+Access.swift:201-211`). Nettleseren kan likevel vise om gruppeverten finnes (svaret når cellen `Groups` ikke finnes), og hvilken revisjon som kjører. Finnes verten, trengs serverloggen eller SSH, og begge trenger Kjetils ja. Nettleseren viser heller ikke data som en tidligere revisjon kan ha lagt igjen; det krever lista over utsatte revisjoner i HAVEN-Deploy.
