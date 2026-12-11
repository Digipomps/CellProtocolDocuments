#!/usr/bin/env python3
"""Tester for ko.py, migrer-hold.py og runnerens rekkefølge (HD-0663, PDD_koe-arkiv-omordne-endre).

Kjør:  perl -e 'alarm 900; exec @ARGV' /usr/bin/python3 verktoy/test_ko.py -v
Miljø: KO_TEST_ROT (standard /Volumes/HavenBygg/koe-arkiv-20261211/test), KO_RUNNER (runner som testes;
standard ../runner.sh). Hver test bygger en egen kø-rot under KO_TEST_ROT og rører aldri den ekte køen.
Fixtures: verktoy/fixtures/ko/*.json (samme filer som i PDD-ens contract/fixtures/).
"""
from __future__ import annotations

import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import time
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

HER = Path(__file__).resolve().parent
KOEN = HER.parent
TEST_ROT = Path(os.environ.get("KO_TEST_ROT", "/Volumes/HavenBygg/koe-arkiv-20261211/test"))
RUNNER = Path(os.environ.get("KO_RUNNER", str(KOEN / "runner.sh")))
FIXTURES = HER / "fixtures" / "ko"


def last(navn, fil):
    spec = importlib.util.spec_from_file_location(navn, HER / fil)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


ko = last("ko", "ko.py")
migrer = last("migrer_hold", "migrer-hold.py")

TESTSKRIPT = """#!/bin/bash
# testjobb for køtestene: skriver id og tid, venter $1 sekunder
echo "$HAVEN_JOB_ID $(date +%s)" >> "$(dirname "$0")/kjort.txt"
sleep "${1:-0}"
echo ferdig
"""


