# Using this dataset with LLMs

This repository does **not** ship a trained model. It provides a small
source-linked seed dataset and an exporter that turns entries into chat-format
JSONL for research.

## Export format

```bash
pahang-dialect export --out build/pahang_sft.jsonl
```

Each line is an OpenAI-style chat sample with metadata:

```json
{
  "id": "pd-lex-036:dialect_to_standard",
  "task": "dialect_to_standard",
  "messages": [
    {"role": "system", "content": "You are a careful Pahang Malay dialect research assistant. ..."},
    {"role": "user", "content": "Pahang Malay: reloh\nRegion: Pahang (general)\nAttested variants: retuh, machoong, mole\nTask: Give the Standard Malay equivalent and a short English gloss."},
    {"role": "assistant", "content": "Standard Malay: tidur\nEnglish: sleep"}
  ],
  "metadata": {
    "entry_id": "pd-lex-036",
    "kind": "lexicon",
    "region": "Pahang (general)",
    "status": "source-linked",
    "source_ids": ["enwiki-pahang-malay", "mswiki-bahasa-melayu-pahang"],
    "license": "CC-BY-SA-4.0"
  }
}
```

Tasks:

| Task | Input | Output |
| --- | --- | --- |
| `dialect_to_standard` | Pahang form, region, variants | Standard Malay + English gloss |
| `standard_to_dialect` | Standard Malay, English, region | Pahang form, region, variants |
| `gloss` | Pahang form, region | English gloss |

Use `--tasks dialect_to_standard,gloss` to select tasks.
IPA entries (`kind: pronunciation`) are excluded by default; `--include-pronunciation`
adds them to `dialect_to_standard` and `gloss` exports.

Default counts in v0.2.0:

- 101 text (Rumi) entries × 3 tasks = 303 records
- with `--include-pronunciation`: 415 records (471 minus 56 `standard_to_dialect` records skipped for IPA-only entries)

## Workflow A: small fine-tuning experiment

1. Export the JSONL.
2. Inspect the records and decide how to split them. Because this is a seed set,
   hold out a small evaluation subset **before** training, preferably one that includes
   variants and regional forms rather than random near-duplicates.
3. Train a small open model or LoRA adapter with your preferred framework.
4. Evaluate with native speakers, not only exact-match accuracy. A model can memorize
   the seed pairs and still fail on unseen Pahang sentences.
5. Report training data provenance and note that the underlying data is CC-BY-SA-4.0.

The task is very small; a single epoch on 303 records is more of a smoke test than a
serious dialect-adaptation experiment.

## Workflow B: retrieval prompts

Instead of training, retrieve matching entries and place them in the system or user
prompt. Example:

```text
You are helping with Pahang Malay vocabulary research. Use only the entries below.
If an entry is not listed, say you do not know instead of guessing.

Entry: reloh (variants: retuh, machoong, mole)
Standard Malay: tidur
English: sleep
Region: Pahang (general)
Source: English Wikipedia rev 1391393208; Malay Wikipedia rev 6818820

Question: What does "reloh" mean?
```

Retrieval is usually more appropriate for a 157-entry seed dataset than fine-tuning
because it keeps provenance visible.

## Workflow C: evaluation prompts

You can turn entries into prompts and ask models to produce Standard Malay or English
glosses. Be careful:

- A score on this set is a **traceability/evaluation exercise**, not a measure of
  Pahang Malay fluency.
- Wikipedia entries may appear in model pretraining data, so the evaluation is not
  clean or contamination-free.
- A model that knows the example may still fail on natural Pahang sentences, which
  this dataset does not contain.

## Caveats and responsible use

- This is not a conversational corpus, not audio, and not native-speaker validated.
- Community blogs, Scribd word lists, and the I ♥ PAHANG Facebook page were checked
  for corroboration only and are not included in the dataset; see
  `research/source_review.json`.
- Pahang Malay varies by river/region; many entries use `Pahang (general)`.
- Variants are preserved as attested alternatives, not as judgment of correctness.
- Do not use model output from this tiny dataset as an authoritative translation for
  legal, medical, or safety-critical purposes.
- Do not claim "we trained an AI that speaks Pahang Malay" based only on a 157-entry
  seed set.
- If you publish results, cite the repository, the pinned Wikipedia revisions, and
  the underlying academic references in `ATTRIBUTION.md`.

## Tokenizer note

IPA characters and some variant spellings may be split into several tokens by existing
tokenizers. If you run a fine-tuning experiment, log tokenization and truncation
statistics and consider padding/evaluation choices before drawing conclusions.
