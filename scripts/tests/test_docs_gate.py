import os
import subprocess
import unittest
from unittest.mock import patch
from docs_gate import check, published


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

    def test_authentication_not_in_failure_diagnostics(self):
        def fail(args, *, input):
            self.assertEqual(input, b"Authorization: Bearer synthetic-value\n")
            self.assertEqual(args[-3:-1], ["--header", "@-"])
            raise subprocess.CalledProcessError(28, args)

        with patch.dict(os.environ, GH_TOKEN="synthetic-value"), patch(
            "docs_gate.subprocess.check_output", side_effect=fail
        ), self.assertRaises(subprocess.CalledProcessError) as error:
            published("1234567")
        self.assertNotIn("synthetic-value", str(error.exception))

    def test_public_lookup_without_authentication(self):
        with patch.dict(os.environ, GH_TOKEN=""), patch(
            "docs_gate.subprocess.check_output",
            side_effect=[b'{"status":"identical"}', b'{"files":[{"filename":"docs/test.md"}]}'],
        ) as fetch:
            self.assertTrue(published("1234567"))
        self.assertEqual(fetch.call_count, 2)
        for call in fetch.call_args_list:
            self.assertNotIn("--header", call.args[0])
            self.assertEqual(call.kwargs["input"], b"")
