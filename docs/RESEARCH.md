# Research summary

Cumulative synthesis of the research workstreams. Details, quotations and full reference lists live in the linked files. Evidence tags: **[D]** documented (research or official authority), **[C]** community observation, **[H]** hypothesis of this project.

## A. Upstream and community (UPSTREAM_ANALYSIS.md, COMMUNITY_FEEDBACK.md)

1. blader/humanizer is a single 5,400-word English prompt with 26 patterns ordered by strength, a "weak alone" rule, an injection guard and an informal-text guard. It has no evaluation corpus, no language resources and no deterministic checks. [D: code inspection]
2. Non-English support is the largest unmet demand: 14 language PRs (German, Russian, Spanish, Arabic, pt-BR, Chinese, Korean, Dutch), none merged; the maintainer moved toward "English only" while SKILL.md §1 still says the contrast pattern "appears in every language". [D: GitHub]
3. Contributors converge on which English rules break elsewhere: quote style, dash bans, dropped subjects, hyphenated pairs, title case. Real non-English tells are calques, bureaucratic nominal style, connector inflation, mixing of politeness levels and of regional varieties. [C]
4. The best-evidenced upstream changes are the informal-text restraint (#318: 8 human controls changed 0 times after the patch vs 7/8 before) and the injection guard (#317: 9/30 hijacked before, 0/30 after). Both are author-reported, not reproduced here. [C]
5. Upstream 4.0.0 reversed its no-invention rule without an evaluation; a request to restore it (#341) was closed "by design". [D: GitHub]
6. Useful designs in forks/competitors: mode matrix + claim lock + "no edit needed" exit (marmbiz/humanizer-de), per-language overrides (jooray), severity levels (finestructure-ai), register gate and anti-overcorrection list (jiji262), rigorous eval setup (Vladimir-Human/humanizer-ru). Avoid: install telemetry, vendor lines in output, runtime fetching of lists, absolute bans. [C]

## B. Linguistics (LINGUISTIC_RESEARCH.md, LANGUAGE_EVIDENCE.md)

1. Instruction-tuned models over-use present participial clauses (~5x), nominalizations (~2x) and phrasal coordination, and **under-use** agentless passives (~0.5x) compared with human writing in English (Reinhart et al., PNAS 2025). "Make everything active" moves text away from human norms. [D]
2. Excess vocabulary is real (Kobak et al.; Juzek & Ward; Liang et al.) but word tells go stale quickly between model versions. Words are density hints, never bans. [D]
3. Rhetorical templates (corrective "not X but Y", inflated significance, challenges/outlook endings, over-signposting, throwaway disclaimers next to overconfident claims) are more stable signals than words. [D/C] Their cross-lingual validity is plausible and partly measured (Chinese 不是X而是Y 2.5-9.2x more frequent in model text). [D for zh, H elsewhere]
4. Em dashes are no longer a reliable sign: Wikipedia now treats them as a historical indicator, newer models under-use them, and many languages use dashes grammatically. [C/D]
5. Outside English, the main mechanism is English interference: English word order (German early-closed sentence brackets: 64% subject-first vs 46% human), Oxford comma in Italian, -ing calques (German Partizip I, Russian деепричастия, Romance gerunds), Title Case headings in French/Dutch/Polish, English quotation marks. [D/C, per language]
6. Models drift toward dominant varieties: pt-PT -> pt-BR forms, dialect requests -> MSA, Spanish varieties levelled. [D]
7. Detectors are unreliable and biased: OpenAI withdrew its classifier (26% TPR, 9% FPR); detectors flagged 61% of non-native TOEFL essays as AI; paraphrasing defeats them (Sadasivan et al.; RAID). [D]
8. Writing with models homogenises style across writers and cultures (Padmakumar & He; Agarwal et al.). A humanizer that imposes one "human" style repeats the problem; voice preservation needs an author profile. [D]
9. Over-correction harms real writers: L2 writers over-use some connectors, hedging rates differ by culture, school traditions teach avoiding repetition (Italian, French). These are human features, not defects. [D/C]

## C. Skill engineering (SKILL_ENGINEERING.md)

1. Portable frontmatter keys: `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`; name 1-64 lowercase/digits/hyphens, matching the folder, without "anthropic"/"claude"; description ≤1024 chars, no angle brackets; compatibility ≤500. [D]
2. Body under 500 lines / ~5k tokens; put key rules first (after compaction only the first ~5k tokens survive); use one-level references loaded on demand. [D]
3. Explain the reason behind rules instead of ALL-CAPS commands; isolate untrusted input; examples must be diverse to avoid copying. [D]
4. skill-creator eval schemas: `evals.json` (`skill_name`, `evals[].id/prompt/expected_output/files/expectations`), `grading.json`, `benchmark.json`; its description optimiser fails on Windows (WinError 10093) and `quick_validate.py` needs `-X utf8` on Windows. [D: tested]

## D. How the research shaped V1

See the decision table in `ARCHITECTURE.md`. In short: mechanism-based patterns with stable IDs; per-language profiles with evidence levels; diagnose-then-level workflow with a real level 0; no invention; variety lock; per-language typography; passive voice dropped as a pattern; participial tails and nominalizations raised; deterministic protected-token checks; candidate markers instead of bans; evaluation with natural-text controls, injection items and voice items.

## E. Open questions (not resolved by V1)

- No measured phrase-frequency study found for French, Spanish or pt-BR model text; their word-level markers remain [C]/[H].
- Korean speech-level drift and Arabic stylistic tells are unsourced hypotheses.
- Whether rhythm metrics (sentence-length variation) are a useful target in CJK languages is unknown.
- No independent native-speaker review was available for V1.
