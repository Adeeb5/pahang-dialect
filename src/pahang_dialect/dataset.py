"""Loading and validation for the Pahang dialect seed dataset."""

from __future__ import annotations

import json
import os
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any

VALID_KINDS = (
    "lexicon",
    "pronoun",
    "intensifier",
    "phrase",
    "particle",
    "pronunciation",
)
ID_PREFIX = {
    "lexicon": "lex",
    "pronoun": "pro",
    "intensifier": "int",
    "phrase": "phr",
    "particle": "prt",
    "pronunciation": "pron",
}
VALID_ORTHOGRAPHIES = ("rumi", "ipa")
VALID_STATUSES = ("source-linked", "community-reviewed", "needs-review")
DATA_LICENSE = "CC-BY-SA-4.0"

REQUIRED_FIELDS = (
    "id",
    "kind",
    "orthography",
    "pahang",
    "standard_malay",
    "english",
    "region",
    "source_ids",
    "source_location",
    "status",
    "license",
)
OPTIONAL_FIELDS = ("variants", "regional_forms", "ipa", "notes", "tags")
ALLOWED_FIELDS = set(REQUIRED_FIELDS) | set(OPTIONAL_FIELDS)


class DatasetError(Exception):
    """Raised when the dataset files cannot be read."""


@dataclass(frozen=True)
class ValidationReport:
    entries: list[dict[str, Any]]
    errors: list[str]
    sources: dict[str, dict[str, Any]]

    @property
    def ok(self) -> bool:
        return not self.errors


def default_data_dir() -> Path:
    """Locate the data directory, allowing an explicit override for testing."""
    env = os.environ.get("PAHANG_DIALECT_DATA")
    if env:
        return Path(env)
    repo_data = Path(__file__).resolve().parents[2] / "data"
    if repo_data.is_dir():
        return repo_data
    return Path.cwd() / "data"


