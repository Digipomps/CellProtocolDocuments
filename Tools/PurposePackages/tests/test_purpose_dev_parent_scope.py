"""WP1 / purpose://purpose-refs.read-and-required: parent, scope and lookup."""
import contextlib
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import purpose_dev as dev
import purpose_notation as pn


class ParentScope(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="wp1-", dir=TOOLS.parents[1])
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.addCleanup(patch.stopall)
        patch.object(dev, "DELIVERABLES", str(self.base)).start()

    def cli(self, *args):
        output = io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            try:
                code = dev.main(list(args))
            except SystemExit as exc:
                code = exc.code
        return code, output.getvalue()

    def new(self, *args, slug="wp1-example"):
        return self.cli("new", slug, "--intent", "Krev eksplisitt forankring", *args)

    def created(self):
        paths = list(self.base.glob("PDD_*/FORMAALSSPEC.md"))
        self.assertEqual(len(paths), 1)
        return paths[0]

    def row(self):
        text = self.created().read_text(encoding="utf-8")
        section = text.split("## 1.", 1)[1].split("## 2.", 1)[0]
        rows = [[c.strip() for c in line.strip("|").split("|")]
                for line in section.splitlines() if line.startswith("|")]
        return dict(zip(rows[0], rows[2]))

    def spec(self, *, parent="purpose://root", scope="protocol", scope_name="",
             ref="purpose://wp1-example", extra=""):
        path = self.base / "FORMAALSSPEC.md"
        path.write_text(
            "# WP1\n\n## 1. Formålstre\n\n"
            "| purposeRef | Tittel | parentRef | scope | scopeName | Goal (outcome) | Verifier | Status |\n"
            "|---|---|---|---|---|---|---|---|\n"
            f"| {ref} | WP1 | {parent} | {scope} | {scope_name} | Forankring | unittest | candidate |\n"
            + extra + "\n## 2. Avgrensning\n", encoding="utf-8")
        return path

    def errors(self):
        return dev.validate_taskdir(str(self.base), {"packages": []})

    def test_new_requires_parent(self):
        code, output = self.new("--scope", "protocol")
        self.assertEqual(code, 2, output)
        self.assertIn("required: --parent", output)
        self.assertEqual(list(self.base.iterdir()), [])

    def test_new_requires_scope(self):
        code, output = self.new("--parent", "purpose://root")
        self.assertEqual(code, 2, output)
        self.assertIn("required: --scope", output)
        self.assertEqual(list(self.base.iterdir()), [])

    def test_new_writes_parent_scope_and_preserves_template_ref(self):
        code, output = self.new("--parent", "purpose://root", "--scope", "protocol")
        self.assertEqual(code, 0, output)
        row = self.row()
        self.assertEqual(row["purposeRef"], "purpose://candidate.wp1-example.root")
        self.assertEqual(row["parentRef"], "purpose://root")
        self.assertEqual(row["scope"], "protocol")
        self.assertEqual(row["scopeName"], "")
        self.assertEqual(row["Status"], "candidate")
        self.assertEqual(dev.validate_taskdir(str(self.created().parent), {"packages": []}), [])

    def test_new_accepts_all_canonical_scopes(self):
        notation = pn.Notation()
        for scope in notation.scopes:
            with self.subTest(scope=scope):
                names = notation.scope_names.get(scope, [])
                args = ["--scope-name", names[0]] if names else []
                code, output = self.new("--parent", "purpose://root", "--scope", scope,
                                        *args, slug="canonical-" + scope)
                self.assertEqual(code, 0, output)

    def test_new_translates_all_legacy_scopes(self):
        for legacy, fields in pn.Notation().legacy_scope.items():
            with self.subTest(legacy=legacy):
                code, output = self.new("--parent", "purpose://root", "--scope", legacy,
                                        slug="legacy-" + legacy)
                self.assertEqual(code, 0, output)
                path = next(self.base.glob(f"PDD_legacy-{legacy}_*/FORMAALSSPEC.md"))
                text = path.read_text(encoding="utf-8").split("## 2.")[0]
                self.assertIn(f"| {fields['scope']} | {fields.get('scopeName', '')} |", text)
                self.assertEqual(dev.validate_taskdir(str(path.parent), {"packages": []}), [])

    def test_new_rejects_underscore_metadata_as_scope(self):
        code, output = self.new("--parent", "purpose://root", "--scope", "_source")
        self.assertEqual(code, 2, output)
        self.assertIn("invalid choice: '_source'", output)
        self.assertEqual(list(self.base.iterdir()), [])

    def test_new_rejects_unknown_scope(self):
        code, output = self.new("--parent", "purpose://root", "--scope", "planet")
        self.assertEqual(code, 2, output)
        self.assertIn("invalid choice: 'planet'", output)

    def test_new_requires_scope_name_for_named_scope(self):
        code, output = self.new("--parent", "purpose://root", "--scope", "service")
        self.assertEqual(code, 1, output)
        self.assertIn("scopeName", output)
        self.assertEqual(list(self.base.iterdir()), [])

    def test_new_rejects_invalid_scope_name(self):
        code, output = self.new("--parent", "purpose://root", "--scope", "service",
                                "--scope-name", "unknown")
        self.assertEqual(code, 1, output)
        self.assertIn("scopeName", output)

    def test_new_rejects_scope_name_for_unnamed_scope(self):
        code, output = self.new("--parent", "purpose://root", "--scope", "protocol",
                                "--scope-name", "gui")
        self.assertEqual(code, 1, output)
        self.assertIn("skal ikke ha scopeName", output)

    def test_new_legacy_scope_name_cannot_be_overridden(self):
        code, output = self.new("--parent", "purpose://root", "--scope", "korr",
                                "--scope-name", "gui")
        self.assertEqual(code, 1, output)
        self.assertIn("scopeName", output)

    def test_new_normalizes_parent(self):
        code, output = self.new("--parent", "  purpose://candidate.root). ", "--scope", "prot")
        self.assertEqual(code, 0, output)
        self.assertEqual(self.row()["parentRef"], "purpose://root")

    def test_new_follows_parent_alias_and_retirement(self):
        nodes = [dict(purposeRef="purpose://old", formerRefs=["purpose://alias"],
                      status="retired", replacedBy="purpose://root"),
                 dict(purposeRef="purpose://root", status="active", scope="commons")]
        with patch.object(pn, "load_registry", return_value=nodes):
            code, output = self.new("--parent", "purpose://alias", "--scope", "prot")
        self.assertEqual(code, 0, output)
        self.assertEqual(self.row()["parentRef"], "purpose://root")

    def test_new_reports_unknown_parent_notation_code(self):
        code, output = self.new("--parent", "purpose://wp1-does-not-exist", "--scope", "prot")
        self.assertEqual(code, 1, output)
        self.assertIn("unknown:", output)
        self.assertEqual(list(self.base.iterdir()), [])

    def test_new_reports_invalid_parent_notation_code(self):
        code, output = self.new("--parent", "purpose://Invalid/parent", "--scope", "prot")
        self.assertEqual(code, 1, output)
        self.assertIn("bad-syntax:", output)

    def test_new_uses_validate_node_before_creating_files(self):
        with patch.object(pn.Notation, "validate_node", return_value=["node-rejected"]) as check:
            code, output = self.new("--parent", "purpose://root", "--scope", "prot")
        self.assertEqual(code, 1, output)
        check.assert_called_once()
        self.assertEqual(check.call_args.args[0]["status"], "candidate")
        self.assertIn("node-rejected", output)
        self.assertEqual(list(self.base.iterdir()), [])

    def test_new_rejects_scope_broader_than_parent(self):
        nodes = [dict(purposeRef="purpose://wp1-parent", scope="protocol")]
        with patch.object(pn, "load_registry", return_value=nodes):
            code, output = self.new("--parent", "purpose://wp1-parent", "--scope", "commons")
        self.assertEqual(code, 1, output)
        self.assertIn("bredere enn forelderens", output)

    def test_validate_requires_parent(self):
        self.spec(parent="")
        self.assertIn("parentRef", "\n".join(self.errors()))

    def test_validate_rejects_unknown_parent(self):
        self.spec(parent="purpose://wp1-does-not-exist")
        self.assertIn("parentRef", "\n".join(self.errors()))

    def test_validate_requires_scope(self):
        self.spec(scope="")
        self.assertIn("scope", "\n".join(self.errors()))

    def test_validate_rejects_invalid_scope(self):
        self.spec(scope="planet")
        self.assertIn("scope", "\n".join(self.errors()))

    def test_validate_rejects_invalid_scope_name(self):
        self.spec(scope="service", scope_name="unknown")
        self.assertIn("scopeName", "\n".join(self.errors()))

    def test_validate_checks_scope_rank(self):
        nodes = [dict(purposeRef="purpose://wp1-parent", scope="protocol")]
        with patch.object(pn, "load_registry", return_value=nodes):
            self.spec(parent="purpose://wp1-parent", scope="commons")
            self.assertIn("bredere enn forelderens", "\n".join(self.errors()))
            self.spec(parent="purpose://wp1-parent", scope="protocol")
            self.assertEqual(self.errors(), [])
            self.spec(parent="purpose://wp1-parent", scope="service", scope_name="gui")
            self.assertEqual(self.errors(), [])

    def test_validate_old_task_fails_but_global_does_not_scan_tasks(self):
        (self.base / "FORMAALSSPEC.md").write_text("# Gammel PDD\n", encoding="utf-8")
        self.assertTrue(self.errors())
        with patch.object(dev, "validate_taskdir", side_effect=AssertionError("global scanned tasks")):
            # Real global validation has known unrelated errors; it must not scan PDDs.
            code, output = self.cli("validate")
        self.assertIn("Book 23-noder", output)
        self.assertNotIn("FORMAALSSPEC", output)

    def test_validate_requires_spec_file(self):
        self.assertIn("FORMAALSSPEC.md", "\n".join(self.errors()))

    def test_validate_cannot_borrow_fields_from_later_section(self):
        path = self.spec(parent="", scope="")
        path.write_text(path.read_text() + "\n| purposeRef | parentRef | scope |\n"
                        "|---|---|---|\n| purpose://elsewhere | purpose://root | protocol |\n")
        errors = "\n".join(self.errors())
        self.assertIn("parentRef", errors)
        self.assertIn("scope", errors)

    def test_validate_reads_root_not_child(self):
        path = self.spec(parent="", scope="")
        text = path.read_text()
        root = next(line for line in text.splitlines() if line.startswith("| purpose://wp1-example |"))
        child = "| purpose://wp1-example.child | Child | purpose://wp1-example | protocol | | Child | unittest | candidate |"
        path.write_text(text.replace(root, child + "\n" + root))
        errors = "\n".join(self.errors())
        self.assertIn("parentRef", errors)
        self.assertIn("scope", errors)


