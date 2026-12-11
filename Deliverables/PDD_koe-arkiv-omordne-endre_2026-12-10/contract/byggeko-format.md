# Kontrakt: byggekøens format for plass, arkiv og logg (v1, 11.12.2026)

PDD `PDD_koe-arkiv-omordne-endre_2026-12-10`, WP1–WP2 (ks.kontrakt, ks.plass, ks.arkiv, ks.logg). HD-0663.
Gjelder `_losen-queue` på Kjetils Mac. Andre køer (hd, `.agent-spool`, AgentJobs, WorkItem) får adaptere mot samme
operasjoner i WP5–WP6.

Verktøyet er `_losen-queue/verktoy/ko.py`. Runneren (`_losen-queue/runner.sh`) leser bare det som står i
«Rekkefølge» under. Alt annet i denne kontrakten skrives og leses av `ko.py`.

## Operasjoner

| Operasjon | Hva den gjør | Kan ikke |
|---|---|---|
| `list` | Viser alle ventende jobber i felles rekkefølge (plass, nøkkel, kilde for nøkkelen), holdte jobber, kjørende jobber og arkivet | — |
| `arkiver <id> --grunn` | Flytter jobbfilene til `arkiv/<bane>/<id>/` med `ARKIV.json`. Jobben startes aldri derfra | Arkivere en kjørende jobb (stopp først). Arkivere uten grunn |
| `gjenopprett <id>` | Flytter filene tilbake til innboksen med samme navn og samme rang | Gjenopprette når en jobb med samme id finnes i en innboks eller i `running/` |
| `flytt <id> --opp/--ned/--til N/--forst/--sist` | Gir jobben ny rang, slik at den står på plass N i felles rekkefølge | Flytte en kjørende eller holdt jobb. En som ikke er kø-eier kan bare flytte sin egen jobb nedover |
| `endre <id> --felt verdi …` | Endrer feltene i `.job`, oppdraget (`.prompt.md`) og meta. Rang og ankomst endres ikke | Endre en kjørende jobb. Endre rang (det er `flytt`) |
| `stopp <id> --grunn` | Avslutter prosessene til en kjørende jobb. Runneren legger den tilbake som `<id>.job.hold.STOPPET` | Stoppe en jobb som ikke kjører |

Alle operasjoner som endrer noe, krever `--som <avsender>` og skriver én linje i `logs/queue-events.log`.
`migrer-hold.py` (WP3) er en egen engangsoperasjon som bruker `arkiver`.

## Sidecar `<id>.meta.json`

Ligger ved siden av `<id>.job` (eller `<id>.job.hold…`) i innboksen. Runneren flytter den med jobben til `running/` og
`done/`, og tilbake ved hold.

```json
{
  "schema": "haven.losen-queue.meta.v1",
  "id": "eksempel-r1",
  "rang": 1765472400000,
  "ankomst": "2026-12-11T17:00:00Z",
  "ankomstMs": 1765472400000,
  "eier": "claude",
  "tittel": "Bygg og fokuserte tester for …",
  "purposeRef": "purpose://candidate.koe-styring",
  "venterPaaKjetil": false
}
```

- **`rang`** er et heltall i samme skala som ankomsttiden i millisekunder siden epoken. Lavere rang starter først.
  En ny jobb får `rang = ankomstMs`, slik at standarden fortsatt er FIFO. Mellom to jobber som kom med ett sekunds
  mellomrom, er det 1000 ledige plasser. `flytt` setter rangen midt mellom naboene. Er det ikke plass, nummereres
  de ventende jobbene på nytt med 1000 i mellomrom fra den første rangen, i samme rekkefølge. Det logges.
- **`ankomst` / `ankomstMs`** settes én gang, første gang jobben observeres, til jobbfilas mtime. De endres aldri.
- **`eier`** er avsenderen som la inn jobben (`--som`), eller `ukjent` for jobber fra før sidecaren fantes.
- Meta skrives atomisk (midlertidig fil og `rename`) med to mellomroms innrykk og én nøkkel per linje. Runneren leser
  `"rang": <tall>` og `"ankomstMs": <tall>` med `sed`. Andre skrivere må beholde dette formatet.

## Rekkefølge (det runneren leser)

For hver `<id>.job` i en innboks er nøkkelen den første av disse som finnes:

1. linjenummeret for `<id>` i fila `FORAN` (1, 2, 3 …). Alt i `FORAN` går foran alt annet;
2. `rang` i `<id>.meta.json`;
3. `ankomstMs` i `<id>.meta.json`;
4. jobbfilas mtime × 1000 (oppførselen før 11.12).

