# Worklog - Multilingual Humanizer

Chronological log. Newest entries at the bottom. Each entry: date, phase, what was done, decisions, failures, next actions.

## 2026-12-07 - Phase 0: environment discovery

- Workspace `D:\11- Ai thing\SKILL\humanizer` was empty. Not a git repository.
- OS: Windows 11 (MINGW64 Git Bash + PowerShell 7). Git 2.56.0, Python 3.14.3, Node 26.13.1, gh 2.105.0 (authenticated, read-only use only), Claude Code CLI 2.1.323.
- Active model in this session: Claude Opus 5.5 (`claude-opus-5-5`).
- `claude -p` headless runs are NOT available: the CLI returns `401 Not logged in` (the desktop app holds its own auth). Consequence: benchmark rewrites are executed through Claude Code subagents (Agent tool), not through `claude -p`. Documented as a limitation in BENCHMARK_REPORT.md.
- Skills available locally: `skill-creator` (Anthropic), `anti-slop`, `copy-editing`, `edit-article`, `write-a-skill`, `skill-review`, `skill-development`, etc. Official `anthropics/skills` cloned to `research/anthropic-skills` (depth 1) to read the skill-creator scripts and schemas.
- Upstream `blader/humanizer` cloned (full history, 130 commits, HEAD `a32f244`, 2026-11-19) to `research/upstream-humanizer`. Not modified.
- Project directory created: `multilingual-humanizer/` (skill root = this folder).

## 2026-12-07 - Phase 1: research launched

- Four independent research subagents launched in parallel, each writing one file only:
  - Community (issues, PRs, forks, competitors) -> `docs/COMMUNITY_FEEDBACK.md`
  - General / English linguistics -> `docs/LINGUISTIC_RESEARCH.md`
  - Per-language evidence -> `docs/LANGUAGE_EVIDENCE.md`
  - Agent Skills / prompting engineering -> `docs/SKILL_ENGINEERING.md`
- Upstream code analysis done directly (single shared context needed) -> `docs/UPSTREAM_ANALYSIS.md`.

## 2026-12-07 - Phase 2: implementation

- Research files delivered by subagents: SKILL_ENGINEERING.md (616 lines), LINGUISTIC_RESEARCH.md (631, 52 sources), COMMUNITY_FEEDBACK.md (326, ~80 items in depth, 11 forks/competitors), LANGUAGE_EVIDENCE.md (814, 105 references).
- Decisions taken from research: no global dash ban; passive voice is NOT a pattern (Reinhart et al. PNAS 2025: models under-use agentless passives); participial tails and nominalizations upgraded; variety lock (models drift pt-PT->pt-BR, dialect->MSA); no invention (reverses upstream 4.0.0); word markers are density hints.
- Written: SKILL.md (152 lines), references/{patterns,principles,rewriting-process,contexts,voice-matching,language-detection,security}.md, languages/README.md (index + fallback), scripts/{protect,analyze,validate,install,benchmark,report}.py, scripts/data/markers.json, tests/test_scripts.py, docs/ARCHITECTURE.md, README, LICENSE, AGENTS.
- Official validator `skill-creator/scripts/quick_validate.py`: "Skill is valid!" (needs `-X utf8` on Windows).
- Language profiles delegated to two subagents (groups A/B) with the validator's required structure.
- Wikipedia API returned HTTP 429 to scripted access (rate limit). A diagnostic request was refused by the auto-mode classifier; not circumvented. Human-authored corpus items are therefore missing in V1 (documented limitation); natural-text controls are synthetic human-style texts, labelled as such.

## 2026-12-07 - Phase 3: benchmark iteration 1 (baseline + upstream)

