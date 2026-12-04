# WP1 — parentRef, scope og lookup

HD-0539 · purposeRef `purpose://purpose-refs.read-and-required` · Codex.
Gren `codex/purposeref-wp1`, grunnlag `aa369219b578e595433d0205922aa46da969d5f8`.
Kontrollert 2026-12-04T21:36:48.710700+00:00 med Python 3.13.5.

Arbeidsgrunnlag: Kjetils WP1-prompt; G1 og G2 oppgitt godkjent der.
`origin/claude/purposeref-paakrevd` finnes ikke lokalt (`git show`: invalid object name).
Ingen nett, Swift-bygg, GitHub Actions, commit eller push. Notasjonsfilene,
registeret og eksisterende tester er uendret. Kjetil avgjør formålsakseptansen.

## (a) Hva verifikatorene viste per mål

| Mål | Måling | Resultat og avgrensning |
|---|---|---|
| 1 — `new` krever forelder og scope og skriver §1 | 17 nye unittest-metoder | Alle grønne. Påkrevde argumenter, alle 6 kanoniske scope-verdier, alle 10 legacy-koder, avvisning av metadata/ukjent scope, scopeName-regler, parent-normalisering, alias/retirement, NotationError-koder, validate_node og bredere scope dekkes. Filer opprettes først etter godkjent nodekontroll. Roundtrip fra ny fil til validate_taskdir er grønn. |
| 2 — enkeltvalidering av §1-roten | 10 nye unittest-metoder | Alle grønne. Manglende/ukjent forelder, manglende/ugyldig scope, ugyldig scopeName og bredere scope avvises. Likere/smalere scope tillates. Gammel mappe og manglende spec feiler; senere avsnitt/barn kan ikke erstatte rotfeltene. Global validate skanner ikke mapper. Breddesjekken er bevist med eksplisitte scope-testdata, ikke med dagens register uten scope. |
| 3 — relevante lærdommer og foreldrekandidater | 5 nye unittest-metoder og samme lookup mot HEAD/arbeidskopi | Alle grønne. Med oppdragets eksakte kommaseparerte filter: før 63 lærdommer / 0 foreldre; etter 31 lærdommer / 11 foreldreforslag. Listen er leksikalske forslag, ikke vurdert egnethet. |
| 4 — testutdrag og diff | Denne filen, rålogger og SHA-256-manifest | Rød-først-utdrag for alle 32 nye tester under; sammendrag før/etter; full kode-/test-/README-diff under. `git diff --check`: exit 0. |

TESTRESULT, siste kjøring av de nye testene:

```text
Ran 32 tests in 0.647s
OK
```

Testene bruker `TemporaryDirectory` inne i arbeidskatalogen, omdirigerer
`DELIVERABLES` og rydder via unittest-cleanup også ved feil. Ingen `wp1-*`
testmapper står igjen. Python-cache fra kjøringene er flyttet til
`_to_delete/purposeref-wp1-r1/Tools/PurposePackages/__pycache__/` og
`_to_delete/purposeref-wp1-r1/Tools/PurposePackages/tests/__pycache__/`.
Mappene er ignorerte testrester; de skal ikke inngå i commit.

## (b) Rød først — utdrag per ny test

Kommando, kjørt før implementasjonsendring:

```sh
python3 -m unittest discover -s Tools/PurposePackages/tests -p test_purpose_dev_parent_scope.py -v
```

Alle 32 testmetoder feilet mot dagens kode; scope-løkkene gir totalt 46
feilende underpunkter/metoder. Ingen grønn test er omdøpt til rød.
De samme testene ble kjørt etter implementasjonen. CLI-feil før implementasjonen
skyldes blant annet at `--parent`/`--scope` ikke eksisterte; tester for
påkrevd-argument og NotationError sjekker riktig feilmelding, ikke bare exit != 0.
Utdraget viser første AssertionError for hver metode. Hele kjøringen er bevart
ordrett i `evidence/purposeref-wp1-red.txt`.

