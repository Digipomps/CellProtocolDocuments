#!/bin/bash
# PDD purposeref-paakrevd, WP6 #agentjob (HD-0540): send agentjobber gjennom MCP-inngangen til en
# haven-agentd-mcp bygd fra HavenAgentD main (med #55), med egen rot i kjøremappa. Aldri den levende agenten.
# Bygg og rot på HavenBygg. Ingen push, ingen install. Rapport til stdout.
# Bruk: agentjob-mcp.sh "<cpd-commit> <hagd-commit>"
set -u; export PATH=/usr/bin:/bin:/usr/sbin:/sbin TZ=UTC
[ $# -eq 1 ] && set -- $1
CPD="${1:?cpd-commit}"; HAGD="${2:?hagd-commit}"
V=$(bash /Users/kjetil/Build/Digipomps/HAVEN/_losen-queue/verktoy/havenbygg.sh) || { echo "$V"; exit 75; }
HAVEN=/Users/kjetil/Build/Digipomps/HAVEN
SRCREPO=$HAVEN/_worktrees/hagd-purposeref-wp5
CPDREPO=$HAVEN/_worktrees/cpd-purposeref-wp6
B=$V/purposeref-20261204; W=$B/hagd-src; RUN=$B/wp6-agentjob-$(date -u +%Y%m%dT%H%M%SZ)
mkdir -p "$RUN" "$B/tmp"
export TMPDIR=$B/tmp/ CLANG_MODULE_CACHE_PATH=$B/tmp/clang
ttl() { local n="$1"; shift; perl -e 'alarm shift; exec @ARGV' "$n" "$@"; }
# Køen setter ulimit -f 2 GiB for skript-jobber (runner.sh:242); r1 av swift build døde av «Filesize limit exceeded».
ulimit -S -f unlimited 2>/dev/null || { echo "STOPP: filstørrelsestak"; exit 75; }
echo "# WP6 #agentjob: agentjobb gjennom MCP (haven-agentd-mcp) $(date -u +%FT%TZ)"
echo "Kjøremappe: $RUN"

rm -rf "$RUN/cpd" && mkdir -p "$RUN/cpd" && git -C "$CPDREPO" archive "$CPD" Book Deliverables | tar -x -C "$RUN/cpd" \
  || { echo "STOPP: git archive $CPD feilet"; exit 2; }
export CELLPROTOCOL_DOCUMENTS_ROOT="$RUN/cpd"
echo "Register: CellProtocolDocuments $(git -C "$CPDREPO" rev-parse --short "$CPD") (CELLPROTOCOL_DOCUMENTS_ROOT=$RUN/cpd)"

[ -d "$W/.git" ] || git clone -q --no-checkout "$SRCREPO" "$W" || { echo "STOPP: klone feilet"; exit 2; }
git -C "$W" fetch -q "$SRCREPO" '+refs/heads/*:refs/remotes/kilde/*' '+refs/remotes/origin/main:refs/remotes/kilde-origin/main' \
  || { echo "STOPP: fant ikke grenene"; exit 2; }
for i in $(seq 1 120); do pgrep -qf "scratch-path $B/hagd-scratch-agentjob" || break; sleep 30; done
pgrep -qf "scratch-path $B/hagd-scratch-agentjob" && { echo "STOPP: et annet bygg brukte $B/hagd-scratch-agentjob etter 60 min"; exit 75; }
git -C "$W" -c advice.detachedHead=false checkout -q -f --detach "$HAGD" || { echo "STOPP: fant ikke $HAGD"; exit 2; }
git -C "$W" clean -q -fdx >/dev/null 2>&1
echo "HavenAgentD $(git -C "$W" log -1 --format='%h %s' | cut -c1-100)"
git -C "$W" merge-base --is-ancestor 0afcccb5 HEAD 2>/dev/null && echo "inneholder #55 (0afcccb5): ja" || echo "inneholder #55 (0afcccb5): NEI"

t0=$(date +%s)
( cd "$W" && ttl 5400 /usr/bin/caffeinate -ims swift build --product haven-agentd-mcp \
    --scratch-path "$B/hagd-scratch-agentjob" --cache-path "$B/hagd-swiftpm-cache" ) > "$RUN/build.log" 2>&1; brc=$?
echo "BUILD_EXIT=$brc sekunder=$(( $(date +%s)-t0 ))"
[ "$brc" -eq 0 ] || { grep -aE "error:" "$RUN/build.log" | sort -u | head -15; exit 1; }
BIN=$(cd "$W" && swift build --product haven-agentd-mcp --scratch-path "$B/hagd-scratch-agentjob" --cache-path "$B/hagd-swiftpm-cache" --show-bin-path)/haven-agentd-mcp
[ -x "$BIN" ] || { echo "STOPP: fant ikke $BIN"; exit 1; }

ROOT="$RUN/agent-root"; mkdir -p "$ROOT/HAVENAgent"
# v2 (r5: gyldig ref ga «config.json couldn't be opened»): testroten trenger en config. Eksempelconfigen fra samme bygg,
# med agentJobs og codexAppServer slått på og bare kjøremappa som tillatt arbeidsrot. Ingen daemon kjører i testen,
# så en godtatt jobb registreres, men utføres aldri.
AGENTD="$(dirname "$BIN")/haven-agentd"
[ -x "$AGENTD" ] || { echo "STOPP: fant ikke $AGENTD"; exit 1; }
ttl 30 "$AGENTD" print-example-config > "$RUN/example-config.json" || { echo "STOPP: print-example-config feilet"; exit 1; }
python3 - "$RUN/example-config.json" "$ROOT/HAVENAgent/config.json" "$RUN" <<'PY' || { echo "STOPP: kunne ikke lage config"; exit 1; }
import json, sys
c = json.load(open(sys.argv[1]))
j = c["agentJobs"]; j["enabled"] = True
j["codexAppServer"]["enabled"] = True; j["codexAppServer"]["allowedWorkspaceRoots"] = [sys.argv[3]]
# r6: registreringen krever en kjørbar executablePath. Ingen daemon kjører i testen, så den startes aldri;
# /usr/bin/false gjør det åpenbart om noe likevel prøvde.
j["codexAppServer"]["executablePath"] = "/usr/bin/false"
json.dump(c, open(sys.argv[2], "w"), indent=2)
PY
echo "Config: $ROOT/HAVENAgent/config.json (agentJobs.enabled, codexAppServer.enabled, allowedWorkspaceRoots=[kjøremappa])"
echo "Testagent: $BIN --root $ROOT (egen rot i kjøremappa, ikke ~/Library)"
echo
REQ="$RUN/requests.jsonl"
python3 - "$REQ" "$RUN" <<'PY'
import json, sys
out, run = sys.argv[1], sys.argv[2]
base = {"itemType": "job", "title": "WP6-bevis", "prompt": "Skriv ingenting.", "workspacePath": run}
cases = [
    ("uten purposeRef", dict(base)),
    ("ugyldig form (purpose:fritekst)", dict(base, purposeRef="purpose:fritekst")),
    ("reservert første ledd (purpose://candidate.foo)", dict(base, purposeRef="purpose://candidate.foo")),
    ("ikke i registeret (purpose://finnes.ikke-her)", dict(base, purposeRef="purpose://finnes.ikke-her")),
    ("gyldig og registrert (purpose://purpose-taxonomy.capture-and-place)", dict(base, purposeRef="purpose://purpose-taxonomy.capture-and-place")),
]
lines = [
    {"jsonrpc": "2.0", "id": 0, "method": "initialize",
     "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "wp6-bevis", "version": "1"}}},
    {"jsonrpc": "2.0", "method": "notifications/initialized"},
]
for i, (label, args) in enumerate(cases, 1):
    lines.append({"jsonrpc": "2.0", "id": i, "method": "tools/call", "params": {"name": "agent.jobs.submit", "arguments": args}, "_label": label})
with open(out, "w") as f:
    for l in lines:
        f.write(json.dumps(l, ensure_ascii=False) + "\n")
PY
( sed 's/, "_label": "[^"]*"//' "$REQ"; sleep 5 ) | ttl 120 "$BIN" --root "$ROOT" > "$RUN/responses.jsonl" 2> "$RUN/mcp.stderr.log"
echo "MCP_EXIT=$?"
python3 - "$REQ" "$RUN/responses.jsonl" <<'PY'
import json, sys
reqs = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
labels = {r.get("id"): r.get("_label") for r in reqs if "_label" in r}
args = {r.get("id"): r["params"]["arguments"] for r in reqs if "_label" in r}
for line in open(sys.argv[2]):
    if not line.strip():
        continue
    r = json.loads(line)
    rid = r.get("id")
    if rid not in labels:
        continue
    res = r.get("result") or {}
    texts = [c.get("text", "") for c in res.get("content", []) if isinstance(c, dict)]
    print(f"## {labels[rid]}")
    print("```")
    print(f"tools/call agent.jobs.submit purposeRef={args[rid].get('purposeRef', '<mangler>')!r}")
    if "error" in r:
        print(f"JSON-RPC-feil: {r['error']}")
    print(f"isError={res.get('isError')}")
    for t in texts:
        print(t[:600])
    print("```")
    print()
PY
echo "Rå svar: $RUN/responses.jsonl · stderr: $RUN/mcp.stderr.log"
echo "Jobbfiler skrevet i testroten:"; find "$ROOT" -type f -newer "$REQ" 2>/dev/null | sed "s#$ROOT/##" | head -20
# Den godtatte jobben slettes etterpå (bestilling 08.12 22:45Z). Testroten er kastbar; listen over viser hva som fantes.
for d in "$ROOT"/HAVENAgent/Jobs/*; do [ -e "$d" ] && rm -rf "$d" && echo "slettet ${d#$ROOT/}"; done
echo "Igjen etter sletting:"; find "$ROOT" -type f -newer "$REQ" 2>/dev/null | sed "s#$ROOT/##" | head -20
echo "Slutt $(date -u +%FT%TZ)"
