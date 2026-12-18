"""HAVEN mode WP-A (Kjetil 2026-12-18): a lesson seen twice must name what enforces it."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import purpose_dev  # noqa: E402


def lesson(**kw):
    base = {"lessonRef": "lesson.x"}
    base.update(kw)
    return base


class EnforcementTests(unittest.TestCase):
    def test_seen_twice_without_enforcement_fails(self):
        errs = purpose_dev.enforcement_errors(lesson(occurrences=[{"date": "2026-12-01", "source": "a"}, {"date": "2026-12-02", "source": "b"}]))
        self.assertEqual(len(errs), 1)
        self.assertIn("uten enforcedBy", errs[0])

    def test_seen_twice_with_check_passes(self):
        l = lesson(occurrences=[{"date": "2026-12-01", "source": "a"}, {"date": "2026-12-02", "source": "b"}],
                   enforcedBy=["runner:byggesti-backup"])
        self.assertEqual(purpose_dev.enforcement_errors(l), [])

    def test_judgment_is_allowed_but_counted_separately(self):
        l = lesson(occurrences=[{"date": "2026-12-01", "source": "a"}, {"date": "2026-12-02", "source": "b"}],
                   enforcedBy=["judgment:krever å lese brukerens hensikt"])
        self.assertEqual(purpose_dev.enforcement_errors(l), [])
        st = purpose_dev.enforcement_status({"lessons": [l]})
        self.assertEqual(st["judgmentOnly"], 1)
        self.assertEqual(st["enforced"], 0)

    def test_seen_once_needs_nothing(self):
        self.assertEqual(purpose_dev.enforcement_errors(lesson(occurrences=[{"date": "2026-12-01", "source": "a"}])), [])
        self.assertEqual(purpose_dev.enforcement_errors(lesson()), [])

    def test_text_is_not_an_enforcement_kind(self):
        errs = purpose_dev.enforcement_errors(lesson(enforcedBy=["claude.md:står i CLAUDE.md"]))
        self.assertEqual(len(errs), 1)
        errs = purpose_dev.enforcement_errors(lesson(enforcedBy=["runner:"]))
        self.assertEqual(len(errs), 1)

    def test_malformed_occurrences_fail(self):
        self.assertTrue(purpose_dev.enforcement_errors(lesson(occurrences=[{"date": "2026-12-01"}])))

    def test_register_validates(self):
        _, _, ls = purpose_dev.load_all()
        errs = [e for l in ls["lessons"] for e in purpose_dev.enforcement_errors(l)]
        self.assertEqual(errs, [])


if __name__ == "__main__":
    unittest.main()
