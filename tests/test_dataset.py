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
        self.assertEqual(len(report.entries), 157)
        self.assertEqual(
            set(report.sources),
            {
                "enwiki-pahang-malay",
                "mswiki-bahasa-melayu-pahang",
                "jatma-2023-rompin-pronouns",
            },
        )

    def test_stats_counts_by_kind(self):
        report = validate(self.data_dir)
        summary = stats(report.entries)
        self.assertEqual(summary["entries"], 157)
        self.assertEqual(
            summary["by_kind"],
            {
                "intensifier": 11,
                "lexicon": 61,
                "particle": 7,
                "phrase": 5,
                "pronoun": 17,
                "pronunciation": 56,
            },
        )
        self.assertEqual(summary["by_status"], {"source-linked": 157})

    def test_all_entries_are_source_linked_and_have_license(self):
        for entry in load_entries(self.data_dir):
            self.assertEqual(entry["license"], "CC-BY-SA-4.0")
            self.assertEqual(entry["status"], "source-linked")
            self.assertTrue(entry["source_location"])
            self.assertTrue(entry["source_ids"])

    def test_sources_have_date_and_license(self):
        sources = load_sources(self.data_dir)
        for source_id, source in sources.items():
            self.assertTrue(
                source.get("revision_timestamp") or source.get("publication_date")
            )
            if source_id.startswith(("enwiki-", "mswiki-")):
                self.assertIn("oldid=", source["url"])
                self.assertEqual(source["license"], "CC-BY-SA-4.0")
            else:
                self.assertEqual(source["license"], "CC-BY-4.0")
                self.assertEqual(source["publication_date"], "2023")
                self.assertTrue(source["license_url"])

    def test_rompin_pronoun_cells_are_preserved(self):
        report = validate(self.data_dir)
        rompin = [
            entry
            for entry in report.entries
            if entry["source_ids"] == ["jatma-2023-rompin-pronouns"]
        ]
        self.assertEqual(len(rompin), 23)
        self.assertTrue(all(entry["kind"] == "pronunciation" for entry in rompin))
        self.assertTrue(all(entry["orthography"] == "ipa" for entry in rompin))
        self.assertTrue(all(entry["region"] == "Rompin, Pahang" for entry in rompin))
        self.assertEqual(sum("KGND1 /saya/" in e["source_location"] for e in rompin), 7)
        self.assertEqual(sum("KGND2 /kamu/" in e["source_location"] for e in rompin), 6)
        self.assertEqual(sum("KGND3 /dia/" in e["source_location"] for e in rompin), 5)
        self.assertEqual(
            sum("KGND3 /mereka/" in e["source_location"] for e in rompin), 5
        )
        forms = [entry["pahang"] for entry in rompin]
        self.assertEqual(forms.count("[ɑwɔʔ]"), 2)
        self.assertEqual(forms.count("[ɑwɔʔ sumə]"), 1)
        self.assertEqual(forms.count("[ɑwɑʔ]"), 2)
        self.assertIn("[ɑwaʔ]", " ".join(e["notes"] for e in rompin))

    def test_source_review_registry(self):
        review = json.loads(
            (self.data_dir.parent / "research" / "source_review.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertEqual(review["summary"]["source_slots_requested"], 10)
        included = [s for s in review["sources"] if s["included_in_dataset"]]
        self.assertEqual([s["id"] for s in included], ["jatma-2023-rompin-pronouns"])
        self.assertEqual(len(review["sources"]) - len(included), 11)
        for source in review["sources"]:
            self.assertTrue(source["url"].startswith("http"))
            self.assertTrue(source["license_status"])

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
            self.assertTrue("raw_url" in source or "pdf_url" in source)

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
