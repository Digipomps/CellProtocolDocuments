# PLAN — Signert medlemsbevis i en gruppeentitet

G1 godkjent 2026-11-25 · G1-GUI godkjent 2026-11-30 · G2 godkjent 2026-11-30 (test-IdP: A, egen test-OIDC)

Én arbeidspakke per bladformål i FORMAALSSPEC §1, i rekkefølgen de avhenger av hverandre. Swift (CellBase,
CellScaffold, Binding) bygges først i hver pakke. Python og Go porteres fra Swift-genererte fixtures i
`CellProtocol/fixtures/interop/v1`, slik organisasjonsarbeidet (CP #91, Py #3, Go #37) gjorde.

Utførere: **Claude** (skyen: CellBase/ScaffoldKit i Docker `swift:6.1-noble`, Python, Go),
**Mac** (Claude via Remote Control i en /tmp-klon: full `swift test`, Binding/CellApple),
**Kjetil** (merge, tag, HAVEN-Deploy). Claude merger, tagger og deployer ingenting. Staging går via
HAVEN-Deploy-toget med en FORESPOERSEL, og ingenting legges i køen før det er bygd grønt på Mac.

Kodestand planen er skrevet mot (30.11.2026): CellProtocol `80f87ce`, CellScaffold `3e49e7a`,
PyCellProtocol `1ec9082`, GoCellProtocol `c0274c2`.

## Arbeidspakker

| WP | purposeRef (`…medlemsbevis-gruppe.*`) | Repo | Hva | Test(er) som skal bli grønne | Utfører |
|---|---|---|---|---|---|
| WP0 | — (baseline) | alle | Ekte kjøring før endring på ren eksport av main: org-testene i CellProtocol (53 i Linux-riggen 23.11, tall føres som «forventet ≈ N»), Py/Go-interop, CellScaffold eID-testene (`EIDAuthenticationProviderTests`, `EIDRoutesTests`) og `LiveInteraction*`-testene | TESTRESULT.md#baseline | Claude + Mac |
| WP1 | credential | CellProtocol | Rollen `member` og feltet `admittedVia` (`moderator` \| `national-id:NO`) i `OrganizationRoleCredential` (`OrganizationRoles.swift`); `admittedVia` ligger i `credentialSubject` og dekkes av beviset. Ingen pseudonym i beviset. Fixtures `org.membership.valid`, `org.membership.tampered` | test.cred.roundtrip (Swift), test.cred.tampered (Swift), test.priv.no-pseudonym-in-credential | Claude |
| WP2 | moderator-admits | CellProtocol | `OrganizationRole.moderator`; handlingsklassene `membership.admit` og `membership.revoke` (`OwnershipAgreement.swift`), adskilt fra `role.issue`. Moderator-regelen dekker bare `membership.*`. Evaluatoren nekter godkjenning der godkjenner = subjekt. Malene i `OwnershipAgreement` får en moderatorregel; startpolicy: Kjetil eier og moderator | test.mod.admit, test.mod.scope-negative, test.mod.self-negative | Claude |
| WP3 | national-id-admits.one-per-number, revoke-and-leave | CellProtocol | `GroupNationalIDPseudonym`: HMAC-SHA256 over versjonert `["group-nid-v1", groupAnchorID, "NO", nummer]` med gruppas pseudonymnøkkel (egen nøkkel, ikke hvelvets signeringsnøkkel). `GroupMembershipRegister`: pseudonym → medlemskaps-ID (stabil ved flytting) + bevis-ID + samtykketid; `admit`, `move` (trekker gammelt bevis), `leave` (sletter pseudonymet). Ren logikk, ingen lagring av nummer | test.nid.duplicate, test.nid.unlinkable, test.revoke.free-pseudonym | Claude |
| WP4 | agreement-gates | CellProtocol | `ProvedClaimCondition` mot `member` fra gruppa, valgfritt krav `admittedVia = national-id:NO`. Felles fixture `org.membership.access-matrix.json`: gyldig, endret, trukket, status ukjent, feil utsteder, moderator-bevis der eID kreves | test.access.matrix (Swift-kolonnen) | Claude |
| WP5 | credential … agreement-gates (port) | PyCellProtocol | Port av WP1–WP4: verifisering av medlemsbevis, `admittedVia`, pseudonym-fixture (samme nøkkel og nummer gir samme pseudonym), tilgangsmatrisen. Bare fra fixtures | test.cred.*, test.access.matrix (Py) | Claude |
| WP6 | samme (port) | GoCellProtocol | Som WP5 for Go | samme tester, Go-kolonnen | Claude |
| WP7 | national-id-admits, eid-source, privacy | CellScaffold (ScaffoldKit) | I `EIDAuthenticationProvider.swift:149–154`: når kallet gjelder en gruppe, regnes gruppepseudonymet i samme kall som dagens saltede pseudonym; subjektet forlater aldri kallet. Samtykket (`EIDConsentTickets`) sier hva som lagres, og må være gitt før noe lagres. Test-IdP godtas bare når konfigurasjonen er merket staging | test.nid.admit, test.nid.same-call, test.nid.no-plaintext, test.nid.untrusted-issuer, test.nid.test-issuer-staging-only, test.priv.consent-first | Claude |
| WP8 | moderator-admits, national-id-admits, revoke-and-leave | CellScaffold | `GroupMembershipCell` eid av gruppas identitet: søk/trekk søknad, moderatorkø, godta via hvelvet, eID-opptak, flytting med melding til moderator, utmelding som sletter pseudonymet, statusliste ved hver endring. Pseudonymnøkkelen lagres i scaffoldens nøkkellager, ikke i databasen. Ny suite i `ci/test-filter.txt`; svarer på de tre provisjoneringsspørsmålene (`lesson.new-cell-must-declare-its-provisioning-mode`) | test.mod.admit (scaffold), test.revoke.status, test.cell.auth-negative | Claude |
| WP9 | surfaces (web) | CellScaffold | «Medlemsbevis» og moderatorkøen etter `skeleton/medlemsbevis.v1.json` og `moderator.v1.json`; keypaths `membership.*`, `moderation.*` mot WP8. Moderatorens godkjenning med passkey gir samme bundle-format som gruppeflaten | test.skeleton.no-unreachable-elements, test.skeleton.purpose-actions-reachable, test.gui.load-time | Claude |
| WP10 | surfaces (Binding) | Binding | Samme skjeletter i Binding; moderator godkjenner med Face ID via `Identity.sign(data:)` | test.gui.parity (Binding) | Claude lager patch/PR; Mac bygger og tester |
| WP11 | one-vote-example | CellScaffold | `LiveInteractionCell`: en avstemming kan kreve medlemsbevis; stemmen nøkles på medlemskaps-ID-en (stabil ved flytting) i stedet for `requesterKey` (`LiveInteractionCell.swift:1711`) når kravet er satt. Eksisterende avstemminger uendret | test.vote.one-per-credential, LiveInteraction-regresjon | Claude |
| WP12 | limits-stated | CellProtocolDocuments | Nytt avsnitt HF-09-07 [med forbehold] i kapittel 09 + `claims.json`; studentark `Manuals/Student_Medlemsbevis_unik_representasjon.md`. De påstandene som i §0 er «recalled» (D-nummer, endret juridisk kjønn, ny nummerstruktur, personopplysningsloven § 12) sjekkes mot Skatteetaten, Lovdata og Digdir før de skrives | test.docs.claims, test.docs.no-overclaim | Claude; Kjetil godkjenner teksten |
| WP13 | — (release) | CellProtocol, CellScaffold, Binding | Full `swift test` på Mac; CellProtocol-tag etter at Binding er bygd mot kandidaten; pins i CellScaffold og Binding; FORESPOERSEL til HAVEN-Deploy | test.build, test.regression | Mac, Kjetil (merge/tag), Claude (forespørsel) |
| WP14 | root | staging | Med test-IdP og syntetiske numre: testkonto A godtas med eID, testkonto B med samme nummer får «allerede medlem» og kan flytte, testkonto C godtas av moderator, avstemming gir én stemme per medlemskap; web og Binding side om side med de godkjente bildene | test.gui.parity, alle §5-tester på staging | Kjetil + Claude |

## Avhengigheter som ikke er denne planens arbeid

| Avhengighet | Tilstand 30.11 | Hva den sperrer |
|---|---|---|
| Hvelv-restore (`claude/organization-vault-restore`, CellProtocol `8774d31`) | branch, ingen PR | WP8 på staging (moderator-godkjenning overlever ikke omstart uten den) |
| Gruppa på scaffolden (WP11–13 i informasjonssystemer-PDD, CellScaffold `claude/informasjonssystemer-gruppeentitet` `9fc98442`) | branch, ingen PR | WP8–WP11 |
| Test-IdP på staging | finnes ikke; testene bruker en falsk IdP i prosessen | WP14 (se spørsmålet under) |
| Rettslig grunnlag og DPIA for fødselsnummer | finnes ikke | all bruk med ekte eID; ikke denne planen |

WP1–WP7 og WP12 kan gjøres nå. WP8–WP11 venter på de to første radene.

## Ett valg til G2: test-IdP på staging

- **A (forslag): en egen test-OIDC-tjeneste på staging** (f.eks. en mock-OAuth2-server) som bare utsteder syntetiske numre, og som bare staging-konfigurasjonen stoler på. Raskest, og helt under vår kontroll.
- **B: ID-portens testmiljø.** Ekte protokoll og testbrukere, men krever registrering hos Digdir og en organisasjon som kunde.

## Pakkeartefakter

- `contract/membership-cell.v1.json`: keypaths og handlinger for `GroupMembershipCell` (pkg.std.cell-contract).
- `dataflow.md`: kantene mellom eID, register, hvelv, statusliste og Agreement-vilkåret (pkg.std.cell-combination).

## Risiko og rekkefølge

- Pseudonymnøkkelen er det eneste som skiller pseudonymet fra et nummer som kan prøves ut. Taper vi den, må alle eID-medlemmer bevise på nytt; det skal aldri falle tilbake til klartekst eller vanlig hash.
- Flytting (q2) er en vei til å ta over et medlemskap for den som har tilgang til noens eID. Det gamle beviset trekkes, og moderator får melding; mer enn det gjør vi ikke i v1.
- Swift rapporteres først i alle resultater. Py/Go er porter.
