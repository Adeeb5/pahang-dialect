# pahang-dialect

An open, source-linked **seed dataset and LLM research toolkit** for Pahang Malay
(*loghat Pahang*), the Malay dialect spoken in Pahang, Malaysia.

This is a small, reproducible starting point for language-technology research on an
under-resourced dialect. It is **not** a trained model, a conversational corpus, or
native-speaker validated data.

## Why this exists

Pahang Malay has no ISO 639-3 language code and little public machine-readable
language data. Researchers who want to test dialect understanding, retrieval, or
fine-tuning usually start from scratch. This repository provides:

- **157 source-linked seed entries**: lexicon, pronunciation/IPA, regional pronouns,
  intensifiers, particles, and example phrases.
- **Pinned provenance**: two Wikipedia revisions (English and Malay) plus a
  peer-reviewed UKM/JATMA article, with URLs, dates, licenses, and SHA-256 digests.
- **A zero-dependency CLI** for validation, lookup, statistics, and chat-format JSONL
  export.
- **A JSON Schema, data card, and test suite** so others can extend the dataset
  without losing traceability.

> **Important:** Putting this repository on GitHub does not by itself make ChatGPT,
> Claude, or another model speak Pahang Malay. The dataset can be used for
> retrieval-augmented generation, fine-tuning experiments, evaluation prompts, or as
> a base for a larger community-collected corpus. Every entry is marked
> `source-linked`; none has yet been validated by a named native speaker.

## Quick start

Requires Python 3.11+ and no third-party runtime dependencies.

```bash
git clone https://github.com/Adeeb5/pahang-dialect.git
cd pahang-dialect
python3 -m pip install -e .
```

Or run directly from the source tree without installing:

```bash
PYTHONPATH=src python3 -m pahang_dialect validate
PYTHONPATH=src python3 -m pahang_dialect stats
PYTHONPATH=src python3 -m pahang_dialect lookup "tidur"
PYTHONPATH=src python3 -m pahang_dialect export --out build/pahang_sft.jsonl
```

Example:

```text
$ pahang-dialect validate
OK: 157 entries across 3 sources

$ pahang-dialect lookup "machoong"
pd-lex-036 [lexicon] reloh
  Standard Malay: tidur
  English: sleep
  Region: Pahang (general) | variants: retuh, machoong, mole
  Notes: Source notes derivation from reluh; Malay Wikipedia adds retuh, machoong, mole.
  Sources: enwiki-pahang-malay, mswiki-bahasa-melayu-pahang (Vocabulary table (en) / Kosa kata (ms))

$ pahang-dialect export --out build/pahang_sft.jsonl
Wrote 303 chat-format records to build/pahang_sft.jsonl
```

## Dataset at a glance

`data/pahang_seed.jsonl` contains one JSON object per line.

| Kind | Count | Examples / notes |
| --- | ---: | --- |
| `lexicon` | 61 | Core vocabulary and regional alternants |
| `pronunciation` | 56 | IPA realisations: 33 regional phonology items plus 23 Rompin pronoun cells |
| `pronoun` | 17 | Pronouns and river-specific variants |
| `intensifier` | 11 | Forms such as *busuk melantong* |
| `particle` | 7 | Particles such as *la*, *kot*, *kek* |
| `phrase` | 5 | Short example phrases |
| **Total** | **157** | All `status: source-linked` |

Each entry includes `id`, `kind`, `orthography`, `pahang`, `standard_malay`,
`english`, `region`, `variants`, `source_ids`, `source_location`, `status`, and
`license`; optional fields include `ipa`, `regional_forms`, `notes`, and `tags`.
See [`data/schema.json`](data/schema.json) and a sample:

```json
{
  "id": "pd-lex-036",
  "kind": "lexicon",
  "orthography": "rumi",
  "pahang": "reloh",
  "variants": ["retuh", "machoong", "mole"],
  "standard_malay": "tidur",
  "english": "sleep",
  "region": "Pahang (general)",
  "source_ids": ["enwiki-pahang-malay", "mswiki-bahasa-melayu-pahang"],
  "source_location": "Vocabulary table (en) / Kosa kata (ms)",
  "notes": "Source notes derivation from reluh; Malay Wikipedia adds retuh, machoong, mole.",
  "tags": ["vocabulary", "rumi"],
  "status": "source-linked",
  "license": "CC-BY-SA-4.0"
}
```

## Sources and provenance

The two Wikipedia sources are pinned to specific revisions and licensed
CC-BY-SA-4.0. The JATMA article is CC-BY-4.0, and its Table 1 forms are adapted into
this CC-BY-SA-4.0 dataset with attribution.

