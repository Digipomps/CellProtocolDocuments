#!/usr/bin/env python3
"""ko.py — styr byggekøen _losen-queue: list, arkiver, gjenopprett, flytt, endre, stopp.

PDD_koe-arkiv-omordne-endre_2026-12-10 (WP1–WP2, HD-0663). Kontrakten står i PDD-ens contract/byggeko-format.md.
Bare standardbiblioteket. Kjør med /usr/bin/python3 (3.9 på macOS).

  ko.py list [--json] [--ingen-skriving]
  ko.py arkiver <id> --som <avsender> --grunn "<tekst>"
  ko.py gjenopprett <id> --som <avsender> [--bane <bane>]
  ko.py flytt <id> --som <avsender> (--opp | --ned | --forst | --sist | --til N)
  ko.py endre <id> --som <avsender> [--tittel T] [--purpose-ref R] [--venter-paa-kjetil ja|nei] [--eier E]
                [--cwd C] [--modus M] [--leveranse L] [--frist MIN] [--skript S] [--arg A] [--tillatelse F]
                [--oppdrag-fil FIL] [--bane B]
  ko.py stopp <id> --som <avsender> --grunn "<tekst>" [--vent SEK]

Køroten er mappa over verktoy/, eller --ko <sti>. Rekkefølgen er den runneren bruker (eldste_i): FORAN-linje,
ellers rang i <id>.meta.json, ellers ankomstMs, ellers mtime × 1000. Lavest nøkkel starter først.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

SCHEMA_META = "haven.losen-queue.meta.v1"
SCHEMA_ARKIV = "haven.losen-queue.archive.v1"
MODUSER = ("read-only", "workspace-write", "workspace-write-net", "skript", "claude")
RUNNER_HOLD = ("hold", "hold.RESERVERT", "hold.STOPPET")   # suffikser runneren selv setter
ENDRES = "ko-endres"
STANDARD_EIERE = ("deploy", "kjetil")
LAAS_FORELDET_S = 120
MELLOMROM = 1000
ARKIV_VARSEL_D = 27
ARKIV_SLETT_D = 30
BANENAVN = re.compile(r"^[a-z0-9]+$")
ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")


class KoFeil(Exception):
    """Avslag med forklaring. Exit-kode 2."""


# ------------------------------------------------------------------ tid og filer
def naa() -> dt.datetime:
    fast = os.environ.get("KO_NAA")   # for tester
    if fast:
        return dt.datetime.fromisoformat(fast.replace("Z", "+00:00"))
    return dt.datetime.now(dt.timezone.utc)


def iso(t: dt.datetime) -> str:
    return t.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def skriv_atomisk(sti: Path, tekst: str) -> None:
    tmp = sti.parent / (".%s.ko-tmp-%d" % (sti.name, os.getpid()))
    tmp.write_text(tekst, encoding="utf-8")
    os.replace(tmp, sti)


def skriv_json(sti: Path, data: dict) -> None:
    skriv_atomisk(sti, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def les_json(sti: Path) -> dict:
    try:
        return json.loads(sti.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


# ------------------------------------------------------------------ køen
class Ko:
    def __init__(self, rot: Path):
        self.q = rot
        if not (rot / "runner.sh").exists() and not (rot / "logs").is_dir():
            raise KoFeil("%s ser ikke ut som en kø-rot (mangler runner.sh og logs/)" % rot)
        (rot / "logs").mkdir(exist_ok=True)

    # baner
    def baner(self) -> dict:
        ut = {}
        for d in sorted(self.q.glob("inbox*")):
            if not d.is_dir():
                continue
            if d.name == "inbox":
                ut["a"] = d
            elif d.name.startswith("inbox-"):
                b = d.name[len("inbox-"):]
                if BANENAVN.match(b) and b != "a":
                    ut[b] = d
        return ut

    def banemappe(self, bane: str) -> Path:
        if bane == "a":
            return self.q / "inbox"
        if not BANENAVN.match(bane):
            raise KoFeil("ugyldig banenavn %r (må være [a-z0-9]+)" % bane)
        return self.q / ("inbox-" + bane)

    @staticmethod
    def bane_for(mappe: Path) -> str:
        return "a" if mappe.name == "inbox" else mappe.name[len("inbox-"):]

    # eiere
    def eiere(self) -> set:
        f = self.q / "KO-EIERE"
        if f.exists():
            return {l.strip() for l in f.read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")}
        return set(STANDARD_EIERE)

    # FORAN
    def foran(self) -> dict:
        f = self.q / "FORAN"
        if not f.exists():
            return {}
        ut = {}
        for n, l in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            l = l.strip()
            if l and l not in ut:
                ut[l] = n
        return ut

    # jobber i en innboks
    def jobber_i(self, mappe: Path) -> list:
        """Liste av dict: id, tilstand (venter|holdt|endres|annet), fil, suffiks."""
        ut = []
        for f in sorted(mappe.iterdir()):
            n = f.name
            if n.startswith(".") or not f.is_file():
                continue
            if n.endswith(".job"):
                ut.append({"id": n[:-4], "tilstand": "venter", "fil": f, "suffiks": ""})
            elif ".job." in n:
                i, suf = n.split(".job.", 1)
                tilstand = "endres" if suf == ENDRES else ("holdt" if suf.startswith("hold") else "annet")
                ut.append({"id": i, "tilstand": tilstand, "fil": f, "suffiks": suf})
            elif n.endswith(".hold") or ".hold." in n:
                i = n.split(".hold", 1)[0]
                ut.append({"id": i, "tilstand": "annet", "fil": f, "suffiks": n[len(i) + 1:]})
        return ut

    # meta
    @staticmethod
    def meta_sti(mappe: Path, jid: str) -> Path:
        return mappe / (jid + ".meta.json")

    def sikre_meta(self, mappe: Path, jid: str, jobbfil: Path, hvem: str, skriv: bool = True) -> dict:
        sti = self.meta_sti(mappe, jid)
        m = les_json(sti)
        if m.get("schema") == SCHEMA_META and isinstance(m.get("rang"), int):
            return m
        ms = int(jobbfil.stat().st_mtime) * 1000
        m = {
            "schema": SCHEMA_META, "id": jid, "rang": ms,
            "ankomst": iso(dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc)), "ankomstMs": ms,
            "eier": "ukjent", "tittel": self.tittel_fra_prompt(mappe / (jid + ".prompt.md")) or jid,
            "purposeRef": None, "venterPaaKjetil": False,
        }
        if skriv:
            skriv_json(sti, m)
            self.logg(hvem, "meta-opprettet", jid, self.bane_for(mappe), None, {"rang": ms, "ankomst": m["ankomst"]}, None)
        return m

    @staticmethod
    def tittel_fra_prompt(p: Path) -> str:
        try:
            for l in p.read_text(encoding="utf-8").splitlines()[:20]:
                l = l.strip()
                if l.startswith("#"):
                    return l.lstrip("#").strip()[:120]
        except OSError:
            pass
        return ""

    # nøkkel som runneren
    def nokkel(self, mappe: Path, jid: str, jobbfil: Path, foran: dict) -> tuple:
        if jid in foran:
            return foran[jid], "FORAN"
        m = les_json(self.meta_sti(mappe, jid))
        if isinstance(m.get("rang"), int):
            return m["rang"], "rang"
        if isinstance(m.get("ankomstMs"), int):
            return m["ankomstMs"], "ankomst"
        return int(jobbfil.stat().st_mtime) * 1000, "mtime"

    def ventende(self, hvem: str = "ko.py", skriv: bool = True) -> list:
        """Alle ventende jobber i alle baner i felles rekkefølge."""
        foran = self.foran()
        rader = []
        for bane, mappe in self.baner().items():
            for j in self.jobber_i(mappe):
                if j["tilstand"] != "venter":
                    continue
                try:
                    m = self.sikre_meta(mappe, j["id"], j["fil"], hvem, skriv)
                    k, kilde = self.nokkel(mappe, j["id"], j["fil"], foran)
                except FileNotFoundError:
                    continue   # runneren tok den akkurat nå
                rader.append({"id": j["id"], "bane": bane, "mappe": mappe, "fil": j["fil"], "nokkel": k,
                              "kilde": kilde, "meta": m})
        rader.sort(key=lambda r: (r["nokkel"], str(r["fil"])))
        for i, r in enumerate(rader, 1):
            r["plass"] = i
        return rader

    def kjorende(self) -> list:
        return sorted(f.name[:-4] for f in (self.q / "running").glob("*.job")) if (self.q / "running").is_dir() else []

    def arkivert(self) -> list:
        ut = []
        a = self.q / "arkiv"
        if not a.is_dir():
            return ut
        for bane in sorted(a.iterdir()):
            if not bane.is_dir():
                continue
            for d in sorted(bane.iterdir()):
                info = les_json(d / "ARKIV.json")
                if info:
                    info["mappe"] = str(d.relative_to(self.q))
                    ut.append(info)
        return ut

    def finn(self, jid: str) -> dict:
        """Finn en jobb i innboksene. Feiler hvis den kjører, mangler eller er tvetydig."""
        if not ID_RE.match(jid):
            raise KoFeil("ugyldig jobb-id %r" % jid)
        treff = []
        for bane, mappe in self.baner().items():
            for j in self.jobber_i(mappe):
                if j["id"] == jid:
                    j["bane"], j["mappe"] = bane, mappe
                    treff.append(j)
        if not treff:
            if jid in self.kjorende():
                raise KoFeil("%s kjører; bruk «stopp» først" % jid)
            raise KoFeil("fant ingen ventende eller holdt jobb %s" % jid)
        if len(treff) > 1:
            raise KoFeil("%s finnes flere steder: %s" % (jid, ", ".join(str(t["fil"].relative_to(self.q)) for t in treff)))
        return treff[0]

    # logg
    def logg(self, hvem, handling, jobb, bane, foer, etter, grunn) -> None:
        linje = {"naar": iso(naa()), "hvem": hvem, "handling": handling, "jobb": jobb, "bane": bane,
                 "foer": foer, "etter": etter, "grunn": grunn}
        with open(self.q / "logs" / "queue-events.log", "a", encoding="utf-8") as f:
            f.write(json.dumps(linje, ensure_ascii=False, sort_keys=False) + "\n")

    # lås
    def laas(self):
        return KoLaas(self.q / ".ko.lock.d")

    # tilgang
    def er_eier(self, som: str) -> bool:
        return som in self.eiere()

    def krev_egen(self, som: str, meta: dict, handling: str) -> None:
        if self.er_eier(som):
            return
        if meta.get("eier") != som:
            raise KoFeil("%s kan bare %s egne jobber (jobbens eier er %r); kø-eiere: %s"
                         % (som, handling, meta.get("eier"), ", ".join(sorted(self.eiere()))))


class KoLaas:
    def __init__(self, sti: Path):
        self.sti = sti

    def __enter__(self):
        frist = time.time() + 30
        while True:
            try:
                self.sti.mkdir()
                (self.sti / "pid").write_text(str(os.getpid()))
                return self
            except FileExistsError:
                try:
                    if time.time() - self.sti.stat().st_mtime > LAAS_FORELDET_S:
                        shutil.rmtree(self.sti, ignore_errors=True)
                        continue
                except FileNotFoundError:
                    continue
                if time.time() > frist:
                    raise KoFeil("køens verktøylås %s er tatt; prøv igjen" % self.sti)
                time.sleep(0.2)

    def __exit__(self, *a):
        shutil.rmtree(self.sti, ignore_errors=True)


# ------------------------------------------------------------------ operasjoner
def jobbfelt(fil: Path) -> dict:
    """Feltene i en .job-fil (linje for linje, se JOBBFELT). Tom dict hvis fila er borte."""
    try:
        linjer = fil.read_text(encoding="utf-8").split("\n")
    except OSError:
        return {}
    return {navn: (linjer[i] if i < len(linjer) else "") for navn, i in JOBBFELT}


def kjorende_detaljer(ko: Ko) -> list:
    """Kjørende jobber med starttid og bane fra runner.log (siste START-linje) og pid-er fra prosesslista."""
    starter = {}
    try:
        with open(ko.q / "logs" / "runner.log", encoding="utf-8", errors="replace") as f:
            for l in f:
                deler = l.split()
                if len(deler) >= 3 and deler[1] == "START":
                    bane = next((d[5:] for d in deler[3:] if d.startswith("bane=")), None)
                    starter[deler[2]] = (deler[0], bane)
    except OSError:
        pass
    ut = []
    for jid in ko.kjorende():
        startet, bane = starter.get(jid, (None, None))
        meta = les_json(ko.q / "running" / (jid + ".meta.json")) or {}
        ut.append({"id": jid, "bane": bane, "startet": startet, "pider": jobbprosesser(jid, ko.q),
                   "eier": meta.get("eier"),
                   "tittel": meta.get("tittel") or ko.tittel_fra_prompt(ko.q / "running" / (jid + ".prompt.md")) or jid,
                   "felt": jobbfelt(ko.q / "running" / (jid + ".job"))})
    return ut


def ferdige(ko: Ko, antall: int) -> list:
    """De siste `antall` ferdige jobbene i done/, nyeste først, med EXIT fra svaret og stier til svar og logg."""
    d = ko.q / "done"
    if antall <= 0 or not d.is_dir():
        return []
    merker = sorted(d.glob("*.done"), key=lambda f: (f.stat().st_mtime, f.name), reverse=True)[:antall]
    ut = []
    for m in merker:
        jid = m.name[:-5]
        rc = None
        try:
            for l in (d / (jid + ".svar.md")).read_text(encoding="utf-8", errors="replace").splitlines()[::-1]:
                if l.startswith("EXIT="):
                    rc = int(l[5:].strip()) if l[5:].strip().lstrip("-").isdigit() else None
                    break
        except OSError:
            pass
        meta = les_json(d / (jid + ".meta.json")) or {}
        rad = {"id": jid, "exit": rc, "ferdig": iso(dt.datetime.fromtimestamp(m.stat().st_mtime, dt.timezone.utc)),
               "tittel": meta.get("tittel") or ko.tittel_fra_prompt(d / (jid + ".prompt.md")) or jid,
               "eier": meta.get("eier"), "svar": "done/%s.svar.md" % jid if (d / (jid + ".svar.md")).exists() else None,
               "felt": jobbfelt(d / (jid + ".job"))}
        for navn, fil in (("logg", jid + ".stdout.log"), ("stderr", jid + ".stderr.log")):
            rad[navn] = "logs/" + fil if (ko.q / "logs" / fil).exists() else None
        ut.append(rad)
    return ut


def op_list(ko: Ko, a) -> int:
    with ko.laas():
        rader = ko.ventende(hvem=a.som or "ko.py", skriv=not a.ingen_skriving)
    holdt = []
    for bane, mappe in ko.baner().items():
        for j in ko.jobber_i(mappe):
            if j["tilstand"] in ("holdt", "annet", "endres"):
                rad = {"id": j["id"], "bane": bane, "tilstand": j["tilstand"], "suffiks": j["suffiks"]}
                if a.detaljer:
                    m = les_json(ko.meta_sti(mappe, j["id"]))
                    rad.update(eier=m.get("eier"), tittel=m.get("tittel") or ko.tittel_fra_prompt(mappe / (j["id"] + ".prompt.md")) or j["id"],
                               felt=jobbfelt(j["fil"]))
                holdt.append(rad)
    data = {
        "venter": [{"plass": r["plass"], "id": r["id"], "bane": r["bane"], "nokkel": r["nokkel"], "kilde": r["kilde"],
                    "eier": r["meta"].get("eier"), "tittel": r["meta"].get("tittel"),
                    "venterPaaKjetil": r["meta"].get("venterPaaKjetil", False),
                    **({"purposeRef": r["meta"].get("purposeRef"), "ankomst": r["meta"].get("ankomst"),
                        "rang": r["meta"].get("rang"), "felt": jobbfelt(r["fil"])} if a.detaljer else {})}
                   for r in rader],
        "kjorer": ko.kjorende(),
        "holdt": holdt,
        "arkiv": [{"id": x.get("id"), "bane": x.get("bane"), "grunn": x.get("grunn"), "av": x.get("av"),
                   "naar": x.get("naar"), "slettesEtter": x.get("slettesEtter"), "mappe": x.get("mappe")}
                  for x in ko.arkivert()],
    }
    if a.detaljer:
        data["kjorerDetaljer"] = kjorende_detaljer(ko)
        data["ferdig"] = ferdige(ko, a.ferdig)
    if a.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0
    print("VENTER (%d)" % len(data["venter"]))
    for r in data["venter"]:
        print("  %3d  %-40s bane=%-10s %s=%s  eier=%s%s" % (r["plass"], r["id"], r["bane"], r["kilde"], r["nokkel"],
              r["eier"], "  VENTER PÅ KJETIL" if r["venterPaaKjetil"] else ""))
    print("KJØRER (%d)" % len(data["kjorer"]))
    for i in data["kjorer"]:
        print("       %s" % i)
    print("HOLDT/ANNET (%d)" % len(holdt))
    for h in holdt:
        print("       %-40s bane=%-10s .%s" % (h["id"], h["bane"], h["suffiks"]))
    print("ARKIV (%d)" % len(data["arkiv"]))
    for x in data["arkiv"]:
        print("       %-40s bane=%-10s %s · av %s %s · slettes etter %s" % (x["id"], x["bane"], x["grunn"], x["av"],
              x["naar"], x["slettesEtter"]))
    return 0


def arkiver(ko: Ko, jid: str, som: str, grunn: str, kilde_mappe: Path = None, bane_navn: str = None,
            kjent: dict = None) -> Path:
    """Flytt en jobb til arkiv/<bane>/<id>/. Brukes også av migrer-hold.py (kilde_mappe utenfor innboksene)."""
    if not grunn or not grunn.strip():
        raise KoFeil("arkivering krever --grunn")
    j = kjent or ko.finn(jid)
    mappe = kilde_mappe or j["mappe"]
    bane = bane_navn or j["bane"]
    meta = ko.sikre_meta(mappe, jid, j["fil"], som)
    ko.krev_egen(som, meta, "arkivere")
    foer_plass = None
    if j["tilstand"] == "venter":
        for r in ko.ventende(som):
            if r["id"] == jid:
                foer_plass = r["plass"]
    mal = ko.q / "arkiv" / bane / jid
    n = 2
    while mal.exists():
        mal = ko.q / "arkiv" / bane / ("%s~%d" % (jid, n))
        n += 1
    mal.mkdir(parents=True)
    filer = []
    # jobbfila først: da kan den ikke lenger startes
    try:
        os.rename(j["fil"], mal / j["fil"].name)
    except FileNotFoundError:
        mal.rmdir()
        raise KoFeil("%s ble tatt av runneren før arkiveringen; bruk «stopp»" % jid)
    filer.append(j["fil"].name)
    for ekstra in (jid + ".prompt.md", jid + ".meta.json"):
        p = mappe / ekstra
        if p.exists():
            os.rename(p, mal / ekstra)
            filer.append(ekstra)
    t = naa()
    info = {"schema": SCHEMA_ARKIV, "id": jid, "bane": bane, "grunn": grunn.strip(), "av": som, "naar": iso(t),
            "gammelRang": meta.get("rang"), "gammelTilstand": j["tilstand"], "filer": filer,
            "varsel": iso(t + dt.timedelta(days=ARKIV_VARSEL_D)),
            "slettesEtter": iso(t + dt.timedelta(days=ARKIV_SLETT_D))}
    skriv_json(mal / "ARKIV.json", info)
    ko.logg(som, "arkiver", jid, bane, {"plass": foer_plass, "rang": meta.get("rang"), "fil": j["fil"].name},
            {"arkiv": str(mal.relative_to(ko.q))}, grunn.strip())
    return mal


def op_arkiver(ko: Ko, a) -> int:
    with ko.laas():
        mal = arkiver(ko, a.id, a.som, a.grunn)
    print("arkivert: %s" % mal)
    return 0


def op_gjenopprett(ko: Ko, a) -> int:
    with ko.laas():
        kandidater = [x for x in ko.arkivert() if x.get("id") == a.id and (not a.bane or x.get("bane") == a.bane)]
        if not kandidater:
            raise KoFeil("fant %s ikke i arkivet" % a.id)
        if len(kandidater) > 1:
            raise KoFeil("%s ligger flere steder i arkivet: %s; velg med --bane eller flytt den ene"
                         % (a.id, ", ".join(x["mappe"] for x in kandidater)))
        info = kandidater[0]
        kilde = ko.q / info["mappe"]
        if a.id in ko.kjorende():
            raise KoFeil("en jobb med id %s kjører nå" % a.id)
        for bane, mappe in ko.baner().items():
            if any(j["id"] == a.id for j in ko.jobber_i(mappe)):
                raise KoFeil("en jobb med id %s finnes alt i %s" % (a.id, mappe.name))
        meta = les_json(kilde / (a.id + ".meta.json"))
        ko.krev_egen(a.som, meta or {"eier": None}, "gjenopprette")
        mappe = ko.banemappe(info["bane"])
        mappe.mkdir(exist_ok=True)
        if meta:
            meta["rang"] = info.get("gammelRang") if isinstance(info.get("gammelRang"), int) else meta.get("rang")
            skriv_json(kilde / (a.id + ".meta.json"), meta)
        filer = list(info.get("filer") or [])
        # .job sist: den er signalet om at jobben er klar (LES_MEG punkt 6)
        filer.sort(key=lambda n: 1 if (n.endswith(".job") or ".job." in n) else 0)
        for n in filer:
            if (kilde / n).exists():
                os.rename(kilde / n, mappe / n)
        (kilde / "ARKIV.json").unlink()
        fjern_varsel(ko, info["bane"], a.id)
        try:
            kilde.rmdir()
        except OSError:
            pass
        ko.logg(a.som, "gjenopprett", a.id, info["bane"], {"arkiv": info["mappe"]},
                {"rang": info.get("gammelRang"), "mappe": mappe.name}, a.grunn)
        plass = next((r["plass"] for r in ko.ventende(a.som) if r["id"] == a.id), None)
    print("gjenopprettet: %s i %s%s" % (a.id, mappe.name, (", plass %d" % plass) if plass else " (holdt)"))
    return 0


def ny_rang(foer, etter) -> int:
    if foer is None and etter is None:
        return int(naa().timestamp()) * 1000
    if foer is None:
        return max(1, etter - MELLOMROM)
    if etter is None:
        return foer + MELLOMROM
    return (foer + etter) // 2


def op_flytt(ko: Ko, a) -> int:
    with ko.laas():
        rader = ko.ventende(a.som)
        jobb = next((r for r in rader if r["id"] == a.id), None)
        if jobb is None:
            ko.finn(a.id)   # gir riktig feilmelding (kjører, holdt, mangler)
            raise KoFeil("%s venter ikke (den er holdt); bare ventende jobber har plass" % a.id)
        if jobb["kilde"] == "FORAN":
            raise KoFeil("%s står i FORAN; den lista styres av Deploy-eieren" % a.id)
        andre = [r for r in rader if r["id"] != a.id]
        n_foran = sum(1 for r in andre if r["kilde"] == "FORAN")
        naa_plass = jobb["plass"]
        if a.opp:
            maal = naa_plass - 1
        elif a.ned:
            maal = naa_plass + 1
        elif a.forst:
            maal = 1
        elif a.sist:
            maal = len(rader)
        else:
            maal = a.til
        maal = max(1, min(len(rader), maal))
        if maal <= n_foran:
            maal = n_foran + 1
            print("merk: plass 1–%d holdes av FORAN; jobben settes på plass %d" % (n_foran, maal), file=sys.stderr)
        if maal < naa_plass and not ko.er_eier(a.som):
            raise KoFeil("%s kan ikke flytte en jobb foran andre; bare kø-eiere (%s) kan det"
                         % (a.som, ", ".join(sorted(ko.eiere()))))
        if maal > naa_plass:
            ko.krev_egen(a.som, jobb["meta"], "flytte")
        if maal == naa_plass:
            print("%s står alt på plass %d" % (a.id, maal))
            return 0
        foer = andre[maal - 2]["nokkel"] if maal >= 2 else None
        etter = andre[maal - 1]["nokkel"] if maal - 1 < len(andre) else None
        rang = ny_rang(foer, etter)
        gammel = jobb["meta"]["rang"]
        if (foer is not None and rang <= foer) or (etter is not None and rang >= etter):
            # ingen plass mellom naboene: nummerer de ventende (utenom FORAN) på nytt i ønsket rekkefølge
            rekke = [r for r in andre if r["kilde"] != "FORAN"]
            rekke.insert(maal - 1 - n_foran, jobb)
            base = min(r["nokkel"] for r in rader if r["kilde"] != "FORAN")
            endret = []
            for i, r in enumerate(rekke):
                m = dict(r["meta"])
                m["rang"] = base + i * MELLOMROM
                skriv_json(ko.meta_sti(r["mappe"], r["id"]), m)
                endret.append({"id": r["id"], "rang": m["rang"]})
            ko.logg(a.som, "omnummerert", a.id, jobb["bane"], None, {"rekke": endret}, "ingen plass mellom naboene")
            rang = next(e["rang"] for e in endret if e["id"] == a.id)
        else:
            m = dict(jobb["meta"])
            m["rang"] = rang
            skriv_json(ko.meta_sti(jobb["mappe"], a.id), m)
        ko.logg(a.som, "flytt", a.id, jobb["bane"], {"plass": naa_plass, "rang": gammel},
                {"plass": maal, "rang": rang}, a.grunn)
    print("%s: plass %d → %d" % (a.id, naa_plass, maal))
    return 0


JOBBFELT = (("cwd", 0), ("modus", 1), ("leveranse", 2), ("frist", 3), ("skript", 4), ("arg", 5), ("tillatelse", 6))


def sjekk_felt(navn: str, verdi: str) -> str:
    if "\n" in verdi or "\r" in verdi:
        raise KoFeil("%s kan ikke inneholde linjeskift" % navn)
    if navn == "modus" and verdi not in MODUSER:
        raise KoFeil("modus må være en av %s" % ", ".join(MODUSER))
    if navn == "frist" and not re.fullmatch(r"[1-9][0-9]{0,4}", verdi):
        raise KoFeil("frist må være et helt antall minutter (1–99999)")
    if navn == "skript" and (".." in verdi or not re.fullmatch(r"HAVEN-Deploy/_handoff/.+\.sh", verdi)):
        raise KoFeil("skript må ligge under HAVEN-Deploy/_handoff/ og slutte på .sh, uten ..")
    if navn in ("cwd", "leveranse") and ".." in verdi.split("/"):
        raise KoFeil("%s kan ikke inneholde .." % navn)
    if navn == "tillatelse":
        if verdi and not re.fullmatch(r"[A-Za-z0-9._-]+\.json", verdi):
            raise KoFeil("tillatelse må være et filnavn i tillatelser/ som slutter på .json")
        return ("tillatelse=" + verdi) if verdi else ""
    return verdi


def op_endre(ko: Ko, a) -> int:
    with ko.laas():
        j = ko.finn(a.id)
        if j["tilstand"] == "endres":
            raise KoFeil("%s endres av en annen nå" % a.id)
        if j["tilstand"] == "annet":
            raise KoFeil("%s har et fritt suffiks (.%s); arkiver den eller migrer den først" % (a.id, j["suffiks"]))
        mappe = j["mappe"]
        meta = ko.sikre_meta(mappe, a.id, j["fil"], a.som)
        ko.krev_egen(a.som, meta, "endre")
        if a.eier is not None and not ko.er_eier(a.som):
            raise KoFeil("bare kø-eiere kan endre eier")
        foer, etter = {}, {}
        # 1. ta jobben fra runneren (atomisk). Holdte jobber ser runneren ikke, men de døpes om likt.
        fil = j["fil"]
        tatt = mappe / (a.id + ".job." + ENDRES)
        try:
            os.rename(fil, tatt)
        except FileNotFoundError:
            raise KoFeil("%s ble tatt av runneren; en kjørende jobb kan ikke endres" % a.id)
        mtime = tatt.stat().st_mtime
        maal_mappe = mappe
        try:
            linjer = tatt.read_text(encoding="utf-8").split("\n")
            if linjer and linjer[-1] == "":
                linjer = linjer[:-1]
            for navn, idx in JOBBFELT:
                ny = getattr(a, navn)
                if ny is None:
                    continue
                ny = sjekk_felt(navn, ny)
                while len(linjer) <= idx:
                    linjer.append("")
                if linjer[idx] != ny:
                    foer[navn], etter[navn] = linjer[idx], ny
                    linjer[idx] = ny
            if foer:
                skriv_atomisk(tatt, "\n".join(linjer) + "\n")
                os.utime(tatt, (mtime, mtime))
            if a.oppdrag_fil:
                ny = Path(a.oppdrag_fil).read_text(encoding="utf-8")
                p = mappe / (a.id + ".prompt.md")
                gml = p.read_text(encoding="utf-8") if p.exists() else ""
                if ny != gml:
                    skriv_atomisk(p, ny)
                    foer["oppdrag"], etter["oppdrag"] = "%d tegn" % len(gml), "%d tegn" % len(ny)
            m = dict(meta)
            for navn, nokkel in (("tittel", "tittel"), ("purpose_ref", "purposeRef"), ("eier", "eier")):
                v = getattr(a, navn)
                if v is not None and m.get(nokkel) != v:
                    foer[nokkel], etter[nokkel] = m.get(nokkel), v
                    m[nokkel] = v
            if a.venter_paa_kjetil is not None:
                v = a.venter_paa_kjetil == "ja"
                if m.get("venterPaaKjetil", False) != v:
                    foer["venterPaaKjetil"], etter["venterPaaKjetil"] = m.get("venterPaaKjetil", False), v
                    m["venterPaaKjetil"] = v
            if m != meta:
                skriv_json(ko.meta_sti(mappe, a.id), m)
            if a.bane is not None and a.bane != j["bane"]:
                ny_mappe = ko.banemappe(a.bane)
                if ny_mappe.exists() and any(x["id"] == a.id for x in ko.jobber_i(ny_mappe)):
                    raise KoFeil("en jobb med id %s finnes alt i %s" % (a.id, ny_mappe.name))
                ny_mappe.mkdir(exist_ok=True)
                for ekstra in (a.id + ".prompt.md", a.id + ".meta.json"):
                    if (mappe / ekstra).exists():
                        os.rename(mappe / ekstra, ny_mappe / ekstra)
                maal_mappe = ny_mappe
                foer["bane"], etter["bane"] = j["bane"], a.bane
        finally:
            # 2. gi jobben tilbake, med samme navn og samme mtime (rang står i meta). .job sist.
            os.rename(tatt, maal_mappe / fil.name)
        if not foer:
            print("ingen endring")
            return 0
        ko.logg(a.som, "endre", a.id, etter.get("bane", j["bane"]), foer, etter, a.grunn)
    print("endret %s: %s" % (a.id, ", ".join(sorted(etter))))
    return 0


def jobbprosesser(jid: str, q: Path | None = None) -> list:
    """Prosessene til en kjørende jobb: de med HAVEN_JOB_ID=<jid> i miljøet, og (med kø-rot `q`) de runneren har ført i
    logs/<jid>.etterkommere som fortsatt lever med samme starttid. Det siste trengs fordi ps -E ikke viser miljøet til
    prosesser launchd har startet (11.12: stopp fant 0 prosesser i en ekte jobb)."""
    pider = _jobbprosesser_miljo(jid)
    if q is not None:
        try:
            linjer = (q / "logs" / (jid + ".etterkommere")).read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            linjer = []
        sett = set()
        for l in linjer:
            p, _, start = l.partition("|")
            if not p.strip().isdigit() or int(p) in sett:
                continue
            sett.add(int(p))
            naa_start = subprocess.run(["ps", "-o", "lstart=", "-p", p.strip()], capture_output=True, text=True,
                                       timeout=10).stdout.strip()
            if naa_start and naa_start == start.strip() and int(p) != os.getpid() and int(p) not in pider:
                pider.append(int(p))
    return pider


def _jobbprosesser_miljo(jid: str) -> list:
    ut = subprocess.run(["ps", "-Eww", "-axo", "pid=,command="], capture_output=True, text=True, timeout=30).stdout
    monster = re.compile(r"(^|\s)HAVEN_JOB_ID=%s(\s|$)" % re.escape(jid))
    selv = os.getpid()
    pider = []
    for l in ut.splitlines():
        l = l.strip()
        if not l:
            continue
        pid, _, rest = l.partition(" ")
        if pid.isdigit() and int(pid) != selv and monster.search(rest):
            pider.append(int(pid))
    return pider


def op_stopp(ko: Ko, a) -> int:
    if not a.grunn:
        raise KoFeil("stopp krever --grunn")
    with ko.laas():
        if a.id not in ko.kjorende():
            raise KoFeil("%s kjører ikke" % a.id)
        meta = les_json(ko.q / "running" / (a.id + ".meta.json"))
        ko.krev_egen(a.som, meta or {"eier": None}, "stoppe")
        sd = ko.q / "stopp"
        sd.mkdir(exist_ok=True)
        skriv_json(sd / a.id, {"av": a.som, "grunn": a.grunn, "naar": iso(naa())})
        pider = jobbprosesser(a.id, ko.q)
        for p in pider:
            try:
                os.kill(p, signal.SIGTERM)
            except ProcessLookupError:
                pass
        frist = time.time() + a.vent
        while time.time() < frist and jobbprosesser(a.id, ko.q):
            time.sleep(0.5)
        rest = jobbprosesser(a.id, ko.q)
        for p in rest:
            try:
                os.kill(p, signal.SIGKILL)
            except ProcessLookupError:
                pass
        ko.logg(a.som, "stopp", a.id, None, {"tilstand": "kjører", "pider": pider},
                {"tilstand": "stoppes", "drept": rest}, a.grunn)
    print("stopp sendt til %s (%d prosesser). Runneren legger den tilbake som %s.job.hold.STOPPET."
          % (a.id, len(pider), a.id))
    return 0


# ------------------------------------------------------------------ feiing (WP4, ks.arkiv TTL)
VARSEL_SKJEMA = "haven.losen-queue.notice.v1"


def fra_iso(s):
    try:
        return dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None


def varsel_sti(ko: "Ko", bane: str, jid: str) -> Path:
    return ko.q / "varsel" / ("arkiv-%s--%s.json" % (bane, jid))


def fjern_varsel(ko: "Ko", bane: str, jid: str) -> bool:
    try:
        varsel_sti(ko, bane, jid).unlink()
        return True
    except FileNotFoundError:
        return False


def op_feie(ko: Ko, a) -> int:
    """TTL for arkivet: varsel ved `varsel` (27 d), sletting ved `slettesEtter` (30 d).

    Varselet er en fil i `varsel/` som agentens «Trenger deg» leser (kilde `job`). Feiingen er idempotent:
    et varsel skrives én gang (ARKIV.json får `varslet`), og en jobb slettes bare når fristen er passert.
    `--hoyst-hver SEK` lar runneren kalle feiingen hvert minutt uten at den gjør noe oftere enn én gang per SEK.
    """
    if a.som != "runner" and not ko.er_eier(a.som):
        raise KoFeil("bare runneren eller en kø-eier kan feie (%s)" % ", ".join(sorted(ko.eiere())))
    t = naa()
    merke = ko.q / "logs" / ".ko-feiet"
    if a.hoyst_hver:
        sist = fra_iso(merke.read_text(encoding="utf-8").strip()) if merke.exists() else None
        if sist and (t - sist).total_seconds() < a.hoyst_hver:
            return 0
    varslet, slettet = [], []
    with ko.laas():
        for info in ko.arkivert():
            mappe = ko.q / info["mappe"]
            bane, jid = info.get("bane"), info.get("id")
            naar = fra_iso(info.get("naar"))
            frist_varsel = fra_iso(info.get("varsel")) or (naar and naar + dt.timedelta(days=ARKIV_VARSEL_D))
            frist_slett = fra_iso(info.get("slettesEtter")) or (naar and naar + dt.timedelta(days=ARKIV_SLETT_D))
            if not frist_slett:
                continue
            if t >= frist_slett:
                if a.torr:
                    slettet.append(jid)
                    continue
                shutil.rmtree(mappe)
                fjern_varsel(ko, bane, jid)
                ko.logg(a.som, "slettet", jid, bane, {"arkiv": info["mappe"], "slettesEtter": iso(frist_slett)}, None,
                        "TTL: arkivert %s (%s)" % (info.get("naar"), info.get("grunn")))
                slettet.append(jid)
            elif frist_varsel and t >= frist_varsel and not info.get("varslet"):
                if a.torr:
                    varslet.append(jid)
                    continue
                meta = les_json(mappe / (jid + ".meta.json"))
                (ko.q / "varsel").mkdir(exist_ok=True)
                skriv_json(varsel_sti(ko, bane, jid), {
                    "schema": VARSEL_SKJEMA, "id": "arkiv-slettes:%s/%s" % (bane, jid), "type": "arkiv-slettes",
                    "jobb": jid, "bane": bane, "tittel": meta.get("tittel") or jid, "grunn": info.get("grunn"),
                    "arkivertAv": info.get("av"), "arkivertNaar": info.get("naar"), "slettesEtter": iso(frist_slett),
                    "opprettet": iso(t),
                    "gjenopprett": "python3 _losen-queue/verktoy/ko.py gjenopprett %s --bane %s --som kjetil" % (jid, bane)})
                raa = les_json(mappe / "ARKIV.json")
                raa["varslet"] = iso(t)
                skriv_json(mappe / "ARKIV.json", raa)
                ko.logg(a.som, "varslet", jid, bane, None, {"slettesEtter": iso(frist_slett)},
                        "TTL: slettes om %d d" % max(0, (frist_slett - t).days))
                varslet.append(jid)
        if not a.torr:
            skriv_atomisk(merke, iso(t) + "\n")
    if varslet or slettet or not a.hoyst_hver:
        print("%sfeiing %s: varslet %d%s, slettet %d%s" % ("TØRR " if a.torr else "", iso(t), len(varslet),
              (" (" + ", ".join(varslet) + ")") if varslet else "", len(slettet),
              (" (" + ", ".join(slettet) + ")") if slettet else ""))
    return 0


# ------------------------------------------------------------------ CLI
def standard_rot() -> Path:
    if os.environ.get("LOSEN_QUEUE_ROOT"):
        return Path(os.environ["LOSEN_QUEUE_ROOT"]) / "_losen-queue"
    return Path(__file__).resolve().parent.parent


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="ko.py", description="Styr byggekøen: list, arkiver, gjenopprett, flytt, endre, stopp, feie.")
    p.add_argument("--ko", type=Path, default=None, help="kø-rot (standard: mappa over verktoy/)")
    sub = p.add_subparsers(dest="cmd", required=True)

    def felles(s, som_paakrevd=True):
        s.add_argument("--som", required=som_paakrevd, help="avsender (kjetil, deploy, claude, codex, …)")

    s = sub.add_parser("list")
    felles(s, False)
    s.add_argument("--json", action="store_true")
    s.add_argument("--ingen-skriving", action="store_true", help="ikke opprett manglende meta")
    s.add_argument("--detaljer", action="store_true", help="med jobbfelt, purposeRef og rang (for flaten «Køer»)")
    s.add_argument("--ferdig", type=int, default=20, help="antall ferdige jobber med --detaljer (standard 20)")
    s.set_defaults(fn=op_list)

    s = sub.add_parser("arkiver")
    s.add_argument("id")
    felles(s)
    s.add_argument("--grunn", required=True)
    s.set_defaults(fn=op_arkiver)

    s = sub.add_parser("gjenopprett")
    s.add_argument("id")
    felles(s)
    s.add_argument("--bane")
    s.add_argument("--grunn")
    s.set_defaults(fn=op_gjenopprett)

    s = sub.add_parser("flytt")
    s.add_argument("id")
    felles(s)
    g = s.add_mutually_exclusive_group(required=True)
    g.add_argument("--opp", action="store_true")
    g.add_argument("--ned", action="store_true")
    g.add_argument("--forst", action="store_true")
    g.add_argument("--sist", action="store_true")
    g.add_argument("--til", type=int)
    s.add_argument("--grunn")
    s.set_defaults(fn=op_flytt)

    s = sub.add_parser("endre")
    s.add_argument("id")
    felles(s)
    for navn, _ in JOBBFELT:
        s.add_argument("--" + navn)
    s.add_argument("--oppdrag-fil")
    s.add_argument("--tittel")
    s.add_argument("--purpose-ref")
    s.add_argument("--venter-paa-kjetil", choices=("ja", "nei"))
    s.add_argument("--eier")
    s.add_argument("--bane")
    s.add_argument("--grunn")
    s.set_defaults(fn=op_endre)

    s = sub.add_parser("stopp")
    s.add_argument("id")
    felles(s)
    s.add_argument("--grunn", required=True)
    s.add_argument("--vent", type=float, default=10.0)
    s.set_defaults(fn=op_stopp)

    s = sub.add_parser("feie", help="TTL for arkivet: varsle 3 d før, slette etter 30 d")
    felles(s)
    s.add_argument("--hoyst-hver", type=int, default=0, help="gjør ingenting hvis forrige feiing er yngre enn SEK")
    s.add_argument("--torr", action="store_true", help="vis bare hva som ville skjedd")
    s.set_defaults(fn=op_feie)
    return p


def main(argv=None) -> int:
    a = parser().parse_args(argv)
    try:
        ko = Ko((a.ko or standard_rot()).resolve())
        return a.fn(ko, a)
    except KoFeil as e:
        print("ko.py: %s" % e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