def load_sources(data_dir: Path | None = None) -> dict[str, dict[str, Any]]:
    path = (data_dir or default_data_dir()) / "sources.json"
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise DatasetError(f"Sources file not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise DatasetError(f"Invalid JSON in {path}: {exc}") from exc

    sources = raw.get("sources")
    if not isinstance(sources, list):
        raise DatasetError("sources.json must contain a 'sources' array")
    result: dict[str, dict[str, Any]] = {}
    for source in sources:
        if not isinstance(source, dict) or "id" not in source:
            raise DatasetError("Each source must be an object with an 'id'")
        source_id = source["id"]
        if source_id in result:
            raise DatasetError(f"Duplicate source id: {source_id}")
        result[source_id] = source
    return result


def load_entries(data_dir: Path | None = None) -> list[dict[str, Any]]:
    path = (data_dir or default_data_dir()) / "pahang_seed.jsonl"
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError as exc:
        raise DatasetError(f"Dataset file not found: {path}") from exc

    entries: list[dict[str, Any]] = []
    for lineno, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError as exc:
            raise DatasetError(f"{path}:{lineno}: invalid JSON: {exc}") from exc
        if not isinstance(entry, dict):
            raise DatasetError(f"{path}:{lineno}: entry must be a JSON object")
        entry["_line"] = lineno
        entries.append(entry)
    return entries


def _is_nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _validate_entry(
    entry: dict[str, Any],
    sources: dict[str, dict[str, Any]],
    seen_ids: set[str],
) -> list[str]:
    errors: list[str] = []
    entry_id = entry.get("id", "<missing id>")
    lineno = entry.get("_line")

    def err(message: str) -> None:
        where = f"line {lineno}" if lineno else entry_id
        errors.append(f"{where} ({entry_id}): {message}")

    unknown = set(entry) - ALLOWED_FIELDS - {"_line"}
    if unknown:
        err(f"unknown field(s): {', '.join(sorted(unknown))}")

    for field in REQUIRED_FIELDS:
        if field not in entry:
            err(f"missing required field '{field}'")

    entry_id_value = entry.get("id")
    if _is_nonempty_string(entry_id_value):
        if entry_id_value in seen_ids:
            err("duplicate id")
        seen_ids.add(entry_id_value)

    kind = entry.get("kind")
    if kind not in VALID_KINDS:
        err(f"invalid kind {kind!r}; expected one of {', '.join(VALID_KINDS)}")

    orthography = entry.get("orthography")
    if orthography not in VALID_ORTHOGRAPHIES:
        err(f"invalid orthography {orthography!r}")

    if _is_nonempty_string(entry_id_value) and kind in ID_PREFIX:
        expected = re.compile(rf"^pd-{ID_PREFIX[kind]}-[0-9]{{3}}$")
        if not expected.match(entry_id_value):
            err(
                f"id must match ^pd-{ID_PREFIX[kind]}-[0-9]{{3}}$ " f"for kind '{kind}'"
            )

    for field in (
        "pahang",
        "standard_malay",
        "english",
        "region",
        "source_location",
    ):
        if field in entry and not _is_nonempty_string(entry[field]):
            err(f"'{field}' must be a non-empty string")

    status = entry.get("status")
    if status not in VALID_STATUSES:
        err(f"invalid status {status!r}")

    license_value = entry.get("license")
    if license_value != DATA_LICENSE:
        err(f"license must be '{DATA_LICENSE}'")

    variants = entry.get("variants", [])
    if not isinstance(variants, list):
        err("'variants' must be a list of strings")
    else:
        if any(not _is_nonempty_string(v) for v in variants):
            err("'variants' must contain only non-empty strings")
        if len(variants) != len(set(variants)):
            err("'variants' contains duplicate values")

    source_ids = entry.get("source_ids")
    if not isinstance(source_ids, list) or not source_ids:
        err("'source_ids' must be a non-empty list")
    else:
        if len(source_ids) != len(set(source_ids)):
            err("'source_ids' contains duplicate values")
        for source_id in source_ids:
            if source_id not in sources:
                err(f"unknown source id {source_id!r}")

    regional_forms = entry.get("regional_forms")
    if regional_forms is not None:
        if not isinstance(regional_forms, dict) or not regional_forms:
            err("'regional_forms' must be a non-empty object")
        elif any(
            not _is_nonempty_string(key) or not _is_nonempty_string(value)
            for key, value in regional_forms.items()
        ):
            err("'regional_forms' keys and values must be non-empty strings")

    if "ipa" in entry and not _is_nonempty_string(entry["ipa"]):
        err("'ipa' must be a non-empty string when present")
    if "notes" in entry and not isinstance(entry["notes"], str):
        err("'notes' must be a string when present")

    tags = entry.get("tags", [])
    if not isinstance(tags, list) or any(not _is_nonempty_string(t) for t in tags):
        err("'tags' must be a list of non-empty strings")
    elif len(tags) != len(set(tags)):
        err("'tags' contains duplicate values")

    if kind == "pronunciation" and orthography != "ipa":
        err("pronunciation entries must use orthography 'ipa'")
    if kind != "pronunciation" and orthography != "rumi":
        err("non-pronunciation entries must use orthography 'rumi'")

    return errors


def validate(data_dir: Path | None = None) -> ValidationReport:
    """Validate data/sources.json and data/pahang_seed.jsonl."""
    directory = data_dir or default_data_dir()
    errors: list[str] = []
    try:
        sources = load_sources(directory)
    except DatasetError as exc:
        return ValidationReport([], [str(exc)], {})

    if not sources:
        errors.append("sources.json contains no sources")
    for source_id, source in sources.items():
        if not _is_nonempty_string(source.get("url")):
            errors.append(f"source {source_id}: missing url")
        if not _is_nonempty_string(source.get("license")):
            errors.append(f"source {source_id}: missing license")
        if not _is_nonempty_string(
            source.get("revision_timestamp")
        ) and not _is_nonempty_string(source.get("publication_date")):
            errors.append(
                f"source {source_id}: missing revision_timestamp or publication_date"
            )

    try:
        entries = load_entries(directory)
    except DatasetError as exc:
        return ValidationReport([], errors + [str(exc)], sources)

    if not entries:
        errors.append("dataset contains no entries")

    seen_ids: set[str] = set()
    for entry in entries:
        errors.extend(_validate_entry(entry, sources, seen_ids))
    public_entries = [
        {key: value for key, value in entry.items() if key != "_line"}
        for entry in entries
    ]
    return ValidationReport(public_entries, errors, sources)


def stats(entries: list[dict[str, Any]]) -> dict[str, Any]:
    """Return summary counts used by the CLI and tests."""
    by_kind = Counter(entry.get("kind", "unknown") for entry in entries)
    by_status = Counter(entry.get("status", "unknown") for entry in entries)
    by_source = Counter(
        source_id for entry in entries for source_id in entry.get("source_ids", [])
    )
    by_orthography = Counter(entry.get("orthography", "unknown") for entry in entries)
    return {
        "entries": len(entries),
        "by_kind": dict(sorted(by_kind.items())),
        "by_status": dict(sorted(by_status.items())),
        "by_source": dict(sorted(by_source.items())),
        "by_orthography": dict(sorted(by_orthography.items())),
    }
