# Research snapshots and source review

`enwiki.wikitext` and `mswiki.wikitext` are verbatim wikitext snapshots of the two
Wikipedia revisions cited in `../data/sources.json`. They are kept for provenance
and audit and are themselves CC-BY-SA-4.0; see `../ATTRIBUTION.md`.

`jatma-2023-rompin-pronouns.pdf` is the CC-BY-4.0 JATMA article by Junaini Kasdan,
Nur Afiqah Azmay and Anis Shahira Shamsuri (2023) from which the 23 Rompin pronoun
IPA entries (`pd-pron-034`–`pd-pron-056`) were transcribed; see `../ATTRIBUTION.md`.

`source_review.json` records the URLs, HTTP status, page titles, snapshot hashes,
and license notes for the community word lists and the I ♥ PAHANG Facebook page
that were checked but not copied into the dataset, plus the JATMA article. Those
community items have no explicit reuse license and remain the property of their
respective authors.

Verify all pinned snapshots without network access:

```bash
python3 scripts/fetch_sources.py --check
```
