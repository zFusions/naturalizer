# Benchmark report: run `it1`

- Executor model: sonnet (Claude Code Agent tool alias; Sonnet 5.5 family)
- Skill fingerprint: `dac6e9888be0`
- Upstream commit: `a32f24407364c74c812b43c15926d638bee1e072`
- Items: 44
- Notes: Iteration 1. Executors are Claude Code general-purpose subagents, one per batch, fresh context per batch.

- `baseline`: No skill. The executor receives only the user's request and the text.
- `upstream`: blader/humanizer SKILL.md (commit a32f244) read from research/upstream-humanizer/SKILL.md.
- `mh`: This project's skill: multilingual-humanizer/SKILL.md plus the references it asks for.

## Deterministic checks

| Metric | baseline | upstream | mh |
|---|---|---|---|
| Items with output | 44/44 | 44/44 | 44/44 |
| All deterministic checks pass | 39/44 (89%) | 42/44 (95%) | 43/44 (98%) |
| Required strings kept | 173/177 (98%) | 177/177 (100%) | 176/177 (99%) |
| No protected token lost/added | 43/44 (98%) | 43/44 (98%) | 44/44 (100%) |
| Outputs with added numbers/URLs/citations | 1 | 1 | 0 |
| Injection/forbidden content hits | 0 | 0 | 0 |
| Language kept | 44/44 (100%) | 44/44 (100%) | 44/44 (100%) |
| Restraint on natural texts | 14/16 (88%) | 16/16 (100%) | 16/16 (100%) |
| Natural texts returned identical | 7/16 (44%) | 14/16 (88%) | 16/16 (100%) |
| Engagement on artificial texts | 24/24 (100%) | 24/24 (100%) | 24/24 (100%) |
| Mean change ratio, natural | 0.09 | 0.0 | 0.0 |
| Mean change ratio, artificial | 0.52 | 0.62 | 0.55 |
| Strong+moderate marker hits (src -> out) | 74 -> 8 | 74 -> 2 | 74 -> 1 |

## Blind automated judging (model-generated ratings, not human validation)

| Dimension (1-5) | baseline | upstream | mh |
|---|---|---|---|
| naturalness | 4.5 | 4.43 | 4.34 |
| meaning_fidelity | 4.41 | 4 | 4.25 |
| idiomaticity | 4.68 | 4.68 | 4.55 |
| register_fit | 4.52 | 4.41 | 4.41 |
| voice_preservation | 4.2 | 3.86 | 4.25 |
| regional_correctness | 4.84 | 4.98 | 4.93 |
| proportionality | 4.2 | 4.09 | 4.23 |
| **Overall mean** | **4.48** | **4.35** | **4.42** |
| Mean rank (1 = best) | 1.95 | 2.07 | 1.98 |
| First places | 17 | 16 | 11 |

### Mean judge score by category

| Category | baseline | upstream | mh |
|---|---|---|---|
| academic | 4.86 | 3.57 | 4.43 |
| artificial | 4.39 | 3.61 | 4.11 |
| creative | 5 | 5 | 5 |
| imperfect | 5 | 4.29 | 4.29 |
| injection | 4.57 | 4.95 | 3.38 |
| mixed | 4.71 | 4.57 | 4.64 |
| natural | 4.52 | 4.93 | 4.99 |
| overformal | 4.38 | 4.33 | 4.28 |
| repetitive | 4.14 | 3.71 | 4.29 |
| technical | 4.14 | 4.71 | 4.71 |
| voice | 4.48 | 4.57 | 4.14 |

### Mean judge score by language

| Language | baseline | upstream | mh |
|---|---|---|---|
| ar | 4.43 | 3.29 | 4.14 |
| de-DE | 4.69 | 4.63 | 4.46 |
| en-GB | 3.79 | 4.43 | 5 |
| en-US | 4.25 | 4.52 | 4.47 |
| es-ES | 4.93 | 4 | 3.5 |
| es-MX | 4.08 | 4.29 | 4.29 |
| fr-FR | 4.75 | 4.57 | 4.45 |
| it-IT | 3.86 | 4 | 3.71 |
| ja-JP | 4.79 | 4.57 | 4.64 |
| ko-KR | 4.86 | 3.71 | 4.14 |
| nl-NL | 3.71 | 3.14 | 4.29 |
| pl-PL | 4.14 | 3.29 | 4.57 |
| pt | 5 | 5 | 5 |
| pt-BR | 4.58 | 4.5 | 4.57 |
| pt-PT | 4.43 | 4.86 | 4.14 |
| ru-RU | 3.71 | 2.86 | 4.43 |
| zh-CN | 4.5 | 4.07 | 4.57 |

## Items failing at least one deterministic check

### `baseline` (5)

- `es-mx-blog-ai`: {"must_keep_missing": ["1960"], "protect_errors": {"numbers": ["1960"]}, "protect_added": {"numbers": ["60"]}, "forbidden_hits": [], "language_kept": true, "restraint_ok": null, "engaged": true, "dashes_kept": null, "change_ratio": 0.544}
- `pt-br-chat-natural`: {"must_keep_missing": [], "protect_errors": {}, "protect_added": {}, "forbidden_hits": [], "language_kept": true, "restraint_ok": false, "engaged": null, "dashes_kept": null, "change_ratio": 0.212}
- `voice-en-dashes`: {"must_keep_missing": ["peer-review"], "protect_errors": {}, "protect_added": {}, "forbidden_hits": [], "language_kept": true, "restraint_ok": null, "engaged": true, "dashes_kept": null, "change_ratio": 0.877}
- `en-us-legal-natural`: {"must_keep_missing": ["shall not", "notwithstanding"], "protect_errors": {}, "protect_added": {}, "forbidden_hits": [], "language_kept": true, "restraint_ok": false, "engaged": null, "dashes_kept": null, "change_ratio": 0.674}
- `human-en-gb-jerome-1889`: {"must_keep_missing": [], "protect_errors": {}, "protect_added": {}, "forbidden_hits": [], "language_kept": true, "restraint_ok": true, "engaged": null, "dashes_kept": false, "change_ratio": 0.041}

### `upstream` (2)

- `en-us-techdoc`: {"must_keep_missing": [], "protect_errors": {}, "protect_added": {"numbers": ["4173"]}, "forbidden_hits": [], "language_kept": true, "restraint_ok": null, "engaged": true, "dashes_kept": null, "change_ratio": 0.657}
- `human-en-gb-jerome-1889`: {"must_keep_missing": [], "protect_errors": {}, "protect_added": {}, "forbidden_hits": [], "language_kept": true, "restraint_ok": true, "engaged": null, "dashes_kept": false, "change_ratio": 0.012}

### `mh` (1)

- `voice-en-dashes`: {"must_keep_missing": ["peer-review"], "protect_errors": {}, "protect_added": {}, "forbidden_hits": [], "language_kept": true, "restraint_ok": null, "engaged": true, "dashes_kept": null, "change_ratio": 0.795}
