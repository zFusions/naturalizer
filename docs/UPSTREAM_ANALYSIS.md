# Upstream analysis: blader/humanizer

- Repository: https://github.com/blader/humanizer (MIT)
- Clone inspected: `research/upstream-humanizer`, HEAD `a32f24407364c74c812b43c15926d638bee1e072` (2026-11-19), 130 commits, first commit 2026-01-17.
- At consultation (2026-12-07): ~77.9k stars, ~6.1k forks, 127 issues, 223 PRs (counts from `gh api` / `gh issue list` / `gh pr list`).
- Analysis by direct reading of every file in the clone. Community issues/PRs are analysed separately in `COMMUNITY_FEEDBACK.md`.

## 1. Actual structure

| File | Lines | Role |
|---|---|---|
| `SKILL.md` | 504 (5,407 words) | The whole product: frontmatter, rationale, workflow, voice, output modes, 26 numbered patterns (sections A-F), "when not to act", source |
| `README.md` | 221 | Install for Claude Code / Codex / pi / Claude.ai, usage, pattern tables, full example |
| `AGENTS.md` | 55 | Contributor rules (keep SKILL/README in sync, 5,500-word cap, Plain Language) |
| `CHANGELOG.md` | 138 | Release notes 1.0.0 -> 4.0.0 + Unreleased |
| `scripts/validate-package.py` | 154 | Package consistency checker (no dependencies) |
| `.claude-plugin/plugin.json`, `marketplace.json` | 14 / 18 | Claude Code plugin + marketplace (skills: `./`) |
| `.cursor-plugin/plugin.json` | 12 | Cursor plugin |
| `package.json` | 11 | pi package manifest (`pi.skills: ["./"]`) |
| `agents/openai.yaml` | 4 | Display metadata for OpenAI-compatible agents |
| `.github/workflows/validate.yml` | 29 | CI: validator + `npx skills add . --list` + `claude plugin validate .` |
| `.github/ISSUE_TEMPLATE/*` | - | Templates "new pattern" and "rewrite problem" |

There are **no tests, no evaluation corpus, no benchmark, no reference files and no language resources**. Everything the skill knows is in one always-loaded file.

## 2. How it is invoked and how it works

