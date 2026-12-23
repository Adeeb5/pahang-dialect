# Contributing

Terima kasih! Contributions are welcome from Pahang Malay speakers, linguists,
educators, and developers. The goal is a trustworthy, source-linked dataset that
respects how Pahang Malay is actually spoken.

## Most valuable contributions

1. **Speaker review** — confirm, correct, or reject existing entries.
2. **Attested additions** — words, phrases, particles, pronouns, intensifiers, and
   regional variants you can explain and source.
3. **Regional detail** — which river/area uses which form, with a source or speaker
   provenance note.
4. **Audio and conversation data** — only with clear informed consent and an explicit
   license; open an issue first so we can agree on consent and governance.
5. **Tooling, documentation, and tests.**

## Data contribution rules

- **No invented forms.** If you are unsure, mark the entry `needs-review` and explain
  the uncertainty in `notes`.
- **Every entry needs provenance.** Provide `source_ids` pointing to an entry in
  `data/sources.json`, or, for speaker-provided data, describe provenance in `notes`
  (for example: "Pahang speaker, Kuantan, 2026; contributor self-reported") and use
  `status: "needs-review"` until reviewed.
- **Do not overwrite variants silently.** If a form differs by subdialect, add it to
  `variants` or `regional_forms` and explain in `notes`.
- **Use the existing schema and ID prefixes.** See `data/schema.json`; IDs must match
  `pd-<kind-prefix>-NNN` and be unique.
- **Do not copy copyrighted material.** Short factual glosses are fine; do not paste
  dictionary pages, articles, or social media posts. Cite sources instead.
- **Respect speakers.** Do not include personal information, mock a dialect, or
  publish recordings without consent.

## Adding or editing entries

Edit `data/pahang_seed.jsonl` (one JSON object per line) and, if you add a new
source, `data/sources.json`.

```bash
python3 -m pip install -e .
pahang-dialect validate
pahang-dialect stats
python3 -m pytest -q
```

Tests use only the standard library and `pytest` (you can also run
`python3 -m unittest discover -s tests -v`).

When adding a new source, include:

- `id`, `title`, `url`, `revision_timestamp` or `publication_date`, `license`, and notes
- `raw_url` (for a wiki revision snapshot) or `pdf_url` (for a PDF), plus `sha256`
- `license_url`

## Reviewing status

- `source-linked`: traceable to a cited source but not confirmed by a named speaker.
- `community-reviewed`: a named reviewer confirmed the entry; record the reviewer and
  scope in `notes`.
- `needs-review`: uncertain or disputed; explain why.

A review PR should include what was checked and by whom (for example, "Reviewed by a
Kuantan speaker; confirms *reloh* and *machoong* are used; *mole* is understood but
less common"). Never claim approval from a group without their consent.

## Code contributions

- Keep runtime dependencies at **zero**; use the Python 3.11+ standard library.
- Preserve deterministic output ordering: entries are emitted in dataset order, then
  by requested task order.
- Add or update tests for behavior changes.
- Keep the data CC-BY-SA-4.0 and the code MIT; do not add incompatible dependencies.
- Run:

```bash
python3 -m pytest -q
pahang-dialect validate
```

## AI assistance

AI-assisted contributions are allowed when the contributor reviews and takes
responsibility for the result. Please disclose tool use in the PR and never use an
LLM to generate unattested dialect forms. See `docs/AI_DISCLOSURE.md`.

## Pull requests

- Keep PRs focused and describe the provenance of added data.
- Link issues where relevant.
- Confirm that you have the right to contribute the data under CC-BY-SA-4.0.
- Be patient and respectful; language documentation depends on trust.