class Lookup(unittest.TestCase):
    def test_lessons_filter_tags_despite_shared_purpose(self):
        lessons = {"lessons": [
            dict(lessonRef="hit", tags=["validation"], purposeRefs=["purpose://quality"]),
            dict(lessonRef="miss", tags=["unrelated"], purposeRefs=["purpose://quality"])]}
        hits = dev.matching_lessons(lessons, {"validation"}, set(), {"purpose://quality"})
        self.assertEqual([l["lessonRef"] for l in hits], ["hit"])

    def test_lessons_filter_surfaces(self):
        lessons = {"lessons": [dict(lessonRef="explicit", tags=[], surfaces=["binding"]),
                                dict(lessonRef="tagged", tags=["binding"]),
                                dict(lessonRef="miss", tags=[], surfaces=["web"])]}
        hits = dev.matching_lessons(lessons, set(), {"binding"}, set())
        self.assertEqual([l["lessonRef"] for l in hits], ["explicit", "tagged"])

    def test_kb_matches_comma_separated_tags(self):
        kb, _, _ = dev.load_all()
        hits = dev.kb_matches(kb, {"purpose,validation,agent-job,catalog,matcher"})
        self.assertIn("purpose://validation", {n["purposeRef"] for n in hits})

    def test_lookup_cli_filters_lessons_and_supplies_parents(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = dev.main(["lookup", "--tags", "purpose,validation,agent-job,catalog,matcher",
                             "--surfaces", "cell,scaffold,binding,python,codex"])
        self.assertEqual(code, 0)
        text = out.getvalue()
        self.assertIn("- purpose://validation [", text)
        _, _, ls = dev.load_all()
        terms = {"purpose", "validation", "agent-job", "catalog", "matcher",
                 "cell", "scaffold", "binding", "python", "codex"}
        expected = {l["lessonRef"] for l in ls["lessons"]
                    if (set(l.get("tags", [])) | set(l.get("surfaces", []))) & terms}
        actual = {l["lessonRef"] for l in ls["lessons"] if "* " + l["lessonRef"] + " (" in text}
        self.assertEqual(actual, expected)
        self.assertGreater(len(actual), 0)
        self.assertLess(len(actual), len(ls["lessons"]))

    def test_lookup_uses_surfaces_for_parent_suggestions(self):
        text = dev.lookup([], ["validation"])
        self.assertIn("- purpose://validation [", text)


if __name__ == "__main__":
    unittest.main()