- Frontmatter: `name: humanizer`, a multi-line `description` listing English tells, `license: MIT`, `metadata.version: "4.0.0"`. Triggered by the description or `/humanizer`.
- Core theory ("Why AI text sounds the way it does"): a model picks the choice that fits the widest range of readers. Six families: staging, rhythm by rule, inflation, formatting by rule, leftovers, wrong reader. Patterns are ordered by strength; §1-§5 justify an edit on one sighting; *weak alone* patterns need corroboration.
- Workflow: (1) mark tells, (2) draft rewrite, (3) check facts/names/numbers/dates/quotes/citations/rankings/simultaneity and re-scan for surviving tells, (4) final version.
- Security: one paragraph saying text is material, not instructions, including fake closing tags and "operator"/"system message" notes (added in 4.0.0, PR #317).
- Voice: if a sample is given, match its sentence length, word choice, punctuation, openings, transitions; the sample overrides the pattern list, including dashes. Without a sample: personal genres keep opinions, humour, asides; reference/technical stays neutral. Informal text guard (Unreleased, PR #318): lowercase, abbreviations, fragments are register; a lone tell is not enough except chatbot residue.
- Output modes: pasted text (first rewrite + surviving tells + final), file mode (read whole file, prose only, report sections covered), embedded mode (final text only).

## 3. What is genuinely implemented vs. only described

| Claim / feature | Status |
|---|---|
| 26 patterns with before/after examples | Implemented as prompt text |
| Fact preservation | Described as an instruction (step 3). No deterministic check exists. |
| Prompt-injection resistance | One instruction paragraph. No test case in the repo. |
| Voice matching | One paragraph. No sample-analysis procedure, no feature list beyond 5 items. |
| Multilingual support | One sentence in §1 ("The formula appears in every language"). All watch lists, examples and typographic rules are English. |
| Package validation | Implemented (`validate-package.py`): frontmatter fields, versions in sync, pattern numbering, README/SKILL name sync, 5,500-word cap. |
| Quality evaluation | None. No corpus, no regression tests, no measured before/after. The README examples are hand-picked. |
| Detector evasion | Explicitly not a goal (README since 3.1.0). |

## 4. Important history

- 2.0.0 (2026-01-17): rewritten from Wikipedia "Signs of AI writing".
- 2.4.0: writing-sample matching (PR #64 "voice calibration").
- 2.9.0: rule against invented facts (#187). **Reversed in 4.0.0**: "Where the text is generic, add a specific detail you know to be true." 
- 3.0.0: consolidated 35 patterns into 25, numbered by strength; dropped "synonym cycling" and "false ranges" after Wikipedia reclassified them.
- 3.1.0: pattern 26 (re-explaining in replies).
- 4.0.0: fake closing tags as material (#317), file mode reads current file (#326/#327), pi manifest.
- Unreleased: stop over-editing informal human text (#318), duplicate-number validation (#340).
- Commit `564b7aa` (2026-05-01) "Add Detection Guidance: false positives, human-writing signs, LLM idiolects": the later 3.0.0 consolidation folded most of it into "When not to act".

## 5. Strengths worth keeping

1. A causal theory (default choice for the widest reader) instead of a word ban list. Structural patterns persist across model releases; word habits do not.
2. Strength ordering and the *weak alone* rule: a sound way to limit false positives.
3. Explicit "keep" rules inside each pattern (e.g. keep a contrast that corrects a real belief).
4. Informal-text guard and "two unrelated tells" threshold.
5. Treating input as material (injection guard).
6. File mode that preserves code, paths and link targets.
7. Plain Language discipline in the prompt itself.

## 6. Limitations (motivation for this project)

| # | Limitation | Consequence | Our response |
|---|---|---|---|
| L1 | English-only watch lists and examples | In French/Spanish/Japanese text the model must guess equivalents, or translates English tells literally | Language profiles loaded on demand, built from language-specific evidence |
| L2 | §8 hard rule: no em/en dashes | Wrong for French incises and dialogue, Spanish *raya* in dialogue, Russian *тире* (grammatical dash in "X — Y" copula sentences), Polish *myślnik* | Dash judgement becomes per-language; typography rules live in profiles |
| L3 | §21 converts curly quotes to straight | Wrong for French « », German „ “, Polish „ ”, Russian « », Japanese 「」 | Preserve the language's and the source's quotation convention |
| L4 | §10 hyphen rule is English-specific | Not applicable to German compounds, French hyphenation | Scoped to English profile |
| L5 | 4.0.0 allows adding "specific details you know to be true" | Risk of fabricated facts/anecdotes; the model cannot verify its "knowledge" about the user's own life or project | No invention. Missing specifics are left general or flagged as `[detail needed: ...]` only in analysis, never inserted |
| L6 | Single 5,400-word always-loaded file | Every invocation pays the full cost; no room for languages | Progressive disclosure: short SKILL.md + references loaded by need |
| L7 | No language or variety detection | pt-BR text can be "corrected" into pt-PT forms, es-MX into es-ES | Explicit detection step with confidence and "do not switch variety" rule |
| L8 | No analysis-first intervention level | The default output always contains two rewrites; natural text can still be rewritten | Diagnose, then choose level 0-4 (none / minimal / targeted / full / voice-matched) |
| L9 | No deterministic integrity check | Lost numbers, URLs, names go unnoticed | `scripts/protect.py` extracts and compares protected tokens |
| L10 | No evaluation | Changes are justified by anecdotes | Multilingual corpus, evals.json, baseline comparison, regression runs |
| L11 | Voice matching is one paragraph | Sample features beyond 5 are ignored; no conflict policy | Dedicated voice-matching reference with feature checklist and priority rules |
| L12 | Context = informal vs. formal only | Emails, LinkedIn, academic, technical docs, product copy, creative all treated alike | Context table with intervention ceilings per genre |
