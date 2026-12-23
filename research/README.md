# Research snapshots

`enwiki.wikitext` and `mswiki.wikitext` are verbatim wikitext snapshots of the two
Wikipedia revisions cited in `../data/sources.json`. They are kept for provenance
and audit and are themselves CC-BY-SA-4.0; see `../ATTRIBUTION.md`.

Verify the snapshots without network access:

```bash
python3 scripts/fetch_sources.py --check
```
