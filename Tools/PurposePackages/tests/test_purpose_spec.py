"""purpose_dev.py spec: en PDD som haven.purpose-spec.v0 til fanen «Formålsspesifikasjoner» (PDD_formaalsspec-i-workbench WP1)."""
import os
from pathlib import Path
import sys
import tempfile
import unittest

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import purpose_spec as ps
import purpose_tree as pt

SPEC = """# Formålsspesifikasjon — eksempel

## 0. Intensjon (ordrett)

> Lag noe.

## 1. Formålstre

Forankret under `purpose://human-agency`.

| Kode | purposeRef | Tittel | Goal (outcome) | Verifier | Status |
|---|---|---|---|---|---|
| — | `purpose://candidate.eks.root` | Roten | Alt virker | T-R | candidate |
| **A** | `…eks.read` | Lese | Leser | T-A | candidate |
| A1 | `…eks.read.docx` | Word | Docx leses | T-A1 | candidate |
| A2 | `…eks.read.pdf` | PDF | PDF leses | T-A2 | candidate |
| B | `…eks.share` | Dele | Deler | T-B | candidate |
| B1 | `…eks.share.link` | Lenke | Lenken virker | T-B1 | candidate |

## 2. Avgrensning

Ikke mer.

## 3. Forventningskontrakt

| Du gjør | Du ser |
|---|---|
| åpner | lista |
| velger | spesifikasjonen |

## 5. Avledede tester

| Test | Formål | Hvordan |
|---|---|---|
| test.a1 | A1 | fixture |
| test.a2 | A2 | fixture |
| test.b1 | B1 | fixture |

## 6. Åpne spørsmål

Ingen.

## 7. Revisjonslogg

| # | Dato | Hva |
|---|---|---|
| 1 | 2026-12-12 | Første |
"""

STATUS = """# STATUS
## Porter
- G1: godkjent 2026-12-12 (Kjetil)        (formålsspesifikasjon)
- G1-GUI: venter        (bilde)
- G2: venter        (plan)
- G3: venter        (akseptanse)
"""

KB = {
    "purpose://root": {"purposeRef": "purpose://root", "parentRef": None, "interests": ["human-worth", "agency"]},
    "purpose://human-agency": {"purposeRef": "purpose://human-agency", "parentRef": "purpose://root",
                               "interests": ["agency", "consent"]},
}


def make(tmp, spec=SPEC, status=STATUS, name="PDD_eks_2026-12-12", images=False):
    d = os.path.join(tmp, name)
    os.makedirs(d)
    Path(d, "FORMAALSSPEC.md").write_text(spec, encoding="utf-8")
    Path(d, "STATUS.md").write_text(status, encoding="utf-8")
    if images:
        os.makedirs(os.path.join(d, "images"))
        Path(d, "images", "a.png").write_bytes(b"\x89PNG")
    return d


class PurposeSpecTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def test_fs_tree_hierarchy_code_prefix(self):
        """test.fs.tree-hierarchy: A1 og A2 under A, B1 under B, A og B under roten, uten Forelder-kolonne."""
        spec = ps.build(make(self.tmp), KB)
        by = {n["ref"]: n for n in spec["tree"]["nodes"]}
        parent = {n["code"]: by.get(n["parentRef"], {}).get("code") for n in spec["tree"]["nodes"]}
        self.assertEqual(parent["A1"], "A")
        self.assertEqual(parent["A2"], "A")
        self.assertEqual(parent["B1"], "B")
        self.assertEqual(parent["A"], parent["B"])
        self.assertIsNone(by[spec["tree"]["rootRef"]]["parentRef"])
        self.assertFalse([n for n in spec["notes"] if "ingen forelder" in n])

    def test_fs_sections_rows_match_file(self):
        """test.fs.sections: radene i §3, §5 og §7 er like fila."""
        spec = ps.build(make(self.tmp), KB)
        self.assertEqual(len(spec["sections"]["s3"]["rows"]), 2)
        self.assertEqual(len(spec["sections"]["s5"]["rows"]), 3)
        self.assertEqual(spec["sections"]["s5"]["columns"], ["Test", "Formål", "Hvordan"])
        self.assertEqual(spec["sections"]["s7"]["rows"][0]["Hva"], "Første")
        self.assertIn("Lag noe.", spec["sections"]["s0"]["text"])
        self.assertEqual(spec["schema"], "haven.purpose-spec.v0")
        self.assertEqual(len(spec["sha256"]), 64)

    def test_fs_parse_warnings_never_empty(self):
        """test.fs.parse-warnings: §1 uten purposeRef gir tree null og en merknad, ikke en tom spes."""
        bad = SPEC.replace("purposeRef", "Ref").replace("purpose://candidate.eks.root", "x")
        spec = ps.build(make(self.tmp, spec=bad), KB)
        self.assertIsNone(spec["tree"])
        self.assertTrue(spec["notes"][0].startswith("§1 kunne ikke leses"))
        self.assertEqual(len(spec["sections"]["s5"]["rows"]), 3)

    def test_fs_parse_warnings_missing_section(self):
        spec = ps.build(make(self.tmp, spec=SPEC.replace("## 6. Åpne spørsmål\n\nIngen.\n", "")), KB)
        self.assertIn("§6 mangler", spec["notes"])

    def test_fs_interests_inherited_along_anchor(self):
        """test.fs.interests: arvede interesser langs ankerkjeden, uten duplikater, med kilde."""
        spec = ps.build(make(self.tmp), KB)
        i = spec["interests"]
        self.assertEqual(i["anchorRef"], "purpose://human-agency")
        self.assertEqual([x["interest"] for x in i["inherited"]], ["agency", "consent", "human-worth"])
        self.assertEqual(i["inherited"][2]["from"], "purpose://root")

    def test_fs_interests_no_anchor_and_unknown_anchor(self):
        no_anchor = ps.build(make(self.tmp, spec=SPEC.replace("Forankret under `purpose://human-agency`.", "")), KB)
        self.assertIsNone(no_anchor["interests"]["anchorRef"])
        self.assertTrue(no_anchor["interests"]["note"].startswith("Ingen interesser"))
        unknown = ps.build(make(self.tmp, spec=SPEC.replace("human-agency", "finnes-ikke"), name="PDD_b_2026-12-12"), KB)
        self.assertIn("finnes ikke i formålsbasen", unknown["interests"]["note"])
        self.assertEqual(unknown["interests"]["inherited"], [])

    def test_fs_interests_own_column(self):
        spec_text = SPEC.replace("| Kode | purposeRef | Tittel | Goal (outcome) | Verifier | Status |\n|---|---|---|---|---|---|",
                                 "| Kode | purposeRef | Tittel | Goal (outcome) | Verifier | Status | Interesser |\n|---|---|---|---|---|---|---|")
        spec_text = spec_text.replace("| A1 | `…eks.read.docx` | Word | Docx leses | T-A1 | candidate |",
                                      "| A1 | `…eks.read.docx` | Word | Docx leses | T-A1 | candidate | learning, sharing |")
        spec = ps.build(make(self.tmp, spec=spec_text), KB)
        a1 = next(n for n in spec["tree"]["nodes"] if n["code"] == "A1")
        self.assertEqual(spec["interests"]["own"][a1["ref"]], ["learning", "sharing"])

    def test_fs_gate_choice_needs_document(self):
        """test.fs.gate-choice: bare neste port som venter og har dokumentet sitt, er klar."""
        without = ps.build(make(self.tmp), KB)
        self.assertIsNone(without["readyGate"])
        self.assertIn("G1-GUI venter, men images/ finnes ikke", without["readyText"])
        with_images = ps.build(make(self.tmp, images=True, name="PDD_c_2026-12-12"), KB)
        self.assertEqual(with_images["readyGate"], "G1-GUI")

    def test_code_parent_convention(self):
        by_code = {"A": {"ref": "purpose://x.a"}}
        self.assertEqual(pt._code_parent("A1", by_code), "purpose://x.a")
        self.assertEqual(pt._code_parent("A12b", by_code), "purpose://x.a")
        self.assertEqual(pt._code_parent("B", by_code), "root")
        self.assertIsNone(pt._code_parent("R", by_code))
        self.assertIsNone(pt._code_parent("pc.chat", by_code))
        self.assertIsNone(pt._code_parent("C1", by_code))


if __name__ == "__main__":
    unittest.main()


