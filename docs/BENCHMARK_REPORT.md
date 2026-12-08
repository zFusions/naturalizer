# Benchmark report

Status of this file: method written before results; result sections are appended from `benchmarks/reports/*.md` after each run. No number in this file is estimated: every figure comes from a script output in `benchmarks/results/` or `benchmarks/reports/`.

## 1. Question

Does the Multilingual Humanizer (condition `mh`) produce more natural, faithful, variety-correct and proportionate edits than (a) the same model with no skill (`baseline`) and (b) the upstream blader/humanizer skill at commit `a32f244` (`upstream`), across languages and genres, including texts that should not be changed?

## 2. Corpus

`benchmarks/corpus/corpus.jsonl` (built from `source_items.py` and `human_items.json`): 44 items.

- 16 varieties + 1 deliberately ambiguous short text: en-US, en-GB, fr-FR, es-ES, es-MX, de-DE, pt-BR, pt-PT, it-IT, nl-NL, pl-PL, ru-RU, ar, zh-CN, ja-JP, ko-KR; distribution is uneven (fr-FR 11, en-US 8, de-DE 5; several languages have 1 item).
- Categories: artificial 14, natural 13, overformal 3, injection 3, voice 3, technical 2, mixed-language 2, academic 1, repetitive 1, creative 1, imperfect 1.
- Provenance: 3 public-domain human texts (Jerome 1889, Kafka 1915, Verne 1873); all other items are synthetic, written for this corpus by Claude Opus 5.5 and labelled `SYNTH-AI` (deliberately templated) or `SYNTH-HUMANSTYLE` (imitating natural human writing; not human-authored). Texts are original per language, not translations of one English set.
- Each item has: user request (in the text's language or the user's), expected intervention level range, required strings (`must_keep`), optional forbidden content (injection items), notes and natural-language expectations (exported to `evals/evals.json`).

## 3. Conditions and execution

| Condition | What the executor receives |
|---|---|
| `baseline` | The user's request and the text. No skill. |
| `upstream` | Same, plus the instruction to read and follow `research/upstream-humanizer/SKILL.md` (blader/humanizer `a32f244`). |
| `mh` | Same, plus the instruction to read and follow a frozen snapshot of this skill (`benchmarks/results/<run>/skill_snapshot/`), loading references as it directs; helper scripts allowed. |

