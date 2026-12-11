#!/usr/bin/env python3
"""migrer-hold.py — flytt frie hold-suffikser og arkiv-20261110/ inn i køens arkiv (WP3, HD-0663).

Tørrkjøring er standard: viser hva som ville blitt arkivert, med suffikset som grunn. --utfor gjør det.

  migrer-hold.py [--ko <kø-rot>] [--utfor --som <kø-eier>] [--json]

Fri = en fil i inbox*/ som heter <id>.job.<suffiks> eller <id>.hold[.<suffiks>], der suffikset ikke er ett av de
runneren selv setter (hold, hold.RESERVERT, hold.STOPPET) eller ko-endres. Runnerens egne holdte jobber blir liggende.
Under arkiv-20261110/ flyttes alle jobbfilene (Deploy-eierens kvalitetssikring 10.11) med «arkiv-20261110:
<suffiks>» som grunn. Promptfila og meta følger jobben. Foreldreløse prompter vises, men flyttes ikke.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path

HER = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("ko", HER / "ko.py")
ko_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ko_mod)

GAMMELT_ARKIV = "arkiv-20261110"


def er_runnerens(suffiks: str) -> bool:
    return suffiks in ko_mod.RUNNER_HOLD or suffiks == ko_mod.ENDRES


def plan(ko) -> dict:
    flytt, foreldreloese = [], []
    for bane, mappe in ko.baner().items():
        jobber = ko.jobber_i(mappe)
        ider = {j["id"] for j in jobber}
        for j in jobber:
            # Runnerens egne er <id>.job.hold[.RESERVERT|.STOPPET]. <id>.hold (uten .job) er satt for hånd og er fri.
            if j["tilstand"] == "venter" or (".job." in j["fil"].name and er_runnerens(j["suffiks"])):
                continue
            flytt.append({"id": j["id"], "bane": bane, "fil": str(j["fil"].relative_to(ko.q)),
                          "grunn": j["suffiks"], "kilde": "innboks", "_j": dict(j, bane=bane, mappe=mappe)})
        for p in sorted(mappe.glob("*.prompt.md")):
            i = p.name[: -len(".prompt.md")]
            if i not in ider:
                foreldreloese.append(str(p.relative_to(ko.q)))
    gml = ko.q / GAMMELT_ARKIV
    if gml.is_dir():
        for d in sorted(gml.iterdir()):
            if not d.is_dir():
                continue
            bane = "a" if d.name == "inbox" else d.name[len("inbox-"):] if d.name.startswith("inbox-") else d.name
            for j in ko.jobber_i(d):
                grunn = "%s: %s" % (GAMMELT_ARKIV, j["suffiks"] or "ventende .job")
                flytt.append({"id": j["id"], "bane": bane, "fil": str(j["fil"].relative_to(ko.q)), "grunn": grunn,
                              "kilde": GAMMELT_ARKIV, "_j": dict(j, bane=bane, mappe=d)})
    return {"flytt": flytt, "foreldreloese_prompter": foreldreloese}


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="migrer-hold.py")
    p.add_argument("--ko", type=Path)
    p.add_argument("--utfor", action="store_true", help="gjør det (standard er tørrkjøring)")
    p.add_argument("--som", help="kø-eier som utfører (påkrevd med --utfor)")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    try:
        ko = ko_mod.Ko((a.ko or ko_mod.standard_rot()).resolve())
        if a.utfor:
            if not a.som or not ko.er_eier(a.som):
                raise ko_mod.KoFeil("--utfor krever --som <kø-eier> (%s)" % ", ".join(sorted(ko.eiere())))
            with ko.laas():
                pl = plan(ko)
                for x in pl["flytt"]:
                    mal = ko_mod.arkiver(ko, x["id"], a.som, x["grunn"], kilde_mappe=x["_j"]["mappe"],
                                         bane_navn=x["bane"], kjent=x["_j"])
                    x["arkiv"] = str(mal.relative_to(ko.q))
        else:
            pl = plan(ko)
    except ko_mod.KoFeil as e:
        print("migrer-hold.py: %s" % e, file=sys.stderr)
        return 2
    for x in pl["flytt"]:
        x.pop("_j", None)
    if a.json:
        print(json.dumps(pl, ensure_ascii=False, indent=2))
        return 0
    print("%s: %d jobber %s arkivet" % ("UTFØRT" if a.utfor else "TØRRKJØRING", len(pl["flytt"]),
                                        "flyttet til" if a.utfor else "ville blitt flyttet til"))
    for x in pl["flytt"]:
        print("  %-55s → arkiv/%s/%s  grunn: %s" % (x["fil"], x["bane"], x["id"], x["grunn"]))
    print("Foreldreløse prompter (flyttes ikke): %d" % len(pl["foreldreloese_prompter"]))
    for f in pl["foreldreloese_prompter"]:
        print("  %s" % f)
    return 0


if __name__ == "__main__":
    sys.exit(main())
