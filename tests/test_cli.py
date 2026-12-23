import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from pahang_dialect.cli import main


class CliTests(unittest.TestCase):
    def run_cli(self, argv):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            code = main(argv)
        return code, stdout.getvalue(), stderr.getvalue()

    def test_validate(self):
        code, out, err = self.run_cli(["validate"])
        self.assertEqual(code, 0, err)
        self.assertIn("OK: 157 entries", out)

    def test_stats_json(self):
        code, out, err = self.run_cli(["stats", "--json"])
        self.assertEqual(code, 0, err)
        data = json.loads(out)
        self.assertEqual(data["entries"], 157)
        self.assertEqual(data["by_kind"]["lexicon"], 61)

    def test_lookup_finds_lexicon_and_variant(self):
        code, out, err = self.run_cli(["lookup", "machoong"])
        self.assertEqual(code, 0, err)
        self.assertIn("pd-lex-036", out)
        self.assertIn("sleep", out)

        code, out, err = self.run_cli(
            ["lookup", "tidur", "--kind", "lexicon", "--limit", "1"]
        )
        self.assertEqual(code, 0, err)
        self.assertIn("Standard Malay: tidur", out)

    def test_lookup_unknown_query(self):
        code, out, err = self.run_cli(["lookup", "zzzz-not-present"])
        self.assertEqual(code, 0, err)
        self.assertIn("No entries matched", out)

    def test_export_writes_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "train.jsonl"
            code, out, err = self.run_cli(
                ["export", "--out", str(path), "--tasks", "gloss"]
            )
            self.assertEqual(code, 0, err)
            self.assertIn("Wrote 101 chat-format records", out)
            self.assertEqual(len(path.read_text(encoding="utf-8").splitlines()), 101)

    def test_export_gloss_with_pronunciation(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "all.jsonl"
            code, out, err = self.run_cli(
                [
                    "export",
                    "--out",
                    str(path),
                    "--tasks",
                    "gloss",
                    "--include-pronunciation",
                ]
            )
            self.assertEqual(code, 0, err)
            self.assertIn("Wrote 157 chat-format records", out)
            self.assertEqual(len(path.read_text(encoding="utf-8").splitlines()), 157)

    def test_export_rejects_unknown_task(self):
        with tempfile.TemporaryDirectory() as tmp:
            code, _, err = self.run_cli(
                ["export", "--out", str(Path(tmp) / "x.jsonl"), "--tasks", "bogus"]
            )
            self.assertEqual(code, 2)
            self.assertIn("Unknown task", err)


if __name__ == "__main__":
    unittest.main()
