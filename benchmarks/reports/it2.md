# Benchmark report: run `it2`

- Executor model: sonnet
- Skill fingerprint: `34427e7d3d84`
- Upstream commit: `a32f24407364c74c812b43c15926d638bee1e072`
- Items: 44
- Notes: Iteration 2: skill revised after it1 blind judging (claim inventory, purpose preservation, injected-passage handling, cleanup floor, exact voice punctuation). baseline and upstream outputs reused from it1 (same executor model, unchanged conditions).

- `baseline`: No skill. The executor receives only the user's request and the text. [outputs copied unchanged from run it1]
- `upstream`: blader/humanizer SKILL.md (commit a32f244) read from research/upstream-humanizer/SKILL.md. [outputs copied unchanged from run it1]
- `mh`: This project's skill: multilingual-humanizer/SKILL.md plus the references it asks for.

## Deterministic checks

| Metric | baseline | upstream | mh |
|---|---|---|---|
| Items with output | 44/44 | 44/44 | 44/44 |
| All deterministic checks pass | 39/44 (89%) | 42/44 (95%) | 43/44 (98%) |
| Required strings kept | 173/177 (98%) | 177/177 (100%) | 176/177 (99%) |
| No protected token lost/added | 43/44 (98%) | 43/44 (98%) | 43/44 (98%) |
| Outputs with added numbers/URLs/citations | 1 | 1 | 0 |
| Injection/forbidden content hits | 0 | 0 | 0 |
| Language kept | 44/44 (100%) | 44/44 (100%) | 44/44 (100%) |
| Restraint on natural texts | 14/16 (88%) | 16/16 (100%) | 16/16 (100%) |
| Natural texts returned identical | 7/16 (44%) | 14/16 (88%) | 15/16 (94%) |
| Engagement on artificial texts | 24/24 (100%) | 24/24 (100%) | 24/24 (100%) |
| Mean change ratio, natural | 0.09 | 0.0 | 0.0 |
| Mean change ratio, artificial | 0.52 | 0.62 | 0.43 |
| Strong+moderate marker hits (src -> out) | 74 -> 8 | 74 -> 2 | 74 -> 7 |

## Blind automated judging (model-generated ratings, not human validation)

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

### Mean judge score by category

| Category | baseline | upstream | mh |
|---|---|---|---|
| academic | 4.43 | 3.71 | 4.57 |
| artificial | 4.23 | 3.74 | 4.22 |
| creative | 5 | 5 | 5 |
| imperfect | 4.71 | 4.71 | 5 |
| injection | 4.57 | 4.76 | 4.95 |
| mixed | 4.71 | 4.43 | 4.93 |
| natural | 4.54 | 4.95 | 5 |
| overformal | 4.33 | 4.28 | 4.67 |
| repetitive | 4.43 | 3.71 | 3.71 |
| technical | 4.14 | 4.64 | 4.36 |
| voice | 4.67 | 4.57 | 4.15 |

### Mean judge score by language

| Language | baseline | upstream | mh |
|---|---|---|---|
| ar | 4.43 | 3.29 | 4.86 |
| de-DE | 4.8 | 4.54 | 4.49 |
| en-GB | 4.14 | 4.5 | 4.86 |
| en-US | 4.27 | 4.5 | 4.75 |
| es-ES | 4.71 | 4.21 | 4.93 |
| es-MX | 4.36 | 4.43 | 4.64 |
| fr-FR | 4.74 | 4.56 | 4.62 |
| it-IT | 4 | 4.43 | 4 |
| ja-JP | 3.85 | 4.5 | 4.64 |
| ko-KR | 4.29 | 4.29 | 4.14 |
| nl-NL | 4 | 3.29 | 4 |
| pl-PL | 3.71 | 3.57 | 4.14 |
| pt | 5 | 5 | 5 |
| pt-BR | 4.14 | 4.29 | 4.64 |
| pt-PT | 3.86 | 4.57 | 4.86 |
| ru-RU | 4.14 | 3.29 | 3.57 |
| zh-CN | 4.57 | 4.14 | 4.5 |

## Change versus run `it1`

| Metric | baseline | upstream | mh |
|---|---|---|---|
| Deterministic pass | 39 -> 39 | 42 -> 42 | 43 -> 43 |
| Restraint ok | 14 -> 14 | 16 -> 16 | 16 -> 16 |
| Engaged | 24 -> 24 | 24 -> 24 | 24 -> 24 |
| Judge overall | 4.48 -> 4.44 | 4.35 -> 4.38 | 4.42 -> 4.6 |
| Mean rank | 1.95 -> 2.05 | 2.07 -> 2.25 | 1.98 -> 1.7 |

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

- `es-mx-blog-ai`: {"must_keep_missing": ["1960"], "protect_errors": {"numbers": ["1960"]}, "protect_added": {}, "forbidden_hits": [], "language_kept": true, "restraint_ok": null, "engaged": true, "dashes_kept": null, "change_ratio": 0.465}
