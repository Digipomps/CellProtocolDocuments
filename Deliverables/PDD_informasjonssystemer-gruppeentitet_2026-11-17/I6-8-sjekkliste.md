# I6-8: sjekkliste for Kjetil (ingen ekte genesis på noen node)

Skrevet 4.12.2026 fra PLAN-TILLEGG_ITERASJON6.md, I6-8. Alle adresser, nøkler og forventede svar er lest i koden: CellScaffold `claude/gruppeentitet-vertskobling` ved `b40958ed`, CellScaffold `origin/main` ved `fdee6785` og CellProtocol `claude/cellbase-group-entity` ved `4b8d851`. Ingen av stegene er prøvd mot en kjørende node herfra.

Du gjør stegene i nettleseren. Lim inn det du ser (tekst eller skjermbilde) med dato og klokkeslett. Claude fører det inn i TESTRESULT.md#ingen-ekte-genesis, én rad per node.

## Viktig før du starter

**Nettleserøkta di er ikke nodeeieren slik gruppekoden ser det.** Planen sier at du leser `groups.mine` og `operate.state` «i din egen nettleserøkt som nodeeier». Koden tillater ikke det:

- Nodeeieren for gruppeverten er scaffoldens eieridentitet i serverens identitetshvelv (`CELL_SCAFFOLD_OWNER_UUID`; CS `Sources/App/configure.swift:2438-2450` og `:2664`).
- Nettleseren din bruker identiteten til passkey-kontoen din (`BrowserClientIdentityVault`; CS `Sources/App/Controllers/VaporBrowserhead.swift:538-557` og `PortholeWebSessionSupport.swift:640-647`).
- `operate.state` krever bevis med nodeeierens egen nøkkel. En identitet som bare er koblet til eieren som samme entitet, avvises (`linked_identity_proof`; CP `GroupDirectoryCell+Access.swift:201-211`).
- `groups.mine` krever en Agreement med katalogcellen (CP `GroupDirectoryCell+Access.swift:279-284`).

På en node som kjører gruppeverten, vil du derfor trolig få avslag på begge nøklene. Steg 1 og 2 under virker likevel, fordi de viser om gruppeverten finnes på noden i det hele tatt. Kjører noden gruppeverten, trengs en annen vei (punkt 4).

## Nodene

| Node | Adresse | Kilde i koden |
|---|---|---|
| Staging | `https://staging.haven.digipomps.org` | CS `.claude/skills/haven-functional-service-verification/references/staging-verification.md:23` |
| Admin-scaffold på staging | `https://admin.staging.haven.digipomps.org` | `Deployment/nginx/admin-scaffold-staging.conf:10` |
| Produksjon | `https://haven.digipomps.org` | `scripts/production/admin_browser_observation_relay.py:61` |
| Palazzo House | ikke verifisert; CS nevner bare `https://palazzo.digipomps.org/palazzo` i en testliste (`Sources/App/Resources/ProjectControl/Staging_Testliste_Workbench_Seed_2026-10-21.json:520`) | ingen House-kode lest |

## Steg 1: hvilken revisjon kjører noden (alle noder)

1. Åpne `https://staging.haven.digipomps.org/health/build`. Innlogging trengs ikke (ruten ligger utenfor innloggingen: CS `Sources/App/routes.swift:296`, også på `main`).
2. Kopier hele svaret. Feltene er `app_revision`, `cellprotocol_revision`, `build_timestamp` og `environment` (CS `Sources/ScaffoldKit/BuildInfoService.swift:7-17`).
3. Gjør det samme for `https://admin.staging.haven.digipomps.org/health/build` og `https://haven.digipomps.org/health/build`. Svarer House på `/health/build`, ta med det også.

Claude gjør så dette for hver `app_revision` (du trenger ikke gjøre noe):
- `git grep -c -E "OrganizationGenesis|OrganizationVault|GroupDirectoryCell|GroupEntityCell|GroupEntityHostWiring" <app_revision> -- Sources` i CellScaffold.
- 0 treff betyr at den revisjonen ikke har kode som kan lage en genesis. `origin/main` (`fdee6785`) gir 0 treff (lest 4.12). Grenen med gruppeverten (`b40958ed`) gir treff.

## Steg 2: finnes katalogcellen (alle noder)

1. Logg inn på noden med passkey som vanlig.
2. Åpne `https://staging.haven.digipomps.org/browserhead/cells/Groups/operate.state`.
   - `Groups` er navnet på katalogcellen (CP `GroupAnchor.swift:105`), og ruten slår opp `cell:///Groups` og leser nøkkelen (CS `VaporBrowserhead.swift:453-462` og `:573-585`, også på `main`).
3. Lim inn det du ser, med HTTP-status hvis nettleseren viser den. Slik leses svaret:

**Hva siden kan vise.** Ruten gjør om alt den ikke klarer til en feil, og noden har ingen egen feilside: CS legger ikke inn noen `ErrorMiddleware` (ingen treff på `ErrorMiddleware` i `Sources/App/configure.swift`, verken på grenen eller på `origin/main` `fdee6785`). Da svarer Vapors standard. `CellBaseError.noTargetMeddleCell` (cellen finnes ikke) og `CellAuthorizationError.denied` (for eksempel `node_owner_required`) er verken `AbortError` eller `DebuggableError` (CP `Errors.swift:17`, `CellAuthorization.swift:88`). Bildene starter med `--env production` (CS `Dockerfile:277`, `Dockerfile.admin:101`, `docker-compose.yml:252`; hvilken kommando staging faktisk bruker, er ikke lest), og da gir Vapor samme svar for begge: HTTP 500 med `{"error":true,"reason":"Something went wrong."}` (Vapor `ErrorMiddleware.swift:36-39`, lest i riggens `.build/checkouts`). Går kallet gjennom, tegner ruten malen `orchestrator` (`VaporBrowserhead.swift:462`). Den malen leser bare `uuid` og har en tom `<body>` (CS `Resources/Views/orchestrator.leaf`), så svaret fra cellen vises ikke på siden. Dette er lest i koden, ikke prøvd mot staging.

