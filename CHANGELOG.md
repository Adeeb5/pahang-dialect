# Changelog

## Unreleased

- Added the I ♥ PAHANG Facebook page (`facebook.com/ILOVEPAHANG`) to
  `research/source_review.json` as a community reference checked but not
  redistributed.

## 0.2.0 - 2026-12-23

- Added 23 Rompin Malay pronoun IPA entries (`pd-pron-034` to `pd-pron-056`) from
  Junaini Kasdan et al. (2023), Table 1, licensed CC-BY-4.0.
- Preserved one entry per Table 1 cell and recorded later table/prose character
  variants in entry notes.
- Added `research/source_review.json` documenting community blogs/Scribd word
  lists checked but not redistributed, plus the JATMA article.
- Extended `scripts/fetch_sources.py` to fetch and verify the JATMA PDF snapshot.
- Validator accepts `publication_date` for sources that are not wiki revisions.
- Dataset now has 157 entries across 3 sources; default export remains 303 records
  and `--include-pronunciation` export has 415 records.

## 0.1.0 - 2026-12-23

- Initial public release: 134 entries from pinned English and Malay Wikipedia
  revisions, zero-dependency CLI (`validate`, `stats`, `lookup`, `export`), JSON
  Schema, tests, and provenance snapshots.
