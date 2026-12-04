# PLAN: purposeRef lest og påkrevd (G2 godkjent 4. desember 2026)

Alt bygges og testes på Kjetils Mac (byggedisken), aldri med GitHub Actions. Hver endring nevner sin purposeRef i commit-meldingen. Én gren per repo; PR/landing først når Kjetil har sagt ja til landingsmåten.

| WP | Formål | Repo | Hva | Test | Utfører | Avhenger av |
|---|---|---|---|---|---|---|
| WP0 | F0, A6, A7 | CellProtocol | `PurposeRefFormat` i CellBase (mønster, reserverte første ledd, maks lengde) med skrivemåtens fixtures som test. `CellConfigurationDiscovery.purposeRefs` og skjelettets `modifiers.purposeRef` avviser feil form. `EntityAtlasCellDescriptors` og `ExploreManifest` får `purpose://`. | T0 (Swift), T6, T7 | Claude på Macen | skrivemåten |
| WP1 | B7 | CellProtocolDocuments | `purpose_dev.py new --parent --scope` påkrevd; `validate_taskdir` sjekker §1-roten med `purpose_notation.validate_node()`. Lookup skriver Book 23-forslag til forelder (i dag tom). | T0 (Python), T14 | Codex (Astra) | `purpose_notation.py` |
| WP2 | B1 | HAVEN-Deploy | `task.schema.json`: `purposeRef` påkrevd, `purpose` → `purposeText`. `hd new --purpose-ref` eller `--pdd`. Gamle poster: ref der PDD kan leses (31), resten på listen «uten formål». | T8 | Codex (Astra) | WP1 |
| WP3 | A1, A2, A3, A5, B6 | CellScaffold | `PurposeRegistry` som leser Book 23 fra disk og bruker `PurposeRefFormat`. Katalog, Co-Pilot-lager, ruter, Butler, WorkItem. Pin-løft av CellProtocol. Ruter-testene får `purpose://`. | T1, T2, T3, T5, T13 + full suite | Claude på Macen | WP0 landet |
| WP4 | A4 | Binding | Deskriptoren får `purposeRefs`; ref-treff over ordtreff; pin-løft i pbxproj og Package.resolved. | T4 + BindingTests | Claude på Macen | WP0, WP3 |
| WP5 | B2, B3, B4, B5 | HavenAgentD | `agent-job-v1`: `purposeRef` påkrevd i alle innganger; inntakene arver; prompt-kø og planlagte jobber får `purposeRef`; registeret fra disk, ellers avvisning med sti. | T9–T12 + full suite | Codex (Astra) | WP0 |
| WP6 | alle | alle | Full regresjon, dekningstall, TESTRESULT.md og ACCEPT.md bygd fra bevisfilene, kontrollert av en uavhengig tråd | alle | Claude | WP0–WP5 |

Rekkefølge: WP0 og WP1 parallelt, så WP2, WP3 og WP5, så WP4, så WP6.
