#!/bin/bash
# Losen -> Codex jobbkø. Kjøres av launchd hvert 60. sekund.
# Kan KUN kjøre `codex exec` med en promptfil, eller et navngitt skript (se LES_MEG). Ingen vilkårlig shell.
#
# BANER (28.09): hver mappe `inbox/` og `inbox-<navn>/` er en egen bane. Banene kjører parallelt i
# samme runner-prosess; innen én bane kjøres én jobb om gangen, alfabetisk, og mappen leses på nytt
# før hver jobb (en ny a0-jobb kommer altså foran resten).
# TILSYN (02.10): en bane lever bare så lenge innboksen dens har en jobb. Hovedprosessen ser etter
# hvert TILSYN-sekund og starter en bane for hver innboks som har en ventende jobb og ingen levende
# bane. Runneren avslutter når ingen bane lever og ingen jobb venter. Se «TILSYN» nederst.
# Regel: to baner skal aldri jobbe i samme arbeidstre/gren. Se LES_MEG.md, «Baner».
set -u
export PATH="/Users/kjetil/.local/bin:/usr/bin:/bin:/usr/sbin:/sbin:/usr/local/bin:/opt/homebrew/bin:$PATH"
# Overstyringene finnes bare for testing av en kopi av runneren (LES_MEG punkt 8); launchd setter dem ikke.
ROOT="${LOSEN_QUEUE_ROOT:-/Users/kjetil/Build/Digipomps/HAVEN}"
Q="$ROOT/_losen-queue"
CODEX="${LOSEN_QUEUE_CODEX:-/Users/kjetil/.local/bin/codex}"
# 2026-12-02 (PDD_jobber-i-utviklerbenken, WP2): modus «claude» kjører Claude Code. Krever alltid en jobbtillatelse.
CLAUDE="${LOSEN_QUEUE_CLAUDE:-/Users/kjetil/.local/bin/claude}"
PYTHON="${LOSEN_QUEUE_PYTHON:-/usr/bin/python3}"
TILSYN="${LOSEN_QUEUE_TILSYN:-10}"          # sekunder mellom hver gang tilsynet ser etter jobber
HJERTESLAG="${LOSEN_QUEUE_HJERTESLAG:-30}"  # sekunder mellom hvert slag på låsen
# 2026-10-03 (Losen): runneren avslutter IKKE lenger når codex-binæren mangler. 03.10 10:48Z forsvant
# /Users/kjetil/.local/bin/codex, og linjen som sto her («codex mangler … exit 0») stanset hele køen, også
# skript-jobber som ikke bruker codex. Nå sjekkes binæren per jobb i kjoer_jobb: en Codex-jobb holdes tilbake
# som <id>.job.hold, en skript-jobb kjører som før.

# nullglob MAA staa foer laasesjekken under: uten den utvider «running/*.job» seg
# til sitt eget moenster naar mappen er tom, loekken kjoerer én gang, og «ingen jobb
# i gang» blir feil. Maalt 30.09 paa en kopi av runneren: den overtok ikke en 15 min
# gammel laas selv om running/ var tom.
shopt -s nullglob

