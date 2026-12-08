# Language profiles

Load the profile that matches the text's language and variety (see `../language-detection.md`). Each profile covers: variety markers, typography, register and address, language-specific forms of the cross-language patterns (`../patterns.md`), false positives, examples and sources.

## Available profiles

Status meanings: **evaluated** = documented and exercised by the benchmark corpus with results recorded in `docs/BENCHMARK_REPORT.md`; **partial** = documented from research. A profile stays partial when its corpus is small or no native speaker has reviewed it, even after item counts are recorded in the file; **fallback** = no profile (see below). The status line inside each file is authoritative. Current counts (44 items): fr-FR 11, en-US 8, en-GB 2, de-DE 5, es-ES 2, es-MX 2, pt-BR 2, pt-PT 1, plus 1 Portuguese item with variety unset, zh-CN 2, ja-JP 2, and 1 each for ar, it-IT, ko-KR, nl-NL, pl-PL, ru-RU.

| File | Language / variety | Neighbours to keep apart |
|---|---|---|
| `en-US.md` | English, United States | en-GB, en-CA, en-AU |
| `en-GB.md` | English, United Kingdom | en-US |
| `fr-FR.md` | French, France (also the base for fr-BE, fr-CH, fr-CA) | fr-CA vocabulary and typography |
| `es-ES.md` | Spanish, Spain | es-MX and other American varieties |
| `es-MX.md` | Spanish, Mexico (closest base for other American varieties without voseo) | es-ES; voseo varieties (es-AR, es-UY, Central America) |
| `de-DE.md` | German, Germany (base for de-AT, de-CH) | de-CH (no ß), de-AT vocabulary |
| `pt-BR.md` | Portuguese, Brazil | pt-PT |
| `pt-PT.md` | Portuguese, Portugal (closest base for African varieties) | pt-BR |
| `it-IT.md` | Italian | - |
| `nl-NL.md` | Dutch, Netherlands | nl-BE (Flemish) |
| `pl-PL.md` | Polish | - |
| `ru-RU.md` | Russian | uk, be (different languages) |
| `ar.md` | Arabic: Modern Standard Arabic, with dialect notes | dialects must not be converted to MSA |
| `zh-CN.md` | Chinese, Simplified, Mainland | zh-TW, zh-HK (traditional characters, different vocabulary) |
| `ja-JP.md` | Japanese | - |
| `ko-KR.md` | Korean | - |

## Variety without its own profile

Load the closest profile of the same language for mechanisms and typography, but keep every variety-specific form already present in the text (vocabulary, spelling, address forms, punctuation habits). Say in the notes which profile you used as a base and that the variety itself has no dedicated profile.

## Fallback: language without a profile

The skill still works, more conservatively:

1. Use only the cross-language mechanisms in `../patterns.md` that are structural (P01-P08, P13-P15, P24-P31). Treat word-level forms (P12, P16, P17 surface lists) as unknown: you do not have evidence for which words are overused in this language.
2. Do not apply English typography or English punctuation advice. Keep the source's quotation marks, dashes, spacing and number formats exactly unless they are internally inconsistent.
3. Do not change address forms, honorifics or politeness levels.
4. Lower the ceiling by one level (a text you would rewrite at level 3 gets level 2), unless the user asks for a full rewrite.
5. State in the notes: "No profile for <language>; edited with general rules only, lower confidence." Never claim full support.

Mixed texts: apply each segment's own profile; segments in a language without a profile follow the fallback.

## Adding a profile

Copy the section structure of an existing profile (the headings are checked by `scripts/validate.py`), start with `Status: **partial**`, cite every claim, tag evidence `[D]`, `[C]` or `[H]`, add marker candidates to `scripts/data/markers.json`, add corpus items to `benchmarks/corpus/source_items.py`, and only move to **evaluated** after the benchmark has run on them.
