# PR-utkast: CellScaffold `claude/gruppeentitet-vertskobling` mot `main`

Ikke åpnet. Utkast skrevet 4.12.2026 etter `.github/pull_request_template.md`. Feltene Kjetil må fylle ut, er merket «Kjetil fyller ut».

**Tittel:** Gruppeentitet: vertskobling, definisjonsmal for Informasjonssystemer og godkjenning med passkey

## Formål og påstand

| purposeRef | Problemet formålet hevder å løse | Goal (målbart utfall) | Baseline → mål → tidsrom | Nåværende assessment weight og begrunnelse |
| --- | --- | --- | --- | --- |
| `purpose://candidate.informasjonssystemer-gruppeentitet.approve` | En eier må se hva som signeres og godkjenne med egen nøkkel | Godkjenning på web med passkey gir samme bundle-format som Binding; et sammendrag som ikke svarer til payloaden avvises | 0 → test.ge.approve-web grønn i full app → Mac-vinduet I6-9 | Kjetil fyller ut |
| `purpose://candidate.informasjonssystemer-gruppeentitet.localized-labels` | Rollenavn og regler skal vises på eierens språk, aldri som rå id | Flatene viser merkelapper fra katalogen og meldingskodene; nye oversettelser endrer ingen hash | blandet språk i malen → nb-NO og en-US per rolle → denne PR-en | Kjetil fyller ut |
| `purpose://candidate.informasjonssystemer-gruppeentitet.role-node` | Rolle-id-er må være uten mening før første ekte genesis | Malen har id-er på 12 tegn `[a-z0-9-]`; ingen kode sammenligner med ordene | ord som id → id uten mening → før fletting | Kjetil fyller ut |

## Evidens og motbevis

- Direkte evidens: riggen på Linux mot CellProtocol `4b8d851`, CS `63fdc731`: Swift 6.1, 92 testtilfeller bestått, 0 feil (`/home/user/orgrig/revfix-t61.log`); Swift 6.4: 92 bestått, 0 feil (`/home/user/orgrig/revfix-t64.log`). Kilde: PDD `accept-updates/review-fix-1204.md`.
- Indirekte evidens: CellProtocol `4b8d851` grønn på Linux (994 / 2 hoppet over / 0 feil med Swift 6.1 og 6.4, PDD `TESTRESULT.md:477-478`). All CS-evidens over gjelder pinnen `4b8d851`, ikke CellProtocol-hodet `7090ad4` som skal flettes. Commitene etter `4b8d851` endrer bare tester, dokumentasjon og to fixturfiler (`org.access-matrix.json` og README); ingen kildekode (`git diff --stat 4b8d851 7090ad4 -- Sources` er tom), men pinnen må flyttes til den CellProtocol-commiten som flettes, og riggen må kjøres på nytt før fletting.
- Motbevis/usikkerhet: App-målet bygger ikke på Linux, så `Sources/App` (blant annet `GroupEntityApprovalRoutes.swift` og `GroupEntityHostWiring.swift`) er lest, ikke bygget. Klienten (`Public/js/porthole-webo.js`, `runGroupPasskeyApproval`) leser ikke `summary`, `summaryFingerprint` eller `summaryLocale` og sjekker ikke fingeravtrykket før passkey-spørsmålet (funn 1 i `cs-invitation.md`, ikke rettet).
- Hva ville falsifisert formålspåstanden: at en godkjenning på web går gjennom med et sammendrag som ikke svarer til payloaden, eller at en flate viser en rå rolle-id.

## Endring og scope

- Hva endres: ny modul `GroupEntityWebHost` (godkjenningsseremoni, WebAuthn-verifikator, konfigurasjon, mottakeroppslag, vertsplass); kobling i `Sources/App/Support/GroupEntityHostWiring.swift`, `GroupEntityNameMapping.swift`, `GroupEntityRuntimeIdentities.swift` og `configure.swift`; App-ruten `GroupEntityApprovalRoutes.swift`; definisjonsmalen `Deployment/config/group-entity/informasjonssystemer.group.json.template` med README; pin av CellProtocol.
- Hva endres uttrykkelig ikke: ingen gruppe grunnlegges, og malen har plassholdere `@@HAVEN_DEPLOY:…@@` for nøkler. Ingen eksisterende Agreement-vilkår endres.
- Persisted state, identitet, autoritet eller persondata som berøres: vertens runtime-identiteter (`CellScaffoldRuntimeIdentityRegistry.swift`, `…Provisioner.swift`) får to identiteter per gruppe (cellens eier og nøkkelforvalter); gruppekatalog og ledger lagres av verten; passkey-godkjenning er en autoritetshandling for gruppas eiere.

## Verifikasjon

- [ ] Testet lokalt fra ren checkout eller isolert build/cache (riggen `/home/user/orgrig/sk919` er en isolert pakke på Linux, ikke full app)
- [x] Eksakte kommandoer og resultater er oppgitt (over)
- [ ] Clean main merge-candidate-gaten er grønn på denne PR-revisjonen (ikke kjørt; grenen er 19 commits bak `origin/main` `fdee6785`)
- [ ] Relevante brukerflyter er kjørt gjennom ordinær inngang (ikke kjørt; full app og staging gjenstår)
- [x] Kjente feil, skips og manglende miljøbevis er oppgitt (over)

## Release og læring

- Stagingforventning: eksakt `main` commit og immutable image digest: ikke kjent ennå.
- Rollbackenhet: hele PR-en; malen grunnlegger ingenting av seg selv.
- Produksjonsgater som denne endringen påvirker: porten I6-8 (ingen ekte genesis på noen node, se `I6-8-sjekkliste.md` i PDD-mappen) og `trust.list` på nytt for alle oppføringer etter deploy (I6-7 punkt 2, eget steg i forespørselen til HAVEN-Deploy).
- Observasjonsvindu og måling etter deploy: Kjetil fyller ut.
- Weight review: Kjetil fyller ut.
- Begrunnelse og outcome-evidens for eventuell weight-endring: Kjetil fyller ut.

**Pin:** `Package.swift:134` og `Package.resolved:44` pinner CellProtocol på revisjon `4b8d85149e9716e15d51ff14809a0e071245b489` på den ikke-flettede grenen `claude/cellbase-group-entity`. Grenen står nå på `7090ad4`. Før fletting flyttes pinnen til den CellProtocol-commiten som flettes (siden `main` eller en tag), på alle steder `git grep 4b8d851` viser, og riggen kjøres på nytt med Swift 6.1 og 6.4.

## Tredjepart og lisens

- [ ] DCO sign-off er med (nei: ingen av de 33 commitene på grenen har `Signed-off-by`)
- [x] Tredjepartsmateriale og lisensgrenser er oppgitt, eller ikke aktuelt (ingen nye avhengigheter utover CellProtocol-pinnen)

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_014bpJepyLeQXgDj5LZCdBvN
