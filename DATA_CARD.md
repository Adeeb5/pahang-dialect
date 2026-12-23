# Data Card: Pahang Malay Seed Dataset (v0.2.0)

## Overview

`pahang_seed.jsonl` is a small, source-linked dataset of Pahang Malay (*loghat
Pahang*) lexical, pronunciation, pronominal, intensifier, particle, and phrase
items. It is designed as a reproducible starting point for language-technology
research and community data collection, not as a representative corpus.

- **Version:** 0.2.0
- **Released:** 2026-12-23
- **Entries:** 157
- **Format:** JSON Lines (UTF-8)
- **Data license:** CC-BY-SA-4.0
- **Code license:** MIT
- **Language identifier:** Pahang Malay (Glottolog `paha1256`; no ISO 639-3 code)
- **Regions:** Pahang, Malaysia; some entries name river-based subdialect areas

## Composition

| Kind | Count | Description |
| --- | ---: | --- |
| `lexicon` | 61 | Pahang Malay words with Standard Malay and English glosses |
| `pronunciation` | 56 | IPA realisations: 33 Wikipedia items plus 23 Rompin pronoun cells from JATMA |
| `pronoun` | 17 | Pronouns and regional alternants |
| `intensifier` | 11 | Intensifier constructions (Kata penguat) |
| `particle` | 7 | Discourse particles (Bunga Bahasa) |
| `phrase` | 5 | Short example phrases, some with IPA |
| **Total** | **157** | |

All entries have `status: "source-linked"`. None has `status:
"community-reviewed"` yet.

### Entry fields

Required: `id`, `kind`, `orthography`, `pahang`, `standard_malay`, `english`,
`region`, `source_ids`, `source_location`, `status`, `license`.
Optional: `variants`, `regional_forms`, `ipa`, `notes`, `tags`.

See `data/schema.json` for the JSON Schema.

## Collection process

This seed was extracted in December 2026 from two Wikipedia articles and one
peer-reviewed journal article, each pinned to a specific revision or publication:

1. **English Wikipedia, "Pahang Malay"** (revision 1391393208, 2026-12-14)
   - Vocabulary table, intensifiers, phonology/IPA tables, pronouns, and sample phrases.
2. **Malay Wikipedia, "Bahasa Melayu Pahang"** (revision 6818820, 2026-04-06)
   - Kosa kata vocabulary, regional pronouns, Bunga Bahasa particles, and Kata penguat.
3. **Junaini Kasdan, Nur Afiqah Azmay & Anis Shahira Shamsuri (2023),**
   "Variasi kata ganti nama diri dalam dialek Melayu, Rompin, Pahang: analisis
   geolinguistik", *JATMA* 11(1), 31–50, doi:10.17576/jatma-2023-1101-04 (CC-BY-4.0)
   - Table 1 (p. 37) pronoun variants, transcribed as 23 IPA entries (one per cell).

The wikitext and PDF snapshots and SHA-256 digests are stored in `research/` and
`data/sources.json`. No new fieldwork, interviews, audio recordings, or web-scraped
social media were collected by the dataset author. Community word lists (Scribd
documents and blogs), two further blog word lists, and the I ♥ PAHANG Facebook page
were checked for corroboration only because no explicit reuse license was found;
see `research/source_review.json`.

### Preprocessing

- Facts were restructured into one JSON object per entry with stable IDs.
- Variants from the two articles were merged into a `variants` array; spelling
  differences and unresolved inconsistencies are recorded in `notes`.
- English glosses were standardized (for example, "colour" to "color").
- Pronoun entries list regional forms in `regional_forms`; common forms are stored
  in `variants`.
- JATMA Table 1 cells were kept one entry per cell, so forms shared across pronoun
  columns appear more than once. IPA was copied verbatim; where later tables print a
  slightly different character variant, that is recorded in `notes`.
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
  pronunciation examples; the JATMA source is a single Rompin pronoun study. The
  dataset under-represents everyday conversation, morphology, syntax, pragmatics,
  code-switching, and wider subdialect variation.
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
- The two Wikipedia sources are CC-BY-SA-4.0 and the JATMA article is CC-BY-4.0;
  this dataset preserves attribution and ShareAlike terms for the adapted data. See
  `ATTRIBUTION.md`.
- Data does not contain personal data, but future audio or conversational additions
  must address consent, speaker anonymity, and community governance.
- AI-assisted tooling was used to restructure source material; all facts remain
  traceable to the cited revisions and article. See `docs/AI_DISCLOSURE.md`.

## Maintenance

Maintained by Adeeb (`github.com/Adeeb5`). Issues and pull requests are welcome via
the repository. Versioning follows semantic versioning for the schema and CLI;
dataset additions are recorded in release notes. There is no guaranteed update
schedule.

## Citation

See `CITATION.cff`. When using the data, cite the repository, the sources listed in
`data/sources.json`, and where possible the underlying academic references named in
`ATTRIBUTION.md`.
