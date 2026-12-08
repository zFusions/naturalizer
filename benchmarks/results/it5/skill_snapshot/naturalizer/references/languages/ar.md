# Arabic (ar)

## Status
Status: **partial**
Evidence: partial for dialect behaviour (one large documented study [LE-100]); weak for stylistic tells (one qualitative study [LE-101] and stylometry excerpts [LE-102][LE-104]). Most phrase-level items below are hypotheses: edit conservatively. Benchmark coverage: 1 corpus item, variety ar (ar-msa-ai). Status stays partial: no native-speaker review, and 1 item does not evaluate the variety.

## Variety and detection
- First decide the variety: **Modern Standard Arabic (MSA)** or a dialect (Egyptian *ده، إزاي، عامل إيه*; Levantine *هيك، شو*; Gulf *شلون*; Maghrebi *واش، بزاف*). Use positive markers only.
- **Never convert a dialect to MSA**, or one dialect into another, unless the user asks. Models fall back to MSA when dialect is requested; most failures to produce dialect are MSA answers, and post-training can inhibit dialect generation [D][LE-100]. When a casual or dialect text is requested, check the rewrite for MSA leakage.
- Lower-resourced dialects (e.g. Kuwaiti) are generated much worse than Egyptian or Moroccan [D][LE-100]: make minimal edits there and do not promise idiomatic output.
- Arabizi (Latin script with digits such as 3, 7) and code-switching with English or French are authentic informal styles; keep them [D][LE-104] / [H].
- Mixed or unclear variety: keep every existing form; do not "standardise".

## Typography and orthography
- Arabic punctuation: ، (U+060C), ؛ (U+061B), ؟ (U+061F), ٪ (U+066A) [D][LE-106]. Latin `,` `;` `?` inside Arabic running text is a defect in edited prose (frequency as a tell: [H]).
- Right-to-left text: punctuation and spaces take direction from context; embedded Latin terms, numbers and URLs need correct bidi handling. Do not insert or move directional marks blindly [D][LE-105].
- **Digits**: Western (0-9) and Arabic-Indic (٠-٩) sets differ by region (North-West Africa vs the East); keep the source's digit set and formatting [D][LE-105].
- Diacritics (tashkil) are normally sparse in MSA prose; do not add or strip them. Their ratio is a measurable style feature [H][LE-104].
- Do not add tatweel (ـ) for decoration; keep the source's spelling of hamza forms (ا/أ/إ), ى/ي and ة/ه in informal text [H].
- Arabic has no letter case: English title-case rules do not apply.

## Register and address
- MSA is correct in formal, news, legal, administrative and religious writing; dialect in chat, social media and many ads. Register mismatch (MSA in a requested dialect chat) is P19, strong [D][LE-100].
- Address forms carry gender and number (أنتَ / أنتِ / أنتم); Egyptian *حضرتك* is polite. Keep the author's choices [H].
- Native formulas to keep: *السلام عليكم*, *تحية طيبة وبعد*, *مع خالص التحيات*, religious formulas (*إن شاء الله*, *الحمد لله*). They are not filler [H].
- *أتمنى أن تكون بخير* is native MSA, but it is the wrong register when Egyptian chat was asked for (see example 2).

## Patterns in this language
- **P19** MSA leakage in dialect or casual text. Strong when the variety is known [D][LE-100].
- **P18** *يلعب ... دوراً كبيراً/محورياً في* ("plays a big role in"): grammatical but "with the flavor of a translation"; teachers prefer verbs such as *يسهم* or *يؤثر*. Moderate; act on repetition, not single use [D][LE-101].
- **P21** Agreement, case-marking, long-distance dependency and preposition/transitivity errors in model MSA. Moderate; fix only when certain of the norm [D][LE-101].
- **P11 / P22** Higher word repetition than human text. Weak alone [D][LE-102].
- **P20** Latin comma and question mark in Arabic text. Moderate [H] (characters per [LE-106]).
- **P04** *من المهم أن نلاحظ*, *تجدر الإشارة إلى*; **P12** *بالإضافة إلى ذلك*, *علاوة على ذلك* stacked; **P06** *في عالمنا المعاصر*; **P02** *في الختام*. Not found in the opened sources; weak, density only [H].
- **P27** *بالتأكيد! إليك...*, *آمل أن يكون هذا مفيدًا*. Strong in non-chat genres [H] (catalogue pattern).
- Caution: in news, model text resembles human style so closely that detectors fail across genres [D][LE-103]. Expect few reliable surface tells; prefer level 0 or light edits.
- Do not apply: English sentence-length advice. Long sentences linked with *و* and *ف* are native Arabic cohesion; do not chop them into short English-like sentences [H]. The passive (*المبني للمجهول*) is normal in formal MSA.

## False positives
- MSA in formal, news, legal or religious contexts [D][LE-100].
- *يلعب دوراً* is accepted modern MSA; only overuse is an issue [D][LE-101].
- Letter repetition and heavy punctuation in informal dialect text are human features [D][LE-104].
- Code-switching, Arabizi, religious formulas, sentence-initial *و*.

## Examples
Illustrative; from the evidence file's researcher-written pairs.
1. Unnatural: «تلعب الخوادم دوراً محورياً في تعزيز الأداء, هل أنت مستعد?»
   Natural: «تُسهم الخوادم في تحسين الأداء. هل أنت مستعد؟»
2. Unnatural (Egyptian chat requested, MSA produced): «كيف حالك؟ أتمنى أن تكون بخير.»
   Natural (Egyptian): «إزيك؟ عامل إيه؟»

## Sources
- [LE-100] Robinson N. R. et al., "AL-QASIDA: Analyzing LLM Quality and Accuracy Systematically in Dialectal Arabic", Findings of ACL 2025. https://doi.org/10.18653/v1/2025.findings-acl.1137
- [LE-101] Ismail A. F. et al., "Grammatical Error Patterns in ChatGPT-Generated Modern Standard Arabic Texts", Languages 11(5):86, 2026. https://doi.org/10.3390/languages11050086
- [LE-102] Al-Shaibani M. S., Ahmed M., "The Arabic AI Fingerprint: Stylometric Analysis and Detection of Large Language Models Text", arXiv:2505.23276, 2025. https://arxiv.org/pdf/2505.23276v2.pdf
- [LE-103] Khairallah A., Zubiaga A., "ALHD: A Large-Scale and Multigenre Benchmark Dataset for Arabic LLM-Generated Text Detection", arXiv:2510.03502, 2025. https://arxiv.org/abs/2510.03502
- [LE-104] Hamed I. et al., "Benchmarking Arabic Authorship Attribution and Style Transfer with Large Language Models", LREC 2026. https://aclanthology.org/2026.lrec-1.576.pdf
- [LE-105] W3C Internationalization WG, "Arabic & Persian Layout Requirements", 2025. https://www.w3.org/TR/alreq/
- [LE-106] The Unicode Consortium, The Unicode Standard 18.0.0, Core Specification, Chapter 9. http://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/
