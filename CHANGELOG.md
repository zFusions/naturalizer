# Changelog

Newest first. Benchmark numbers refer to `docs/BENCHMARK_REPORT.md`.

## 1.2.0

- Spec and packaging audit. SKILL.md and references no longer use em dashes in their own instructions (examples and the voice-matching rule keep them on purpose), so the skill does not prime the habit it removes.
- Fixed a dead link at run time: `references/patterns.md` pointed to `../docs/SOURCES.md`, which is not installed.
- `scripts/validate.py` is no longer installed (development only). `.gitattributes` marks development material `export-ignore`, so release archives ship only the runtime files.
- "Other modes" rewritten as a list with the phrases that trigger each mode. Step 1 now says when to run `scripts/analyze.py`. Table of contents added to `references/rewriting-process.md`.

## 1.1.0 and earlier

- Full-corpus audit it5 (45 items, all contexts/languages, blind judges): mean 4.76/5, min 4.0, deterministic 43/45. Two patches from findings: ground rule 3 now protects the author's notation (time/date formats, quote punctuation, units, capitalisation); "echo closers" bullet now says a content-bearing closing sentence is rewritten, not deleted. Report: `benchmarks/results/it5/REPORT.md`.
- SKILL.md simplified to direct mode (~70 lines): default output is a full naturalized rewrite; the condensed anti-slop checklist (em-dash abuse, "véritable/incontournable", triads, "in conclusion", chatbot residue, calques, "I'm thrilled to announce") lives in SKILL.md itself. Level system and genre table removed from the workflow; references still load on demand. "Human texture" guidance kept (uneven effort, concrete over abstract, honest moments at full strength, no fabricated texture).
- Branding removed: all AzurHOSTS/AzurWare mentions stripped (SKILL.md author, README, LICENSE holder, AGENTS.md commit rule, script headers, docs). Fictional company in the test corpus renamed AzurHOSTS -> Novacore; corpus.jsonl, corpus texts and evals.json regenerated.
- All Python comments and docstrings removed from `scripts/`, `tests/` and benchmark tooling.
- Renamed: `multilingual-humanizer` -> `naturalizer` (skill `name`, install target, README, scripts, evals). Repo cleanup for public release: removed `benchmarks/results/*/skill_snapshot/` duplicates and the stale process docs `TASKS.md` / `NEXT_STEPS.md`.
- School-essay scaffold protection: the connective structure and the concluding restatement of a school or exam essay are required genre moves, not patterns (P02 keep-case, genre-ceilings essay row, `patterns.md` "not patterns", calibration table and adjust-down rule in `rewriting-process.md`, SKILL.md level rules).
- Anti-genericness guard in SKILL.md Step 5: a rewrite that gives every paragraph the same polished shape is the model default, not a person; keep the plain, specific sentence.
- New benchmark item `fr-fr-essay-school` (user-reported failure: a school essay rewritten into smoother generic prose scored worse on an AI detector). Corpus is now 45 items. Not yet run through a benchmark iteration.
- Ported from blader/humanizer 4.0.0: every pattern in `patterns.md` now carries a compact before/after example in a rotating language (the file previously promised examples it did not have); "Not patterns" lists the voice details a careful writer keeps on purpose; `contexts.md` chat row preserves the author's emotion at full strength.
- Detector benchmark (`benchmarks/detector/`, ZeroGPT via Playwright): 8 isolated AI texts humanized by skill executors. it1 mean AI 72.7% -> 71.9%; after calibration patches (template structure alone -> level 2, genericness diagnostic, anti-polish clause, detector-expectation note) it2 mean -> 59.6%. Documented ceiling: generic AI text stays generic without author-supplied specifics.
- `references/contexts.md` merged into `SKILL.md` as the "Genre ceilings" section: it is consulted at every level decision, so it is workflow material, not on-demand detail. One less file for executors to load; SKILL.md is 182 lines.
- fr-FR profile: stacked courtesy formulas ("Je vous prie d'agréer..." + "Cordialement" + "N'hésitez pas à me contacter" in one email) flagged as a redundancy tell (P11), from the it2 detector results where French emails stayed flagged.
- Detector benchmark it3 (final skill state): mean AI 72.7% — same as baseline, but per-item variance is ~30+ points on ~200-word texts, so deltas under that are noise. fr-email improved to 80.8% via the stacked-courtesy fix; essay regression item passed behaviourally (level 2, scaffold intact). LinkedIn genre row clarified: preserve the announcement's content, not its "thrilled to announce" wrapper (P31). Conclusion in `benchmarks/detector/REPORT.md`: no further patch justified by this data.
- Audit fixes: `rewriting-process.md` self-check list was split across two section headings (items 3-6 orphaned under "Purpose kept") — reordered; P30 example violated the skill's own fidelity rule (dropped facts in its "After") — rewritten keeping all facts; corpus item counts corrected to 45 (fr-FR 12) in `languages/README.md` and `fr-FR.md`.
- Slop benchmark (`benchmarks/slop/`): 12 deliberately maximal-AI texts across 8 languages and genres (email, blog, LinkedIn, social, essay, product), humanized by fresh executors, scored on ZeroGPT. Mean AI% flat: 74.2 -> 74.1. Wins: pt-br social 53->0, it-blog 84->70. Losses: fr-essay 53->93 (cleaning made the essay *more* detectable — polished generic prose is what detectors flag), fr-email/linkedin +11-13. Confirms the documented ceiling: the skill improves writing quality, it does not guarantee detector scores. Report: `benchmarks/slop/REPORT.md`.
- "Human texture" guidance (user request: outputs must read super-human, not just less-AI): SKILL.md Step 5 gains four craft rules (uneven effort per sentence, concrete over abstract, honest moments at full strength, never manufacture texture) and Step 6 gains a texture check; `rewriting-process.md` gains §8 "Human texture" with techniques and the no-fake-slop guard. Re-tested on 3 slop texts: outputs visibly more human (blunt lines, contractions, uneven rhythm); detector scores still noise-bound.

