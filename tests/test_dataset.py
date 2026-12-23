import json
import shutil
import tempfile
import unittest
from pathlib import Path

from pahang_dialect.dataset import (
    DatasetError,
    default_data_dir,
    load_entries,
    load_sources,
    stats,
    validate,
)


class DatasetTests(unittest.TestCase):
    def setUp(self):
        self.data_dir = default_data_dir()

    def test_seed_dataset_validates(self):
        report = validate(self.data_dir)
        self.assertTrue(report.ok, report.errors)
        self.assertEqual(len(report.entries), 134)
        self.assertEqual(
            set(report.sources),
            {
                "enwiki-pahang-malay",
                "mswiki-bahasa-melayu-pahang",
            },
        )

    def test_stats_counts_by_kind(self):
        report = validate(self.data_dir)
        summary = stats(report.entries)
        self.assertEqual(summary["entries"], 134)
        self.assertEqual(
            summary["by_kind"],
            {
                "intensifier": 11,
                "lexicon": 61,
                "particle": 7,
                "phrase": 5,
                "pronoun": 17,
                "pronunciation": 33,
            },
        )
        self.assertEqual(summary["by_status"], {"source-linked": 134})

    def test_all_entries_are_source_linked_and_have_license(self):
        for entry in load_entries(self.data_dir):
            self.assertEqual(entry["license"], "CC-BY-SA-4.0")
            self.assertEqual(entry["status"], "source-linked")
            self.assertTrue(entry["source_location"])
            self.assertTrue(entry["source_ids"])

    def test_sources_have_revision_and_license(self):
        sources = load_sources(self.data_dir)
        for source in sources.values():
            self.assertIn("oldid=", source["url"])
            self.assertEqual(source["license"], "CC-BY-SA-4.0")
            self.assertTrue(source["revision_timestamp"])

    def test_duplicate_id_and_unknown_source_are_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmpdir = Path(tmp)
            shutil.copy(self.data_dir / "sources.json", tmpdir / "sources.json")
            rows = [
                json.loads(line)
                for line in (self.data_dir / "pahang_seed.jsonl")
                .read_text()
                .splitlines()
            ]
            rows.append(dict(rows[0]))
            rows[1] = dict(rows[1], source_ids=["missing-source"])
            (tmpdir / "pahang_seed.jsonl").write_text(
                "\n".join(json.dumps(row, ensure_ascii=False) for row in rows) + "\n"
            )
            report = validate(tmpdir)
            self.assertFalse(report.ok)
            text = "\n".join(report.errors)
            self.assertIn("duplicate id", text)
            self.assertIn("unknown source id 'missing-source'", text)

    def test_bad_id_prefix_and_license_are_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmpdir = Path(tmp)
            shutil.copy(self.data_dir / "sources.json", tmpdir / "sources.json")
            rows = [
                json.loads(line)
                for line in (self.data_dir / "pahang_seed.jsonl")
                .read_text()
                .splitlines()
            ]
            rows[0] = dict(rows[0], id="pd-pro-999", license="MIT")
            (tmpdir / "pahang_seed.jsonl").write_text(
                "\n".join(json.dumps(row, ensure_ascii=False) for row in rows) + "\n"
            )
            report = validate(tmpdir)
            self.assertFalse(report.ok)
            text = "\n".join(report.errors)
            self.assertIn("id must match ^pd-lex-[0-9]{3}$", text)
            self.assertIn("license must be 'CC-BY-SA-4.0'", text)

    def test_schema_required_fields_match_validator(self):
        from pahang_dialect.dataset import REQUIRED_FIELDS

        schema = json.loads((self.data_dir / "schema.json").read_text(encoding="utf-8"))
        self.assertEqual(set(schema["required"]), set(REQUIRED_FIELDS))

    def test_sources_include_pinned_digests(self):
        for source in load_sources(self.data_dir).values():
            self.assertRegex(source["sha256"], r"^[0-9a-f]{64}$")
            self.assertIn("action=raw", source["raw_url"])

    def test_missing_files_raise_dataset_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(DatasetError):
                load_entries(Path(tmp))
            with self.assertRaises(DatasetError):
                load_sources(Path(tmp))

    def test_variants_must_be_unique_strings(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmpdir = Path(tmp)
            shutil.copy(self.data_dir / "sources.json", tmpdir / "sources.json")
            rows = [
                json.loads(line)
                for line in (self.data_dir / "pahang_seed.jsonl")
                .read_text()
                .splitlines()
            ]
            rows[0] = dict(rows[0], variants=["x", "x"])
            (tmpdir / "pahang_seed.jsonl").write_text(
                "\n".join(json.dumps(row, ensure_ascii=False) for row in rows) + "\n"
            )
            report = validate(tmpdir)
            self.assertIn(
                "'variants' contains duplicate values", "\n".join(report.errors)
            )


if __name__ == "__main__":
    unittest.main()