```text
FAIL: test_kb_matches_comma_separated_tags (test_purpose_dev_parent_scope.Lookup.test_kb_matches_comma_separated_tags)
AssertionError: 'purpose://validation' not found in set()

FAIL: test_lessons_filter_surfaces (test_purpose_dev_parent_scope.Lookup.test_lessons_filter_surfaces)
AssertionError: Lists differ: ['tagged'] != ['explicit', 'tagged']

FAIL: test_lessons_filter_tags_despite_shared_purpose (test_purpose_dev_parent_scope.Lookup.test_lessons_filter_tags_despite_shared_purpose)
AssertionError: Lists differ: ['hit', 'miss'] != ['hit']

FAIL: test_lookup_cli_filters_lessons_and_supplies_parents (test_purpose_dev_parent_scope.Lookup.test_lookup_cli_filters_lessons_and_supplies_parents)
AssertionError: '- purpose://validation [' not found in '=== Formålspakker som festes ===\n* pkg.std.everything-works — Alt skal virke (standard kvalitetsport)\n    - purpose://quality.build-and-regression: Alle berørte mål bygger og eksisterende tes … [utdrag; full melding i råloggen]

FAIL: test_lookup_uses_surfaces_for_parent_suggestions (test_purpose_dev_parent_scope.Lookup.test_lookup_uses_surfaces_for_parent_suggestions)
AssertionError: '- purpose://validation [' not found in '=== Formålspakker som festes ===\n* pkg.std.everything-works — Alt skal virke (standard kvalitetsport)\n    - purpose://quality.build-and-regression: Alle berørte mål bygger og eksisterende tes … [utdrag; full melding i råloggen]

FAIL: test_new_accepts_all_canonical_scopes (test_purpose_dev_parent_scope.ParentScope.test_new_accepts_all_canonical_scopes) (scope='commons')
AssertionError: 2 != 0 : usage: python3 -m unittest [-h]
  (6 røde underpunkter; alle i evidence/purposeref-wp1-red.txt)

FAIL: test_new_follows_parent_alias_and_retirement (test_purpose_dev_parent_scope.ParentScope.test_new_follows_parent_alias_and_retirement)
AssertionError: 2 != 0 : usage: python3 -m unittest [-h]

FAIL: test_new_legacy_scope_name_cannot_be_overridden (test_purpose_dev_parent_scope.ParentScope.test_new_legacy_scope_name_cannot_be_overridden)
AssertionError: 2 != 1 : usage: python3 -m unittest [-h]

FAIL: test_new_normalizes_parent (test_purpose_dev_parent_scope.ParentScope.test_new_normalizes_parent)
AssertionError: 2 != 0 : usage: python3 -m unittest [-h]

FAIL: test_new_rejects_invalid_scope_name (test_purpose_dev_parent_scope.ParentScope.test_new_rejects_invalid_scope_name)
AssertionError: 2 != 1 : usage: python3 -m unittest [-h]

FAIL: test_new_rejects_scope_broader_than_parent (test_purpose_dev_parent_scope.ParentScope.test_new_rejects_scope_broader_than_parent)
AssertionError: 2 != 1 : usage: python3 -m unittest [-h]

FAIL: test_new_rejects_scope_name_for_unnamed_scope (test_purpose_dev_parent_scope.ParentScope.test_new_rejects_scope_name_for_unnamed_scope)
AssertionError: 2 != 1 : usage: python3 -m unittest [-h]

FAIL: test_new_rejects_underscore_metadata_as_scope (test_purpose_dev_parent_scope.ParentScope.test_new_rejects_underscore_metadata_as_scope)
AssertionError: "invalid choice: '_source'" not found in 'usage: python3 -m unittest [-h]\n                           {validate,lookup,new,gates,lesson,judge,tree,treediff} ...\npython3 -m unittest: error: unrecognized arguments: --parent purpose://r … [utdrag; full melding i råloggen]

FAIL: test_new_rejects_unknown_scope (test_purpose_dev_parent_scope.ParentScope.test_new_rejects_unknown_scope)
AssertionError: "invalid choice: 'planet'" not found in 'usage: python3 -m unittest [-h]\n                           {validate,lookup,new,gates,lesson,judge,tree,treediff} ...\npython3 -m unittest: error: unrecognized arguments: --parent purpose://ro … [utdrag; full melding i råloggen]

FAIL: test_new_reports_invalid_parent_notation_code (test_purpose_dev_parent_scope.ParentScope.test_new_reports_invalid_parent_notation_code)
AssertionError: 2 != 1 : usage: python3 -m unittest [-h]

FAIL: test_new_reports_unknown_parent_notation_code (test_purpose_dev_parent_scope.ParentScope.test_new_reports_unknown_parent_notation_code)
AssertionError: 2 != 1 : usage: python3 -m unittest [-h]

FAIL: test_new_requires_parent (test_purpose_dev_parent_scope.ParentScope.test_new_requires_parent)
AssertionError: 'required: --parent' not found in 'usage: python3 -m unittest [-h]\n                           {validate,lookup,new,gates,lesson,judge,tree,treediff} ...\npython3 -m unittest: error: unrecognized arguments: --scope protocol\n'

FAIL: test_new_requires_scope (test_purpose_dev_parent_scope.ParentScope.test_new_requires_scope)
AssertionError: 'required: --scope' not found in 'usage: python3 -m unittest [-h]\n                           {validate,lookup,new,gates,lesson,judge,tree,treediff} ...\npython3 -m unittest: error: unrecognized arguments: --parent purpose://root\n'

FAIL: test_new_requires_scope_name_for_named_scope (test_purpose_dev_parent_scope.ParentScope.test_new_requires_scope_name_for_named_scope)
AssertionError: 2 != 1 : usage: python3 -m unittest [-h]

FAIL: test_new_translates_all_legacy_scopes (test_purpose_dev_parent_scope.ParentScope.test_new_translates_all_legacy_scopes) (legacy='prot')
AssertionError: 2 != 0 : usage: python3 -m unittest [-h]
  (10 røde underpunkter; alle i evidence/purposeref-wp1-red.txt)

FAIL: test_new_uses_validate_node_before_creating_files (test_purpose_dev_parent_scope.ParentScope.test_new_uses_validate_node_before_creating_files)
AssertionError: 2 != 1 : usage: python3 -m unittest [-h]

FAIL: test_new_writes_parent_scope_and_preserves_template_ref (test_purpose_dev_parent_scope.ParentScope.test_new_writes_parent_scope_and_preserves_template_ref)
AssertionError: 2 != 0 : usage: python3 -m unittest [-h]

FAIL: test_validate_cannot_borrow_fields_from_later_section (test_purpose_dev_parent_scope.ParentScope.test_validate_cannot_borrow_fields_from_later_section)
AssertionError: 'parentRef' not found in ''

FAIL: test_validate_checks_scope_rank (test_purpose_dev_parent_scope.ParentScope.test_validate_checks_scope_rank)
AssertionError: 'bredere enn forelderens' not found in ''

FAIL: test_validate_old_task_fails_but_global_does_not_scan_tasks (test_purpose_dev_parent_scope.ParentScope.test_validate_old_task_fails_but_global_does_not_scan_tasks)
AssertionError: [] is not true

FAIL: test_validate_reads_root_not_child (test_purpose_dev_parent_scope.ParentScope.test_validate_reads_root_not_child)
AssertionError: 'parentRef' not found in ''

FAIL: test_validate_rejects_invalid_scope (test_purpose_dev_parent_scope.ParentScope.test_validate_rejects_invalid_scope)
AssertionError: 'scope' not found in ''

FAIL: test_validate_rejects_invalid_scope_name (test_purpose_dev_parent_scope.ParentScope.test_validate_rejects_invalid_scope_name)
AssertionError: 'scopeName' not found in ''

FAIL: test_validate_rejects_unknown_parent (test_purpose_dev_parent_scope.ParentScope.test_validate_rejects_unknown_parent)
AssertionError: 'parentRef' not found in ''

FAIL: test_validate_requires_parent (test_purpose_dev_parent_scope.ParentScope.test_validate_requires_parent)
AssertionError: 'parentRef' not found in ''

FAIL: test_validate_requires_scope (test_purpose_dev_parent_scope.ParentScope.test_validate_requires_scope)
AssertionError: 'scope' not found in ''

FAIL: test_validate_requires_spec_file (test_purpose_dev_parent_scope.ParentScope.test_validate_requires_spec_file)
AssertionError: 'FORMAALSSPEC.md' not found in ''

Ran 32 tests in 0.850s
FAILED (failures=46)
```

## (c) Hele testmengden, før og etter

```sh
python3 -m unittest discover -s Tools/PurposePackages/tests
```

Før (exit 1):

```text
Ran 47 tests in 0.818s
FAILED (failures=2)
```

Etter (exit 1):

```text
Ran 79 tests in 1.537s
FAILED (failures=2)
```

47 + 32 = 79 tester. De samme to testnavnene feiler; ingen nye testmetoder
feiler. Hele suiten er fortsatt rød. De eksisterende feilene er ikke rettet:

1. `test_purpose_composition.CommandLineAndSchema.test_gates_cli_all_states_and_validate_false_green` — underpunkt `state='green'`.
2. `test_purpose_composition.CommandLineAndSchema.test_validate_repository_warning_count_and_preserved_canonical_nodes`.

Begge stoppet før endringen fordi fem lærdommer peker på den uregistrerte
`purpose://candidate.testflyt-verktoycelle.haven-lenke-begge-veier`.
Etter endringen får den første testen også en feil om manglende FORMAALSSPEC:
den kaller enkeltvalidering på en ren composition-logg uten §1. Dette er en
ny forventet diagnostikk innenfor samme allerede røde test, ikke skjult som
uendret feilårsak. Testen er ikke redigert. Den andre testen inneholder også
en forventning om 18 advarsler; faktisk antall er 27 før og etter, men den
assertionen nås ikke fordi returkodekontrollen feiler først.

