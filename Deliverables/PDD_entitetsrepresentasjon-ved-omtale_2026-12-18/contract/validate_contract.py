#!/usr/bin/env python3
"""Prøver omtale-fixtures mot kontrakten. Bare standardbiblioteket. Avslutter med 1 ved avvik."""
import glob, json, os, sys
HER = os.path.dirname(os.path.abspath(__file__))
K = json.load(open(os.path.join(HER, "mention_contract_v0.json")))["message"]["mentions"]["item"]
def gyldig(m):
    if not isinstance(m, dict) or any(not isinstance(m.get(k), str) or not m[k] for k in K["required"]): return False
    if not 1 <= len(m["name"]) <= 120 or m["kind"] not in K["properties"]["kind"]: return False
    if "subkind" in m and (m["kind"] != "group" or m["subkind"] not in K["properties"]["subkind"]): return False
    return set(m) <= set(K["properties"])
avvik = 0
for f in sorted(glob.glob(os.path.join(HER, "fixtures", "*.json"))):
    d = json.load(open(f)); fikk = "valid" if gyldig(d["mention"]) else "invalid"
    ok = fikk == d["expect"]; avvik += not ok
    print(("ok  " if ok else "AVVIK"), os.path.basename(f), "ventet", d["expect"], "fikk", fikk)
if avvik: sys.exit(1)