class PublishAndDecisionsTests(unittest.TestCase):
    """Skrivevei A (Kjetil 2026-12-13: «A så B»): test.fs.publish og test.fs.decision-written."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def decision(self, d, outcome="godkjent", gate="G1-GUI", comment="", sha=None, did="d-1"):
        return {"schema": ps.DECISIONS_SCHEMA, "decisions": [{
            "schema": ps.DECISION_SCHEMA, "kind": "spec", "id": did, "specID": os.path.basename(d),
            "pdd": os.path.basename(d), "gate": gate, "decision": outcome, "comment": comment,
            "sha256": sha or ps.content_sha(d, gate), "revision": 1, "at": "2026-12-13T19:05:00Z", "by": "uuid-eier"}]}

    def test_publish_bundle_only_ready_folders_and_never_writes(self):
        ready = make(self.tmp, images=True)
        make(self.tmp, name="PDD_uten-bilder_2026-12-12")
        before = sorted(os.listdir(ready))
        self.assertEqual(ps.publishable(self.tmp), [ready])
        b = ps.bundle(ps.publishable(self.tmp), KB, now="2026-12-13T00:00:00Z")
        self.assertEqual(b["schema"], ps.BUNDLE_SCHEMA)
        self.assertEqual([s["id"] for s in b["specs"]], ["PDD_eks_2026-12-12"])
        self.assertEqual(b["specs"][0]["readyGate"], "G1-GUI")
        self.assertEqual(sorted(os.listdir(ready)), before)
        b2 = ps.bundle([ready, os.path.join(self.tmp, "ikke-pdd")], KB)
        self.assertEqual(b2["skipped"], [["ikke-pdd", "ikke en PDD-mappe"]])

    def test_sha_covers_the_gate_document(self):
        d = make(self.tmp, images=True)
        before = ps.build(d, KB)
        Path(d, "images", "b.png").write_bytes(b"\x89PNG2")
        after = ps.build(d, KB)
        self.assertNotEqual(before["sha256"], after["sha256"])
        self.assertEqual(before["specSha256"], after["specSha256"])

    def test_approval_sets_gate_once_and_keeps_description(self):
        d = make(self.tmp, images=True)
        export = self.decision(d, comment="[A2] fint")
        dry = ps.apply_decisions(export, self.tmp, dry_run=True)
        self.assertIn("satt til godkjent", dry[0][1])
        self.assertEqual(ps.gate_status(d)["G1-GUI"], "venter")
        ps.apply_decisions(export, self.tmp)
        status = Path(d, "STATUS.md").read_text(encoding="utf-8")
        self.assertIn("- G1-GUI: godkjent 2026-12-13 (eier i Workbench 19:05Z: «[A2] fint»; revisjon 1", status)
        self.assertIn("        (bilde)", status)
        self.assertTrue(ps.gate_status(d)["G1-GUI"].startswith("godkjent 2026-12-13"))
        self.assertEqual(ps.gate_status(d)["G2"], "venter")
        self.assertTrue(ps.last_decision(d)["applied"])
        again = ps.apply_decisions(export, self.tmp)
        self.assertIn("allerede ført inn", again[0][1])
        self.assertEqual(len(ps._read_decisions(d)), 1)

    def test_changed_file_or_rejection_never_sets_the_gate(self):
        d = make(self.tmp, images=True)
        stale = ps.apply_decisions(self.decision(d, sha="0" * 64, did="d-stale"), self.tmp)
        self.assertIn("annen versjon", stale[0][1])
        rejected = ps.apply_decisions(self.decision(d, outcome="avvist", did="d-avvist"), self.tmp)
        self.assertIn("venter fortsatt", rejected[0][1])
        self.assertEqual(ps.gate_status(d)["G1-GUI"], "venter")
        status = Path(d, "STATUS.md").read_text(encoding="utf-8")
        self.assertIn("G1-GUI avvist i Workbench uten kommentar", status)
        self.assertEqual([r["applied"] for r in ps._read_decisions(d)], [False, True])

    def test_bad_input_is_refused(self):
        d = make(self.tmp, images=True)
        with self.assertRaises(ValueError):
            ps.apply_decisions({"schema": "feil"}, self.tmp)
        bad = self.decision(d)
        bad["decisions"][0]["pdd"] = "../../etc"
        bad["decisions"][0]["specID"] = "../../etc"
        self.assertIn("ugyldig", ps.apply_decisions(bad, self.tmp)[0][1])
