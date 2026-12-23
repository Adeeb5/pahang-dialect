import json
import tempfile
import unittest
from pathlib import Path

from pahang_dialect.dataset import load_entries
from pahang_dialect.export import (
    SYSTEM_PROMPT,
    build_sft_records,
    write_sft,
)


class ExportTests(unittest.TestCase):
    def setUp(self):
        self.entries = load_entries()

    def test_default_export_excludes_pronunciation(self):
        records = build_sft_records(self.entries)
        self.assertTrue(records)
        self.assertTrue(all(r["metadata"]["kind"] != "pronunciation" for r in records))
        self.assertEqual(len(records), (157 - 56) * 3)

    def test_tasks_have_chat_messages(self):
        records = build_sft_records(self.entries, ["dialect_to_standard"])
        record = records[0]
        self.assertEqual(record["task"], "dialect_to_standard")
        messages = record["messages"]
        self.assertEqual([m["role"] for m in messages], ["system", "user", "assistant"])
        self.assertEqual(messages[0]["content"], SYSTEM_PROMPT)
        self.assertIn("Pahang Malay", messages[1]["content"])
        self.assertIn("Standard Malay:", messages[2]["content"])

    def test_standard_to_dialect_includes_variants(self):
        entries = [e for e in self.entries if e["id"] == "pd-int-001"]
        record = build_sft_records(entries, ["standard_to_dialect"])[0]
        self.assertIn(
            "Attested variants: busuk lantong", record["messages"][1]["content"]
        )
        self.assertIn("Variants: busuk lantong", record["messages"][2]["content"])

    def test_pronunciation_only_included_when_requested(self):
        records = build_sft_records(
            self.entries,
            ["dialect_to_standard"],
            include_pronunciation=True,
        )
        pronunciation = [r for r in records if r["metadata"]["kind"] == "pronunciation"]
        self.assertEqual(len(pronunciation), 56)
        self.assertTrue(all(r["task"] == "dialect_to_standard" for r in pronunciation))

    def test_total_with_pronunciation_is_415(self):
        records = build_sft_records(self.entries, include_pronunciation=True)
        self.assertEqual(len(records), 415)

    def test_rompin_pronunciation_record_keeps_source(self):
        records = build_sft_records(
            self.entries,
            ["gloss"],
            include_pronunciation=True,
        )
        rompin = [
            record
            for record in records
            if record["metadata"]["source_ids"] == ["jatma-2023-rompin-pronouns"]
        ]
        self.assertEqual(len(rompin), 23)
        self.assertEqual(rompin[0]["metadata"]["region"], "Rompin, Pahang")
        self.assertEqual(
            rompin[0]["messages"][1]["content"].splitlines()[0], "Pahang Malay: [sɑjə]"
        )

    def test_unknown_task_raises(self):
        with self.assertRaises(ValueError):
            build_sft_records(self.entries, ["not-a-task"])

    def test_write_sft_is_valid_jsonl(self):
        records = build_sft_records(self.entries, ["gloss"])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "nested" / "out.jsonl"
            count = write_sft(records, path)
            lines = path.read_text(encoding="utf-8").splitlines()
        self.assertEqual(count, len(records))
        self.assertEqual(len(lines), len(records))
        first = json.loads(lines[0])
        self.assertIn("messages", first)


if __name__ == "__main__":
    unittest.main()
