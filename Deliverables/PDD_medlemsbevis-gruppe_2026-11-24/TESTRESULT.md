# TESTRESULT: medlemsbevis i gruppe

Forventning mot faktisk for WP0–WP7 og WP12. Kjørt på Linux i skyen (Docker `swift:6.1-noble` og `swift:6.4-noble`, Python 3, Go), 30.11.2026. **Full `swift test` på Kjetils Mac er ikke kjørt ennå** (WP13); den skal kjøres før noen PR.

## #baseline (WP0)

| Repo | Commit | Resultat |
|---|---|---|
| CellProtocol (org-testene i rigg) | main `1d07a40` | 55 tester, 1 hoppet over, 0 feil |
| PyCellProtocol | main `32a4d2c` | 327 bestått, 1 hoppet over |
| GoCellProtocol | `c0274c2` | `go test ./...` ok |

## #swift (WP1–WP4), CellProtocol `claude/medlemsbevis-gruppe` `acdc6a0`

Rigg: `/home/user/mbrig/rig` (org-testene, `GroupMembershipTests`, `InteropFixturesV1*`) mot klonen.

| Swift | Resultat |
|---|---|
| 6.1 | 66 tester, 1 hoppet over (fixture-skriveren), 0 feil |
| 6.4 (`--scratch-path .build64`) | 66 tester, 1 hoppet over, 0 feil |

Testene i `GroupMembershipTests` og hvilke §5-tester de dekker: policy med moderator (test.mod.admit), moderator kan ikke gi rollen researcher (test.mod.scope-negative), medlem kan ikke godkjenne seg selv (test.mod.self-negative), endret `admittedVia` gir ugyldig signatur (test.cred.tampered), tilbaketrekking og gjenoppretting av hvelvet (test.revoke.status), ingen pseudonym i beviset (test.priv.no-pseudonym-in-credential), to grupper får ulike pseudonymer (test.nid.unlinkable), felles vektorer, registeret (én per nummer, flytting beholder medlemskaps-id, utmelding sletter pseudonymet), tilgangsmatrisen (test.access.matrix, 8 scenarier).

Eksisterende fixture-bytes er uendret; nye filer er `org.policy.moderated`, `org.membership.{moderator,national-id,tampered}`, `org.bundle.{membership-admit,role-issue}.moderator`, `org.status.membership-revoked`, `org.membership.access-matrix.json`, `org.membership.pseudonym-vectors.json`, og `carol` (moderator) er lagt til i `manifest.json` under parties.

## #parity (WP5–WP6)

| Repo | Gren | Resultat |
|---|---|---|
| PyCellProtocol | `claude/medlemsbevis-gruppe` `b5bfb4e` | 361 bestått, 1 hoppet over. Python bygger `org.policy.moderated` og begge medlemsbevisene byte-likt med Swift (Ed25519 er deterministisk), samme sammendragstekst, samme verdikt for bundlene, alle 8 matrisescenarier, alle pseudonymvektorer og feilkodene `malformedNumber`/`keyTooShort` |
| GoCellProtocol | `claude/medlemsbevis-gruppe` | `go test ./...` ok; de samme sju kontrollene som Python |

Pseudonymvektorene ble regnet ut i Python uavhengig av Swift før Swift-testen ble skrevet, og stemmer.

## #nid (WP7), CellScaffold `claude/medlemsbevis-gruppe-eid`

Rigg: `/home/user/mbrig/eid` (de to eID-filene fra ScaffoldKit + `EIDGroupPseudonymTests`) mot CellProtocol-klonen, fordi App-målet ikke bygger i skyen (private DiMy-pakker). De eksisterende `EIDAuthenticationProviderTests` og `EIDRoutesTests` er ikke kjørt her; de må kjøres på Macen.

| Swift | Resultat |
|---|---|
| 6.1 | 7 tester, 0 feil |
| 6.4 | 7 tester, 0 feil |

Dekker test.nid.admit og test.nid.same-call (gruppepseudonymet regnes i `complete` og er lik `GroupNationalIDPseudonym`), test.nid.no-plaintext (lagret bevis har verken nummer eller nøkkel), test.nid.untrusted-issuer, test.nid.test-issuer-staging-only (profilen `test` lastes bare med `VAPOR_ENV`/`HAVEN_DEPLOYMENT_ENVIRONMENT` = staging), test.priv.consent-first (ingen start uten samtykke; et forsøk startet for vanlig lenke eller en annen gruppe kan ikke fullføres som denne gruppas).

Avhengighet: CellScaffold må flytte CellProtocol-pinnen til en commit med `GroupNationalIDPseudonym` før grenen kan bygges i CI.

## #docs (WP12), CellProtocolDocuments `claude/medlemsbevis-kap09`

HF-09-07 [med forbehold] i kapittel 09 og i `claims.json` (status `proposed`), studentark `Manuals/Student_Medlemsbevis_unik_representasjon.md`. Fakta sjekket 30.11: Skatteetaten (nye numre fra 1.1.2032, fortsatt 11 siffer, eksisterende beholdes; d-nummer), Stortingets lovvedtak 54 (2017–2018) for personopplysningsloven § 12 (Lovdata kunne ikke leses maskinelt), Store norske leksikon for at fødselsnummeret endres ved endret juridisk kjønn (sekundærkilde; Skatteetatens side om endring av kjønn sier det ikke). Kodeeksempelet i studentarket er kjørt mot vektorene: stemmer.

## Ikke kjørt ennå

- Full `swift test` for CellProtocol og CellScaffold på Macen (WP13).
- WP8–WP11 og WP14 (venter på gruppa på scaffolden).