# én runner om gangen — mkdir er atomisk og finnes på macOS (flock gjør ikke)
LOCKDIR="$Q/.lock.d"
if ! mkdir "$LOCKDIR" 2>/dev/null; then
  # Foreldet lås? TO betingelser, ikke én.
  #
  # Køen har stanset stille to ganger på to dager på en lås ingen ryddet: 29.09
  # 23:45 etter `gh run watch`, og 30.09 14:31. Begge ganger var `running/` tom og
  # ingen `.bane-*.opptatt` fantes — altså levde ingen jobb — men alderskravet på
  # to timer gjorde at ingen ny runner slapp til, og køen stod til et menneske
  # flyttet låsen for hånd. To timers stillhet på en demodag er for dyrt.
  #
  # Alder alene er likevel ikke nok til å senke grensen: en runner på en Mac som
  # sover ser gammel ut uten å være død (Mac-en sov to ganger 30.09). Derfor kreves
  # begge: låsen må være gammel OG ingen jobb må være i gang. Det er nøyaktig det
  # mennesket sjekker for hånd, skrevet ned. En levende runner holder dessuten
  # låsen fersk med hjerteslaget nedenfor, så «gammel» betyr nå virkelig forlatt.
  ingen_jobb=1
  for m in "$Q"/running/*.job "$Q"/.bane-*.opptatt; do ingen_jobb=""; break; done
  if [ -n "$ingen_jobb" ] && [ -d "$LOCKDIR" ] \
     && [ -z "$(find "$LOCKDIR" -maxdepth 0 -mmin -10 2>/dev/null)" ]; then
    echo "$(date -u +%FT%TZ) foreldet laas (eldre enn 10 min, ingen jobb i gang) — overtar" >> "$Q/logs/runner.log"
    rmdir "$LOCKDIR" 2>/dev/null && mkdir "$LOCKDIR" 2>/dev/null || exit 0
  else
    exit 0
  fi
fi
# Opptatt- og stanset-markører fra en tidligere runner er foreldet: bare én runner lever om gangen.
rm -f "$Q"/.bane-*.opptatt "$Q"/.bane-*.stanset "$Q"/.tilsyn-pider 2>/dev/null
# Puls: tidspunktet for siste runner-start. Før 02.10 skrev hver start en «BANER startet»-linje i
# loggen, også når ingenting ventet, og den linjen var eneste tegn på at launchd fortsatt tikket.
# Nå startes en bane bare når det finnes en jobb til den, så pulsen står her:
#   ls -l /Users/kjetil/Build/Digipomps/HAVEN/_losen-queue/logs/.runner-puls
touch "$Q/logs/.runner-puls" 2>/dev/null
# FEIING (11.12, HD-0663 WP4): TTL for arkivet (`arkiv/<bane>/<id>/`). Varsel i `varsel/` (leses av agentens «Trenger deg»)
# 27 dager etter arkivering, sletting etter 30. ko.py gjør dette høyst én gang i timen (logs/.ko-feiet), så kallet her
# koster nesten ingenting de andre 59 minuttene. Levetid 60 s. En feil i feiingen stopper aldri køen.
if [ -f "$Q/verktoy/ko.py" ]; then
  perl -e 'alarm 60; exec @ARGV' "$PYTHON" -I "$Q/verktoy/ko.py" --ko "$Q" feie --som runner --hoyst-hver 3600 >> "$Q/logs/ko-feiing.log" 2>&1 || true
fi

# Hjerteslag: en levende runner holder låsen fersk, også midt i en jobb som tar en
# time. Uten dette måtte aldersgrensen være lengre enn den lengste jobben, og da er
# en forlatt lås usynlig i timevis. Slaget skriver ingenting i loggen — bare
# overtakelsen over er verdt en linje.
# 02.10: slaget stanser også når hovedprosessen er borte (kill -0 $$; i en subshell er $$ fortsatt
# hovedprosessens pid). Uten det ville et hjerte som overlevde en drept runner holdt låsen fersk for
# alltid, og regelen «gammel lås OG ingen jobb» over ville aldri slått til.
( while :; do sleep "$HJERTESLAG"; [ -d "$LOCKDIR" ] || exit 0; kill -0 $$ 2>/dev/null || exit 0; touch "$LOCKDIR" 2>/dev/null || exit 0; done ) &
HJERTE=$!
trap 'kill "$HJERTE" 2>/dev/null; rm -f "$Q"/.bane-*.opptatt "$Q"/.bane-*.stanset "$Q"/.tilsyn-pider 2>/dev/null; rmdir "$LOCKDIR" 2>/dev/null' EXIT


# kjoer_jobb <jobbfil> <bane>: én jobb, samme regler som før baner fantes.
kjoer_jobb() {
  job="$1"; BANE="$2"
  INBOX=$(dirname "$job")
  id=$(basename "$job" .job)
  prompt="$INBOX/$id.prompt.md"
  # avvis(): flytter BEGGE jobbfilene (job + prompt, hvis den finnes) til done/.
  # Feilen 9. sept.: en avvist jobb flyttet bare .job, og en foreldreløs
  # .prompt.md ble liggende usynlig i inbox/ uten at noen oppdaget det.
  avvis() {
    mv "$job" "$Q/done/$id.job.AVVIST"
    [ -f "$prompt" ] && mv "$prompt" "$Q/done/$id.prompt.md.AVVIST"
    [ -f "$INBOX/$id.meta.json" ] && mv "$INBOX/$id.meta.json" "$Q/done/$id.meta.json.AVVIST"
    echo "$(date -u +%FT%TZ) $id avvist: $1" >> "$Q/logs/runner.log"
  }
  # job-format: linje 1 = cwd (relativ til ROOT), linje 2 = sandbox, resten ignoreres
  cwd_rel=$(sed -n '1p' "$job")
  sandbox=$(sed -n '2p' "$job")
  outpath=$(sed -n '3p' "$job")          # valgfri: erklært leveransesti, relativt HAVEN-rot
  # workspace-write-net = workspace-write + nett for NETTOPP denne jobben, via
  # codex sin egen per-kjoering-overstyring (-c sandbox_workspace_write.network_access).
  # Global ~/.codex/config.toml roeres ikke, saa ingen annen codex-oekt paavirkes.
  # Bekreftet 2026-09-17 mot codex-cli 0.154.0-alpha.6.2 sin egen dokumentasjon.
  # skript = kjoer EN navngitt fil under HAVEN-Deploy/_handoff/**.sh, uten codex.
  case "$sandbox" in read-only|workspace-write|workspace-write-net|skript|claude) ;; *) sandbox=read-only ;; esac
  # Ingen bash-arrays her: macOS /bin/bash er 3.2, og "${arr[@]}" paa en TOM
  # array med `set -u` er en fatal feil der. Den feilen drepte runneren
  # 17.9 kl. 10:21 og stanset Kjetils verk-render foer den fikk kjoert.
  CODEX_SANDBOX="$sandbox"; CODEX_NET=""; SKRIVER=0
  case "$sandbox" in
    workspace-write)     SKRIVER=1 ;;
    workspace-write-net) SKRIVER=1; CODEX_SANDBOX=workspace-write; CODEX_NET=1 ;;
    skript)              SKRIVER=1 ;;
    claude)              SKRIVER=1 ;;
  esac
  [ -z "${cwd_rel// }" ] && cwd_rel="."  # tom linje 1 = HAVEN-rot
  # cwd må ligge under ROOT
  cwd="$ROOT/${cwd_rel#/}"
  cwd=$(cd "$cwd" 2>/dev/null && pwd -P) || { avvis "ugyldig cwd"; return 0; }
  case "$cwd" in "$ROOT"*) ;; *) avvis "cwd utenfor HAVEN"; return 0 ;; esac
  # PREFLIGHT: erklært leveransesti må ligge under cwd og kreve skrivetilgang.
  # Tre jobbspesifikasjonsfeil 3.-4. sept. hadde alle denne formen — se LES_MEG.
  # Merk: leveransestien er relativ til HAVEN-ROTEN, ikke til cwd — skriv den
  # derfor som "<cwd_rel>/…", ikke bare "…" (feilen som utløste denne fiksen).
  if [ -n "${outpath// }" ]; then
    outabs="$ROOT/${outpath#/}"
    outdir=$(dirname "$outabs")
    if [ "$SKRIVER" != "1" ]; then
      avvis "leveransesti erklaert men sandbox=$sandbox"
      return 0
    fi
    case "$outdir/" in "$cwd"/*) ;; *)
      avvis "leveransesti $outpath ligger utenfor cwd $cwd"
      return 0 ;;
    esac
    mkdir -p "$outdir" 2>/dev/null
  fi

  [ -f "$prompt" ] || { avvis "mangler promptfil"; return 0; }

  # 2026-10-03 (Losen): mangler codex-binæren, holdes Codex-jobben tilbake i sin innboks som <id>.job.hold
  # (prompten blir liggende ved siden av); fjern .hold når binæren er tilbake. Skript-jobber berøres ikke.
  if [ "$sandbox" = "claude" ] && [ ! -x "$CLAUDE" ]; then
    mv "$job" "$INBOX/$id.job.hold"
    echo "$(date -u +%FT%TZ) $id CLAUDE MANGLER ($CLAUDE): holdt tilbake som $id.job.hold" >> "$Q/logs/runner.log"
    return 0
  fi
  if [ "$sandbox" != "skript" ] && [ "$sandbox" != "claude" ] && [ ! -x "$CODEX" ]; then
    mv "$job" "$INBOX/$id.job.hold"
    echo "$(date -u +%FT%TZ) $id CODEX MANGLER ($CODEX): holdt tilbake som $id.job.hold; skript-jobber kjoerer som foer" >> "$Q/logs/runner.log"
    return 0
  fi

  # skript-jobber: linje 5 er stien til skriptet, relativt HAVEN-rot. Bare
  # filer under HAVEN-Deploy/_handoff/ som slutter paa .sh kan kjoeres, og
  # bare naar de finnes. Ingen fri kommandostreng finnes i jobbformatet.
  SKRIPT=""; SKRIPT_ARG=""
  if [ "$sandbox" = "skript" ]; then
    [ -n "${outpath// }" ] || { avvis "skript-jobb uten leveransesti paa linje 3"; return 0; }
    s_rel=$(sed -n '5p' "$job")
    SKRIPT_ARG=$(sed -n '6p' "$job")
    case "$s_rel" in
      *..*)                        avvis "skriptsti med .. er ikke tillatt: $s_rel"; return 0 ;;
      HAVEN-Deploy/_handoff/*.sh)  ;;
      *)                           avvis "skriptsti utenfor HAVEN-Deploy/_handoff/**.sh: $s_rel"; return 0 ;;
    esac
    SKRIPT="$ROOT/$s_rel"
    [ -f "$SKRIPT" ] || { avvis "skriptet finnes ikke: $s_rel"; return 0; }
    # Byggevakt (Kjetil 03.12: ingen kaskade av tillatelsesdialoger). Byggestier rett på /Volumes/Backup gir én TCC-dialog per
    # kjørbar fil under launchd; bygg skal på /Volumes/HavenBygg (LES_MEG «Byggevolum»). Avviser skript som setter TMPDIR,
    # scratch, cache eller DerivedData rett under /Volumes/Backup. Linjer med «backup-lesing-ok» er unntatt (bare lesing).
    if grep -vE 'backup-lesing-ok' "$SKRIPT" | grep -qE '(TMPDIR|CACHE_ROOT|CACHE_PATH|scratch|derivedDataPath|DerivedData|^[[:space:]]*(B|W|BUILD|WORK)=)[^#]*/Volumes/Backup'; then
      avvis "byggesti rett på /Volumes/Backup (gir TCC-dialoger); bruk /Volumes/HavenBygg, se LES_MEG «Byggevolum»"; return 0
    fi
  fi

  # TILLATELSE (2026-12-02, PDD_jobber-i-utviklerbenken WP2): linje 7 kan være «tillatelse=<fil>.json»,
  # en fil i $Q/tillatelser/. Claude-jobber MÅ ha en. Finnes linjen, sjekkes den av tillatelse_sjekk.py:
  # jobb-id, modus, bane, arbeidsmappe, utløp, tilbaketrekking og avtrykket av omfanget. Nei → avvist, ingenting startes.
  # Nett (workspace-write-net) med tillatelse krever i tillegg et ja for akkurat dette steget: $Q/tillatelser/nett-ja/<id>.
  # Jobber uten linje 7 (alle fra før) kjører som før.
  GRANT_ID=""; GRANT_MAX=""
  t_linje=$(sed -n '7p' "$job")
  t_fil=""
  case "$t_linje" in tillatelse=*) t_fil="${t_linje#tillatelse=}" ;; esac
  if [ "$sandbox" = "claude" ] && [ -z "$t_fil" ]; then avvis "claude-jobb uten tillatelse paa linje 7"; return 0; fi
  if [ -n "$t_fil" ]; then
    case "$t_fil" in
      */*|*..*|'') avvis "tillatelse: ugyldig filnavn $t_fil"; return 0 ;;
      *.json) ;;
      *) avvis "tillatelse: ugyldig filnavn $t_fil"; return 0 ;;
    esac
    t_svar=$("$PYTHON" -I "$Q/tillatelse_sjekk.py" "$Q/tillatelser/$t_fil" "$id" "$sandbox" "$BANE" "$cwd" "$Q/tillatelser/nett-ja" 2>&1)
    t_rc=$?
    if [ "$t_rc" != "0" ]; then avvis "tillatelse: $(echo "$t_svar" | head -1)"; return 0; fi
    GRANT_ID=$(echo "$t_svar" | head -1 | awk '{print $2}')
    GRANT_MAX=$(echo "$t_svar" | head -1 | awk '{print $3}')
  fi

  # RESERVASJON (2026-11-22, Deploy, HD-0402 Q1): finnes $Q/RESERVASJON, kan bare jobben med id lik linje 1
  # starte, uansett bane. Andre jobber legges til side som <id>.job.hold.RESERVERT i sin innboks (ingen sletting).
  # Kontrollen gjøres FØR og ETTER flyttingen til running/. Utsteder skriver RESERVASJON og leser deretter running/:
  # en jobb som flyttet seg inn før reservasjonen ble skrevet, ligger da i running/ og er synlig for utstederen;
  # en som flytter seg inn etter, ser reservasjonen i etterkontrollen og føres tilbake før den starter.
  reservert() { [ -f "$Q/RESERVASJON" ] && [ "$(sed -n '1p' "$Q/RESERVASJON" 2>/dev/null)" != "$id" ]; }
  if reservert; then
    mv -n "$job" "$INBOX/$id.job.hold.RESERVERT"
    echo "$(date -u +%FT%TZ) $id RESERVERT for $(sed -n '1p' "$Q/RESERVASJON" 2>/dev/null): holdt tilbake før start, bane=$BANE" >> "$Q/logs/runner.log"
    return 0
  fi
  # META (11.12, HD-0663): <id>.meta.json (rang, ankomst, eier) følger jobben til running/ og done/, og tilbake ved hold.
  [ -f "$INBOX/$id.meta.json" ] && mv "$INBOX/$id.meta.json" "$Q/running/$id.meta.json"
  mv "$job" "$Q/running/$id.job"; mv "$prompt" "$Q/running/$id.prompt.md"
  if reservert; then
    [ -f "$Q/running/$id.meta.json" ] && mv -n "$Q/running/$id.meta.json" "$INBOX/$id.meta.json"
    mv -n "$Q/running/$id.prompt.md" "$INBOX/$id.prompt.md"; mv -n "$Q/running/$id.job" "$INBOX/$id.job.hold.RESERVERT"
    echo "$(date -u +%FT%TZ) $id RESERVERT for $(sed -n '1p' "$Q/RESERVASJON" 2>/dev/null): tilbakeført fra running/ før start, bane=$BANE" >> "$Q/logs/runner.log"
    return 0
  fi
  # Nett og skript skal aldri skje stille: begge staar i runner.log.
  echo "$(date -u +%FT%TZ) START $id bane=$BANE cwd=$cwd sandbox=$sandbox NETT=$([ -n "$CODEX_NET" ] && echo JA || echo nei)${SKRIPT:+ SKRIPT=$SKRIPT}${GRANT_ID:+ TILLATELSE=$GRANT_ID}" >> "$Q/logs/runner.log"

  # Vaktbikkje: linje 4 kan sette vegg-klokke-grense i minutter (standard 90).
  # 17.9 hang `docker ps` i en jobb i 49 minutter; launchd starter ikke en ny
  # runner mens den gamle lever, saa foreldet-laas-regelen biter ikke da.
  frist=$(sed -n '4p' "$Q/running/$id.job" 2>/dev/null)
  case "${frist:-}" in ''|*[!0-9]*) frist=90 ;; esac
  # Tillatelsens lengste steg er et tak, aldri en forlengelse.
  if [ -n "$GRANT_MAX" ] && [ "$GRANT_MAX" -lt "$frist" ] 2>/dev/null; then frist="$GRANT_MAX"; fi

  # Skrivetak 2 GiB per fil for skript-jobber (ulimit -f): 26.09 skrev natt-inventar 52 GB i én fil
  # (stdout og skriptets egen utfil var samme fil, og skriptet cat-et den) og fylte Mac-disken.
  # Se HAVEN-Deploy/lessons/L-2026-09-26-mac-disk-full-stanser-koeen-stille.json.
  # 2026-09-29 (Losen): bare MYKT tak (-S). Et hardt tak stoppet «swift test» for CellProtocol
  # («Filesize limit exceeded», exit 153) i HAVEN-Deploy/_handoff/LANDING/land-cellprotocol.sh, og kunne ikke
  # heves av skriptet. Byggeskript som trenger det, hever det mykt taket selv, eksplisitt og med begrunnelse.
  # TTL (Kjetil 2026-12-03: «ALLE prosesser dere starter må ha en time to live»). Alle prosesser jobben starter arver
  # HAVEN_JOB_ID og HAVEN_JOB_DEADLINE (epoke-sekunder). Etter jobben, og ved vaktbikkje, ryddes alt som fortsatt lever med
  # denne jobb-id-en i miljøet, eller som ble sett som etterkommer av jobben mens den kjørte (også om det er koblet fra med nohup/setsid).
  export HAVEN_JOB_ID="$id" HAVEN_JOB_DEADLINE=$(( $(date +%s) + frist*60 ))
  ETTERK="$Q/logs/$id.etterkommere"; : > "$ETTERK"
  if [ "$sandbox" = "skript" ]; then
    # Linje 1 i jobbfila gjelder ogsaa for skript: uten cd arver skriptet
    # launchd sin cwd (/), og et skript som gjoer ROOT="$(pwd)" ender paa
    # //PalazzoScaffold. Det skjedde i pz12 foerste gang.
    if [ -n "${SKRIPT_ARG// }" ]; then
      ( ulimit -S -f 2097152 && cd "$cwd" && bash "$SKRIPT" "$SKRIPT_ARG" > "$ROOT/${outpath#/}" 2>&1 ) &
    else
      ( ulimit -S -f 2097152 && cd "$cwd" && bash "$SKRIPT" > "$ROOT/${outpath#/}" 2>&1 ) &
    fi
  elif [ "$sandbox" = "claude" ]; then
    # Claude Code uten skall og uten nett: bare lese, søke og redigere filer i arbeidsmappen.
    # Overleveringspakken (HAVEN_JOB_HANDOVER) er prompten selv; jobb-id og tillatelse står i miljøet.
    ( cd "$cwd" && HAVEN_JOB_ID="$id" HAVEN_JOB_GRANT="$GRANT_ID" HAVEN_JOB_HANDOVER="$Q/running/$id.prompt.md" \
        "$CLAUDE" -p "$(cat "$Q/running/$id.prompt.md")" --permission-mode acceptEdits \
        --allowedTools "Read,Edit,Write,Glob,Grep" --disallowedTools "Bash,WebFetch,WebSearch" --output-format text \
        > "$Q/done/$id.svar.md" 2> "$Q/logs/$id.stderr.log" ) &
  elif [ -n "$CODEX_NET" ]; then
    ( "$CODEX" exec --sandbox "$CODEX_SANDBOX" -c 'sandbox_workspace_write.network_access=true' \
        --skip-git-repo-check -C "$cwd" "$(cat "$Q/running/$id.prompt.md")" \
        > "$Q/done/$id.svar.md" 2> "$Q/logs/$id.stderr.log" ) &
  else
    ( "$CODEX" exec --sandbox "$CODEX_SANDBOX" \
        --skip-git-repo-check -C "$cwd" "$(cat "$Q/running/$id.prompt.md")" \
        > "$Q/done/$id.svar.md" 2> "$Q/logs/$id.stderr.log" ) &
  fi
  CHILD=$!
  ( while kill -0 "$CHILD" 2>/dev/null; do
      ny="$CHILD"; alle=""
      while [ -n "$ny" ]; do alle="$alle $ny"; ny=$(for p in $ny; do pgrep -P "$p" 2>/dev/null; done | tr '\n' ' '); done
      for p in $alle; do [ "$p" = "$CHILD" ] && continue; l=$(ps -o lstart= -p "$p" 2>/dev/null); [ -n "$l" ] && echo "$p|$l"; done >> "$ETTERK"
      sleep 15
    done ) &
  SPOR=$!
  ( sleep $((frist*60))
    if kill -0 "$CHILD" 2>/dev/null; then
      echo "$(date -u +%FT%TZ) $id VAKTBIKKJE: over ${frist} min, avslutter jobben" >> "$Q/logs/runner.log"
      kill -TERM -"$CHILD" 2>/dev/null || kill -TERM "$CHILD" 2>/dev/null
      sleep 20
      kill -KILL -"$CHILD" 2>/dev/null || kill -KILL "$CHILD" 2>/dev/null
    fi ) &
  WATCH=$!
  wait "$CHILD"; rc=$?
  kill "$WATCH" 2>/dev/null
  kill "$SPOR" 2>/dev/null
  # Rydd etterlatte prosesser fra jobben (TTL). Gjenbrukte pid-er skånes: start-tiden må være den som ble sett.
  rester=""
  selv=$(exec sh -c 'echo $PPID')   # denne (bane-)prosessen; bash 3.2 har ikke BASHPID
  for p in $(ps -Eww -axo pid=,command= 2>/dev/null | grep -E "HAVEN_JOB_ID=$id( |\$)" | awk '{print $1}'); do [ "$p" != "$$" ] && [ "$p" != "$selv" ] && rester="$rester $p"; done
  for linje in $(sort -u "$ETTERK" 2>/dev/null | tr ' ' '_'); do p="${linje%%|*}"; l="${linje#*|}"; [ "$(ps -o lstart= -p "$p" 2>/dev/null | tr ' ' '_')" = "$l" ] && rester="$rester $p"; done
  rester=$(echo $rester | tr ' ' '\n' | sort -u | tr '\n' ' ')
  # Aldri systemhjelpere: 03.12 ryddet TTL diskimagesiod/DiskArbitrationAgent som jobben hadde fått startet via hdiutil, og byggevolumet hang.
  rester=$(for p in $rester; do c=$(ps -o comm= -p "$p" 2>/dev/null); case "$c" in (/usr/libexec/*|/System/*|/usr/sbin/*|/sbin/*|/Library/Apple/*|*diskimage*|*DiskArbitration*|*hdiutil*|'') ;; (*) echo "$p" ;; esac; done | tr '\n' ' ')
  if [ -n "${rester// }" ]; then
    kill -TERM $rester 2>/dev/null; sleep 5; kill -KILL $rester 2>/dev/null
    echo "$(date -u +%FT%TZ) $id TTL: ryddet etterlatte prosesser:$rester" >> "$Q/logs/runner.log"
  fi
  unset HAVEN_JOB_ID HAVEN_JOB_DEADLINE
  # STOPP (11.12, HD-0663): `verktoy/ko.py stopp <id>` skriver $Q/stopp/<id> og avslutter jobbens prosesser. Da legges
  # jobben tilbake i sin innboks som <id>.job.hold.STOPPET (prompt og meta ved siden av), ikke i done/. Svaret så langt
  # flyttes til logs/<id>.svar-stoppet.md, og stoppfila til logs/<id>.stoppet.json.
  if [ -f "$Q/stopp/$id" ]; then
    [ -f "$Q/done/$id.svar.md" ] && mv "$Q/done/$id.svar.md" "$Q/logs/$id.svar-stoppet.md"
    [ -f "$Q/running/$id.meta.json" ] && mv "$Q/running/$id.meta.json" "$INBOX/$id.meta.json"
    mv "$Q/running/$id.prompt.md" "$INBOX/$id.prompt.md"; mv "$Q/running/$id.job" "$INBOX/$id.job.hold.STOPPET"
    mv "$Q/stopp/$id" "$Q/logs/$id.stoppet.json"
    echo "$(date -u +%FT%TZ) $id STOPPET (rc=$rc): lagt tilbake som $id.job.hold.STOPPET, bane=$BANE" >> "$Q/logs/runner.log"
    return 0
  fi
  # 2026-09-29 (Losen): tom Codex-kvote. `codex exec` svarer straks «You’ve hit your usage limit … try again at …».
  # Før dette ble jobben flyttet til done/ som om den var kjørt, og 29.09 11:30Z brant fire jobber på fire minutter.
  # Nå legges jobben tilbake i sin innboks som <id>.job.hold (prompten ved siden av); fjern .hold når kvoten er tilbake.
  # 2026-09-30 (Losen): sjekk bare Codex' egen feillinje på slutten av stderr. Codex skriver også innholdet i filer den
  # leser til stderr; 29.09 17:56Z leste A1-jobben en STATUS.md som siterte feilmeldingen, og ble holdt tilbake etter 4 t arbeid.
  if [ "$sandbox" != "skript" ] && [ "$sandbox" != "claude" ] && tail -n 30 "$Q/logs/$id.stderr.log" 2>/dev/null | grep -q "^ERROR: .*hit your usage limit"; then
    [ -f "$Q/running/$id.meta.json" ] && mv "$Q/running/$id.meta.json" "$INBOX/$id.meta.json"
    mv "$Q/running/$id.prompt.md" "$INBOX/$id.prompt.md"; mv "$Q/running/$id.job" "$INBOX/$id.job.hold"
    rm -f "$Q/done/$id.svar.md"
    echo "$(date -u +%FT%TZ) $id KVOTE TOM ($(tail -n 30 "$Q/logs/$id.stderr.log" | grep "^ERROR: " | grep -o 'try again at [^.]*' | head -1)): lagt tilbake som $id.job.hold" >> "$Q/logs/runner.log"
    return 0
  fi
  if [ "$sandbox" = "skript" ]; then cp "$ROOT/${outpath#/}" "$Q/done/$id.svar.md" 2>/dev/null; fi
  echo "EXIT=$rc" >> "$Q/done/$id.svar.md"
  [ -f "$Q/running/$id.meta.json" ] && mv "$Q/running/$id.meta.json" "$Q/done/$id.meta.json"
  mv "$Q/running/$id.job" "$Q/done/$id.job"; mv "$Q/running/$id.prompt.md" "$Q/done/$id.prompt.md"
  touch "$Q/done/$id.done"
  if [ -n "${outpath// }" ]; then
    if [ -f "$ROOT/${outpath#/}" ]; then
      echo "$(date -u +%FT%TZ) $id leveranse OK: $outpath" >> "$Q/logs/runner.log"
    else
      echo "$(date -u +%FT%TZ) $id ADVARSEL: erklaert leveranse $outpath ble ikke skrevet" >> "$Q/logs/runner.log"
      echo "" >> "$Q/done/$id.svar.md"
      echo "ADVARSEL fra koeen: erklaert leveransesti $outpath finnes ikke etter kjoering." >> "$Q/done/$id.svar.md"
    fi
  fi
  echo "$(date -u +%FT%TZ) SLUTT $id" >> "$Q/logs/runner.log"
  return 0
}

# TAK OG FIFO (Deploy 08.12 tak; 09.12 FIFO etter Kjetil 13:18Z: «…ordren? …som var First In First Out»).
# En jobb starter bare når færre enn MAKS_SAMTIDIGE (fil, standard 2) jobber står i running/. Rekkefølgen er ankomsttid
# (fra 11.12: rang i <id>.meta.json, ellers jobbfilas mtime; se eldste_i), både i en bane og mellom baner: en bane får ikke plass så lenge en annen ledig bane har en eldre
# ventende jobb. Filnavn betyr ingenting for rekkefølgen. Prioritering: fila FORAN (se eldste_i). Banen «vindu» (holdejobber) er unntatt. Fila PRIORITET brukes
# ikke lenger. Før 09.12 ble jobber tatt alfabetisk i banen og banene i alfabetisk rekkefølge.
eldste_i() {   # skriver «nøkkel<TAB>sti» for den .job i mappen som skal først, ingenting hvis tom
  # RANG (11.12, HD-0663, PDD_koe-arkiv-omordne-endre G2): nøkkelen er den første av
  #   1. linjenummeret i FORAN (09.12, Kjetil 15:30Z: FIFO er standard, men det skal gå an å prioritere): linje 1 først,
  #      og alt i FORAN går foran alt annet;
  #   2. "rang" i <id>.meta.json (verktoy/ko.py flytt). Samme skala som ankomst: millisekunder siden epoken;
  #   3. "ankomstMs" i <id>.meta.json;
  #   4. jobbfilas mtime × 1000 (oppførselen før 11.12).
  # Med meta flytter verken touch eller endring av .job jobben bakover. Lavest nøkkel går først. Kontrakt:
  # CellProtocolDocuments/Deliverables/PDD_koe-arkiv-omordne-endre_2026-12-10/contract/byggeko-format.md.
  local d="$1" f m n mf best="" bm=""
  for f in "$d"/*.job; do [ -f "$f" ] || continue
    m=""
    if [ -f "$Q/FORAN" ]; then n=$(grep -nxF "$(basename "$f" .job)" "$Q/FORAN" 2>/dev/null | head -1 | cut -d: -f1); [ -n "$n" ] && m="$n"; fi
    if [ -z "$m" ]; then
      mf="${f%.job}.meta.json"
      if [ -f "$mf" ]; then
        m=$(sed -n 's/^[[:space:]]*"rang":[[:space:]]*\([0-9][0-9]*\).*/\1/p' "$mf" 2>/dev/null | head -1)
        [ -n "$m" ] || m=$(sed -n 's/^[[:space:]]*"ankomstMs":[[:space:]]*\([0-9][0-9]*\).*/\1/p' "$mf" 2>/dev/null | head -1)
      fi
      if [ -z "$m" ]; then m=$(stat -f %m "$f" 2>/dev/null) || continue; m=$((m * 1000)); fi
    fi
    if [ -z "$bm" ] || [ "$m" -lt "$bm" ]; then bm="$m"; best="$f"; fi; done
  [ -n "$best" ] && printf '%s\t%s\n' "$bm" "$best"
}
plass_ledig() {
  local b="$1" maks n f d o min andre am
  [ "$b" = vindu ] && return 0
  maks=$(tr -dc 0-9 2>/dev/null < "$Q/MAKS_SAMTIDIGE"); [ -n "$maks" ] || maks=2
  n=0; for f in "$Q"/running/*.job; do n=$((n+1)); done
  [ "$n" -lt "$maks" ] || return 1
  d="$Q/inbox-$b"; [ "$b" = a ] && d="$Q/inbox"
  min=$(eldste_i "$d" | cut -f1); [ -n "$min" ] || return 0
  for o in "$Q"/inbox "$Q"/inbox-*; do [ -d "$o" ] || continue; [ "$o" = "$d" ] && continue
    andre=a; [ "$o" = "$Q/inbox" ] || andre="${o##*/inbox-}"
    case "$andre" in vindu|''|*[!a-z0-9]*) continue;; esac
    [ -e "$Q/.bane-$andre.opptatt" ] && continue; [ -e "$Q/.bane-$andre.stanset" ] && continue
    am=$(eldste_i "$o" | cut -f1); [ -n "$am" ] || continue
    [ "$am" -lt "$min" ] && return 1
  done
  return 0
}

