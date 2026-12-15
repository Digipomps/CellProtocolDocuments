# TESTRESULT — gruppeeid celle (tillegget for giverkrets)

Bare det som faktisk er kjørt står her. Ingen av `test.group.*`-testene finnes ennå.

<a id="baseline"></a>
## baseline (AP0) — før-tall

**Kilde:** GitHub Actions, arbeidsflyten «CellProtocol macOS regression» (`.github/workflows/security-regression-macos.yml`, `runs-on: macos-26`),
kjøring 45608176683 på CellProtocol `origin/main` `80f87ce`, 25.11.2026. Kommando i arbeidsflyten: `swift test --disable-automatic-resolution --jobs 4`.
Jeg har ikke kjørt noe selv; jeg har lest loggen (`gh run view 45608176683 --log`). Det er GitHubs macOS-maskin, ikke Kjetils Mac.

```
2026-11-25T12:06:36.0554740Z Test Suite 'All tests' passed at 2026-11-25 12:06:35.616.
2026-11-25T12:06:36.0555240Z 	 Executed 2103 tests, with 6 tests skipped and 0 failures (0 unexpected) in 258.375 (258.866) seconds
```

Samme logg har senere `Executed …`-linjer (opptil 249 tester); de hører til senere steg i arbeidsflyten, ikke til hele mengden.
Tallet over er linjen rett etter `Test Suite 'All tests' passed`. Utdrag: `evidence/ci-macos-80f87ce-20261125/total.txt`.

Før første kodeendring fra denne oppgaven tas tallet på nytt, på revisjonen jeg da går ut fra — `origin/main` flytter seg daglig.

<a id="dependencies"></a>
## dependencies (AP1) — det planen hviler på

AP1 i planen sa «én test per påstand». Testene fantes allerede på `origin/main`, så ingen ny kode er skrevet. Resultatene er fra samme kjøring som over
(46 tester i `ExternalAgreementAdmissionTests` og `CellRuntimeReadinessContractTests`, 0 feil). Linjene: `evidence/ci-macos-80f87ce-20261125/admission-og-readiness-testlinjer.txt`.

| Påstand | Test (CellBaseTests) | Linje i loggen | Hva jeg leste i testen |
|---|---|---|---|
| En celle tar imot en avtale signert utenfor verten når eierens nøkkel ikke finnes på verten (A4) | `testExternalOwnerSignatureAdmitsSubjectWithoutOwnerKeyInHostAndRejectsWrite` | `Test Case '-[CellBaseTests.ExternalAgreementAdmissionTests testExternalOwnerSignatureAdmitsSubjectWithoutOwnerKeyInHostAndRejectsWrite]' passed (0.008 seconds).` | Tre hvelv (eier, vert, giver). Testen påstår først at verten ikke har eieren og ikke kan signere som den, tar så imot avtalen, leser med giveren, og får skriving avvist. |
| Lokalt opptak uten eierens nøkkel avvises | `testRejectsHostAddAgreementWithoutOwnerPrivateKey` | `Test Case '-[CellBaseTests.ExternalAgreementAdmissionTests testRejectsHostAddAgreementWithoutOwnerPrivateKey]' passed (0.002 seconds).` | `addAgreement` med eieren uten hvelv gir `.rejected` og ingen avtale lagret. Dette er eier-godkjent opptak; opptak på vilkår (`automaticWhenConditionsMet`) er ikke prøvd av noen test jeg fant. |
| Tilbaketrekking signert utenfor verten virker, kan ikke spilles av på nytt, og overlever lagring | `testRevocationRejectsReplayAndSurvivesSnapshot` | `Test Case '-[CellBaseTests.ExternalAgreementAdmissionTests testRevocationRejectsReplayAndSurvivesSnapshot]' passed (0.007 seconds).` | Tilbaketrekkingen er signert med eierens nøkkel (`ContractRevocation.signed(contract:owner:at:)`) — den signaturen må hvelvet kunne lage. |
| En avtale kan fornyes før den løper ut | `testRenewalWithLaterExpiryReplacesPreviousSubjectContract` | `Test Case '-[CellBaseTests.ExternalAgreementAdmissionTests testRenewalWithLaterExpiryReplacesPreviousSubjectContract]' passed (0.010 seconds).` | Ny avtale erstatter den gamle; den gamle avvises etterpå. |
| Cellen setter opp bindingene sine uten eierens nøkkel | `testRuntimeBindingPrivilegeInstallsUnsignedFreshOwnerHandlersOnlyInsideTokenScope` | `Test Case '-[CellBaseTests.CellRuntimeReadinessContractTests testRuntimeBindingPrivilegeInstallsUnsignedFreshOwnerHandlersOnlyInsideTokenScope]' passed (0.001 seconds).` | Bare navnet og resultatet er lest av meg, ikke testkroppen. |
| En dekodet celle er klar med en gang | `testCellBaseDecodedCellsAreImmediatelyAndConcurrentlyReady` | `Test Case '-[CellBaseTests.CellRuntimeReadinessContractTests testCellBaseDecodedCellsAreImmediatelyAndConcurrentlyReady]' passed (0.099 seconds).` | Bare navnet og resultatet er lest av meg, ikke testkroppen. |
| Eieren i kjøretiden står som «venter» til riktig nøkkel er bundet | `testVerifiedRuntimeOwnerRemainsPendingUntilMatchingRequesterIsBound` | `Test Case '-[CellBaseTests.CellRuntimeReadinessContractTests testVerifiedRuntimeOwnerRemainsPendingUntilMatchingRequesterIsBound]' passed (0.002 seconds).` | Bare navnet og resultatet er lest av meg. Betyr trolig at en gruppeeid celle står med eier «venter» til hvelvet binder seg — må leses før AP4. |

**Ikke målt:** opptak på vilkår i en celle der eierens nøkkel ikke er på verten (planen antok `wrongVault`; nærmeste test er rad 2). Flow til en giver over bridge.
Alt som gjelder hvelvet, regelmalen og gruppen som eier — det venter på kode som ikke finnes.

<a id="contract"></a>
## contract — regelmalen som data

`python3 contract/validate_contract.py` → `26 tilfeller, 0 feil` (26.11.2026, på Macen). Sjekken etterligner regelmotoren i liten skala; den sier at malen stemmer med
spesifikasjonen, ikke noe om Swift-koden. `contract/mutasjonsprove-20261119.json`: rød på alle ti feilene som ble lagt inn i malen.