Lavest nøkkel starter først, både i banen og mellom baner (`plass_ledig`). Uten sidecar er oppførselen lik som før.
Med sidecar flytter `touch` eller redigering av `.job` ikke jobben.

## Arkiv `arkiv/<bane>/<id>/`

`<bane>` er `a` for `inbox/`, ellers navnet etter `inbox-`. Mappa har jobbfilene med sine opprinnelige navn
(`.job` eller `.job.hold…`, `.prompt.md`, `.meta.json`) og `ARKIV.json`:

```json
{
  "schema": "haven.losen-queue.archive.v1",
  "id": "eksempel-r1",
  "bane": "astra",
  "grunn": "erstattet av r2",
  "av": "deploy",
  "naar": "2026-12-11T17:05:00Z",
  "gammelRang": 1765472400000,
  "filer": ["eksempel-r1.job", "eksempel-r1.prompt.md", "eksempel-r1.meta.json"],
  "varsel": "2027-01-07T17:05:00Z",
  "slettesEtter": "2027-01-10T17:05:00Z"
}
```

`grunn` er påkrevd. `varsel` er 27 dager og `slettesEtter` 30 dager etter `naar`. Runneren leser bare `inbox*/`, så
ingenting under `arkiv/` kan starte.

### Feiing (TTL, WP4)

`ko.py feie --som runner --hoyst-hver 3600` kalles av runneren ved hver start (hvert minutt), men gjør noe høyst én gang
i timen (`logs/.ko-feiet` holder tidspunktet). For hver arkivert jobb:

- `naa >= varsel` og ikke varslet: skriv `varsel/arkiv-<bane>--<id>.json` (skjema `haven.losen-queue.notice.v1`:
  `id` = `arkiv-slettes:<bane>/<id>`, `type`, `jobb`, `bane`, `tittel`, `grunn`, `arkivertAv`, `arkivertNaar`,
  `slettesEtter`, `opprettet`, `gjenopprett` (kommandoen)). `ARKIV.json` får `varslet`. Logglinje `varslet`.
- `naa >= slettesEtter`: slett `arkiv/<bane>/<id>/` og varselet. Logglinje `slettet` med gammel grunn.
- `gjenopprett` fjerner varselet.

Agentens «Trenger deg» leser `varsel/` (kilde `job`, se QueueControl i HavenAgentD). Bare runneren og kø-eiere kan feie.
`--torr` viser hva som ville skjedd. `KO_NAA` setter klokka i tester.

## Logg `logs/queue-events.log`

Én JSON-linje per handling:

```json
{"naar":"2026-12-11T17:05:00Z","hvem":"deploy","handling":"arkiver","jobb":"eksempel-r1","bane":"astra","foer":{"plass":3,"rang":1765472400000},"etter":{"arkiv":"arkiv/astra/eksempel-r1"},"grunn":"erstattet av r2"}
```

`handling` er en av `arkiver`, `gjenopprett`, `flytt`, `endre`, `stopp`, `meta-opprettet` eller `omnummerert`.
For `endre` har `foer` og `etter` bare de feltene som er endret.

## Tilgang

`KO-EIERE` i køroten lister kø-eierne, én per linje. Uten fila er det `deploy` og `kjetil`. Kø-eiere kan alt. Andre
avsendere kan endre og arkivere egne ventende jobber (`eier` i meta lik `--som`), flytte egne jobber nedover og stoppe
egne kjørende jobber. De kan aldri flytte en jobb oppover. Avsenderen er et oppgitt navn, ikke en signatur. Det er
samme tillitsnivå som filtilgangen køen har i dag. En signert avsender hører til QueueControl-cellen (WP7).

## Samtidighet

`ko.py` tar sin egen lås `.ko.lock.d` (mkdir, foreldet etter 120 s). Runneren holder `.lock.d` så lenge den lever, så
den låsen kan ikke deles. Mot runneren brukes atomiske `rename`: før en endring døpes `<id>.job` om til
`<id>.job.ko-endres` (runneren ser bare `*.job`). Feiler omdøpingen, har runneren tatt jobben, og operasjonen avvises
med «kjører». Mtime på `.job` settes tilbake etter en endring, slik at plassen holder også uten sidecar.

## Samsvarsfixtures

`fixtures/` har tre køer som starttilstand og forventet `list --json` etter hver operasjon. Hver adapter (WP5–WP6)
kjøres mot de samme fixturene: `fixtures/README.md`.