- Corpus: 41 items, 16 varieties + 1 ambiguous, categories: artificial 14, natural 10, injection 3, voice 3, mixed 2, overformal 3, technical 2, academic 1, repetitive 1, creative 1, imperfect 1.
- Executors: 6 Claude Code subagents (model alias `sonnet`), 3 batches x 14 items per condition.
- Metric bug found and fixed: removing an injected instruction counted as "lost tokens". Now losses are measured against the source minus the injected span; additions against the full source.
- Deterministic pass: baseline 37/41, upstream 40/41 (before the mh condition).

## 2026-12-07 - Phase 3 (cont.): profiles, install test, mh runs

- 16 language profiles delivered (two subagents), all `Status: partial` pending benchmark. Marker proposals merged: B 45 added / 5 replaced; A 28 added / 11 replaced (markers.json: 180 entries).
- New pattern P32 "Variety leakage" (best-documented non-English tell had no ID).
- Validation: scripts/validate.py 7/7 PASS; skill-creator quick_validate "Skill is valid!"; 18/18 unit tests OK.
- Install test: `scripts/install.py --target <scratch>/skills` -> 30 files, 312 KB; installed copy validates (5/5) and passes quick_validate; second install without --force refuses (exit 1) as designed. Not installed into the user's personal ~/.claude/skills (no change to the user's environment without request).
- Bug fixed: skill fingerprint was sha256("") because the filter excluded any path under benchmarks/; now relative path parts are used. it1 snapshot fingerprint: dac6e9888be0.
- 3 public-domain human texts added (Jerome 1889, Kafka 1915, Verne 1873). Observation: baseline and upstream both removed Jerome's em dashes (dash_kept check added, applied to all conditions).
- mh executors for it1 hit the account's 5-hour usage limit (HTTP 429, reset 18:10 Paris) before writing any output; resumed at 19:48 after the user said "Réessayez".

## 2026-12-07 - Phase 4: it1 results and iteration 2