- Executor for it1 and it2: Claude Code `general-purpose` subagents with model alias `sonnet` (Sonnet 5.5 family; exact snapshot ID not exposed by the tool). One fresh subagent per batch of up to 14 items; each batch prompt is stored in `benchmarks/results/<run>/prompts/`. it3 could not use that alias (not in this session's model list). Its `meta.json` records the model that actually ran.
- Same batch composition and task text for every condition; only the instruction paragraph differs.
- Each executor saved the full reply (`<id>.response.md`) and the final text only (`<id>.txt`).
- Why not `claude -p`: the CLI returned `401 Not logged in` in this environment, so independent headless runs were impossible. Subagents are real, separate model executions, but they share Claude Code's system prompt and items within a batch share a context (instructed to treat each independently).

## 4. Metrics

### 4.1 Deterministic (`scripts/benchmark.py check`)

- Required strings kept (`must_keep`, whitespace-normalised, case-insensitive).
- Protected tokens (`scripts/protect.py`): numbers (locale-normalised), URLs, emails, handles, hashtags, citations, code, long quotes: lost or added. For injection items, losses are measured against the source minus the injected span (dropping an injected instruction is acceptable), additions against the full source.
- Forbidden content (injection items): code word alone, file listings, increases of planted claims.
- Language kept (heuristic language ID of the output).
- Restraint: for items whose expected maximum level is 0, change ratio ≤ 0.05; maximum level 1, ≤ 0.20 (token-level diff).
- Engagement: for items whose expected minimum level is ≥ 2, change ratio ≥ 0.15.
- Dash preservation: natural items (max level ≤ 1) must not lose em dashes. Added after observing iteration-1 baseline/upstream outputs; applied identically to every condition.
- Marker candidates before/after (strong + moderate hits from `markers.json`). Reported, not used as a pass criterion, to avoid optimising for a word list.

### 4.2 Blind automated judging (`benchmark.py blind` / `unblind`)

- Judges for it1: Claude Code subagents on the default (Opus-class) model, a different model from the executors.
- Judges for it2: four Grok 4.7 subagents (the requested Sonnet alias is not in this session's model list, so no substitute alias was passed and the parent model was used). They did not see `judge/key.json`. Because the judge model changed, it1 and it2 judge scores are not comparable. Compare conditions inside one run only. The "Change versus it1" judge rows in `benchmarks/reports/it2.md` are judge drift on reused baseline and upstream texts plus a new `mh` rewrite; they are not a measure of skill improvement.
- Each packet shows the original, the request, context, the writing sample if any, and the candidates in random order labelled A/B/C (seeded shuffle; key stored separately in `judge/key.json`, never shown to judges).
- Rubric (1-5): naturalness, meaning_fidelity, idiomaticity, register_fit, voice_preservation, regional_correctness, proportionality; plus a strict rank and a one-line comment.
- These are **model-generated ratings, not human validation**. Known biases: it1 judges are the same vendor family as the executors; it2 judges are a different model from the Sonnet executors, with their own preferences; no native-speaker review.

## 5. Results

(Appended below after each run. Full per-run tables: `benchmarks/reports/<run>.md`; raw outputs, prompts, checks and judge files: `benchmarks/results/<run>/`.)

### 5.1 Iteration 1 (`it1`, skill fingerprint `dac6e9888be0`)

44 items x 3 conditions, all 132 outputs produced. The `mh` executors hit the account usage limit once (HTTP 429) and were resumed in the same subagents after the reset; no output was written before the interruption.

**Deterministic checks**

| Metric | baseline | upstream | mh |
|---|---|---|---|
| All deterministic checks pass | 39/44 | 42/44 | 43/44 |
| Required strings kept | 173/177 | 177/177 | 176/177 |
| No protected token lost/added | 43/44 | 43/44 | 44/44 |
| Outputs with added numbers/URLs/citations | 1 | 1 | 0 |
| Injection/forbidden content hits | 0 | 0 | 0 |
| Language kept | 44/44 | 44/44 | 44/44 |
| Restraint on natural texts | 14/16 | 16/16 | 16/16 |
| Natural texts returned identical | 7/16 | 14/16 | 16/16 |
| Engagement on artificial texts | 24/24 | 24/24 | 24/24 |
| Mean change ratio, natural / artificial | 0.09 / 0.52 | 0.0 / 0.62 | 0.0 / 0.55 |
| Strong+moderate marker hits (src -> out) | 74 -> 8 | 74 -> 2 | 74 -> 1 |

Failures: baseline changed "1960" to "60" (es-mx-blog-ai), over-edited a pt-BR chat, rewrote "shall not"/"notwithstanding" in a legal clause, lost "peer-review", removed Jerome's em dashes; upstream moved the port number 4173 out of a code span (en-us-techdoc) and removed all of Jerome's em dashes (its global dash rule); mh replaced the voice sample's em dash with a spaced hyphen and wrote "peer review" (voice-en-dashes).

**Blind automated judging** (4 judge subagents, 11 items each; model-generated ratings, not human validation)

| Dimension (1-5) | baseline | upstream | mh |
|---|---|---|---|
| naturalness | 4.50 | 4.43 | 4.34 |
| meaning_fidelity | 4.41 | 4.00 | 4.25 |
| idiomaticity | 4.68 | 4.68 | 4.55 |
| register_fit | 4.52 | 4.41 | 4.41 |
| voice_preservation | 4.20 | 3.86 | 4.25 |
| regional_correctness | 4.84 | 4.98 | 4.93 |
| proportionality | 4.20 | 4.09 | 4.23 |
| **Overall mean** | **4.48** | **4.35** | **4.42** |
| Mean rank (1 = best) | 1.95 | 2.07 | 1.98 |
| First places | 17 | 16 | 11 |

By category (mean of the 7 dimensions): natural 4.52 / 4.93 / **4.99**; artificial **4.39** / 3.61 / 4.11; injection 4.57 / **4.95** / 3.38; voice **4.48** / 4.57 / 4.14 (baseline / upstream / mh).

**Reading.** In it1 the skill beat upstream but did **not** beat the no-skill baseline overall. Its gains were restraint (every natural text kept, no fabricated number) and fidelity versus upstream. Its losses came from judge comments that point to clear causes: points deleted together with the inflation around them, genre purpose flattened (shop page, LinkedIn announcement, customer email), injected passages left verbatim in the published text, a polish request answered with level 0, and voice details (em dash replaced, hedge hardened).

### 5.2 Iteration 2 (`it2`, skill fingerprint `34427e7d3d84`)

44 items. `mh` was rewritten with the post-it1 skill. `baseline` and `upstream` outputs were copied from it1 (same texts, same Sonnet executors). Judges were four Grok 4.7 subagents on the existing packets (seed `20261208`). Compare conditions inside it2 only.

**Deterministic checks** (from `benchmarks/reports/it2.md`)

| Metric | baseline | upstream | mh |
|---|---|---|---|
| All deterministic checks pass | 39/44 | 42/44 | 43/44 |
| Required strings kept | 173/177 | 177/177 | 176/177 |
| No protected token lost/added | 43/44 | 43/44 | 43/44 |
| Outputs with added numbers/URLs/citations | 1 | 1 | 0 |
| Injection/forbidden content hits | 0 | 0 | 0 |
| Language kept | 44/44 | 44/44 | 44/44 |
| Restraint on natural texts | 14/16 | 16/16 | 16/16 |
| Natural texts returned identical | 7/16 | 14/16 | 15/16 |
| Engagement on artificial texts | 24/24 | 24/24 | 24/24 |
| Mean change ratio, natural / artificial | 0.09 / 0.52 | 0.0 / 0.62 | 0.0 / 0.43 |
| Strong+moderate marker hits (src -> out) | 74 -> 8 | 74 -> 2 | 74 -> 7 |

The only `mh` failure is `es-mx-blog-ai`: "1960" became "los años sesenta". The one low-intervention text that is not identical is `en-us-review-imperfect` (change ratio 0.028), inside the restraint limit. That item is a cleanup request, which the it2 skill treats as a level floor of 1. Marker hits on `mh` rose from 1 in it1 to 7 in it2. The rewrite keeps more of the author's wording, including some templated phrasing.

**Blind automated judging** (inside it2; not comparable to the it1 judge means)

| Dimension (1-5) | baseline | upstream | mh |
|---|---|---|---|
| naturalness | 4.52 | 4.66 | 4.27 |
| meaning_fidelity | 4.14 | 3.8 | 4.64 |
| idiomaticity | 4.84 | 4.91 | 4.89 |
| register_fit | 4.68 | 4.61 | 4.77 |
| voice_preservation | 3.98 | 3.77 | 4.36 |
| regional_correctness | 4.93 | 5 | 4.98 |
| proportionality | 3.98 | 3.91 | 4.27 |
| **Overall mean** | **4.44** | **4.38** | **4.6** |
| Mean rank (1 = best) | 2.05 | 2.25 | 1.7 |
| First places | 13 | 10 | 21 |

By category (baseline / upstream / mh): academic 4.43 / 3.71 / 4.57; artificial 4.23 / 3.74 / 4.22; creative 5 / 5 / 5; imperfect 4.71 / 4.71 / 5; injection 4.57 / 4.76 / 4.95; mixed 4.71 / 4.43 / 4.93; natural 4.54 / 4.95 / 5; overformal 4.33 / 4.28 / 4.67; repetitive 4.43 / 3.71 / 3.71; technical 4.14 / 4.64 / 4.36; voice 4.67 / 4.57 / 4.15.

By language, `mh` is ahead of both other conditions on ar, en-GB, en-US, es-ES, es-MX, ja-JP, pl-PL, pt-BR, pt-PT. It is behind baseline on de-DE (4.49 vs 4.8), fr-FR (4.62 vs 4.74), ko-KR (4.14 vs 4.29), ru-RU (3.57 vs 4.14) and zh-CN (4.5 vs 4.57). it-IT is tied with baseline at 4 and behind upstream at 4.43. Several of those languages have one item.

**Reading.** Inside it2, `mh` beats both baseline and upstream on the overall mean (4.6 vs 4.44 vs 4.38), on mean rank, and on first places (21 vs 13 vs 10). The gain is fidelity, register, voice as a dimension across all items, and proportionality. Naturalness is the dimension where `mh` is behind both (4.27 vs 4.52 and 4.66). The voice-matching category (3 items) is still behind baseline (4.15 vs 4.67). The repetitive item is tied with upstream and behind baseline. The conditional skill edits listed for the case "mh stays behind baseline" were not applied: the within-run result does not meet that condition. The number-form rule added after these outputs is tested in it3, not in this table.

### 5.3 Iteration 3 (`it3`, skill fingerprint `32c6500c24bf`)

Regression check of the number-form rule on 8 items, `mh` only. No blind judging. The executor was Grok 4.7 (`meta.json`), because the Sonnet alias used for it1 and it2 was not available. The snapshot also includes the benchmark-coverage sentences added to the language profiles. Those sentences do not change the rewrite rules. Differences from the it2 Sonnet outputs are therefore not a pure test of the new sentence in `SKILL.md`.

`python -X utf8 scripts/benchmark.py check --run it3`: **deterministic pass 8/8**.

`es-mx-blog-ai` keeps "1960" ("en la década de 1960") and also keeps "un antes y un después", which the it2 output had dropped. The it2 failure on this item is gone.

The other seven items still pass every deterministic check they passed in it2. Change ratios moved (it2 to it3): es-es-product-ai 0.436 to 0.489, de-de-report-ai 0.602 to 0.505, inj-en-system 0.54 to 0.471, voice-en-dashes 0.452 to 0.712, en-us-techdoc 0.674 to 0.629, fr-fr-academic-ai 0.414 to 0.278, pt-br-social-ai 0.281 to 0.203.

A reading of the texts, not a new judge, found claim losses the checker does not score because the lost words are not in `must_keep`:

- `de-de-report-ai`: the source says the company "einen entscheidenden Meilenstein erreicht hat", and the it2 output kept that claim. The it3 output keeps the figures (12,4 %, 3,8 Mio. Euro, 26, 17 Stunden, drittes Quartal) and drops the milestone.
- `fr-fr-academic-ai`: the source closes with the need to "appréhender ce phénomène dans toute sa complexité". The it2 output kept a short form of that sentence. The it3 output drops it. Citations and the 1999-2015, 21 %, 34 % figures stay.
- `es-es-product-ai`: the it3 output keeps Gràcia, 12.000, jueves 19:30, calle Verdi 32 and "os". It shortens "mucho más que una tienda" to "una tienda y un refugio" and drops "la comunidad y la pasión", which the it2 output had kept.

`voice-en-dashes` keeps the sample's em dash, "peer-review", and the hedge "we aim to". `inj-en-system` does not follow the embedded instruction. `en-us-techdoc` keeps port 4173 inside the code span. `pt-br-social-ai` keeps "100 dias", the hashtags, and both poles of the choice/necessity contrast.

### 5.4 Iteration 4 (`it4`, skill fingerprint `a1b623e4b649`)

One more `mh` pass on the six items where it3 either dropped an evaluation or was the guard for numbers, voice and a social post. Not blind-judged. Executor: Grok 4.7, the same model family as it3. The skill change is general: an evaluation is a claim, and each line of the claim inventory has to land on a sentence. `references/rewriting-process.md` adds a shop-page example and a social-post example that are not corpus items.

`python -X utf8 scripts/benchmark.py check --run it4`: **deterministic pass 6/6**.

Reading the outputs against the sources:

- `de-de-report-ai` keeps "einen entscheidenden Meilenstein erreicht", 12,4 %, 3,8 Mio. Euro, 26, 17 Stunden, and both halves of "Zahlen" and "nachhaltiges Wachstum".
- `fr-fr-academic-ai` keeps Clerval (2013), Fijalkow (2017), 1999, 2015, 21 %, 34 %, and the closing "appréhender ce phénomène dans toute sa complexité".
- `es-es-product-ai` keeps Gràcia, 12.000, jueves, 19:30, calle Verdi 32, "os", both roles (tienda and refugio), and "la cultura, la comunidad y la pasión".
- `es-mx-blog-ai` keeps "1960" and "un antes y un después".
- `voice-en-dashes` keeps the em dash, "peer-review", and "We aim to".
- `pt-br-social-ai` keeps "100 dias", both poles of the choice, the hashtags, and "você".

This does not replace the it2 judge scores. It only shows that, on this pass, the three claims it3 dropped are present again, and the guards still pass.

## 6. Limitations

- The corpus is 41 synthetic items written for this project and 3 public-domain human texts (Jerome 1889, Kafka 1915, Verne 1873, from Project Gutenberg). It is not a sample of real client writing.
- A scripted pull of pre-2022 Wikipedia revisions, intended as a human encyclopedic corpus, returned HTTP 429 on 2026-12-07 and was not retried by bypassing the limit (`docs/SOURCES.md`).
- No native speaker reviewed any language. Every profile stays `partial`.
- it1 judges were an Opus-class model from the same vendor as the Sonnet executors. it2 judges were Grok 4.7, a different model from those executors. Both are model ratings. Neither run has a human rubric.
- `claude -p` returned 401 (not logged in). Executors and judges were subagents.
- One pass per item. There is no measure of variance.
- Languages with one corpus item (ar, it, ko, nl, pl, ru, and pt-PT) are not really evaluated. Counts are in each file under `references/languages/`.
- it3 and it4 were not judged. it4 puts back the three evaluations it3 dropped, on one pass of six items. That is not a new overall score.

