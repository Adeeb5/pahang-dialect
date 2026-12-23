# Data Card: Pahang Malay Seed Dataset (v0.1.0)

## Overview

`pahang_seed.jsonl` is a small, source-linked dataset of Pahang Malay (*loghat
Pahang*) lexical, pronunciation, pronominal, intensifier, particle, and phrase
items. It is designed as a reproducible starting point for language-technology
research and community data collection, not as a representative corpus.

- **Version:** 0.1.0
- **Released:** 2026-12-23
- **Entries:** 134
- **Format:** JSON Lines (UTF-8)
- **Data license:** CC-BY-SA-4.0
- **Code license:** MIT
- **Language identifier:** Pahang Malay (Glottolog `paha1256`; no ISO 639-3 code)
- **Regions:** Pahang, Malaysia; some entries name river-based subdialect areas

## Composition

| Kind | Count | Description |
| --- | ---: | --- |
| `lexicon` | 61 | Pahang Malay words with Standard Malay and English glosses |
| `pronunciation` | 33 | IPA realisations, some with river-specific forms |
| `pronoun` | 17 | Pronouns and regional alternants |
| `intensifier` | 11 | Intensifier constructions (Kata penguat) |
| `particle` | 7 | Discourse particles (Bunga Bahasa) |
| `phrase` | 5 | Short example phrases, some with IPA |
| **Total** | **134** | |

All entries have `status: "source-linked"`. None has `status:
"community-reviewed"` yet.

### Entry fields

Required: `id`, `kind`, `orthography`, `pahang`, `standard_malay`, `english`,
`region`, `source_ids`, `source_location`, `status`, `license`.
Optional: `variants`, `regional_forms`, `ipa`, `notes`, `tags`.

See `data/schema.json` for the JSON Schema.

## Collection process

This seed was extracted in December 2026 from two Wikipedia articles, pinned to
specific revisions:

1. **English Wikipedia, "Pahang Malay"** (revision 1391393208, 2026-12-14)
   - Vocabulary table, intensifiers, phonology/IPA tables, pronouns, and sample phrases.
2. **Malay Wikipedia, "Bahasa Melayu Pahang"** (revision 6818820, 2026-04-06)
   - Kosa kata vocabulary, regional pronouns, Bunga Bahasa particles, and Kata penguat.

The wikitext snapshots and SHA-256 digests are stored in `research/` and
`data/sources.json`. No fieldwork, interviews, audio recordings, or web-scraped
social media were used for this seed.

### Preprocessing

- Facts were restructured into one JSON object per entry with stable IDs.
- Variants from the two articles were merged into a `variants` array; spelling
  differences and unresolved inconsistencies are recorded in `notes`.
- English glosses were standardized (for example, "colour" to "color").
- Pronoun entries list regional forms in `regional_forms`; common forms are stored
  in `variants`.
- No new dialect forms were added by the dataset builder.

## Intended uses

- Retrieval-augmented generation experiments with explicit provenance.
- Small supervised fine-tuning (SFT) or prompt-format experiments.
- Evaluation prompt seeds (with caution; see below).
- A base for community review, additional entries, audio collection, and dialect
  preservation work.
- Teaching and demonstration of source-linked dataset design.

## Out-of-scope uses

- **Do not** treat the dataset as a complete dictionary or authoritative translation
  resource.
- **Do not** claim a model trained on it is fluent in Pahang Malay without
  native-speaker evaluation.
- **Do not** use it to make legal, medical, or safety-critical decisions.
- **Do not** infer demographic or personal information about speakers.
- **Do not** redistribute modified data without preserving attribution and
  ShareAlike terms.

## Quality and validation

- Automated checks: schema conformance, unique IDs, source IDs exist, licenses match,
  non-empty required fields, variant uniqueness.
- Human validation: **not yet performed**. A speaker review workflow is planned;
  contributions that add named reviewer confirmation can promote entries to
  `community-reviewed`.
- Coverage bias: Wikipedia coverage favors conspicuous lexical differences and
  pronunciation examples; it under-represents everyday conversation, morphology,
  syntax, pragmatics, code-switching, and subdialect variation.
- Orthographic variation: there is no single standard spelling; `variants` preserves
  alternate forms instead of selecting one as uniquely correct.

## Known inconsistencies and gaps

- Some sources give multiple forms for the same meaning; these are recorded as
  variants rather than resolved.
- Region labels are coarse. River names appear where the source provides them;
  otherwise entries are `Pahang (general)`.
- IPA transcriptions use the source's conventions; they were not re-transcribed with
  a single phonetic standard.
- English glosses are concise and may collapse semantic nuance.
- Some source notes mention etymologies or dialect comparisons that have not been
  independently verified.

## Ethical and licensing considerations

- Pahang Malay is a living language spoken by communities in Pahang. Contributions
  should respect speakers, obtain consent for recordings, and avoid stereotyping.
- Source articles are CC-BY-SA-4.0; this dataset preserves attribution and
  ShareAlike terms. See `ATTRIBUTION.md`.
- Data does not contain personal data, but future audio or conversational additions
  must address consent, speaker anonymity, and community governance.
- AI-assisted tooling may have been used to restructure source material; all facts
  remain traceable to the cited revisions. See `docs/AI_DISCLOSURE.md`.

## Maintenance

Maintained by Adeeb (`github.com/Adeeb5`). Issues and pull requests are welcome via
the repository. Versioning follows semantic versioning for the schema and CLI;
dataset additions are recorded in release notes. There is no guaranteed update
schedule.

## Citation

See `CITATION.cff`. When using the data, cite the repository, the two Wikipedia
revisions, and where possible the underlying academic references named in
`ATTRIBUTION.md`.
