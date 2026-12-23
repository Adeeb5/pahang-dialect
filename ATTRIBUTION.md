# Attribution

The seed dataset in `data/pahang_seed.jsonl` adapts factual vocabulary, pronunciation,
pronoun, intensifier, particle, and example-phrase material from two Wikipedia
articles. Both were retrieved on 2026-12-23 and are licensed CC-BY-SA-4.0.

## English Wikipedia

- **Title:** Pahang Malay
- **URL:** https://en.wikipedia.org/w/index.php?oldid=1391393208
- **Revision:** 1391393208
- **Revision timestamp:** 2026-12-14T01:38:58Z
- **License:** CC-BY-SA-4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
- **Used for:** vocabulary table, intensifiers, phonology/IPA tables, pronoun notes, and sample phrases.
- **Source identifier:** `enwiki-pahang-malay`

## Malay Wikipedia

- **Title:** Bahasa Melayu Pahang
- **URL:** https://ms.wikipedia.org/w/index.php?oldid=6818820
- **Revision:** 6818820
- **Revision timestamp:** 2026-04-06T17:28:05Z
- **License:** CC-BY-SA-4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
- **Used for:** Kosa kata vocabulary, regional pronouns, Bunga Bahasa particles, and Kata penguat intensifiers.
- **Source identifier:** `mswiki-bahasa-melayu-pahang`

## Changes made

- Facts were restructured into one JSON object per entry with stable IDs, English
  glosses, regional notes, and source-location fields.
- Alternative spellings from the two articles were merged into `variants` and
  spelling differences were recorded in `notes`.
- British spellings such as "colour" and "vapour" were standardized to
  "color" and "vapor" in English glosses.
- Malay Wikipedia glosses such as "sangat tidur" were rendered as English glosses
  in the `english` field and kept as the `standard_malay` field.
- No new dialect forms were invented. Entries are marked `source-linked`, not
  `community-reviewed`, until native speakers review them.

## What this dataset is not

This is a small, source-linked **seed** dataset for research and prototyping.
It is not a corpus of natural conversation, not a complete dictionary, and not
native-speaker validated. Pahang Malay has substantial subdialect variation, so
any single form should be treated as one attested variant rather than the only
correct form.

The underlying Wikipedia articles cite work by Collins (1989), Asmah Omar (2008),
and Tarmizi Hasrah et al. (2010, 2013); consult those sources for academic
citation and deeper analysis.
