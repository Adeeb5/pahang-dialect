"""Command-line interface for the Pahang dialect dataset."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from .dataset import (
    DatasetError,
    default_data_dir,
    stats,
    validate,
)
from .export import TASKS, build_sft_records, write_sft


def _matches(entry: dict[str, Any], query: str) -> bool:
    haystack = [
        entry.get("pahang", ""),
        entry.get("standard_malay", ""),
        entry.get("english", ""),
        entry.get("region", ""),
        entry.get("notes", ""),
        *entry.get("variants", []),
        *entry.get("tags", []),
    ]
    return any(query in str(value).lower() for value in haystack)


def cmd_validate(args: argparse.Namespace) -> int:
    report = validate(Path(args.data_dir))
    if report.ok:
        print(f"OK: {len(report.entries)} entries across {len(report.sources)} sources")
        return 0
    print(f"FAILED: {len(report.errors)} validation error(s)", file=sys.stderr)
    for error in report.errors:
        print(f"- {error}", file=sys.stderr)
    return 1


def cmd_stats(args: argparse.Namespace) -> int:
    report = validate(Path(args.data_dir))
    if not report.ok:
        print(
            "Dataset validation failed; fix errors before computing stats.",
            file=sys.stderr,
        )
        return 1
    summary = stats(report.entries)
    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 0
    print(f"Entries: {summary['entries']}")
    print("By kind:")
    for kind, count in summary["by_kind"].items():
        print(f"  {kind}: {count}")
    print("By status:")
    for status, count in summary["by_status"].items():
        print(f"  {status}: {count}")
    print("By source:")
    for source, count in summary["by_source"].items():
        print(f"  {source}: {count} (entry citations)")
    return 0


def cmd_lookup(args: argparse.Namespace) -> int:
    report = validate(Path(args.data_dir))
    if not report.ok:
        print("Dataset validation failed; fix errors before lookup.", file=sys.stderr)
        return 1
    query = args.query.lower()
    results = [
        entry
        for entry in report.entries
        if (not args.kind or entry["kind"] == args.kind) and _matches(entry, query)
    ]
    if not results:
        print(f"No entries matched {args.query!r}.")
        return 0
    shown = results[: args.limit]
    for entry in shown:
        variants = entry.get("variants") or []
        variant_text = f" | variants: {', '.join(variants)}" if variants else ""
        print(f"{entry['id']} [{entry['kind']}] {entry['pahang']}")
        print(f"  Standard Malay: {entry['standard_malay']}")
        print(f"  English: {entry['english']}")
        print(f"  Region: {entry['region']}{variant_text}")
        if entry.get("notes"):
            print(f"  Notes: {entry['notes']}")
        print(
            f"  Sources: {', '.join(entry['source_ids'])} ({entry['source_location']})"
        )
    if len(results) > len(shown):
        print(
            f"... {len(results) - len(shown)} more match(es); use --limit to show more."
        )
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    report = validate(Path(args.data_dir))
    if not report.ok:
        print("Dataset validation failed; fix errors before export.", file=sys.stderr)
        return 1
    requested = [task.strip() for task in args.tasks.split(",") if task.strip()]
    unknown = [task for task in requested if task not in TASKS]
    if unknown:
        print(
            f"Unknown task(s): {', '.join(unknown)}; available: {', '.join(TASKS)}",
            file=sys.stderr,
        )
        return 2
    records = build_sft_records(
        report.entries,
        requested,
        include_pronunciation=args.include_pronunciation,
    )
    count = write_sft(records, Path(args.out))
    print(f"Wrote {count} chat-format records to {args.out}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pahang-dialect",
        description="Validate, inspect, and export the open Pahang Malay dialect seed dataset.",
    )
    parser.add_argument(
        "--data-dir",
        default=str(default_data_dir()),
        help="Directory containing pahang_seed.jsonl and sources.json (default: repo data/)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_validate = sub.add_parser("validate", help="validate dataset and source metadata")
    p_validate.set_defaults(func=cmd_validate)

    p_stats = sub.add_parser("stats", help="show dataset counts")
    p_stats.add_argument("--json", action="store_true", help="emit JSON")
    p_stats.set_defaults(func=cmd_stats)

    p_lookup = sub.add_parser(
        "lookup", help="search Pahang, Standard Malay, or English"
    )
    p_lookup.add_argument("query", help="case-insensitive substring to search")
    p_lookup.add_argument(
        "--kind",
        choices=[
            "lexicon",
            "pronoun",
            "intensifier",
            "phrase",
            "particle",
            "pronunciation",
        ],
    )
    p_lookup.add_argument("--limit", type=int, default=10)
    p_lookup.set_defaults(func=cmd_lookup)

    p_export = sub.add_parser(
        "export", help="export chat-format JSONL for LLM experiments"
    )
    p_export.add_argument(
        "--out", default="build/pahang_sft.jsonl", help="output JSONL path"
    )
    p_export.add_argument(
        "--tasks",
        default=",".join(TASKS),
        help=f"comma-separated tasks (default: {','.join(TASKS)})",
    )
    p_export.add_argument(
        "--include-pronunciation",
        action="store_true",
        help="also include IPA pronunciation entries (not recommended for text-only SFT)",
    )
    p_export.set_defaults(func=cmd_export)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return int(args.func(args))
    except DatasetError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