class Kobygger:
    """Bygger en kø-rot: <rot>/_losen-queue med innbokser, og <rot>/HAVEN-Deploy/_handoff/ko-test.sh."""

    def __init__(self, navn):
        self.rot = TEST_ROT / ("%s-%d" % (navn, os.getpid()))
        shutil.rmtree(self.rot, ignore_errors=True)
        self.q = self.rot / "_losen-queue"
        for d in ("logs", "running", "done"):
            (self.q / d).mkdir(parents=True)
        (self.q / "runner.sh").write_text("# testrot\n")
        h = self.rot / "HAVEN-Deploy" / "_handoff"
        h.mkdir(parents=True)
        (h / "ko-test.sh").write_text(TESTSKRIPT)
        (self.rot / "ut").mkdir()
        self.mtime = 1765400000   # 2025-12-10, fast og i fortiden

    def jobb(self, jid, bane="t", sek=0, suffiks="", mtime=None, frist=5):
        mappe = self.q / ("inbox" if bane == "a" else "inbox-" + bane)
        mappe.mkdir(exist_ok=True)
        (mappe / (jid + ".prompt.md")).write_text("# Testjobb %s\n\nLøfte: test.\n" % jid)
        f = mappe / (jid + ".job" + ("." + suffiks if suffiks else ""))
        f.write_text(".\nskript\nut/%s.txt\n%d\nHAVEN-Deploy/_handoff/ko-test.sh\n%d\n" % (jid, frist, sek))
        self.mtime += 10
        t = mtime or self.mtime
        os.utime(f, (t, t))
        return f

    def ko(self, *args):
        ut, feil = io.StringIO(), io.StringIO()
        with redirect_stdout(ut), redirect_stderr(feil):
            rc = ko.main(["--ko", str(self.q)] + list(args))
        return rc, ut.getvalue(), feil.getvalue()

    def rekke(self):
        rc, ut, _ = self.ko("list", "--json", "--ingen-skriving")
        return [r["id"] for r in json.loads(ut)["venter"]]

    def hendelser(self):
        p = self.q / "logs" / "queue-events.log"
        return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []

    def runner(self, alarm=180, bakgrunn=False):
        env = dict(os.environ, LOSEN_QUEUE_ROOT=str(self.rot), LOSEN_QUEUE_TILSYN="1", LOSEN_QUEUE_HJERTESLAG="5",
                   LOSEN_QUEUE_CODEX="/finnes/ikke", LOSEN_QUEUE_CLAUDE="/finnes/ikke")
        kmd = ["perl", "-e", "alarm %d; exec @ARGV" % alarm, "/bin/bash", str(RUNNER)]
        if bakgrunn:
            return subprocess.Popen(kmd, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(kmd, env=env, timeout=alarm + 10, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    def startrekke(self):
        log = (self.q / "logs" / "runner.log")
        if not log.exists():
            return []
        return [l.split()[2] for l in log.read_text().splitlines() if " START " in l]

    def rydd(self):
        shutil.rmtree(self.rot, ignore_errors=True)


class KontraktTest(unittest.TestCase):
    """#kontrakt: operasjonene og fixturene."""

    def setUp(self):
        self.k = Kobygger(self._testMethodName)

    def tearDown(self):
        self.k.rydd()

    def test_fixture_start_og_operasjoner(self):
        fx = json.loads((FIXTURES / "tre-jobber.json").read_text())
        for j in fx["start"]:
            self.k.jobb(j["id"], j["bane"], mtime=j["mtime"])
        self.assertEqual(self.k.rekke(), fx["forventet_start"])
        for steg in fx["steg"]:
            rc, ut, feil = self.k.ko(*steg["args"])
            self.assertEqual(rc, steg.get("rc", 0), "%s: %s %s" % (steg["args"], ut, feil))
            if "forventet" in steg:
                self.assertEqual(self.k.rekke(), steg["forventet"], steg["args"])

    def test_list_lager_meta_med_ankomst_lik_mtime(self):
        f = self.k.jobb("j1")
        mt = int(f.stat().st_mtime)
        self.k.ko("list")
        m = json.loads((f.parent / "j1.meta.json").read_text())
        self.assertEqual(m["rang"], mt * 1000)
        self.assertEqual(m["ankomstMs"], mt * 1000)
        self.assertEqual(m["eier"], "ukjent")
        self.assertEqual(m["tittel"], "Testjobb j1")

    def test_ukjent_jobb_og_ugyldig_felt(self):
        self.k.jobb("j1")
        self.assertEqual(self.k.ko("arkiver", "finnes-ikke", "--som", "deploy", "--grunn", "x")[0], 2)
        rc, _, feil = self.k.ko("endre", "j1", "--som", "deploy", "--modus", "rm-rf")
        self.assertEqual(rc, 2)
        self.assertIn("modus", feil)
        rc, _, feil = self.k.ko("endre", "j1", "--som", "deploy", "--skript", "../../etc/x.sh")
        self.assertEqual(rc, 2)
        rc, _, feil = self.k.ko("endre", "j1", "--som", "deploy", "--frist", "abc")
        self.assertEqual(rc, 2)
        self.assertTrue((self.k.q / "inbox-t" / "j1.job").exists(), "jobben skal være tilbake etter avslag")


class PlassTest(unittest.TestCase):
    """#plass: rang lagres eksplisitt; endring og touch flytter ikke jobben."""

    def setUp(self):
        self.k = Kobygger(self._testMethodName)

    def tearDown(self):
        self.k.rydd()

    def test_endre_ti_ganger_og_touch_tre_ganger(self):
        for i in (1, 2, 3):
            self.k.jobb("j%d" % i)
        self.k.ko("list")
        foer = self.k.rekke()
        rang = json.loads((self.k.q / "inbox-t" / "j1.meta.json").read_text())["rang"]
        for n in range(10):
            rc, ut, feil = self.k.ko("endre", "j1", "--som", "deploy", "--frist", str(30 + n), "--tittel", "T%d" % n)
            self.assertEqual(rc, 0, feil)
        for _ in range(3):
            os.utime(self.k.q / "inbox-t" / "j1.job")
        self.assertEqual(self.k.rekke(), foer)
        m = json.loads((self.k.q / "inbox-t" / "j1.meta.json").read_text())
        self.assertEqual(m["rang"], rang)
        self.assertEqual(m["tittel"], "T9")
        self.assertEqual((self.k.q / "inbox-t" / "j1.job").read_text().split("\n")[3], "39")

    def test_flytt_opp_ned_til_forst_sist(self):
        for i in (1, 2, 3, 4):
            self.k.jobb("j%d" % i)
        self.k.ko("flytt", "j4", "--som", "deploy", "--forst")
        self.assertEqual(self.k.rekke(), ["j4", "j1", "j2", "j3"])
        self.k.ko("flytt", "j4", "--som", "deploy", "--ned")
        self.assertEqual(self.k.rekke(), ["j1", "j4", "j2", "j3"])
        self.k.ko("flytt", "j1", "--som", "deploy", "--sist")
        self.assertEqual(self.k.rekke(), ["j4", "j2", "j3", "j1"])
        self.k.ko("flytt", "j1", "--som", "deploy", "--til", "2")
        self.assertEqual(self.k.rekke(), ["j4", "j1", "j2", "j3"])
        self.k.ko("flytt", "j3", "--som", "deploy", "--opp")
        self.assertEqual(self.k.rekke(), ["j4", "j1", "j3", "j2"])

    def test_omnummerering_naar_naboene_er_tette(self):
        for i in (1, 2, 3):
            self.k.jobb("j%d" % i, mtime=1765400000)   # samme sekund
        self.k.ko("list")
        for i, r in enumerate((5, 6, 7), 1):
            p = self.k.q / "inbox-t" / ("j%d.meta.json" % i)
            m = json.loads(p.read_text()); m["rang"] = r; p.write_text(json.dumps(m, indent=2) + "\n")
        self.assertEqual(self.k.ko("flytt", "j3", "--som", "deploy", "--til", "2")[0], 0)
        self.assertEqual(self.k.rekke(), ["j1", "j3", "j2"])
        self.assertIn("omnummerert", [h["handling"] for h in self.k.hendelser()])

    def test_flytt_paa_tvers_av_baner(self):
        self.k.jobb("x1", "x")
        self.k.jobb("y1", "y")
        self.k.jobb("x2", "x")
        self.k.ko("flytt", "x2", "--som", "deploy", "--forst")
        self.assertEqual(self.k.rekke(), ["x2", "x1", "y1"])

    def test_foran_gaar_foran_og_kan_ikke_flyttes(self):
        for i in (1, 2, 3):
            self.k.jobb("j%d" % i)
        (self.k.q / "FORAN").write_text("j3\n")
        self.assertEqual(self.k.rekke(), ["j3", "j1", "j2"])
        self.assertEqual(self.k.ko("flytt", "j3", "--som", "deploy", "--sist")[0], 2)
        self.k.ko("flytt", "j2", "--som", "deploy", "--forst")
        self.assertEqual(self.k.rekke(), ["j3", "j2", "j1"])

    def test_bytt_bane_beholder_rang(self):
        self.k.jobb("j1", "x")
        self.k.ko("list")
        rang = json.loads((self.k.q / "inbox-x" / "j1.meta.json").read_text())["rang"]
        self.assertEqual(self.k.ko("endre", "j1", "--som", "deploy", "--bane", "y")[0], 0)
        self.assertTrue((self.k.q / "inbox-y" / "j1.job").exists())
        self.assertTrue((self.k.q / "inbox-y" / "j1.prompt.md").exists())
        self.assertEqual(json.loads((self.k.q / "inbox-y" / "j1.meta.json").read_text())["rang"], rang)


class ArkivTest(unittest.TestCase):
    """#arkiv: arkiver med grunn, gjenopprett til samme plass."""

    def setUp(self):
        self.k = Kobygger(self._testMethodName)

    def tearDown(self):
        self.k.rydd()

    def test_arkiver_og_gjenopprett(self):
        for i in (1, 2, 3):
            self.k.jobb("j%d" % i)
        self.k.ko("list")
        self.assertEqual(self.k.ko("arkiver", "j2", "--som", "deploy", "--grunn", "")[0], 2)
        rc, ut, feil = self.k.ko("arkiver", "j2", "--som", "deploy", "--grunn", "erstattet av r3")
        self.assertEqual(rc, 0, feil)
        self.assertEqual(self.k.rekke(), ["j1", "j3"])
        a = self.k.q / "arkiv" / "t" / "j2"
        info = json.loads((a / "ARKIV.json").read_text())
        self.assertEqual(info["grunn"], "erstattet av r3")
        self.assertEqual(info["av"], "deploy")
        self.assertEqual(sorted(info["filer"]), ["j2.job", "j2.meta.json", "j2.prompt.md"])
        self.assertTrue(info["slettesEtter"] > info["varsel"] > info["naar"])
        rc, ut, feil = self.k.ko("gjenopprett", "j2", "--som", "deploy")
        self.assertEqual(rc, 0, feil)
        self.assertEqual(self.k.rekke(), ["j1", "j2", "j3"])
        self.assertFalse(a.exists())

    def test_arkiver_holdt_jobb_og_gjenopprett_som_holdt(self):
        self.k.jobb("h1", suffiks="hold")
        self.assertEqual(self.k.ko("arkiver", "h1", "--som", "deploy", "--grunn", "foreldet")[0], 0)
        self.k.ko("gjenopprett", "h1", "--som", "deploy")
        self.assertTrue((self.k.q / "inbox-t" / "h1.job.hold").exists())

    def test_kjorende_kan_ikke_arkiveres_eller_endres(self):
        self.k.jobb("j1")
        os.rename(self.k.q / "inbox-t" / "j1.job", self.k.q / "running" / "j1.job")
        rc, _, feil = self.k.ko("arkiver", "j1", "--som", "deploy", "--grunn", "x")
        self.assertEqual(rc, 2)
        self.assertIn("kjører", feil)
        self.assertEqual(self.k.ko("endre", "j1", "--som", "deploy", "--frist", "9")[0], 2)

    def test_gjenopprett_nekter_naar_id_finnes(self):
        self.k.jobb("j1")
        self.k.ko("arkiver", "j1", "--som", "deploy", "--grunn", "x")
        self.k.jobb("j1")
        self.assertEqual(self.k.ko("gjenopprett", "j1", "--som", "deploy")[0], 2)


class TilgangTest(unittest.TestCase):
    """#tilgang: egne jobber, ingen sniking."""

    def setUp(self):
        self.k = Kobygger(self._testMethodName)
        for i in (1, 2, 3):
            self.k.jobb("j%d" % i)
        self.k.ko("list")
        self.k.ko("endre", "j3", "--som", "deploy", "--eier", "claude")

    def tearDown(self):
        self.k.rydd()

    def test_avsender_kan_ikke_flytte_seg_foran(self):
        rc, _, feil = self.k.ko("flytt", "j3", "--som", "claude", "--forst")
        self.assertEqual(rc, 2)
        self.assertIn("foran", feil)

    def test_avsender_kan_endre_og_arkivere_egen_men_ikke_andres(self):
        self.assertEqual(self.k.ko("endre", "j3", "--som", "claude", "--frist", "40")[0], 0)
        self.assertEqual(self.k.ko("endre", "j1", "--som", "claude", "--frist", "40")[0], 2)
        self.assertEqual(self.k.ko("endre", "j3", "--som", "claude", "--eier", "codex")[0], 2)
        self.assertEqual(self.k.ko("arkiver", "j1", "--som", "claude", "--grunn", "x")[0], 2)
        self.assertEqual(self.k.ko("arkiver", "j3", "--som", "claude", "--grunn", "min egen")[0], 0)

    def test_avsender_kan_flytte_egen_nedover(self):
        self.k.ko("flytt", "j3", "--som", "deploy", "--forst")
        self.assertEqual(self.k.ko("flytt", "j3", "--som", "claude", "--sist")[0], 0)
        self.assertEqual(self.k.rekke(), ["j1", "j2", "j3"])

    def test_ko_eiere_fra_fil(self):
        (self.k.q / "KO-EIERE").write_text("losen\n")
        self.assertEqual(self.k.ko("flytt", "j1", "--som", "deploy", "--sist")[0], 2)
        self.assertEqual(self.k.ko("flytt", "j1", "--som", "losen", "--sist")[0], 0)


class LoggTest(unittest.TestCase):
    """#logg: én linje per handling, med hvem, før, etter og grunn."""

    def setUp(self):
        self.k = Kobygger(self._testMethodName)

    def tearDown(self):
        self.k.rydd()

    def test_en_linje_per_handling(self):
        for i in (1, 2):
            self.k.jobb("j%d" % i)
        self.k.ko("list")
        n0 = len(self.k.hendelser())
        self.k.ko("flytt", "j2", "--som", "deploy", "--forst", "--grunn", "haster")
        self.k.ko("endre", "j1", "--som", "deploy", "--frist", "45")
        self.k.ko("endre", "j1", "--som", "deploy", "--frist", "45")   # ingen endring, ingen linje
        self.k.ko("arkiver", "j1", "--som", "deploy", "--grunn", "dobbel")
        self.k.ko("gjenopprett", "j1", "--som", "deploy")
        h = self.k.hendelser()[n0:]
        self.assertEqual([x["handling"] for x in h], ["flytt", "endre", "arkiver", "gjenopprett"])
        self.assertEqual(h[0]["grunn"], "haster")
        self.assertEqual(h[0]["foer"]["plass"], 2)
        self.assertEqual(h[0]["etter"]["plass"], 1)
        self.assertEqual(h[1]["foer"], {"frist": "5"})
        self.assertEqual(h[1]["etter"], {"frist": "45"})
        for x in h:
            self.assertEqual(x["hvem"], "deploy")
            self.assertTrue(x["naar"].endswith("Z"))


class MigreringTest(unittest.TestCase):
    """#migrering: frie suffikser og arkiv-20261110/ → arkivet."""

    def setUp(self):
        self.k = Kobygger(self._testMethodName)
        self.k.jobb("venter1")
        self.k.jobb("runnerhold", suffiks="hold")
        self.k.jobb("reservert", suffiks="hold.RESERVERT")
        self.k.jobb("erstattet", suffiks="hold.ERSTATTET-AV-r2")
        self.k.jobb("trukket", suffiks="hold.TRUKKET-20261027")
        self.k.jobb("flyttet", suffiks="flyttet-til-bane-c")
        f = self.k.q / "inbox-t" / "c1.hold"
        f.write_text(".\nskript\n")
        (self.k.q / "inbox-t" / "foreldrelos.prompt.md").write_text("# x\n")
        g = self.k.q / "arkiv-20261110" / "inbox-w"
        g.mkdir(parents=True)
        (g / "w1.job.hold.avlyst").write_text(".\nskript\n")
        (g / "w1.prompt.md").write_text("# w1\n")

    def tearDown(self):
        self.k.rydd()

    def kjor(self, *args):
        ut = io.StringIO()
        with redirect_stdout(ut):
            rc = migrer.main(["--ko", str(self.k.q), "--json"] + list(args))
        return rc, json.loads(ut.getvalue()) if ut.getvalue().strip().startswith("{") else ut.getvalue()

    def test_torrkjoring_endrer_ingenting(self):
        foer = sorted(p.name for p in (self.k.q / "inbox-t").iterdir())
        rc, pl = self.kjor()
        self.assertEqual(rc, 0)
        self.assertEqual(sorted(x["id"] for x in pl["flytt"]), ["c1", "erstattet", "flyttet", "trukket", "w1"])
        self.assertEqual(pl["foreldreloese_prompter"], ["inbox-t/foreldrelos.prompt.md"])
        self.assertEqual(sorted(p.name for p in (self.k.q / "inbox-t").iterdir()), foer)
        self.assertFalse((self.k.q / "arkiv").exists())

    def test_utfor_krever_ko_eier_og_teller_likt(self):
        rc, _ = self.kjor("--utfor", "--som", "claude")
        self.assertEqual(rc, 2)
        rc, pl = self.kjor("--utfor", "--som", "deploy")
        self.assertEqual(rc, 0)
        arkivert = [x for x in self.k.q.glob("arkiv/*/*/ARKIV.json")]
        self.assertEqual(len(arkivert), len(pl["flytt"]))
        grunner = {json.loads(p.read_text())["id"]: json.loads(p.read_text())["grunn"] for p in arkivert}
        self.assertEqual(grunner["erstattet"], "hold.ERSTATTET-AV-r2")
        self.assertEqual(grunner["w1"], "arkiv-20261110: hold.avlyst")
        self.assertTrue((self.k.q / "arkiv" / "w" / "w1" / "w1.prompt.md").exists())
        igjen = sorted(p.name for p in (self.k.q / "inbox-t").iterdir() if not p.name.endswith((".meta.json", ".prompt.md")))
        self.assertEqual(igjen, ["reservert.job.hold.RESERVERT", "runnerhold.job.hold", "venter1.job"])


class TtlTest(unittest.TestCase):
    """#ttl (T4): simulert klokke. Varsel ved 27 d, sletting ved 30 d, én gang per time fra runneren."""

    def setUp(self):
        self.k = Kobygger(self._testMethodName)
        self.gammel = os.environ.get("KO_NAA")

    def tearDown(self):
        if self.gammel is None:
            os.environ.pop("KO_NAA", None)
        else:
            os.environ["KO_NAA"] = self.gammel
        self.k.rydd()

    def klokke(self, s):
        os.environ["KO_NAA"] = s

    def test_varsel_ved_27_og_sletting_ved_30_dager(self):
        self.k.jobb("g1")
        self.k.jobb("g2")
        self.klokke("2026-12-01T12:00:00Z")
        self.k.ko("arkiver", "g1", "--som", "deploy", "--grunn", "gammel")
        self.klokke("2026-12-05T12:00:00Z")
        self.k.ko("arkiver", "g2", "--som", "deploy", "--grunn", "nyere")
        v = self.k.q / "varsel" / "arkiv-t--g1.json"
        self.klokke("2026-12-28T11:59:59Z")
        self.k.ko("feie", "--som", "runner")
        self.assertFalse(v.exists(), "ikke varsel før 27 d")
        self.klokke("2026-12-28T12:00:00Z")
        rc, ut, _ = self.k.ko("feie", "--som", "runner")
        self.assertEqual(rc, 0)
        self.assertTrue(v.exists())
        n = json.loads(v.read_text())
        self.assertEqual(n["schema"], "haven.losen-queue.notice.v1")
        self.assertEqual(n["slettesEtter"], "2026-12-31T12:00:00Z")
        self.assertEqual(n["grunn"], "gammel")
        self.assertFalse((self.k.q / "varsel" / "arkiv-t--g2.json").exists())
        self.k.ko("feie", "--som", "runner")   # ingen ny linje
        self.klokke("2026-12-31T11:59:59Z")
        self.k.ko("feie", "--som", "runner")
        self.assertTrue((self.k.q / "arkiv" / "t" / "g1").exists(), "ikke slettet før 30 d")
        self.klokke("2026-12-31T12:00:00Z")
        self.k.ko("feie", "--som", "runner")
        self.assertFalse((self.k.q / "arkiv" / "t" / "g1").exists())
        self.assertFalse(v.exists(), "varselet går bort med jobben")
        self.assertTrue((self.k.q / "arkiv" / "t" / "g2").exists())
        h = [x for x in self.k.hendelser() if x["jobb"] == "g1"]
        self.assertEqual([x["handling"] for x in h if x["handling"] != "meta-opprettet"], ["arkiver", "varslet", "slettet"])

    def test_gjenopprett_fjerner_varselet(self):
        self.k.jobb("g1")
        self.klokke("2026-12-01T12:00:00Z")
        self.k.ko("arkiver", "g1", "--som", "deploy", "--grunn", "x")
        self.klokke("2026-12-29T00:00:00Z")
        self.k.ko("feie", "--som", "runner")
        self.assertTrue((self.k.q / "varsel" / "arkiv-t--g1.json").exists())
        self.assertEqual(self.k.ko("gjenopprett", "g1", "--som", "deploy")[0], 0)
        self.assertFalse((self.k.q / "varsel" / "arkiv-t--g1.json").exists())

    def test_hoyst_en_gang_i_timen_og_tilgang(self):
        self.k.jobb("g1")
        self.klokke("2026-12-01T12:00:00Z")
        self.k.ko("arkiver", "g1", "--som", "deploy", "--grunn", "x")
        self.assertEqual(self.k.ko("feie", "--som", "claude")[0], 2)
        self.klokke("2026-12-31T11:30:00Z")
        self.k.ko("feie", "--som", "runner", "--hoyst-hver", "3600")
        self.assertTrue((self.k.q / "varsel" / "arkiv-t--g1.json").exists())
        self.klokke("2026-12-31T12:15:00Z")   # forbi slettesEtter, men bare 45 min siden forrige feiing
        self.k.ko("feie", "--som", "runner", "--hoyst-hver", "3600")
        self.assertTrue((self.k.q / "arkiv" / "t" / "g1").exists())
        self.klokke("2026-12-31T12:31:00Z")
        self.k.ko("feie", "--som", "runner", "--hoyst-hver", "3600")
        self.assertFalse((self.k.q / "arkiv" / "t" / "g1").exists())

    def test_torrkjoring_endrer_ingenting(self):
        self.k.jobb("g1")
        self.klokke("2026-12-01T12:00:00Z")
        self.k.ko("arkiver", "g1", "--som", "deploy", "--grunn", "x")
        self.klokke("2027-02-01T00:00:00Z")
        rc, ut, _ = self.k.ko("feie", "--som", "deploy", "--torr")
        self.assertIn("slettet 1", ut)
        self.assertTrue((self.k.q / "arkiv" / "t" / "g1").exists())


@unittest.skipUnless(RUNNER.exists(), "runner mangler")
class RunnerTest(unittest.TestCase):
    """Ende-til-ende: den ekte runner-koden (KO_RUNNER) mot en testrot."""

    def setUp(self):
        self.k = Kobygger(self._testMethodName)

    def tearDown(self):
        self.k.rydd()

    def test_flytt_nr3_forst_og_runneren_folger(self):
        (self.k.q / "MAKS_SAMTIDIGE").write_text("1\n")
        for i in (1, 2, 3):
            self.k.jobb("r%d" % i)
        self.k.ko("flytt", "r3", "--som", "deploy", "--forst")
        self.k.runner()
        self.assertEqual(self.k.startrekke(), ["r3", "r1", "r2"])
        for i in (1, 2, 3):
            self.assertTrue((self.k.q / "done" / ("r%d.meta.json" % i)).exists(), "meta skal følge jobben til done/")
        self.assertEqual(list((self.k.q / "inbox-t").glob("*.meta.json")), [])

    def test_rang_paa_tvers_av_baner(self):
        # Bane x kommer før y alfabetisk og har den eldste jobben; etter flytt skal y1 likevel starte først.
        # (Ikke x2 før x1 i samme bane: overgangen mellom to jobber i én bane har et kappløp med tilsynet som
        # finnes også i runneren før 11.12; se TESTRESULT.md#plass.)
        (self.k.q / "MAKS_SAMTIDIGE").write_text("1\n")
        self.k.jobb("x1", "x")
        self.k.jobb("y1", "y")
        self.k.ko("flytt", "y1", "--som", "deploy", "--forst")
        self.k.runner()
        self.assertEqual(self.k.startrekke(), ["y1", "x1"])

    def test_touch_og_endring_flytter_ikke(self):
        (self.k.q / "MAKS_SAMTIDIGE").write_text("1\n")
        for i in (1, 2, 3):
            self.k.jobb("r%d" % i)
        self.k.ko("list")
        for n in range(10):
            self.k.ko("endre", "r1", "--som", "deploy", "--frist", str(5 + n))
        for _ in range(3):
            os.utime(self.k.q / "inbox-t" / "r1.job")
            time.sleep(0.01)
        self.k.runner()
        self.assertEqual(self.k.startrekke(), ["r1", "r2", "r3"])

    def test_uten_meta_er_det_som_for(self):
        (self.k.q / "MAKS_SAMTIDIGE").write_text("1\n")
        self.k.jobb("m1", mtime=1765400300)
        self.k.jobb("m2", mtime=1765400100)
        self.k.jobb("m3", mtime=1765400200)
        self.k.runner()
        self.assertEqual(self.k.startrekke(), ["m2", "m3", "m1"])

    def test_arkivert_startes_aldri_og_gjenopprettes_til_samme_plass(self):
        (self.k.q / "MAKS_SAMTIDIGE").write_text("1\n")
        for i in (1, 2, 3):
            self.k.jobb("r%d" % i)
        self.k.ko("list")
        self.k.ko("arkiver", "r2", "--som", "deploy", "--grunn", "test")
        for _ in range(3):
            self.k.runner()
        self.assertNotIn("r2", self.k.startrekke())
        self.assertTrue((self.k.q / "arkiv" / "t" / "r2" / "r2.job").exists())
        # tre nye jobber; r2 kommer tilbake foran dem, på sin gamle plass
        for i in (4, 5):
            self.k.jobb("r%d" % i)
        self.k.ko("gjenopprett", "r2", "--som", "deploy")
        self.assertEqual(self.k.rekke(), ["r2", "r4", "r5"])
        self.k.runner()
        self.assertEqual(self.k.startrekke(), ["r1", "r3", "r2", "r4", "r5"])

    def test_runneren_feier(self):
        (self.k.q / "verktoy").mkdir()
        shutil.copy(HER / "ko.py", self.k.q / "verktoy" / "ko.py")
        self.k.jobb("g1")
        self.k.ko("arkiver", "g1", "--som", "deploy", "--grunn", "test")
        a = self.k.q / "arkiv" / "t" / "g1" / "ARKIV.json"
        info = json.loads(a.read_text())
        info["slettesEtter"] = "2000-01-01T00:00:00Z"
        a.write_text(json.dumps(info, indent=2))
        self.k.runner(alarm=60)
        self.assertFalse(a.parent.exists())
        self.assertIn("slettet 1", (self.k.q / "logs" / "ko-feiing.log").read_text())
        self.assertTrue((self.k.q / "logs" / ".ko-feiet").exists())

    def test_stopp_legger_jobben_tilbake_som_holdt(self):
        self.k.jobb("lang", sek=60, frist=5)
        p = self.k.runner(alarm=120, bakgrunn=True)
        try:
            frist = time.time() + 40
            while time.time() < frist and not (self.k.q / "running" / "lang.job").exists():
                time.sleep(0.5)
            self.assertTrue((self.k.q / "running" / "lang.job").exists(), "jobben startet ikke")
            time.sleep(1)
            rc, ut, feil = self.k.ko("stopp", "lang", "--som", "deploy", "--grunn", "test av stopp")
            self.assertEqual(rc, 0, feil)
            p.wait(timeout=90)
        finally:
            if p.poll() is None:
                p.kill()
        self.assertTrue((self.k.q / "inbox-t" / "lang.job.hold.STOPPET").exists())
        self.assertTrue((self.k.q / "inbox-t" / "lang.prompt.md").exists())
        self.assertFalse((self.k.q / "done" / "lang.job").exists())
        self.assertIn("STOPPET", (self.k.q / "logs" / "runner.log").read_text())
        self.assertEqual(self.k.ko("stopp", "lang", "--som", "deploy", "--grunn", "x")[0], 2)


class FerdigOgKjorerTest(unittest.TestCase):
    """«Ferdig» og kjørende-detaljer i list --detaljer (flaten «Køer», WP8)."""

    def setUp(self):
        self.k = Kobygger("ferdig")

    def tearDown(self):
        shutil.rmtree(self.k.rot, ignore_errors=True)

    def lag_ferdig(self, jid, rc, t):
        d = self.k.q / "done"
        (d / (jid + ".job")).write_text(".\nskript\nut/x.txt\n5\nHAVEN-Deploy/_handoff/ko-test.sh\n0\n")
        (d / (jid + ".prompt.md")).write_text("# Ferdig %s\n" % jid)
        (d / (jid + ".svar.md")).write_text("ok\nEXIT=%d\n" % rc)
        (self.k.q / "logs" / (jid + ".stdout.log")).write_text("ut\n")
        (d / (jid + ".done")).write_text("")
        os.utime(d / (jid + ".done"), (t, t))

    def test_ferdig_er_nyeste_forst_med_exit_og_svar(self):
        self.lag_ferdig("f1", 0, 1765400100)
        self.lag_ferdig("f2", 3, 1765400200)
        self.lag_ferdig("f3", 0, 1765400300)
        rc, ut, _ = self.k.ko("list", "--json", "--detaljer", "--ferdig", "2")
        self.assertEqual(rc, 0)
        f = json.loads(ut)["ferdig"]
        self.assertEqual([x["id"] for x in f], ["f3", "f2"])
        self.assertEqual(f[1]["exit"], 3)
        self.assertEqual(f[0]["tittel"], "Ferdig f3")
        self.assertEqual(f[0]["svar"], "done/f3.svar.md")
        self.assertEqual(f[0]["logg"], "logs/f3.stdout.log")
        self.assertTrue(f[0]["ferdig"].startswith("2025-12-10T"))

    def test_uten_detaljer_ingen_ferdig(self):
        self.lag_ferdig("f1", 0, 1765400100)
        self.assertNotIn("ferdig", json.loads(self.k.ko("list", "--json")[1]))

    def test_kjorende_har_starttid_fra_runnerloggen_og_bane(self):
        self.k.jobb("k1")
        os.rename(self.k.q / "inbox-t" / "k1.job", self.k.q / "running" / "k1.job")
        os.rename(self.k.q / "inbox-t" / "k1.prompt.md", self.k.q / "running" / "k1.prompt.md")
        (self.k.q / "logs" / "runner.log").write_text(
            "2026-12-11T10:00:00Z START k1 bane=gammel cwd=. sandbox=skript\n"
            "2026-12-11T11:31:00Z START k1 bane=astra cwd=. sandbox=skript\n")
        rc, ut, _ = self.k.ko("list", "--json", "--detaljer")
        d = json.loads(ut)
        self.assertEqual(d["kjorer"], ["k1"])
        k = d["kjorerDetaljer"][0]
        self.assertEqual((k["id"], k["startet"], k["bane"], k["tittel"]), ("k1", "2026-12-11T11:31:00Z", "astra", "Testjobb k1"))
        self.assertEqual(k["pider"], [])
        self.assertEqual(k["felt"]["skript"], "HAVEN-Deploy/_handoff/ko-test.sh")

    def test_pid_fra_etterkommerlista_naar_miljoet_er_skjult(self):
        # launchd-startede jobber viser ikke miljøet i ps -E; runneren fører etterkommere med starttid.
        p = subprocess.Popen(["sleep", "30"])
        try:
            l = subprocess.run(["ps", "-o", "lstart=", "-p", str(p.pid)], capture_output=True, text=True).stdout
            (self.k.q / "logs" / "k2.etterkommere").write_text(
                "%d|%s\n%d|Mon Jan  1 00:00:00 2001\n" % (p.pid, l.rstrip("\n"), os.getpid()))
            self.assertEqual(ko.jobbprosesser("k2", self.k.q), [p.pid])
        finally:
            p.kill()
            p.wait()


if __name__ == "__main__":
    unittest.main()