`gates` bevarer kontroll av selvstendige composition-logger uten PDD-spec.
Mapper med FORMAALSSPEC eller `PDD_*`-navn får den strenge rotkontrollen.
`validate_taskdir` og `validate TASKDIR` krever alltid §1, uansett mappenavn.
Global `validate` er fortsatt rød av de fem eksisterende registerreferansene,
men gamle PDD-mapper blir ikke lagt til den globale kontrollen.

Rålogger: `evidence/purposeref-wp1-before.txt`, `evidence/after.txt` og
`evidence/new-tests-final.txt`. `evidence/purposeref-wp1-green.txt` bevarer
første grønne WP1-kjøring, som viste eksisterende ResourceWarning om åpne
filer; de berørte lesingene av STATUS og FORMAALSSPEC bruker nå context manager.

## (e) Hvorfor lookup-seksjonen var tom

`argparse` brukte `nargs="*"`. Det deler mellom argumenter, men ikke på komma.
Dermed mottok `kb_matches` ett søkeord
`purpose,validation,agent-job,catalog,matcher`, og sammenlignet hele strengen
mot tokens og aliases. Ingen node hadde dette sammensatte søkeordet.
Oppslag med de fem separate taggene ga allerede 7 forslag i grunnlinjen.
`lookup` sendte heller ikke surfaces videre til `kb_matches`.

`matching_lessons` godtok enten tagstreff eller en felles purposeRef med en
av de tilknyttede pakkene. Brede formål i alltid tilknyttede pakker omgåtte
derfor brukerens filter. Registeret har nå 149 lærdommer, ikke 65.
Med oppdragets eksakte kommaseparerte argumenter ble 63 vist før, mens
korrekt oppdelte tags/surfaces før endringen ville ha vist 115. Tallene i
oppdraget er ikke brukt som måleresultat.

Endringen deler kommaer, trimmer og normaliserer søkeord til små bokstaver.
Når filter er oppgitt kreves minst ett treff i lærdommens tags/surfaces;
brede purposeRefs kan ikke overstyre det. Eldre lærdommer har overflaten i
`tags`, og disse treffer også surfaces-filteret. Uten filter beholdes
purposeRef-oppslaget. Book 23-forslag bruker både tags og surfaces.
Resultat med oppdragets argumenter er 31 lærdommer og 11 foreldreforslag.
Se `evidence/lookup-before.txt`, `evidence/lookup-after.txt` og
`evidence/lookup-counts.json`.

## Valg, læringsfangst og (f) åpne spørsmål

- **Foreldrenes scope:** Alle 106 register-noder mangler scope på grunnlaget.
  Koden følger `Notation.validate_node`: bredden kan bare sammenlignes når
  forelderen har gyldig scope. Hvilken eier/arbeidspakke fyller inn scope, og
  skal manglende foreldre-scope senere bli en egen avvisning? WP1 gjetter ingen
  verdi og endrer ikke registeret. Dette er den viktigste begrensningen.
- **Søstertrådens rotform:** Filen beholder nøyaktig
  `purpose://candidate.<slug>.root`. Denne formen avvises av kanonisk
  `check_syntax`; derfor normaliseres bare valideringskopien uten registerkrav
  for den nye noden, før `validate_node`. Avklar ved integrasjon når malen
  får kanonisk form. Parent bruker alltid normalize mot det faktiske registeret.
- **ScopeName:** Et kanonisk navngitt scope trenger `--scope-name`, slik
  `validate_node` krever. En legacy-kode leverer navnet automatisk.
  Et motstridende eksplisitt navn avvises. Ingen navneverdi er gjettet.
- **Parserens omfang:** §1 leses som eksplisitt Markdown-tabell, med `## 1.`
  eller `## §1`. Den godtar parentRef/Forelder/parent, men ikke fritekst,
  Mermaid eller utledet forelder. Flere mulige røtter avvises. WP1 utvider
  ikke den separate Workbench-parserens formatgjetting.
- **Læringsfangst:** `haven_learn.py route --query "formålsdrevet purpose_dev"`
  pekte på `CellProtocolDocuments/.claude/skills/haven-purpose-driven-dev/SKILL.md`
  og Book 35. Lærdommen om kommaseparasjon, brede purposeRefs og manglende
  scope er lagt inn i `Tools/PurposePackages/README.md`, som følger verktøyet.
  Sentral capture/applied/sync er ikke kjørt: de skriver ledger/logg/skills
  utenfor denne arbeidskatalogen, i strid med WP1s eksplisitte grense.
  Den gjennomgående eieren må registrere og distribuere denne oppdateringen
  ved integrasjon; den er ikke merket synkronisert.

## (d) Diff for gjennomgang

`git diff --stat` for de to endrede sporede filene:

```text
 Tools/PurposePackages/README.md      |  53 +++++++++++-
 Tools/PurposePackages/purpose_dev.py | 158 ++++++++++++++++++++++++++++++-----
 2 files changed, 191 insertions(+), 20 deletions(-)
```

Ny testfil er usporet (ingen staging). Derfor vises den i tillegg med
`git diff --no-index --stat -- /dev/null Tools/PurposePackages/tests/test_purpose_dev_parent_scope.py`:

```text
 .../tests/test_purpose_dev_parent_scope.py         | 287 +++++++++++++++++++++
 1 file changed, 287 insertions(+)
```

Full `git diff` for kode og README, fulgt av full `--no-index`-diff for ny
unittest-fil. Leveranserapporten selv, rålogger, manifest og ignorerte
cache-rester er evidens og inngår ikke i denne innebygde kodediffen
(en selvinkluderende rapportdiff ville være rekursiv).

```diff
diff --git a/Tools/PurposePackages/README.md b/Tools/PurposePackages/README.md
index c0e1c3f0..cd3689f4 100644
--- a/Tools/PurposePackages/README.md
+++ b/Tools/PurposePackages/README.md
@@ -3,7 +3,8 @@
 Implementerer Book 36 for kunnskapsbasen, formålene i pakkene og lokale oppgaver.
 Kjør fra en vilkårlig arbeidsmappe med Python 3.9 eller nyere; verktøy og tester
 bruker bare standardbiblioteket. Behold `purpose_dev.py` og
-`purpose_composition.py` i samme mappe når verktøyet kopieres til Cowork-VM-en.
+`purpose_composition.py` og `purpose_notation.py` i samme mappe når verktøyet
+kopieres til Cowork-VM-en, med de tilhørende Book-JSON-filene i samme relative struktur.
 
 ```sh
 python3 Tools/PurposePackages/purpose_dev.py validate
