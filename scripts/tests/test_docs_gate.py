import unittest
from unittest.mock import patch
from docs_gate import check


class Gate(unittest.TestCase):
    def test_code(self):
        for text in ("", "Docs: none - n/a", "Docs: local README.md",
                     "<!-- Docs: none - Only test setup, no behavior changes. -->"):
            with self.assertRaises(ValueError):
                check(["src/a.go"], text)
        check(["a.go", "README.md"], "Docs: local README.md")
        check(["a_test.go"], "Docs: none - Tests only, public behavior is unchanged.")

    def test_pr(self):
        check(["README.md"], "")
        with self.assertRaises(ValueError):
            check(["README.md"], "", True)

    def test_cross_repo(self):
        with patch("docs_gate.published", return_value=True):
            check(["a.go"], "Docs: openpak/docs@1234567")
        with patch("docs_gate.published", return_value=False), self.assertRaises(ValueError):
            check(["a.go"], "Docs: openpak/docs@1234567")