# kjoer_bane <innboks> <bane>: tar den eldste .job (ankomsttid), kjører den, leser mappen på nytt.
# Banen avslutter når innboksen er tom. Den venter ikke på andre baner (se TILSYN under).
kjoer_bane() {
  trap - EXIT   # bare hovedprosessen skal fjerne låsen
  innboks="$1"; bane="$2"; forrige=""
  while :; do
    neste=""
    neste=$(eldste_i "$innboks" | cut -f2-)
    [ -n "$neste" ] || break
    # Vern mot evig løkke: samme jobbfil to ganger på rad og den ligger der fortsatt.
    # Markøren hindrer tilsynet i å starte banen på nytt i denne runneren; neste runner
    # (innen 60 s) prøver én gang til, som før.
    if [ "$neste" = "$forrige" ] && [ -f "$neste" ]; then
      echo "$(date -u +%FT%TZ) bane=$bane: $(basename "$neste") ble liggende etter kjøring; stanser banen" >> "$Q/logs/runner.log"
      touch "$Q/.bane-$bane.stanset"
      break
    fi
    forrige="$neste"
    while ! plass_ledig "$bane"; do sleep 30; done
    touch "$Q/.bane-$bane.opptatt"
    kjoer_jobb "$neste" "$bane"
    rm -f "$Q/.bane-$bane.opptatt"
  done
}

