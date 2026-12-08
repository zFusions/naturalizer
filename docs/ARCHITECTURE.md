# Architecture

## Design goals (from the project brief, in priority order)

1. Natural, idiomatic writing in the text's own language and regional variety.
2. Preservation of meaning and facts; no invention.
3. Preservation of the author's voice.
4. Context-aware, proportional intervention; already-natural text stays unchanged.
5. Consistent quality across genres and languages, with honest coverage claims.
6. Untrusted input stays data; routine use needs no network.

## Components

```
multilingual-humanizer/
├── SKILL.md                      core workflow, ground rules, reference map (always loaded on trigger)
├── references/                   loaded on demand (progressive disclosure)
│   ├── patterns.md               32 cross-language patterns: mechanism, strength, evidence, keep-cases, fix
│   ├── principles.md             theory of "natural", fidelity contract, no-invention rule, evidence levels
│   ├── rewriting-process.md      level calibration, worked examples, output templates, long texts
│   ├── voice-matching.md         voice profile from samples, priority order for conflicts
│   ├── language-detection.md     script/language/variety identification, mixed and short texts
│   ├── security.md               threat table for prompt injection and data handling
│   └── languages/                one profile per variety + README (index, fallback rules)
├── scripts/                      deterministic helpers (stdlib only, offline)
│   ├── protect.py                protected-token diff (lost / added numbers, URLs, code, quotes, citations, names)
│   ├── analyze.py                language guess, sentence-length variation, typography, marker candidates, change ratio
│   ├── validate.py               package + spec + profile + corpus + evals validation
│   ├── install.py                copies runtime files to a skills directory
│   ├── benchmark.py              corpus build, run preparation, deterministic checks, blind judging
│   ├── report.py                 Markdown/JSON reports, iteration deltas
│   └── data/markers.json         per-language regex candidates keyed to pattern IDs
├── evals/evals.json              skill-creator schema, generated from the corpus
├── benchmarks/                   corpus, per-run results, reports
├── tests/                        unit tests for the scripts and package
└── docs/                         research, sources, architecture, benchmark report
```

## Runtime flow

1. **Trigger**: the description covers explicit requests in several languages ("humanize", "rendre plus naturel", "humanizar", ...), and excludes translation and detector evasion.
2. **Identify** (SKILL.md Step 1): language(s), variety with confidence, context, register, voice sample, explicit user constraints.
3. **Load** (Step 2): only the references needed. A typical French email at level 1-2 loads `patterns.md` + `fr-FR.md` (about 3-4k extra tokens), not the whole package. Genre ceilings live in `SKILL.md` itself: they are consulted at every level decision, so they are not progressive-disclosure material.
4. **Diagnose** (Step 3): findings with location, mechanism (pattern ID), strength.
5. **Decide level** (Step 4): 0 keep, 1 minimal, 2 targeted, 3 full, 4 voice-matched; ceilings by genre, floors/ceilings by user request.
6. **Protect, rewrite** (Step 5): protected inventory first; optional `protect.py` check.
7. **Verify** (Step 6): fidelity, variety, register, proportionality, surviving and newly introduced patterns.
8. **Return**: final text + short notes (language, level, main changes, instruction-like content, missing details), or other modes.

## Key decisions and their reasons

| Decision | Alternatives considered | Reason |
|---|---|---|
| Mechanism-based pattern catalogue with stable IDs, language profiles for surface forms | Per-language copies of a full pattern list (several community PRs, see COMMUNITY_FEEDBACK.md) | One theory, no duplication; profiles stay short; upstream renumbering (35 -> 25) broke overlays keyed to numbers |
| Diagnose-then-level workflow with explicit level 0 | Always rewrite twice (upstream default output) | Over-editing natural human text is the most common failure; upstream PR #318 showed restraint matters; the brief requires proportionality |
| No invention, ever | Upstream 4.0.0 allows "specific details you know to be true" | A model cannot verify facts about the author's life; fabricated specifics are the most damaging error and the hardest for users to spot |
| Variety lock | Language-level handling | Research shows models drift to dominant varieties (pt-PT -> pt-BR, dialect -> MSA, es varieties levelled) |
| Typography and punctuation per language; no global dash ban | Upstream §8 removes all em dashes | French, Russian, Spanish and Polish use dashes grammatically; newer models under-use dashes, so bans create a new tell |
| Passive voice not treated as a pattern | Upstream §11 "passive voice" | Reinhart et al. (PNAS 2025): models use agentless passives about half as often as humans; participial clauses and nominalizations are the real excess |
| Deterministic `protect.py` | Instruction-only fact checking | Numbers, URLs, code, quotes and citations can be checked exactly; the model keeps responsibility for meaning |
| Markers as candidates with strengths | Hard word bans, regex auto-replacement | Word tells go stale with model versions and have high false-positive rates; judgement must stay contextual |
| Benchmarks via Claude Code subagents | `claude -p` headless runs | `claude -p` was not authenticated in this environment (401); subagents give real model executions with fresh contexts |
| Fallback lowers the ceiling by one level and states lower confidence | Treat unknown languages like English | No evidence for word-level tells; English advice can damage other languages |

## Extensibility

- New language: add a profile with the required sections, marker candidates, corpus items, then run the benchmark. `validate.py` enforces the structure and the README index.
- New pattern: append `P32+` to `patterns.md`; profiles reference it by ID.
- New genre: add a row to the "Genre ceilings" table in `SKILL.md`.

## Security model

See `references/security.md`. Summary: all material is data; the task is defined only by the user's own message; instruction-like content is kept as text and reported in notes; code is never executed; scripts are offline and stdlib-only; the benchmark contains three injection items in three languages (fake system message, fake closing tags, embedded note asking to invent facts).