@@ -12,6 +13,56 @@ python3 Tools/PurposePackages/purpose_dev.py gates /sti/til/oppgave
 python3 -m unittest discover -s Tools/PurposePackages/tests -v
 ```
 
+## Opprette og validere PDD-roten
+
+```sh
+python3 Tools/PurposePackages/purpose_dev.py new eksempel --intent "Eksplisitt forankring" --parent purpose://root --scope protocol
+python3 Tools/PurposePackages/purpose_dev.py lookup --tags purpose,validation,agent-job,catalog,matcher --surfaces cell,scaffold,binding,python,codex
+```
+
+`new` krever `--parent` og `--scope` før filer opprettes. Forelderen normaliseres
+mot registeret med `purpose_notation.Notation`; en avvisning viser notasjonens
+feilkode. Scope-verdier og legacy-koder leses fra
+`Book/haven_purpose_notation_v1.json`; `_`-nøkler er metadata, ikke koder.
+Eksempel: `--scope korr` skriver `scope=service` og `scopeName=correspondence`.
+Med `--scope service` må navnet oppgis som `--scope-name correspondence`.
+En legacy-kodes navn kan ikke overstyres med et annet navn.
+
+§1-tabellen får `parentRef`, `scope` og `scopeName`. Malens eksisterende
+`purpose://candidate.<slug>.root` beholdes; kun kopien som sendes til
+`Notation.validate_node` normaliseres. Status er `candidate`. Intensjonen
+fyller foreløpig outcome; verifier og øvrige mål må fortsatt utarbeides før G1.
+
+`validate TASKDIR` krever én entydig rot i §1-tabellen, også for gamle mapper.
+Roten har en forelder utenfor tabellen; manglende forelder blir en feil, ikke
+en antatt registerrot. `Forelder`, `parent` og `parentRef` godtas som kolonnetittel.
+Scope og eventuelt scopeName må være gyldige. Barnets scope kan ikke være bredere
+enn forelderens når forelderen har gyldig scope i registeret. Registeret på WP1s
+grunnlinje mangler scope på alle 106 noder; bredde kan derfor ikke sammenlignes
+mot disse før registereieren har lagt inn scope. Verktøyet fyller ikke inn antatt scope.
+
+Global `validate` uten mappe skanner ikke gamle PDD-er. `gates` bruker de samme
+rotkravene for mapper med FORMAALSSPEC eller navn `PDD_*`; selvstendige
+composition-logger beholder artefakt- og composition-kontroll uten PDD-krav.
+
+## Relevante lærdommer og foreldreforslag
+
+`lookup` og `new` godtar både mellomroms- og kommaseparerte tags/surfaces.
+Minst ett treff i lærdommens tags eller surfaces kreves når et filter er oppgitt.
+Historiske lærdommer har flaten i `tags`, så også disse sammenlignes med surfaces.
+Ved tomt filter beholdes lærdomsoppslag via tilknyttede purposeRefs.
+Foreldreforslag sammenligner tags og surfaces med Book 23s matchingHints.
+Dette er leksikalske forslag, ikke verifisert egnethet som forelder.
+
+Fallgruven bak WP1: `nargs="*"` deler ikke kommaer. Hele filterlisten ble ett
+søkeord og ga ingen Book 23-treff. Samtidig hentet OR-grenen for purposeRefs
+lærdommer via brede, alltid tilknyttede pakker uten at filteret traff. Et eksplisitt
+filter får derfor ikke lenger omgås av et felles pakkeformål. Regresjonstestene er
+`tests/test_purpose_dev_parent_scope.py`; rapport og rød-først-bevis ligger i
+`Deliverables/PDD_purposeref-paakrevd_2026-12-04/wp1/LEVERANSE.md` fra repo-roten.
+
+## Formålssammensetning og porter
+
 `validate` gir inntil videre **advarsel** for hver ikke-løvnode uten
 `composition`, med samlet antall og antall Book 23-noder. Feltet får ingen
 default, og en slik samling kan ikke bli verifisert grønn. Eksisterende
diff --git a/Tools/PurposePackages/purpose_dev.py b/Tools/PurposePackages/purpose_dev.py
index ef7eb6ab..aa04a76e 100644
--- a/Tools/PurposePackages/purpose_dev.py
+++ b/Tools/PurposePackages/purpose_dev.py
@@ -7,7 +7,7 @@ Kommandoer
   validate [TASKDIR]          Valider formålspakker, lærdomsregister og (valgfritt) en oppgavemappe.
   lookup  --tags T.. --surfaces S..
                               Vis hvilke pakker, formål, avledede tester og lærdommer som festes.
-  new SLUG --intent "…" [--tags T..] [--surfaces S..]
+  new SLUG --intent "…" --parent REF --scope S [--scope-name N] [--tags T..] [--surfaces S..]
                               Opprett Deliverables/PDD_<SLUG>_<dato>/ med FORMAALSSPEC.md, STATUS.md, images/.
   gates TASKDIR               Vis portstatus (G1, G1-GUI, G2, G3) utledet fra artefaktene i mappen.
   lesson add TASKDIR          Interaktivt: legg til en lærdom i registeret (skriver til Book/haven_lessons_register_v0.json).
@@ -21,7 +21,7 @@ Kommandoer
 
 Eksempel
   python3 Tools/PurposePackages/purpose_dev.py lookup --tags gui palazzo bestilling --surfaces skeleton