# TILSYN (2026-10-02). Hovedprosessen eier banene.
#
# Før: alle banene ble startet én gang, da runneren startet. En bane med tom innboks ventet
# så lenge en ANNEN bane hadde en jobb i gang eller en ventende jobb, og avsluttet ellers.
# Det ga en vranglås, målt to ganger:
#   01.10: bane d avsluttet 11:57:57Z fordi ingenting ventet noe sted. 1,6 sekunder senere
#          kom en jobb til bane a, som fortsatt sov, våknet og kjørte den i fem timer. Jobben
#          som kom til bane d 11:59:13Z hadde ingen bane. Da bane a var ferdig 16:51:23Z, så
#          banene a, b og c «en ventende jobb i en annen bane» og ventet på den — for alltid.
#          Hjerteslaget holdt låsen fersk, så ingen ny runner slapp til. Køen sto i 19 timer.
#   02.10: samme feil med to jobber etter hverandre i bane d: d10 kjørte ferdig 12:29:24Z, bane d
#          avsluttet, d11 kom 12:29:40Z, og banene a, b og c ventet på den.
# Feilen var ikke tidsvinduet, men at en bane kunne dø mens runneren levde, uten at noen
# kunne starte den igjen. Nå finnes det én som kan: hovedprosessen ser etter hvert TILSYN-
# sekund, og hver innboks med en ventende jobb og ingen levende bane får en bane. Ingen
# bane venter på noen annen, så ingen kan vente forgjeves. En ny `inbox-<navn>/` blir også
# sett mens runneren lever; før ble den først sett av neste runner.
#
# «Lever banen?» spørres bash selv om (`jobs -pr` lister hovedprosessens egne kjørende barn),
# ikke med `kill -0`: en pid som er gjenbrukt av en fremmed prosess ville sett levende ut.
# `jobs` skrives til fil i stedet for $(…), for i en kommandosubstitusjon er det et barn som svarer.
BANER=""            # «bane:pid» for banene som lever i denne runneren
while :; do
  jobs -pr > "$Q/.tilsyn-pider" 2>/dev/null
  noe_lever=""; startet=""; pider=""; gjenlevende=""
  for d in "$Q"/inbox "$Q"/inbox-*; do
    [ -d "$d" ] || continue
    venter=""
    for f in "$d"/*.job; do venter=1; break; done
    if [ "$d" = "$Q/inbox" ]; then
      b=a
    else
      b="${d##*/inbox-}"
      case "$b" in
        ''|a|*[!a-z0-9]*)
          # Et navn banen ikke kan ha. Sies bare når noen faktisk venter der.
          [ -n "$venter" ] && echo "$(date -u +%FT%TZ) innboks avvist (navnet må være [a-z0-9], og ikke «a»): ${d##*/}" >> "$Q/logs/runner.log"
          continue ;;
      esac
    fi
    pid=""
    for e in $BANER; do [ "${e%%:*}" = "$b" ] && pid="${e##*:}"; done
    if [ -n "$pid" ] && grep -qx "$pid" "$Q/.tilsyn-pider" 2>/dev/null; then
      noe_lever=1; gjenlevende="$gjenlevende $b:$pid"
      continue
    fi
    [ -n "$venter" ] || continue
    [ -e "$Q/.bane-$b.stanset" ] && continue
    plass_ledig "$b" || { noe_lever=1; continue; }
    kjoer_bane "$d" "$b" &
    gjenlevende="$gjenlevende $b:$!"; noe_lever=1; startet="$startet $b"; pider="$pider $!"
  done
  BANER="$gjenlevende"
  [ -n "$startet" ] && echo "$(date -u +%FT%TZ) BANER startet:${startet} (pider:${pider} )" >> "$Q/logs/runner.log"
  [ -n "$noe_lever" ] || break
  sleep "$TILSYN"
done
kill "$HJERTE" 2>/dev/null
