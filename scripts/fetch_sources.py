#!/usr/bin/env python3
"""Fetch the pinned source documents and verify their SHA-256 digests.

Usage:
    python scripts/fetch_sources.py [--out research]

Network access is required. The dataset itself is stored in data/ and does not
need to be regenerated to use the CLI.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import urllib.request
from pathlib import Path

FILENAMES = {
    "enwiki-pahang-malay": "enwiki.wikitext",
    "mswiki-bahasa-melayu-pahang": "mswiki.wikitext",
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="research", help="output directory")
    parser.add_argument(
        "--check", action="store_true", help="verify existing files only"
    )
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    out = Path(args.out)
    if not out.is_absolute():
        out = root / out
    out.mkdir(parents=True, exist_ok=True)

    sources = json.loads((root / "data" / "sources.json").read_text(encoding="utf-8"))[
        "sources"
    ]
    ok = True
    for source in sources:
        filename = source.get("local_file") or FILENAMES.get(
            source["id"], source["id"] + ".wikitext"
        )
        path = out / filename
        if not args.check:
            download_url = source.get("raw_url") or source.get("pdf_url")
            if not download_url:
                raise SystemExit(f"No download URL for source {source['id']}")
            request = urllib.request.Request(
                download_url,
                headers={"User-Agent": "pahang-dialect-provenance/0.1"},
            )
            with urllib.request.urlopen(request, timeout=120) as response:
                data = response.read()
            path.write_bytes(data)
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        matches = digest == source.get("sha256")
        print(f"{source['id']}: {'OK' if matches else 'MISMATCH'} {digest}")
        if not matches:
            ok = False
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
