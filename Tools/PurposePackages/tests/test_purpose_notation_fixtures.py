"""Samsvarsfixtures for formålsnotasjonen, kjørt som unittest.

Samme fil (Book/haven_purpose_notation_v1.fixtures.json) kjøres av Swift (CellBase,
PurposeRefNotationTests). Seksjonene: normalize (med fixturenes register og commons-kart),
syntax (bare formen) og validateNode.
"""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import purpose_notation as pn  # noqa: E402


class NotationFixtures(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fx = json.loads(pn.FIXTURES_PATH.read_text(encoding="utf-8"))
        cls.n = pn.Notation(nodes=cls.fx["registry"], commons_map=cls.fx["commons"])

    def test_normalize(self):
        for case in self.fx["normalize"]:
            with self.subTest(input=case["input"]):
                try:
                    got = {"ref": self.n.normalize(case["input"])}
                except pn.NotationError as e:
                    got = {"error": e.code}
                self.assertEqual(got, {k: case[k] for k in ("ref", "error") if k in case})

    def test_syntax(self):
        self.assertGreaterEqual(len(self.fx["syntax"]), 20)
        for case in self.fx["syntax"]:
            with self.subTest(input=case["input"]):
                err = self.n.check_syntax(case["input"])
                got = {"ok": True} if err is None else {"error": err.code}
                self.assertEqual(got, {"ok": True} if case.get("ok") else {"error": case["error"]})

    def test_length_is_counted_in_unicode_scalars(self):
        self.assertEqual(pn.load_notation()["ref"]["maxLengthUnit"], "unicodeScalars")
        ref = "purpose://" + "é" * 60  # 60 grafemer, 130 skalarer
        self.assertEqual(self.n.check_syntax(ref).code, "too-long")
        self.assertTrue(any(c["input"] == ref for c in self.fx["syntax"]), "tilfellet må stå i den delte fila")

    def test_trailing_line_break_is_bad_syntax(self):
        # Pythons `$` godtar et avsluttende linjeskift; Swift (CellBase) gjør det ikke.
        for ref in ("purpose://exchange.buy\n", "purpose://root\n", "purpose://prompt.unknown\n"):
            with self.subTest(ref=ref):
                err = self.n.check_syntax(ref)
                self.assertIsNotNone(err)
                self.assertEqual(err.code, "bad-syntax")

    def test_validate_node(self):
        for case in self.fx["validateNode"]:
            with self.subTest(name=case["name"]):
                self.assertEqual(bool(self.n.validate_node(case["node"])), not case["valid"])

    def test_cli_runner_agrees(self):
        self.assertEqual(pn.run_fixtures(), 0)


if __name__ == "__main__":
    unittest.main()