-  python3 Tools/PurposePackages/purpose_dev.py new palazzo-gjestebestilling --intent "Gjesten bestiller fra egen telefon" --tags gui palazzo --surfaces skeleton cell
+  python3 Tools/PurposePackages/purpose_dev.py new palazzo-gjestebestilling --intent "Gjesten bestiller fra egen telefon" --parent purpose://root --scope palazzo --tags gui palazzo --surfaces skeleton cell
 """
 from __future__ import annotations
 
@@ -33,6 +33,7 @@ import re
 import sys
 
 from purpose_composition import Composition, LOG_FIELDS
+import purpose_notation
 
 HERE = os.path.dirname(os.path.abspath(__file__))
 REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
@@ -201,7 +202,9 @@ def read_status(taskdir):
     surfaces, tags = set(), set()
     if not os.path.exists(path):
         return status, surfaces, tags
-    for line in open(path, encoding="utf-8"):
+    with open(path, encoding="utf-8") as fh:
+        lines = fh.readlines()
+    for line in lines:
         m = re.match(r"\s*-\s*(G1-GUI|G1|G2|G3)\s*:\s*(\S+)", line)
         if m:
             status[m.group(1)] = m.group(2).lower()
@@ -252,7 +255,82 @@ def declaration_satisfies(taskdir, artifact):
     return True, ""
 
 
+def read_spec_root(text):
+    """Read explicit §1 table fields; never infer a missing parent or scope.
+
+    The root is the unique row whose parent is outside the local table. This
+    also finds an incomplete root (empty parent) after its children.
+    """
+    section = re.search(r"^##\s+(?:1\.|§1\b)[^\n]*\n(.*?)(?=^##\s|\Z)",
+                        text, re.M | re.S)
+    if not section:
+        raise ValueError("FORMAALSSPEC.md mangler §1-roten")
+    aliases = {"purposeref": "purposeRef", "forelder": "parentRef",
+               "parent": "parentRef", "parentref": "parentRef",
+               "scope": "scope", "scopename": "scopeName", "status": "status"}
+    rows, header = [], None
+    for line in section.group(1).splitlines():
+        if not line.lstrip().startswith("|"):
+            header = None
+            continue
+        cells = [c.strip().replace("`", "").replace("**", "")
+                 for c in line.strip().strip("|").split("|")]
+        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
+            continue
+        if "purposeref" in [c.lower() for c in cells]:
+            header = {i: aliases[c.lower()] for i, c in enumerate(cells) if c.lower() in aliases}
+            continue
+        if header is not None:
+            row = {key: cells[i] if i < len(cells) else "" for i, key in header.items()}
+            if row.get("purposeRef"):
+                rows.append(row)
+    refs = {row["purposeRef"] for row in rows}
+    roots = [row for row in rows if row.get("parentRef") not in refs]
+    if len(roots) != 1:
+        raise ValueError(f"FORMAALSSPEC.md §1 må ha én entydig rot; fant {len(roots)}")
+    return roots[0]
+
+
+def root_parent_scope_errors(node, notation):
+    """WP1 checks explicit root metadata, independent of unfinished goal prose."""
+    errors = []
+    parent = node.get("parentRef")
+    if not parent:
+        errors.append("§1-roten mangler parentRef")
+    elif parent not in notation.nodes:
+        errors.append(f"§1-roten: parentRef {parent!r} finnes ikke i registeret")
+    scope = node.get("scope")
+    rank = notation.scope_rank(scope)
+    if rank is None:
+        errors.append(f"§1-roten: ugyldig eller manglende scope {scope!r}")
+    else:
+        names = notation.scope_names.get(scope)
+        name = node.get("scopeName") or None
+        if names is not None and name not in names:
+            errors.append(f"§1-roten: scopeName {name!r} er ikke gyldig for scope {scope}")
+        if names is None and name is not None:
+            errors.append(f"§1-roten: scope {scope} skal ikke ha scopeName")
+        parent_rank = notation.scope_rank(notation.nodes.get(parent, {}).get("scope"))
+        if parent_rank is not None and rank < parent_rank:
+            errors.append(f"§1-roten: scope {scope} er bredere enn forelderens scope")
+    return errors
+
+
 def validate_taskdir(taskdir, pk):
+    errors = validate_task_artifacts(taskdir, pk)
+    if not os.path.isdir(taskdir):
+        return errors
+    try:
+        with open(os.path.join(taskdir, "FORMAALSSPEC.md"), encoding="utf-8") as fh:
+            root = read_spec_root(fh.read())
+        notation = purpose_notation.Notation(nodes=purpose_notation.load_registry())
+        errors.extend(root_parent_scope_errors(root, notation))
+    except (OSError, ValueError) as exc:
+        errors.append(f"{os.path.basename(taskdir)}: {exc}")
+    return errors
+
+
+def validate_task_artifacts(taskdir, pk):
     errors = []
     if not os.path.isdir(taskdir):
         return [f"oppgavemappe finnes ikke: {taskdir}"]
@@ -280,7 +358,8 @@ def validate_taskdir(taskdir, pk):
         errors.append(f"{os.path.basename(taskdir)}: G2 godkjent før G1 — ingen plan før formålet er godkjent")
     spec = os.path.join(taskdir, "FORMAALSSPEC.md")
     if os.path.exists(spec):
-        text = open(spec, encoding="utf-8").read()
+        with open(spec, encoding="utf-8") as fh:
+            text = fh.read()
         if gui and "images/" not in text:
             errors.append(f"{os.path.basename(taskdir)}: GUI-oppgave, men FORMAALSSPEC.md §3 refererer ingen images/-fil")
         if re.search(r"\bTBD\b|\bTODO\b", text) and status.get("G1") == "godkjent":
@@ -290,6 +369,12 @@ def validate_taskdir(taskdir, pk):
 
 # ---------------------------------------------------------------- lookup
 
+def _terms(values):
+    """CLI accepts both space-separated arguments and comma-separated lists."""
+    if isinstance(values, str):
+        values = [values]
+    return {part.strip().lower() for value in values for part in value.split(",") if part.strip()}
+
 def _match(trig, values):
     return "*" in trig or bool(set(trig) & values)
 
@@ -305,9 +390,11 @@ def attach(pk, tags, surfaces):
 
 def matching_lessons(ls, tags, surfaces, purpose_refs):
     out = []
-    keys = tags | surfaces
+    keys = _terms(tags) | _terms(surfaces)
     for l in ls["lessons"]:
-        if set(l.get("tags", [])) & keys or set(l.get("purposeRefs", [])) & purpose_refs:
+        # Broad always-attached purposes must not bypass an explicit filter.
+        lesson_keys = _terms(l.get("tags", [])) | _terms(l.get("surfaces", []))
+        if (lesson_keys & keys if keys else set(l.get("purposeRefs", [])) & purpose_refs):
             out.append(l)
     return out
 
@@ -315,7 +402,7 @@ def matching_lessons(ls, tags, surfaces, purpose_refs):
 def kb_matches(kb, tags):
     """Book 23-noder hvis aliases/tokens treffer tags (enkel leksikalsk match, kun forslag)."""
     hits = []
-    low = {t.lower() for t in tags}
+    low = _terms(tags)
     for n in kb.get("nodes", []):
         mh = n.get("matchingHints", {})
         words = {w.lower() for w in mh.get("tokens", [])}
@@ -327,13 +414,13 @@ def kb_matches(kb, tags):
 
 def lookup(tags, surfaces, as_markdown=False):
     kb, pk, ls = load_all()
-    tags, surfaces = set(tags), set(surfaces)
+    tags, surfaces = _terms(tags), _terms(surfaces)
     attached = attach(pk, tags, surfaces)
     prefs = {n["purposeRef"] for p in attached for n in p["purposes"]}
     for p in attached:
         prefs |= set(p.get("inheritedPurposeRefs", []))
     lessons = matching_lessons(ls, tags, surfaces, prefs)
-    kbhits = kb_matches(kb, tags)
+    kbhits = kb_matches(kb, tags | surfaces)
     return render_lookup(attached, lessons, kbhits, as_markdown)
 
 
@@ -382,9 +469,9 @@ Oppgavemappe: `{dirname}` · Opprettet {date} · Iterasjon 0 (ikke godkjent)
 
 ## 1. Formålstre
 
-| purposeRef | Tittel | Forelder | Goal (outcome) | Verifier | Status |
-|---|---|---|---|---|---|
-| purpose://candidate.{slug}.root | | | | | candidate |
+| purposeRef | Tittel | parentRef | scope | scopeName | Goal (outcome) | Verifier | Status |
+|---|---|---|---|---|---|---|---|
+| purpose://candidate.{slug}.root | {title} | {parent} | {scope} | {scope_name} | {outcome} | | candidate |
 
 Regler: velg fra Book 23 og pakkene først; nye noder får `purpose://candidate.…` og navngis her, aldri av en modell.
 Hvert bladformål skal ha en test i §5. Et formål uten observerbart Goal er ikke klart til arbeid.
@@ -449,7 +536,31 @@ Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py
 """
 
 