| Source | Identifier | Date | License |
| --- | --- | --- | --- |
| [Pahang Malay — English Wikipedia](https://en.wikipedia.org/w/index.php?oldid=1391393208) | rev. 1391393208 | 2026-12-14T01:38:58Z | CC-BY-SA-4.0 |
| [Bahasa Melayu Pahang — Malay Wikipedia](https://ms.wikipedia.org/w/index.php?oldid=6818820) | rev. 6818820 | 2026-04-06T17:28:05Z | CC-BY-SA-4.0 |
| [Junaini Kasdan et al., "Variasi kata ganti nama diri dalam dialek Melayu, Rompin, Pahang"](https://journalarticle.ukm.my/21662/) | JATMA 11(1), 31–50, doi:[10.17576/jatma-2023-1101-04](https://doi.org/10.17576/jatma-2023-1101-04) | 2023 | CC-BY-4.0 |

Raw snapshots of all three sources are kept in `research/` for reproducibility.
Verify them with:

```bash
python3 scripts/fetch_sources.py --check
```

Community word lists (two Scribd dictionaries, six blogs, one Scribd archive
document, and two further blog word lists) plus the
[I ♥ PAHANG Facebook page](https://www.facebook.com/ILOVEPAHANG) were checked for
corroboration and discovery. No explicit reuse license was found for them, so their
text is **not** copied into the dataset; URLs, HTTP status, snapshot hashes, and
license notes are recorded in
[`research/source_review.json`](research/source_review.json).

See [`ATTRIBUTION.md`](ATTRIBUTION.md) for detailed attribution, changes made, and
the articles' own scholarly references (Collins 1989; Asmah Omar 2008; Tarmizi
Hasrah et al. 2010, 2013).

## LLM usage

```bash
pahang-dialect export --out build/pahang_sft.jsonl
```

The export produces chat-format JSONL with `system`, `user`, and `assistant`
messages for three tasks:

- `dialect_to_standard`
- `standard_to_dialect`
- `gloss`

Entries are deterministic and carry `metadata` (entry ID, region, source IDs,
license) for traceability. IPA entries are excluded by default; pass
`--include-pronunciation` if you want them. The export is useful for small SFT
experiments, retrieval prompts, or an evaluation set — see
[`docs/llm-usage.md`](docs/llm-usage.md) for caveats and example workflows.

**Do not treat generated answers as authoritative.** The seed dataset is small,
includes variants from different subdialects, and has not been reviewed by native
speakers. The dataset does not include natural conversation, audio, or a held-out
benchmark.

## Limitations

- **Small and non-exhaustive.** 157 entries are a seed, not a dictionary or corpus.
- **No native-speaker review yet.** `source-linked` means traceable to a cited
  source, not confirmed by a Pahang speaker.
- **Regional variation is flattened.** Many entries use `Pahang (general)`; where
  the source names a river or region, that is recorded, but coverage is uneven.
- **Spelling varies.** Pahang Malay has no single standard orthography; variants
  from the cited sources are kept rather than silently merged.
- **Mostly secondary sources.** Most entries come from Wikipedia, which cites
  academic work; 23 come from one peer-reviewed Rompin study. For formal research,
  consult the original publications and community consultants.
- **No ISO 639-3 code.** Glottolog identifies Pahang Malay as `paha1256`; the
  language is often treated as a Malay dialect continuum.

## Contributing

Native speakers, linguists, and developers are all welcome. The most valuable
contribution is **review and correction by Pahang Malay speakers**, followed by
additional attested words, phrases, regional variants, and audio with clear consent.

Read [`CONTRIBUTING.md`](CONTRIBUTING.md). In short:

1. Cite a source or describe your speaker/community provenance.
2. Never invent dialect forms to fill a table.
3. Mark entries `needs-review` until a reviewer confirms them.
4. Run `pahang-dialect validate` and `pytest` before opening a pull request.
5. Disclose AI assistance in your PR if you used it.

## License

- **Software** (`src/`, `tests/`, `scripts/`): [MIT](LICENSE).
- **Data** (`data/` and derived exports): [CC-BY-SA-4.0](DATA_LICENSE), with
  attribution as described in [`ATTRIBUTION.md`](ATTRIBUTION.md).

If you redistribute the dataset or a model trained on it, keep the attribution and
ShareAlike terms. This repository is independent research and is not affiliated
with Wikipedia, the Wikimedia Foundation, Universiti Kebangsaan Malaysia, or any
institution.

## Citation

See [`CITATION.cff`](CITATION.cff). If you use the seed data academically, cite the
repository and the sources listed in `data/sources.json`, and follow the underlying
scholarly references where possible.
