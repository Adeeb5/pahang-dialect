# Attribution

The seed dataset in `data/pahang_seed.jsonl` adapts factual vocabulary, pronunciation,
pronoun, intensifier, particle, and example-phrase material from two Wikipedia
articles (CC-BY-SA-4.0) and one peer-reviewed journal article (CC-BY-4.0). All were
retrieved on 2026-12-23. The dataset as a whole is distributed under CC-BY-SA-4.0.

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

## JATMA / Universiti Kebangsaan Malaysia

- **Title:** Variasi kata ganti nama diri dalam dialek Melayu, Rompin, Pahang: analisis geolinguistik
- **Authors:** Junaini Kasdan, Nur Afiqah Azmay, Anis Shahira Shamsuri
- **Journal:** *International Journal of the Malay World and Civilisation (JATMA)*, 11(1), 31–50
- **Publication date:** 2023
- **URL:** https://journalarticle.ukm.my/21662/
- **DOI:** https://doi.org/10.17576/jatma-2023-1101-04
- **License:** CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/)
- **Used for:** Table 1 (p. 37), 23 pronoun variant cells (7 `/saya/`, 6 `/kamu/`, 5 `/dia/`, 5 `/mereka/`), preserved as IPA entries `pd-pron-034`–`pd-pron-056`.
- **Source identifier:** `jatma-2023-rompin-pronouns`

## Changes made

- Facts were restructured into one JSON object per entry with stable IDs, English
  glosses, regional notes, and source-location fields.
- Alternative spellings from the two articles were merged into `variants` and
  spelling differences were recorded in `notes`.
- British spellings such as "colour" and "vapour" were standardized to
  "color" and "vapor" in English glosses.
- Malay Wikipedia glosses such as "sangat tidur" were rendered as English glosses
  in the `english` field and kept as the `standard_malay` field.
- JATMA Table 1 cells were converted into one entry per table cell without merging
  duplicate forms across pronoun columns. IPA transcriptions were copied verbatim.
  Where later tables or prose in the article print slightly different characters,
  that source variation is recorded in `notes` instead of being silently normalised.
- Community word lists (Scribd documents and blogs) and the I ♥ PAHANG Facebook
  page were checked for corroboration and logged in `research/source_review.json`,
  but their text was not copied into the dataset because no explicit reuse license
  was found.
- No new dialect forms were invented. Entries are marked `source-linked`, not
  `community-reviewed`, until native speakers review them.

## What this dataset is not

This is a small, source-linked **seed** dataset for research and prototyping.
It is not a corpus of natural conversation, not a complete dictionary, and not
native-speaker validated. Pahang Malay has substantial subdialect variation, so
any single form should be treated as one attested variant rather than the only
correct form.

The underlying Wikipedia articles cite work by Collins (1989), Asmah Omar (2008),
and Tarmizi Hasrah et al. (2010, 2013); consult those sources and the JATMA article
for academic citation and deeper analysis.