-def new_task(slug, intent, tags, surfaces):
+def new_task(slug, intent, tags, surfaces, parent, scope, scope_name=None):
+    # purpose://purpose-refs.read-and-required — validate before creating files.
+    notation = purpose_notation.Notation(nodes=purpose_notation.load_registry())
+    try:
+        parent = notation.normalize(parent)
+        if parent not in notation.nodes:
+            raise purpose_notation.NotationError("unknown", parent)
+        fields = notation.legacy_scope.get(scope, {"scope": scope})
+        if scope_name is not None and "scopeName" in fields and scope_name != fields["scopeName"]:
+            raise ValueError(f"scopeName {scope_name!r} strider mot legacy-koden {scope!r}")
+        scope = fields["scope"]
+        scope_name = fields.get("scopeName", scope_name)
+        # The sibling thread owns the ref spelling in SPEC_TEMPLATE. Normalize
+        # only the validation copy, without demanding registry membership for a
+        # new candidate; the template's existing ref remains unchanged.
+        ref = purpose_notation.Notation().normalize(f"purpose://candidate.{slug}.root")
+        title = slug.replace("-", " ")
+        node = dict(purposeRef=ref, parentRef=parent, scope=scope, scopeName=scope_name,
+                    status="candidate", title=title, summary=intent, goal={"outcome": intent})
+        errors = notation.validate_node(node)
+        if errors:
+            raise ValueError("\n".join(errors))
+    except (purpose_notation.NotationError, ValueError) as exc:
+        print("FEIL:", exc)
+        return 1
     date = _dt.date.today().isoformat()
     dirname = f"PDD_{slug}_{date}"
     taskdir = os.path.join(DELIVERABLES, dirname)
@@ -458,11 +569,11 @@ def new_task(slug, intent, tags, surfaces):
         return 1
     os.makedirs(os.path.join(taskdir, "images"))
     kb, pk, ls = load_all()
-    tags_s, surf_s = set(tags), set(surfaces)
+    tags_s, surf_s = _terms(tags), _terms(surfaces)
     attached = attach(pk, tags_s, surf_s)
     prefs = {n["purposeRef"] for p in attached for n in p["purposes"]}
     lessons = matching_lessons(ls, tags_s, surf_s, prefs)
-    look = render_lookup(attached, lessons, kb_matches(kb, tags_s), md=True)
+    look = render_lookup(attached, lessons, kb_matches(kb, tags_s | surf_s), md=True)
     tests = []
     for p in attached:
         for n in p["purposes"]:
@@ -472,9 +583,11 @@ def new_task(slug, intent, tags, surfaces):
     gui_note = ("**GUI-oppgave:** hver flate og hver viktig tilstand (tom, fylt, feil) må ha et rendret bilde i `images/` "
                 "som Kjetil har godkjent før G1-GUI. Porthole-preview av skeleton-JSON når formatet tillater det; ellers mockup med "
                 "eksplisitt liste over hva dagens skeleton ikke kan rendre.") if gui else "(ingen GUI-flate deklarert — sett `surfaces` i STATUS.md hvis det er feil)"
-    title = slug.replace("-", " ")
+    # Keep free text in a single Markdown table cell.
+    table_cell = lambda value: " ".join(value.splitlines()).replace("|", "&#124;")
     with open(os.path.join(taskdir, "FORMAALSSPEC.md"), "w", encoding="utf-8") as fh:
-        fh.write(SPEC_TEMPLATE.format(title=title, dirname=dirname, date=date, intent=intent, slug=slug,
+        fh.write(SPEC_TEMPLATE.format(title=table_cell(title), dirname=dirname, date=date, intent=intent, slug=slug,
+                                      parent=parent, scope=scope, scope_name=scope_name or "", outcome=table_cell(intent),
                                       gui_note=gui_note, lookup=look, tests="\n".join(tests) or "| | | | | |"))
     with open(os.path.join(taskdir, "STATUS.md"), "w", encoding="utf-8") as fh:
         fh.write(STATUS_TEMPLATE.format(title=title, surfaces=", ".join(sorted(surf_s)), tags=", ".join(sorted(tags_s)),
@@ -501,7 +614,10 @@ def gates(taskdir):
             ok = (os.path.isdir(ap) and any(f for f in os.listdir(ap) if f != "README.md")) if a["path"].endswith("/") else os.path.exists(ap)
             have.append(f"{'✓' if ok else '✗'} {a['path']}")
         print(f"  {g:7} {status.get(g, 'mangler'):18} artefakter: {', '.join(have) or '(ingen krevd)'}")
-    errs = validate_taskdir(taskdir, pk)
+    # Standalone composition logs need no PDD spec. PDD folders still get the
+    # strict §1 check, including when their spec is missing.
+    is_pdd = os.path.basename(os.path.normpath(taskdir)).startswith("PDD_") or os.path.exists(os.path.join(taskdir, "FORMAALSSPEC.md"))
+    errs = validate_taskdir(taskdir, pk) if is_pdd else validate_task_artifacts(taskdir, pk)
     composition, task = composition_context(kb, pk, taskdir)
     comp_errors, _ = composition.validate()
     errs.extend(comp_errors)
@@ -588,6 +704,10 @@ def main(argv):
     v = sub.add_parser("validate"); v.add_argument("taskdir", nargs="?")
     lk = sub.add_parser("lookup"); lk.add_argument("--tags", nargs="*", default=[]); lk.add_argument("--surfaces", nargs="*", default=[]); lk.add_argument("--md", action="store_true")
     nw = sub.add_parser("new"); nw.add_argument("slug"); nw.add_argument("--intent", required=True); nw.add_argument("--tags", nargs="*", default=[]); nw.add_argument("--surfaces", nargs="*", default=[])
+    notation = purpose_notation.Notation()
+    nw.add_argument("--parent", required=True)
+    nw.add_argument("--scope", required=True, choices=notation.scopes + list(notation.legacy_scope))
+    nw.add_argument("--scope-name")
     g = sub.add_parser("gates"); g.add_argument("taskdir")
     la = sub.add_parser("lesson"); la.add_argument("action", choices=["add"]); la.add_argument("taskdir")
     ju = sub.add_parser("judge", help="rask menneskevurdering av en frosset G1-liste")
@@ -602,7 +722,7 @@ def main(argv):
     if a.cmd == "lookup":
         print(lookup(a.tags, a.surfaces, a.md)); return 0
     if a.cmd == "new":
-        return new_task(a.slug, a.intent, a.tags, a.surfaces)
+        return new_task(a.slug, a.intent, a.tags, a.surfaces, a.parent, a.scope, a.scope_name)
     if a.cmd == "gates":
         return gates(a.taskdir)
     if a.cmd == "lesson":
diff --git a/Tools/PurposePackages/tests/test_purpose_dev_parent_scope.py b/Tools/PurposePackages/tests/test_purpose_dev_parent_scope.py
new file mode 100644
index 00000000..77136972
--- /dev/null
+++ b/Tools/PurposePackages/tests/test_purpose_dev_parent_scope.py
@@ -0,0 +1,287 @@
+"""WP1 / purpose://purpose-refs.read-and-required: parent, scope and lookup."""
+import contextlib
+import io
+from pathlib import Path
+import sys
+import tempfile
+import unittest
+from unittest.mock import patch
+
+TOOLS = Path(__file__).resolve().parents[1]
+sys.path.insert(0, str(TOOLS))
+import purpose_dev as dev
+import purpose_notation as pn
+
+
+class ParentScope(unittest.TestCase):
+    def setUp(self):
+        self.tmp = tempfile.TemporaryDirectory(prefix="wp1-", dir=TOOLS.parents[1])
+        self.addCleanup(self.tmp.cleanup)
+        self.base = Path(self.tmp.name)
+        self.addCleanup(patch.stopall)
+        patch.object(dev, "DELIVERABLES", str(self.base)).start()
+
+    def cli(self, *args):
+        output = io.StringIO()
+        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
+            try:
+                code = dev.main(list(args))
+            except SystemExit as exc:
+                code = exc.code
+        return code, output.getvalue()
+
+    def new(self, *args, slug="wp1-example"):
+        return self.cli("new", slug, "--intent", "Krev eksplisitt forankring", *args)
+
+    def created(self):
+        paths = list(self.base.glob("PDD_*/FORMAALSSPEC.md"))
+        self.assertEqual(len(paths), 1)
+        return paths[0]
+
+    def row(self):
+        text = self.created().read_text(encoding="utf-8")
+        section = text.split("## 1.", 1)[1].split("## 2.", 1)[0]
+        rows = [[c.strip() for c in line.strip("|").split("|")]
+                for line in section.splitlines() if line.startswith("|")]
+        return dict(zip(rows[0], rows[2]))
+
+    def spec(self, *, parent="purpose://root", scope="protocol", scope_name="",
+             ref="purpose://wp1-example", extra=""):
+        path = self.base / "FORMAALSSPEC.md"
+        path.write_text(
+            "# WP1\n\n## 1. Formålstre\n\n"
+            "| purposeRef | Tittel | parentRef | scope | scopeName | Goal (outcome) | Verifier | Status |\n"
+            "|---|---|---|---|---|---|---|---|\n"
+            f"| {ref} | WP1 | {parent} | {scope} | {scope_name} | Forankring | unittest | candidate |\n"
+            + extra + "\n## 2. Avgrensning\n", encoding="utf-8")
+        return path
+
+    def errors(self):
+        return dev.validate_taskdir(str(self.base), {"packages": []})
+
+    def test_new_requires_parent(self):
+        code, output = self.new("--scope", "protocol")
+        self.assertEqual(code, 2, output)
+        self.assertIn("required: --parent", output)
+        self.assertEqual(list(self.base.iterdir()), [])
+
+    def test_new_requires_scope(self):
+        code, output = self.new("--parent", "purpose://root")
+        self.assertEqual(code, 2, output)
+        self.assertIn("required: --scope", output)
+        self.assertEqual(list(self.base.iterdir()), [])
+
+    def test_new_writes_parent_scope_and_preserves_template_ref(self):
+        code, output = self.new("--parent", "purpose://root", "--scope", "protocol")
+        self.assertEqual(code, 0, output)
+        row = self.row()
+        self.assertEqual(row["purposeRef"], "purpose://candidate.wp1-example.root")
+        self.assertEqual(row["parentRef"], "purpose://root")
+        self.assertEqual(row["scope"], "protocol")
+        self.assertEqual(row["scopeName"], "")
+        self.assertEqual(row["Status"], "candidate")
+        self.assertEqual(dev.validate_taskdir(str(self.created().parent), {"packages": []}), [])
+
+    def test_new_accepts_all_canonical_scopes(self):
+        notation = pn.Notation()
+        for scope in notation.scopes:
+            with self.subTest(scope=scope):
+                names = notation.scope_names.get(scope, [])
+                args = ["--scope-name", names[0]] if names else []
+                code, output = self.new("--parent", "purpose://root", "--scope", scope,
+                                        *args, slug="canonical-" + scope)
+                self.assertEqual(code, 0, output)
+
+    def test_new_translates_all_legacy_scopes(self):
+        for legacy, fields in pn.Notation().legacy_scope.items():
+            with self.subTest(legacy=legacy):
+                code, output = self.new("--parent", "purpose://root", "--scope", legacy,
+                                        slug="legacy-" + legacy)
+                self.assertEqual(code, 0, output)
+                path = next(self.base.glob(f"PDD_legacy-{legacy}_*/FORMAALSSPEC.md"))
+                text = path.read_text(encoding="utf-8").split("## 2.")[0]
+                self.assertIn(f"| {fields['scope']} | {fields.get('scopeName', '')} |", text)
+                self.assertEqual(dev.validate_taskdir(str(path.parent), {"packages": []}), [])
+
+    def test_new_rejects_underscore_metadata_as_scope(self):
+        code, output = self.new("--parent", "purpose://root", "--scope", "_source")
+        self.assertEqual(code, 2, output)
+        self.assertIn("invalid choice: '_source'", output)
+        self.assertEqual(list(self.base.iterdir()), [])
+
+    def test_new_rejects_unknown_scope(self):
+        code, output = self.new("--parent", "purpose://root", "--scope", "planet")
+        self.assertEqual(code, 2, output)
+        self.assertIn("invalid choice: 'planet'", output)
+
+    def test_new_requires_scope_name_for_named_scope(self):
+        code, output = self.new("--parent", "purpose://root", "--scope", "service")
+        self.assertEqual(code, 1, output)
+        self.assertIn("scopeName", output)
+        self.assertEqual(list(self.base.iterdir()), [])
+
+    def test_new_rejects_invalid_scope_name(self):
+        code, output = self.new("--parent", "purpose://root", "--scope", "service",
+                                "--scope-name", "unknown")
+        self.assertEqual(code, 1, output)
+        self.assertIn("scopeName", output)
+
+    def test_new_rejects_scope_name_for_unnamed_scope(self):
+        code, output = self.new("--parent", "purpose://root", "--scope", "protocol",
+                                "--scope-name", "gui")
+        self.assertEqual(code, 1, output)
+        self.assertIn("skal ikke ha scopeName", output)
+
+    def test_new_legacy_scope_name_cannot_be_overridden(self):
+        code, output = self.new("--parent", "purpose://root", "--scope", "korr",
+                                "--scope-name", "gui")
+        self.assertEqual(code, 1, output)
+        self.assertIn("scopeName", output)
+
+    def test_new_normalizes_parent(self):
+        code, output = self.new("--parent", "  purpose://candidate.root). ", "--scope", "prot")
+        self.assertEqual(code, 0, output)
+        self.assertEqual(self.row()["parentRef"], "purpose://root")
+
+    def test_new_follows_parent_alias_and_retirement(self):
+        nodes = [dict(purposeRef="purpose://old", formerRefs=["purpose://alias"],
+                      status="retired", replacedBy="purpose://root"),
+                 dict(purposeRef="purpose://root", status="active", scope="commons")]
+        with patch.object(pn, "load_registry", return_value=nodes):
+            code, output = self.new("--parent", "purpose://alias", "--scope", "prot")
+        self.assertEqual(code, 0, output)
+        self.assertEqual(self.row()["parentRef"], "purpose://root")
+
+    def test_new_reports_unknown_parent_notation_code(self):
+        code, output = self.new("--parent", "purpose://wp1-does-not-exist", "--scope", "prot")
+        self.assertEqual(code, 1, output)
+        self.assertIn("unknown:", output)
+        self.assertEqual(list(self.base.iterdir()), [])
+
+    def test_new_reports_invalid_parent_notation_code(self):
+        code, output = self.new("--parent", "purpose://Invalid/parent", "--scope", "prot")
+        self.assertEqual(code, 1, output)
+        self.assertIn("bad-syntax:", output)
+
+    def test_new_uses_validate_node_before_creating_files(self):
+        with patch.object(pn.Notation, "validate_node", return_value=["node-rejected"]) as check:
+            code, output = self.new("--parent", "purpose://root", "--scope", "prot")
+        self.assertEqual(code, 1, output)
+        check.assert_called_once()
+        self.assertEqual(check.call_args.args[0]["status"], "candidate")
+        self.assertIn("node-rejected", output)
+        self.assertEqual(list(self.base.iterdir()), [])
+
+    def test_new_rejects_scope_broader_than_parent(self):
+        nodes = [dict(purposeRef="purpose://wp1-parent", scope="protocol")]
+        with patch.object(pn, "load_registry", return_value=nodes):
+            code, output = self.new("--parent", "purpose://wp1-parent", "--scope", "commons")
+        self.assertEqual(code, 1, output)
+        self.assertIn("bredere enn forelderens", output)
+
+    def test_validate_requires_parent(self):
+        self.spec(parent="")
+        self.assertIn("parentRef", "\n".join(self.errors()))
+
+    def test_validate_rejects_unknown_parent(self):
+        self.spec(parent="purpose://wp1-does-not-exist")
+        self.assertIn("parentRef", "\n".join(self.errors()))
+
+    def test_validate_requires_scope(self):
+        self.spec(scope="")
+        self.assertIn("scope", "\n".join(self.errors()))
+
+    def test_validate_rejects_invalid_scope(self):
+        self.spec(scope="planet")
+        self.assertIn("scope", "\n".join(self.errors()))
+
+    def test_validate_rejects_invalid_scope_name(self):
+        self.spec(scope="service", scope_name="unknown")
+        self.assertIn("scopeName", "\n".join(self.errors()))
+
+    def test_validate_checks_scope_rank(self):
+        nodes = [dict(purposeRef="purpose://wp1-parent", scope="protocol")]
+        with patch.object(pn, "load_registry", return_value=nodes):
+            self.spec(parent="purpose://wp1-parent", scope="commons")
+            self.assertIn("bredere enn forelderens", "\n".join(self.errors()))
+            self.spec(parent="purpose://wp1-parent", scope="protocol")
+            self.assertEqual(self.errors(), [])
+            self.spec(parent="purpose://wp1-parent", scope="service", scope_name="gui")
+            self.assertEqual(self.errors(), [])
+
+    def test_validate_old_task_fails_but_global_does_not_scan_tasks(self):
+        (self.base / "FORMAALSSPEC.md").write_text("# Gammel PDD\n", encoding="utf-8")
+        self.assertTrue(self.errors())
+        with patch.object(dev, "validate_taskdir", side_effect=AssertionError("global scanned tasks")):
+            # Real global validation has known unrelated errors; it must not scan PDDs.
+            code, output = self.cli("validate")
+        self.assertIn("Book 23-noder", output)
+        self.assertNotIn("FORMAALSSPEC", output)
+
+    def test_validate_requires_spec_file(self):
+        self.assertIn("FORMAALSSPEC.md", "\n".join(self.errors()))
+
+    def test_validate_cannot_borrow_fields_from_later_section(self):
+        path = self.spec(parent="", scope="")
+        path.write_text(path.read_text() + "\n| purposeRef | parentRef | scope |\n"
+                        "|---|---|---|\n| purpose://elsewhere | purpose://root | protocol |\n")
+        errors = "\n".join(self.errors())
+        self.assertIn("parentRef", errors)
+        self.assertIn("scope", errors)
+
+    def test_validate_reads_root_not_child(self):
+        path = self.spec(parent="", scope="")
+        text = path.read_text()
+        root = next(line for line in text.splitlines() if line.startswith("| purpose://wp1-example |"))
+        child = "| purpose://wp1-example.child | Child | purpose://wp1-example | protocol | | Child | unittest | candidate |"
+        path.write_text(text.replace(root, child + "\n" + root))
+        errors = "\n".join(self.errors())
+        self.assertIn("parentRef", errors)
+        self.assertIn("scope", errors)
+
+
+class Lookup(unittest.TestCase):
+    def test_lessons_filter_tags_despite_shared_purpose(self):
+        lessons = {"lessons": [
+            dict(lessonRef="hit", tags=["validation"], purposeRefs=["purpose://quality"]),
+            dict(lessonRef="miss", tags=["unrelated"], purposeRefs=["purpose://quality"])]}
+        hits = dev.matching_lessons(lessons, {"validation"}, set(), {"purpose://quality"})
+        self.assertEqual([l["lessonRef"] for l in hits], ["hit"])
+
+    def test_lessons_filter_surfaces(self):
+        lessons = {"lessons": [dict(lessonRef="explicit", tags=[], surfaces=["binding"]),
+                                dict(lessonRef="tagged", tags=["binding"]),
+                                dict(lessonRef="miss", tags=[], surfaces=["web"])]}
+        hits = dev.matching_lessons(lessons, set(), {"binding"}, set())
+        self.assertEqual([l["lessonRef"] for l in hits], ["explicit", "tagged"])
+
+    def test_kb_matches_comma_separated_tags(self):
+        kb, _, _ = dev.load_all()
+        hits = dev.kb_matches(kb, {"purpose,validation,agent-job,catalog,matcher"})
+        self.assertIn("purpose://validation", {n["purposeRef"] for n in hits})
+
+    def test_lookup_cli_filters_lessons_and_supplies_parents(self):
+        out = io.StringIO()
+        with contextlib.redirect_stdout(out):
+            code = dev.main(["lookup", "--tags", "purpose,validation,agent-job,catalog,matcher",
+                             "--surfaces", "cell,scaffold,binding,python,codex"])
+        self.assertEqual(code, 0)
+        text = out.getvalue()
+        self.assertIn("- purpose://validation [", text)
+        _, _, ls = dev.load_all()
+        terms = {"purpose", "validation", "agent-job", "catalog", "matcher",
+                 "cell", "scaffold", "binding", "python", "codex"}
+        expected = {l["lessonRef"] for l in ls["lessons"]
+                    if (set(l.get("tags", [])) | set(l.get("surfaces", []))) & terms}
+        actual = {l["lessonRef"] for l in ls["lessons"] if "* " + l["lessonRef"] + " (" in text}
+        self.assertEqual(actual, expected)
+        self.assertGreater(len(actual), 0)
+        self.assertLess(len(actual), len(ls["lessons"]))
+
+    def test_lookup_uses_surfaces_for_parent_suggestions(self):
+        text = dev.lookup([], ["validation"])
+        self.assertIn("- purpose://validation [", text)
+
+
+if __name__ == "__main__":
+    unittest.main()
```
