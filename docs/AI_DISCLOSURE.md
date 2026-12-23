# AI assistance disclosure

This repository was drafted with AI assistance (Claude Code / an AI coding agent
working with Adeeb). The contributor reviewed the structure, ran the tests, and is
responsible for the final content.

## What was AI-assisted

- Repository scaffolding, CLI code, validation logic, tests, and documentation drafts.
- Restructuring the two cited Wikipedia revisions into JSONL entries, including
  normalizing glosses and merging variants into fields.

## Safeguards

- All seed entries are source-linked to pinned revisions of the two Wikipedia
  articles; the raw wikitext snapshots and SHA-256 digests are stored for audit.
- No dialect forms were generated from model memory; forms not present in the cited
  sources were not added.
- Every entry is marked `source-linked` rather than `community-reviewed` until native
  speakers confirm it.
- Automated validation checks schema, IDs, sources, licenses, and required fields.

If you find an entry that does not match the pinned source revision, please open an
issue with the entry ID and source location so it can be corrected.
