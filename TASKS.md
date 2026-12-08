# Tasks

## Phase 0 - Environment
- [x] Inspect workspace, OS, tools, Claude Code version
- [x] Check headless `claude -p` (blocked: 401 not logged in; use subagents instead)
- [x] Clone upstream and anthropics/skills into `research/`

## Phase 1 - Research
- [x] Upstream code + history analysis (docs/UPSTREAM_ANALYSIS.md)
- [x] Community issues/PRs/forks (docs/COMMUNITY_FEEDBACK.md) - subagent
- [x] General linguistics (docs/LINGUISTIC_RESEARCH.md) - subagent
- [x] Per-language evidence (docs/LANGUAGE_EVIDENCE.md) - subagent
- [x] Skill engineering (docs/SKILL_ENGINEERING.md) - subagent
- [x] Consolidate into docs/RESEARCH.md and docs/SOURCES.md

## Phase 2 - Architecture & implementation
- [x] docs/ARCHITECTURE.md
- [x] SKILL.md (< 500 lines)
- [x] references/: principles, rewriting-process, voice-matching, language-detection, contexts, security, patterns
- [x] references/languages/*.md with evidence level (16 profiles, all `partial` until benchmark evidence)
- [x] scripts/validate.py (spec validation + package checks)
- [x] scripts/protect.py (deterministic invariant checker)
- [x] scripts/benchmark.py, scripts/report.py
- [x] README, LICENSE, CHANGELOG, AGENTS.md

## Phase 3 - Evaluation
- [x] Corpus (multilingual, multi-context, natural human texts with provenance, injection, voice samples)
- [x] evals/evals.json
- [x] Baseline runs: no skill, upstream skill (44 items)
- [x] New-skill (mh) runs it1
- [x] Deterministic checks + blind automated rubric grading (it1)
- [x] Iteration 1 analysis -> fixes (see WORKLOG Phase 4)
- [x] Iteration 2 run (mh) + blind judging against the same baseline/upstream outputs
- [x] Regression report it2 vs it1
- [x] it3 number-form check (8 items, deterministic only, Grok 4.7 executor)
- [x] it4 claim-landing check (6 items, deterministic only, Grok 4.7 executor)

## Phase 4 - Delivery
- [x] Install test into a scratch skills dir (it1 version); repeated on the final tree (temp dir, not ~/.claude/skills)
- [x] docs/BENCHMARK_REPORT.md (method, it1, it2, it3, limitations)
- [x] Final report delivered in the session
