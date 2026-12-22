# TESTRESULT — Entitetsutvidelse som virker

Ført 2026-11-25, sist oppdatert 2026-11-30. Alt under er kjørt på Linux i skyen (Docker `swift:6.1-noble`), mot
CellProtocol-grenen `claude/entitetsutvidelse-leveranse-1` (fire commits oppå `origin/main` `80f87ce`), og mot lokale grener med samme navn i PyCellProtocol og gocellprotocol.
**Ikke kjørt på Mac ennå.** CellApple bygges ikke på Linux, så ankercellen i CellApple er skrevet,
men ikke kompilert. På Linux står CellVapor-ankeret inn for begge i ankertestene.
Grenen er ikke pushet og har ingen PR. Lappene ligger i prosjektfilene under
`masterhaven26/pdd-entitetsutvidelse-som-virker/cellprotocol-patches/`, `pycellprotocol-patches/` og `go-patches/`.

| Test | Formål | Status | Bevis |
|---|---|---|---|
| test.utvidelse.baseline | A0 | målt | [#baseline](#baseline) |
| test.utvidelse.agreement-linked | A1 | grønn på Linux | [#agreement-linked](#agreement-linked) |
| test.utvidelse.portable-admit | B1 | grønn på Linux | [#portable-admit](#portable-admit) |
| test.utvidelse.portable-negative | B1 | grønn på Linux | [#portable-negative](#portable-negative) |
| test.utvidelse.fresh-passkey | B2 | grønn på Linux | [#fresh-passkey](#fresh-passkey) |
| test.utvidelse.host-sets-audience | B2 | grønn på Linux | [#host-sets-audience](#host-sets-audience) |
| test.utvidelse.revoke-propagates | B3 | grønn på Linux | [#revoke-propagates](#revoke-propagates) |
| test.utvidelse.stale-status-denied | B3 | grønn på Linux | [#stale-status-denied](#stale-status-denied) |
| test.utvidelse.parity-fixtures | C1 | grønn i Swift, Python og Go | [#parity-fixtures](#parity-fixtures) |
| test.utvidelse.vocabulary, any-scaffold | C2, C3 | venter | — |

## baseline

WP0, på `origin/main` `80f87ce`, før noe var endret. En hel lenket nøkkel spør om en nøkkelsti
som entitetens eiernøkkel har avtale på:

```
ENTITY-EXTENSION agreement-linked: allowed=false path=deniedNoGrant code=agreement_or_proof_required
```

På en vert som ikke har sett lenkeseremonien, fantes det ingen inngang som tok imot beviset.
Svaret er det spesifikasjonen sa. Ingen stoppregel utløst.

Hele Linux-riggen: 1493 tester. 27 testtilfeller er røde på `main` fordi riggen mangler
fixturefiler (Commons, Skeleton WPR1, OID4VP, FileCrypto, InteropFixtures, OrganizationVault,
OwnerAttach, EntityRelationPerspective). De samme 27 er røde på grenen etter WP1. Ingen nye.

## agreement-linked

`Tests/CellBaseTests/EntityExtensionAgreementTests.swift`, 7 tester, 0 feil.

```
ENTITY-EXTENSION agreement-linked: allowed=true path=signedContract code=linked_identity_agreement
```

Dekker også: en avgrenset lenke får ikke avtalen, en trukket lenke mister den, en nøkkel fra en
annen entitet får den ikke, en organisasjon regnes ikke som samme entitet, og en kopi av
nøkkelbeskrivelsen uten privatnøkkel får den ikke.

## portable-admit

`EntityLinkAdmissionTests` (5), `EntityLinkAdmissionChallengeTests` (4) i CellBase og
`EntityAnchorLinkAdmissionTests` ved ankercellen.

```
ENTITY-EXTENSION portable-admit before: allowed=false path=deniedNoGrant
ENTITY-EXTENSION portable-admit after: allowed=true code=linked_identity_proof
```

Ved ankeret: verten deler ut en utfordring, tar imot beviset, lagrer lenken og kjenner nøkkelen
igjen etter omstart uten at beviset vises på nytt. Samme konvolutt en gang til avvises med
`link_admission_challenge_unknown_or_expired`. En lenke som er trukket på verten, kommer ikke
tilbake ved å vise beviset igjen. Utfordringen brukes én gang, lever fem minutter, og verten
holder høyst 256 ubesvarte.

**Avgjort 2026-11-30:** Kjetil valgte «To åpne innganger i ankercellen». `identityLinks.admissionChallenge` og
`identityLinks.admit` kan kalles av enhver nøkkel. I ankertesten ber telefonen selv om utfordringen og leverer
beviset, uten at en nøkkel verten kjenner er med:

```
ENTITY-EXTENSION portable-admit cloud phone alone: allowed=true code=linked_identity_proof
```

Statuslisten kan ligge i samme konvolutt som beviset, så enheten trenger bare de to inngangene.
`testOnlyTheTwoAdmissionEntriesAreOpenToAKeyTheHostDoesNotKnow` viser at alt annet under `identityLinks` er lukket
for en fremmed, både for lesing og skriving, at et bevis og en liste fra en annen entitet ikke endrer noe i
ankeret, og at én nøkkel får høyst fire ventende utfordringer.

**Grense:** taket per nøkkel stopper én nøkkel. Mange nøkler sammen kan fortsatt fylle de 256 plassene og holde
andre ute i inntil fem minutter. Vern mot det hører til verten (takt per tilkobling), og er ikke bygget.

## portable-negative

Hver avvisning har sin egen kode (`EntityLinkAdmissionTests.testEveryOtherProofIsRefusedWithItsOwnCode`
og ankertesten): fremmed utsteder `link_credential_issuer_is_not_the_entity`, bevis for en annen
nøkkel `link_presentation_holder_mismatch`, kopi uten privatnøkkel `link_presentation_invalid`,
utløpt `link_credential_expired`, avgrenset lenke `link_credential_not_whole`, feil domene
`link_credential_domain_not_approved`.

## fresh-passkey

`EntityLinkFreshPasskeyTests`, 6 tester, 0 feil.

```
ENTITY-EXTENSION fresh-passkey with evidence: admitted
ENTITY-EXTENSION fresh-passkey none: link_credential_fresh_auth_missing
ENTITY-EXTENSION fresh-passkey wrong hash: link_credential_fresh_auth_invalid: challenge does not match request hash
```

Bekreftelsen ligger inne i det signerte beviset. Settes den inn etterpå, ryker signaturen
(`link_credential_signature_invalid`). Seremonien avviser et bevis som bærer en annen bekreftelse
enn godkjenningen.

**Grense, sagt rett ut:** testene bruker en bekreftelse med riktig form, ikke en ekte
WebAuthn-signatur. Selve signaturen sjekkes av en funksjon verten installerer. Hva den kan
sjekke på en ny vert, avhenger av om verten kjenner passkeyens offentlige nøkkel. Det er ikke
bygget, og hører til koblingen i hver vert.

**Antakelse:** et bærbart bevis kan gjelde i høyst 30 dager. Uten at klienten ber om det, er
levetiden som før, fem minutter.

## host-sets-audience

`EntityAnchorLinkAdmissionTests.testTheHostNotTheEnvelopeSaysWhoTheHostIs`.

```
ENTITY-EXTENSION host-sets-audience cloud other audience: audienceMismatch(expected: "second-host.example", actual: "staging.haven.digipomps.org")
```

En konvolutt der alle signaturer holder, men som er laget for en annen vert eller et annet
opphav, avvises. Samme konvolutt laget for denne verten fullføres.

**Grense:** regelen gjelder når verten har satt publikum og opphav i
`IdentityLinkRuntimePolicy`. En vert som ikke har satt dem, leser fortsatt konvoluttens egne
verdier, som før. CellScaffold må sette dem ved oppstart; det er kobling, ikke en tilgangsregel.

## revoke-propagates

`EntityLinkStatusListTests.testARevokedLinkStopsWorkingOnTheNextHostWithinTenMinutes`. Klokken er registerets egen,
flyttet av testen. t er tiden siden vert 2 fikk sin første liste.

```
ENTITY-EXTENSION revoke-propagates t+0s no list: allowed=false code=linked_identity_status_list_stale
ENTITY-EXTENSION revoke-propagates t+0s fresh list: allowed=true code=linked_identity_proof
ENTITY-EXTENSION revoke-propagates t+60s revoked at home, old list: allowed=true code=linked_identity_proof
ENTITY-EXTENSION revoke-propagates t+601s no new list: allowed=false code=linked_identity_status_list_stale
ENTITY-EXTENSION revoke-propagates t+601s new list: allowed=false code=linked_identity_not_on_status_list
```

Lenken ble trukket på vert 1 ved t+60 s. Uten ny liste sluttet den å virke på vert 2 ved t+601 s, altså
9 minutter og 1 sekund etter trekkingen, og aldri senere enn 10 minutter. Med en ny liste slutter den straks.

**Funn som endret formen på listen:** en trukket enhet er fortsatt en hel nøkkel på vert 2 til listen blir
gammel, og kan i de minuttene signere et bevis for enda en nøkkel som vert 1 aldri ser. En liste over trukne
lenker kunne aldri nevnt den. Listen er derfor en liste over **gyldige** bevis, og bare **eiernøkkelen** kan peke
ut hvem som signerer den. Prøvd i `testALinkTheHomeHostNeverSawIsNeverUsableOnTheNextHost`:

```
ENTITY-EXTENSION status-list link the home never saw: allowed=false code=linked_identity_not_on_status_list
```

Ved ankercellen (`EntityAnchorLinkStatusTests`, 2 tester): `identityLinks.designateStatusAuthority` godtas bare
fra eiernøkkelen, `identityLinks.statusList` gir en signert liste, tilbakekalling tar beviset av listen, og
`identityLinks.acceptStatus` tar imot listen på neste vert.

**Antakelser:** listen signeres av en egen statusnøkkel i vertens nøkkelhvelv, pekt ut av eiernøkkelen én gang.
Hvordan listen kommer fra vert til vert er ikke bygget; etter G1 bærer entitetens egen klient den.

**Testene fra WP2 er endret 2026-11-30**, etter Kjetils «Ja, endre testene»: tre i `EntityLinkAdmissionTests` og
én i `EntityAnchorLinkAdmissionTests` gir nå neste vert en fersk liste, og viser at lenken avvises med
`linked_identity_status_list_stale` før listen er kommet. En statusliste overlever ikke omstart; etter omstart
kjenner verten lenken, men bruker den først når en ny liste er levert.

## stale-status-denied

`EntityLinkStatusListTests.testWithoutAFreshListTheNextHostRefusesAndTheHomeHostDoesNot`.

```
ENTITY-EXTENSION stale-status-denied admitted key, list 11 min old: own=allowed=false code=linked_identity_status_list_stale agreement=allowed=false code=linked_identity_status_list_stale
ENTITY-EXTENSION stale-status-denied key linked on this host, same moment: own=allowed=true code=linked_identity_proof agreement=allowed=true code=linked_identity_agreement
```

Hver annen liste avvises med egen kode (`testEveryOtherListIsRefusedWithItsOwnCode`): ukjent eiernøkkel, annen
entitet, signert av feil nøkkel, endret etter signering, datert fram i tid, for gammel ved mottak, eldre enn den
verten har, og eldre utpeking enn den verten har.

## parity-fixtures

`fixtures/entity-link/v1/link-fixtures.v1.json` lages av Swift-testen `EntityLinkParityFixturesTests`: 13 rader om
å slippe inn en lenke og 9 rader om statuslisten, signert med de offentlige testnøklene fra `fixtures/interop/v1`.
Filen er kopiert uendret til PyCellProtocol (`tests/fixtures/entity-link/v1/`) og gocellprotocol
(`interop/testdata/entity-link/v1/`).

| Språk | Rader | Samme svar og kode som raden sier |
|---|---|---|
| Swift (`EntityLinkParityFixturesTests`) | 22 | 22 |
| Python (`tests/test_link_admission_fixtures.py`) | 22 | 22 |
| Go (`interop/link_admission_test.go`) | 22 | 22 |

**Rekkevidde, sagt rett ut:** radene prøver avgjørelsene som funksjoner. At cellene bruker dem, står under
`#any-scaffold` nedenfor.

## any-scaffold

Lenkede nøkler virker nå i alle celler i Python og Go, med de samme avgjørelsene som `GeneralCell` i Swift. Reglene
ligger i protokollbibliotekene (`link_registry.py`, `general_cell.py`, `cells/entity_anchor.py`; `link_registry.go`,
`general_cell.go`, `entity_anchor.go`). Python-scaffolden fikk ingen tilgangsregel: testen
`test_the_python_scaffold_gets_linked_keys_without_one_access_rule_of_its_own` bygger scaffoldens egen resolver og
viser at en lenket nøkkel leser eierens celle der.

| Hva som vises | Python (`tests/test_linked_keys.py`) | Go (`linked_keys_test.go`) |
|---|---|---|
| Hel lenket nøkkel leser det eieren eier. Avgrenset, fremmed, tilbakekalt og feil domene avvises | grønn | grønn |
| Avtale gitt til én nøkkel gjelder for alle hele nøkler, begge veier, og faller når lenken eller avtalen trekkes | grønn | grønn |
| Lenker skrives bare av de navngitte handlingene. Ingen godkjenner sin egen lenke | grønn | grønn |
| Verten sier selv hvem den er | grønn | grønn |
| En annen nøkkel under eierens UUID er en annen entitet | grønn | grønn |
| Neste vert slipper inn på lenkebeviset, bruker lenken i ti minutter, og tar ikke imot en eldre liste | grønn | grønn |
| En lenke tilbakekalt på verten kommer ikke tilbake ved å vise beviset på nytt | grønn | grønn |
| En tilbakekalt nøkkel kan ikke lage en lenke hjemmet aldri så | grønn | grønn |
| Bare de to inngangene er åpne, og én nøkkel kan ikke fylle verten med utfordringer | grønn | grønn |
| Fersk passkey kreves der verten krever det | grønn | ikke skrevet i Go |
| Scaffolden uten egen tilgangsregel | grønn | ikke skrevet i Go |

Hele Python-suiten: 363 bestått, 1 hoppet over. Hele Go-suiten: ok. Reglene er prøvd ved å ta dem bort én om gangen:
i Python falt minst én test for hver regel unntatt den siste kontrollen etter beviset (et kappløp testene ikke kan
framkalle). I Go falt en test for 8 av 10. De to som sto, dekker hverandre: nøkkelen sammenlignes både i registeret
og i cellen, og testene blir røde først når begge tas bort.

**Det som ikke er vist:** over broen har en nøkkel ikke noe hvelv i Python og Go, så «les eierens egen celle» krever
at nøkkelen kan signere lokalt. Det gjelder eieren også, og var slik fra før. Avtaleveien virker over broen.
I Python og Go nektes alle rå skriv under `identityLinks`. Swift tillater eieren én hel post på verter som ikke
krever fersk passkey.

## Sikkerhetsfunn 2026-11-30: anker under en annens UUID

**Funnet.** Registeret over lenker i Swift var ordnet etter eierens UUID alene. En UUID er et navn alle kan skrive
ned. Et anker laget for en annen nøkkel under samme UUID erstattet eierens lenker, og den andre nøkkelen og en
nøkkel lenket til den slapp inn som eier i eierens celler og i eierens anker. Eierens egen telefon mistet lenken.
Dette fantes på `main` før dette arbeidet. Prøvd i ankerriggen før rettelsen: begge slapp inn med
`linked_identity_proof`.

**Rettet.** Anker og celler arkiverer og spør nå under UUID og signeringsnøkkel sammen, i Swift, Python og Go.
`EntityAnchorOwnerKeyBindingTests` (4 tester, mot begge ankercellene) viser at et anker for en annen nøkkel ikke
åpner noe hos eieren, heller ikke når det kom først, og at en vert som har eiernøkkelen bare får den eierens lenker.
Samme scenario er egen test i Python og Go. Ingen eksisterende test er endret.

**Det som står igjen, og som trenger en avgjørelse:**

1. Celler der eieren er lagret uten nøkkel (bare UUID) slår fortsatt opp på UUID. En eksisterende test krever det
   (`IdentityLinkGenesisClassificationTests.testF2GenesisRemainsAvailableToResolverEvidence`).
2. CellScaffold spør `activeLinks(ownerUUID:)` seks steder (`EntityScaffoldEnrollmentCell`,
   `PersonEntityLinkEvidenceStore`). Der har koden eierens identitet for hånden. CellBase har nå
   `activeLinks(owner:)`. Byttet hører til koblingen i CellScaffold.
3. En navngitt celle som finnes én per identitet («EntityAnchor») slås opp per nøkkel som spør, i Swift og Python.
   En lenket nøkkel som spør etter navnet får sitt eget anker, ikke entitetens. Ruting til entitetens anker er
   ikke bygget og står ikke i spesifikasjonen.

Go: `entity.batchPersist` skrev tidligere også under `identityLinks`. Uten register ga det ingen tilgang. Nå avvises
det (`identity_links_not_entity_data`), som i Python.

## vocabulary

CellBase har nå én liste: `IdentityLinkScope.enforced` (`same_entity`). `tests/vocabulary.py` leser hva flatene og
klientene kan be om, og sammenligner. **Rød i dag, 11 ord utenfor listen:**

```
CellBase enforces: same_entity
OUTSIDE   CellBase client default: entity.same
OUTSIDE   Binding «Utvid entiteten»: agreement.sign, entity.read, entity.write, invite.issue
OUTSIDE   CellScaffold interop copy of the Binding cell: agreement.sign, entity.read, entity.write, invite.issue
OK        web /link approval: same_entity
OK        FlowPlacement home: same_entity
OUTSIDE   scaffold setup: same_entity_link
OUTSIDE   HavenAgentD client default: entity.same
scopes outside the list: 11
```

Oppdatert 2026-11-30 etter Kjetils «Ja, bytt og endre testen»: `IdentityLinkClient.defaultScopes` i CellBase er nå
listen selv, og `IdentityLinkClientTests` forventer `same_entity`. Skriptet viser nå 10 ord utenfor: Binding og
kopien i CellScaffold (WP10), `same_entity_link` i scaffold-oppsettet og `entity.same` i HavenAgentD sin egen klient.

## Kjøringer

| Kjøring | Tester | Feil |
|---|---|---|
| CellBase, filter `EntityLink\|EntityExtensionAgreement\|IdentityLink` | 52 | 0 |
| Ankertester (CellVapor-ankeret) | 30 | 0 |
| 2026-11-30, alt til og med WP4 og prøvesettet: CellBase, samme filter | 59 (1 hoppet over) | 0 |
| 2026-11-30: ankertester | 33 | 0 |
| 2026-11-30: hele Linux-riggen | 1515 | de samme 27 testtilfellene som på `main`, ingen nye |
| 2026-11-30, etter eiernøkkel-rettelsen: ankertester | 37 | 0 |
| 2026-11-30, etter eiernøkkel-rettelsen: hele Linux-riggen | 1515 | de samme 27 testtilfellene som på `main`, ingen nye |
| 2026-11-30: PyCellProtocol, hele suiten | 363 (1 hoppet over) | 0 |
| 2026-11-30: gocellprotocol, `go test ./...` | alle pakker | 0 |
