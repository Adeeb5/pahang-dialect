"""Export seed entries as chat-format JSONL for LLM research."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Iterable

SYSTEM_PROMPT = (
    "You are a careful Pahang Malay dialect research assistant. "
    "Pahang Malay (loghat Pahang) has regional variation and no single "
    "standard spelling. Answer concisely; note variation when the provided "
    "context includes it. Do not invent unattested forms."
)

TASKS = (
    "dialect_to_standard",
    "standard_to_dialect",
    "gloss",
)


def _context(entry: dict[str, Any]) -> str:
    parts = [f"Region: {entry['region']}"]
    variants = entry.get("variants") or []
    if variants:
        parts.append(f"Attested variants: {', '.join(variants)}")
    return "\n".join(parts)


def _messages(task: str, entry: dict[str, Any]) -> list[dict[str, str]]:
    pahang = entry["pahang"]
    standard = entry["standard_malay"]
    english = entry["english"]
    context = _context(entry)

    if task == "dialect_to_standard":
        user = (
            f"Pahang Malay: {pahang}\n"
            f"{context}\n"
            "Task: Give the Standard Malay equivalent and a short English gloss."
        )
        assistant = f"Standard Malay: {standard}\nEnglish: {english}"
    elif task == "standard_to_dialect":
        variants = entry.get("variants") or []
        extra = ""
        if variants:
            extra = f"\nAttested variants: {', '.join(variants)}"
        user = (
            f"Standard Malay: {standard}\n"
            f"English: {english}\n"
            f"Region: {entry['region']}{extra}\n"
            "Task: Give a Pahang Malay equivalent and, if the sources list "
            "any, mention variants or regional notes."
        )
        assistant = f"Pahang Malay: {pahang}"
        if entry["region"] != "Pahang (general)":
            assistant += f"\nRegion: {entry['region']}"
        if variants:
            assistant += f"\nVariants: {', '.join(variants)}"
    elif task == "gloss":
        user = (
            f"Pahang Malay: {pahang}\n"
            f"{context}\n"
            "Task: Give a short English gloss."
        )
        assistant = english
    else:
        raise ValueError(f"Unknown task: {task}")

    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user},
        {"role": "assistant", "content": assistant},
    ]


def build_sft_records(
    entries: Iterable[dict[str, Any]],
    tasks: Iterable[str] = TASKS,
    *,
    include_pronunciation: bool = False,
) -> list[dict[str, Any]]:
    """Build deterministic chat-format SFT records from validated entries."""
    task_list = list(tasks)
    for task in task_list:
        if task not in TASKS:
            raise ValueError(f"Unknown task: {task}")

    records: list[dict[str, Any]] = []
    for entry in entries:
        if entry.get("kind") == "pronunciation" and not include_pronunciation:
            continue
        if entry.get("orthography") != "rumi" and not include_pronunciation:
            continue
        for task in task_list:
            if task == "standard_to_dialect" and entry.get("kind") == "pronunciation":
                # IPA is not an orthographic dialect-to-standard prompt.
                continue
            records.append(
                {
                    "id": f"{entry['id']}:{task}",
                    "task": task,
                    "messages": _messages(task, entry),
                    "metadata": {
                        "entry_id": entry["id"],
                        "kind": entry["kind"],
                        "region": entry["region"],
                        "status": entry["status"],
                        "source_ids": entry["source_ids"],
                        "license": entry["license"],
                    },
                }
            )
    return records


def write_sft(
    records: Iterable[dict[str, Any]],
    path: Path,
) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with path.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
            count += 1
    return count