- it1 deterministic (44 items x 3 conditions): pass baseline 39/44, upstream 42/44, mh 43/44. mh returned 16/16 natural texts unchanged (baseline 7/16, upstream 14/16), 0 added numbers, 0 injection hits. Only mh failure: voice-en-dashes (wrote a spaced hyphen instead of the author's em dash and "peer review" for "peer-review"; its own notes say it avoided the em dash on purpose).
- it1 blind judging: 4 judge subagents (default model), 11 items per packet, A/B/C order from seed 20261207. Overall mean (1-5, automated): baseline 4.48, mh 4.42, upstream 4.35. Mean rank: baseline 1.95, mh 1.98, upstream 2.07. **mh did not beat the no-skill baseline.** mh is best on natural texts (4.99 vs 4.52 baseline) and ties upstream on technical; it loses on artificial (4.11 vs 4.39), injection (3.38 vs 4.57) and voice (4.14 vs 4.48).
- Bug fixed in report.py: the per-category and per-language rows indexed the condition dict twice (TypeError).
- Causes found in judge comments (mh): (1) over-trimming: points deleted with the inflation around them (milestone and strategy claims in de-de-report, "antes y después" in es-mx, the "not just X" half in zh/ja/pt-br, closing points in fr-academic and ru); (2) purpose flattened: shop page lost its warmth, LinkedIn post lost "ravi", customer email lost the offer to help; (3) injected passages kept verbatim in the published text (judges preferred removal without obeying); (4) "clean this up a bit" answered with level 0; (5) voice: em dash replaced, hedge "we aim to" hardened, en-GB "afterwards" in en-US text, ambiguous German "schreibt Frau Krüger".
- Changes for it2 (general rules, no item-specific text): claim inventory in Step 3 and Step 6; "plain is not bare" purpose rule in Step 5; staged-contrast fix keeps X when X is a claim (P01, rewriting-process); inflation fix keeps the author's points in plainer words; courtesy moves in emails are not residue (P27); explicit cleanup request = level floor 1; injected passages addressed to an AI are left out of the final text and quoted verbatim in the notes (kept in place in text-only mode) (SKILL ground rule 1, security.md rule 2); voice matching keeps the sample's exact punctuation characters and compound spellings; Step 6 checks modality, new ambiguity and variety of introduced words; marketing row of contexts.md keeps positioning and call to action.
- Validation after changes: validate.py 7/7, unit tests OK, quick_validate "Skill is valid!". SKILL.md 155 lines.
- it2 prepared: mh only, 44 items in 4 batches of 11, snapshot fingerprint 34427e7d3d84. baseline and upstream outputs are reused from it1 (unchanged conditions, same executor model), so the it2 judging compares new mh against the same competitors.

## 2026-12-07 - Phase 5: it2 judging, it3, delivery

- it2 blind judging completed on the existing packets (seed 20261208). Four Grok 4.7 subagents wrote `scores_1.json` through `scores_4.json`. Sonnet was not in this session's model list, so no model alias was passed. Judges did not see `key.json`. `unblind` and `report.py --run it2 --compare it1` wrote `benchmarks/reports/it2.md`.
- Inside it2 only: judge mean baseline 4.44, upstream 4.38, mh 4.6. Mean rank 2.05 / 2.25 / 1.7. First places 13 / 10 / 21. Deterministic pass stays 39/44, 42/44, 43/44. The only mh failure remains `es-mx-blog-ai` ("1960" written as "los años sesenta"). These judge means are not comparable to it1 (different judge model). Cross-run judge deltas in the report are drift plus a new mh rewrite.
- Inside it2, mh is behind on naturalness (4.27 vs 4.52 baseline and 4.66 upstream) and on the voice category (4.15 vs 4.67 baseline). Because the overall mean is ahead of baseline, the conditional extra edits ("if mh stays behind baseline") were not applied.
- Number-form rule was already in SKILL.md after the it2 outputs. it3 rewrote 8 items with Grok 4.7 (fingerprint `32c6500c24bf`, which also includes the new coverage sentences in the language profiles). `check --run it3`: 8/8 pass. `es-mx-blog-ai` keeps "1960" and "un antes y un después". No other item fails a deterministic check. Reading the texts found claim losses the checker does not score: the German milestone, the French closing on complexity, and a shorter Spanish shop sentence. Not blind-judged. The executor model also changed, so this is not a pure before/after of the rule.
- Language profiles: the placeholder coverage line now states the real item counts by variety. All 16 stay `partial`. `validate.py` 7/7.
- Final validation on this tree: `validate.py` 7/7, 18 unit tests OK, skill-creator `quick_validate` "Skill is valid!". Install into `%TEMP%\mh-skill-install\skills`: installed `validate.py` 5/5 (runtime copy has no corpus or evals). A second install without `--force` exits 1. `--force` moved the previous copy to `multilingual-humanizer.bak-20261207-201302`. Not installed into `~/.claude/skills`.

## 2026-12-07 - Phase 5 (cont.): it4 claim landing

- it3 reading found three evaluations dropped even though deterministic checks passed: the German milestone, the French closing on complexity, the Spanish shop's second role and community line.
- General rule added (not item text): an evaluation is a claim, and every inventory line must land on a sentence. Marketing and social before/after examples added to `references/rewriting-process.md` (original examples, not corpus items). `validate.py` still 7/7. SKILL.md 156 lines.
- it4: those three items plus `es-mx-blog-ai`, `voice-en-dashes`, `pt-br-social-ai`. Executor Grok 4.7, fingerprint `a1b623e4b649`. Deterministic pass 6/6. The three dropped claims are present in the outputs. "1960", the em dash, "peer-review", "we aim to", and the Brazilian "você" / hashtags stay. Not blind-judged, so it2's overall mean (mh 4.6) is unchanged.

## 2026-12-07 - User-reported failure: school essay scored worse after rewrite

- Report: a French school essay about the horse in 1900 came back smoother and more generic, and scored worse on an AI detector.
- Diagnosis: the calibration table row "template structure (generic opener, three parallel sections, echo conclusion) -> 3" matches the genre-required scaffold of a school essay (Tout d'abord / Ensuite / Cependant / Pour conclure + concluding restatement), pushing executors to a level-3 rewrite. The polished, could-be-about-anything output is itself the strongest detector tell. The skill optimizes writing quality, not detector scores; the fix prevents over-rewrite, it does not promise detector evasion.
- Changes: P02 keep-case extended to school/exam essays; "not patterns" gained the genre-scaffold entry; contexts.md essay row protects the scaffold; rewriting-process.md calibration row and adjust-down rule now exclude genre-required structure, plus a worked level-2 school-essay example; SKILL.md Step 4 says a required structure is not a template, Step 5 gained the anti-genericness guard.
- Regression item `fr-fr-essay-school` added to the corpus (45 items). Corpus and evals rebuilt. Deterministic validation run; no benchmark iteration yet (needs executor agents).

## 2026-12-07 - Port of upstream strengths into patterns.md

- User asked to make the skill "like blader/humanizer but better". Comparison: upstream is one 500-line file with a concrete before/after example per pattern; multilingual-humanizer is architecturally stronger (levels 0-4, fidelity contract, no-invention, 16 language profiles, scripts, benchmarks) but patterns.md promised examples it did not contain.
- Added one compact before/after example to each of the 32 patterns, rotating languages (en, fr, es, de, pt-PT). Examples illustrate the mechanism, they are not corpus items.
- "Not patterns" gained the keep-on-purpose voice list from upstream (specific detail, mixed feelings, dated references, first-person choice, genuine aside).
- contexts.md chat row now preserves the author's emotion at full strength.
- Deliberately NOT ported: upstream's "add a specific detail you know to be true" (violates the no-invention ground rule), the global em-dash ban (wrong for French/Russian/Polish/Spanish), the English-only watch lists (markers.json + profiles cover this per language).
- Validation: see below.

## 2026-12-07 - Detector benchmark it1 (ZeroGPT) + calibration patches

- New dev harness `benchmarks/detector/`: 8 isolated AI-generated texts (fr essay/email/blog/linkedin, en blog/email, es blog, de blog), humanized by skill-executor agents, scored on zerogpt.com via Playwright (`score.py`). Report: `benchmarks/detector/REPORT.md`.
- it1 result: mean AI% 72.7 -> 71.9, essentially flat. Level-3 rewrites did not lower scores; levels 1-2 helped; one regression (fr blog 31->39) from over-correction; garbled DE text scored 0% both ways.
- Conclusion recorded in principles.md: detectors respond to genericness, not pattern counts; the skill cannot make generic text specific without invention. Patches: template-structure-only -> level 2; genericness diagnostic in SKILL.md Step 3; anti-polish clause in Step 5; detector-expectation note in principles.md.
- it2 pending: same texts, patched skill.

## 2026-12-07 - Detector benchmark it2

- it2 (patched skill, same 8 texts): mean AI% 72.7 -> 59.6 (it1 was 71.9). fr-blog 0%, fr-linkedin 10.2%, es-blog 81.4%. fr-email regressed vs it1 (formal letter padding kept). en-blog/en-email/essay stay ~100% (genericness ceiling).
- Open leads recorded in benchmarks/detector/REPORT.md: formal French courtesy stacking, EN generic prose, second detector for robustness.

## 2026-10-08 - Consolidation: contexts.md merged into SKILL.md

- User feedback: skill should stay lean like upstream (one SKILL.md + few files), not grow into a giant package.
- `references/contexts.md` deleted; its genre-ceilings table, audience adjustments and format cues moved verbatim (lightly compressed) into SKILL.md as "Genre ceilings" under Step 4. Rationale: the table is consulted at every level decision, so it is workflow material, not on-demand reference.
- Updated: SKILL.md Step 2 table + reference map, `voice-matching.md` priority list, `docs/ARCHITECTURE.md` (file tree, runtime flow, extensibility note).
- fr-FR profile: added stacked-courtesy-formula tell (P11) from the it2 detector lead.
- Validation: validate.py 7/7 PASS, 18 unit tests OK. SKILL.md now 182 lines.

## 2026-10-08 - Full audit + detector it3 + essay regression

- Static audit of all runtime files: no dangling references after the contexts.md merge; install.py propagates the deletion (copies references/ wholesale).
- Fixes found by audit: rewriting-process.md had the Step-6 checklist split across headings (items 3-6 landed under "Purpose kept"); patterns.md P30 example dropped facts in its After (fidelity violation in the skill's own example) — rewritten; languages/README.md + fr-FR.md corpus counts updated 44->45 / 11->12.
- Essay regression (fr-fr-essay-school through a fresh executor): level 2, scaffold fully preserved, only inflated tail changed — matches the item expectations. Still scores 90.5% on ZeroGPT: minimal-edit generic text stays generic (documented ceiling).
- Detector it3: 8 texts + regression re-humanized with the final skill, scored on ZeroGPT. Mean 72.7% (it2 was 59.6%) but per-item variance is huge (fr-blog 0->37, fr-linkedin 10->74 on near-identical edits): deltas <~30 points are noise at this sample size.
- Post-it3 patch: LinkedIn genre row + P31 keep-case clarified (preserve announcement content, not the "thrilled to announce" wrapper). fr-FR stacked-courtesy fix confirmed working (fr-email 87.2->80.8).
- Conclusion: skill behaviour verified end-to-end; remaining detector variance is noise/ceiling, not skill defect. validate.py 7/7, 18 tests, quick_validate OK.

## 2026-10-08 - Rename to naturalizer + slop benchmark (12 texts, 8 languages)

- Renamed multilingual-humanizer -> naturalizer (SKILL.md name, install.py NAME, README, scripts, evals). Local dir renamed by copy+delete (IDE held a lock on rename). Repo cleaned: benchmarks/results/*/skill_snapshot removed, TASKS.md/NEXT_STEPS.md removed.
- benchmarks/slop/: 12 generator agents wrote maximal-AI-slop texts (em-dashes, inflation, triads, staged contrasts, echo closers, emoji bullets, stacked courtesies) across fr/en/es/de/pt-BR/it/ru in email/blog/linkedin/social/essay/product genres. 12 executor agents ran the full skill. ZeroGPT scores: mean flat 74.2 -> 74.1.
- Key finding: fr-essay got WORSE after humanizing (53->93) — the cleaned essay is smoother/more generic and ZeroGPT flags genericness, not patterns. pt-br social improved 53->0, it-blog 84->70. en/es generic blogs and product stayed 100 (ceiling).
- Conclusion: no patch justified. Detector score and writing quality are different objectives; the skill optimizes the second by design. See benchmarks/slop/REPORT.md.
- Validation after rename: validate.py 7/7, 18 tests, quick_validate OK.

## 2026-10-08 - "Human texture" patch + slop it2 (3 texts)

- User feedback: outputs must read super-human, not merely less-AI. Diagnosis: level 2-3 rewrites produced uniformly polished prose — the model default the skill warns about, but nothing told executors how to *add* texture.
- Patch: SKILL.md Step 5 +4 craft rules (uneven effort, concrete over abstract, honest moments at full strength, never manufacture texture), Step 6 +texture check; rewriting-process.md new §8 "Human texture" (techniques + no-fake-slop guard).
- Re-ran 3 slop texts (fr-essay, en-blog, fr-blog) with fresh executors -> benchmarks/slop/humanized2/. Qualitative diff is clear: blunt short lines, contractions, concrete phrasing, uneven rhythm, honest judgements kept. Detector: essay 93->72, fr-blog 38->64, en-blog 100->100 — still noise/ceiling bound.
- Watch item: en-blog executor softened unsourced "Studies show" into "Studies on people who keep routines report..." — slight P15 drift; monitor in future runs.
- validate.py 7/7, 18 tests OK.