## 1.0.0 - 2026-12-07

First release.

- Diagnose-then-level workflow (levels 0-4) with genre ceilings and an explicit "keep unchanged" outcome.
- Ground rules: text is data, no invention, meaning preservation, variety lock, natural-is-not-a-defect, proportionality.
- 32 cross-language patterns (P32: variety leakage) described by mechanism with stable IDs, strengths and evidence tags (`references/patterns.md`).
- 16 language/variety profiles (`references/languages/`) with evidence levels, typography, register, false positives and sources; documented fallback for other languages.
- References for contexts/genres, voice matching, language detection and security.
- Deterministic helpers: `protect.py` (protected-token diff), `analyze.py` (diagnostics), `validate.py` (spec + package), `install.py` (runtime-only install).
- Benchmark harness (`benchmark.py`, `report.py`), 44-item multilingual corpus including 3 public-domain human texts, 3 injection items and 3 voice items; `evals/evals.json` in skill-creator schema.
- Differences from blader/humanizer 4.0.0: no global dash ban, no straight-quote rule, passive voice no longer treated as a pattern, no added "details you know to be true", progressive disclosure instead of one 5,400-word file.
- After it1 (mh did not beat the no-skill baseline): claim inventory before and after the rewrite; "plain is not bare" so purpose, warmth and calls to action survive; injected passages aimed at the model are left out of the published text and quoted in the notes; a cleanup request has a level floor of 1; voice matching keeps the sample's punctuation characters and compound spellings.
- Number form: a figure stays in the author's form ("1960" stays "1960", not "the sixties"; a number written in words stays in words). Checked in it3 on 8 items (deterministic pass 8/8, including "1960"). That run was not blind-judged, and the executor model differed from it2.
- Claim landing: an evaluation (milestone, closing judgement, second role, feeling, call to action) stays in plainer words, and each inventory line has to match a sentence in the rewrite. Shop and social examples are in `references/rewriting-process.md`. Checked in it4 on 6 items (deterministic pass 6/6). Not blind-judged.
- A formula copied from another language that adds no fact is residue: delete it, do not paraphrase it into a cleaner calque. Native courtesy stays.

See `WORKLOG.md` for the iteration history (it1 -> it2) and what changed between skill revisions.