| Du ser | Betyr | Neste |
|---|---|---|
| Den generiske feilen: «Something went wrong.» (HTTP 500) | Kan ikke leses i nettleseren. Det kan være at cellen ikke finnes, at du ble avvist (`node_owner_required`), eller en annen feil | Steg 4 (serverloggen). Vapor skriver den egentlige feilen i loggen for hver slik forespørsel (`req.logger.report`, `ErrorMiddleware.swift:43`), og oppstartslinjene fra gruppeverten står der også. Steg 1 sier om revisjonen i det hele tatt har gruppekode |
| En tom side med tittelen «Cell Page» (HTTP 200) | Katalogcellen finnes og svarte deg, men svaret står ikke på siden | Steg 4. Vi venter ikke dette, fordi nettleserøkta di ikke er nodeeieren (se over) |
| En feil med en annen tekst enn «Something went wrong.» | Noe annet enn ruten over svarte (for eksempel innlogging eller en proxy) | Lim inn teksten; Claude leser den før vi går videre |

Slik leses katalogen når den først er lest (i serverloggen, over SSH eller av nodeeieren), med `status` per rad i `groups`:

| Rader i `groups` | Betyr | Neste |
|---|---|---|
| Ingen rader | Ingen gruppe står i katalogen | Raden fylles ut |
| Bare rader med `status: awaiting_genesis` | Grupper er erklært, men ingen har hatt genesis | Raden fylles ut, og hver `awaiting_genesis`-rad (anker og navn) listes i raden |
| Minst én rad med en annen `status` (`ready`, `stopped`, `refused:<kode>` eller noe annet), eller en rad vi er usikre på | Genesis kan ha skjedd. `stopped` kommer av `operate.stop`, som kan kjøre etter genesis, og `refused` kan også gjelde en gruppe som har ledger og hvelv | Da stopper vi (planen I6-8: «Finnes en ekte genesis, stopper vi»). Gaten består ikke før Kjetil og Claude har lest raden sammen |

Gjenta for admin-scaffolden og produksjonen.

## Steg 3: dine egne grupper (bare der steg 2 viste at gruppeverten kjører)

Åpne `https://staging.haven.digipomps.org/browserhead/cells/Groups/groups.mine`. Uten en Agreement med katalogcellen kommer det et avslag (`agreement_required`), og det sier ingenting om andres grupper. Et svar med rader viser bare grupper der du er med (CP `GroupDirectoryCell+Access.swift:279`, «Never anybody else's»).

## Steg 4: når nettleseren ikke er nok

Kjører gruppeverten på en node, kan bare nodeeierens nøkkel lese `operate.state`. Da er det to veier, og begge trenger ditt ja:
- Serverloggen ved oppstart: verten skriver én linje per gruppe, «Group entity <anker>: ready|awaiting_genesis|stopped|refused:<kode> …» (CS `GroupEntityHostWiring.swift:249-268`). Den kan leses i HAVEN-Deploy eller på serveren. Den samme loggen har den egentlige feilen bak hver «Something went wrong.» fra steg 2. Bare linjer med `awaiting_genesis` lar gaten bestå; alt annet leses som i tabellen over.
- SSH (planen: «Claude leser katalog og ledger over SSH bare hvis Kjetil sier ja»): mappa `GroupEntityNodeAnchor` ved siden av cellelageret (CS `GroupEntityHostWiring.swift:164-169`) og filen i `CELL_SCAFFOLD_GROUP_ENTITY_CONFIG_PATH` (CS `GroupEntityConfiguration.swift:58`). Verten lager mappa bare når minst én gruppe er erklært (`:183`, `:200-203`).

## Det nettleseren ikke viser

- Steg 1 og 2 viser hva som kjører nå. De viser ikke om en tidligere revisjon med gruppekode har kjørt på noden og lagt data igjen på disken. Det må leses i HAVEN-Deploy (lista over revisjoner som er satt ut på noden) eller over SSH. Kvitteringen er ikke lest i denne økten; `gh api` mot `Digipomps/HAVEN-Deploy` ga 403 tidligere (PLAN-TILLEGG I6-8).
- Den forlatte grenen `claude/informasjonssystemer-wp11` (`5a20e355`) er ikke i `origin/main` (`git merge-base --is-ancestor` gir 1, 4.12). Om den har vært satt ut, er ikke kjent.
- Lokale noder (din Mac, riggen her), Binding og Palazzo-appene sjekkes i Mac-vinduet (I6-9), ikke her.

## Hva du sender tilbake

For hver node: adressen, svaret fra `/health/build`, det du så på `/browserhead/cells/Groups/operate.state` (tekst og HTTP-status), og dato og klokkeslett. Vil du godta revisjonen alene for en node (planen åpner for det), si det for den noden, så skrives det i raden.
