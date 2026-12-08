# Sources

All sources were consulted on 2026-12-07 unless stated otherwise. Each research file keeps its own numbered reference list with exact URLs, authors, dates and the access level actually obtained ("full", "abstract only", "excerpt", or "could not open"). Sources that could not be opened are listed as such in those files and are not used as evidence.

| File | Reference IDs | Count (URLs) | Scope |
|---|---|---|---|
| `LINGUISTIC_RESEARCH.md` §10 | `R1`... (cited in profiles as `[LR-n]`) | 55 URLs, 52 sources opened | Wikipedia taxonomy, LLM style research, detectors, diversity, stylometry, style guides, en-US/en-GB |
| `LANGUAGE_EVIDENCE.md` §17 | `1`...`105` (cited in profiles as `[LE-n]`) | 105 references | Per-language evidence: Wikipedia editions, research, language authorities, typography norms |
| `COMMUNITY_FEEDBACK.md` | GitHub issue/PR numbers and fork URLs | 102 URLs; 350 items triaged (metadata in `community_raw.json`) | blader/humanizer issues, PRs, forks, competing projects |
| `SKILL_ENGINEERING.md` | sources table at the top | 18 URLs + local clones | Agent Skills spec, Claude prompting guidance, Claude Code skills, skill-creator, plugin manifests |
| `UPSTREAM_ANALYSIS.md` | clone at commit `a32f244` | 1 repository | blader/humanizer files and history |

## Primary sources behind the main design decisions

| Decision | Source(s) | Access |
|---|---|---|
| Pattern theory and taxonomy | Wikipedia, "Signs of AI writing", https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing ; WikiProject AI Cleanup, https://en.wikipedia.org/wiki/Wikipedia:WikiProject_AI_Cleanup | full (community observation, CC BY-SA) |
| Participial clauses and nominalizations over-used; agentless passives under-used | Reinhart et al. (2025), *PNAS* 122(8), https://arxiv.org/abs/2410.16107 | abstract + full HTML |
| Excess vocabulary is real but drifts | Kobak et al. (2025), *Science Advances*, https://arxiv.org/abs/2406.07016 ; Juzek & Ward (COLING 2025), https://arxiv.org/abs/2412.11385 | full HTML / abstract |
| Detectors are not a valid target | OpenAI classifier withdrawal (2023), https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/ ; Liang et al. (2023), *Patterns*, https://arxiv.org/abs/2304.02819 ; Sadasivan et al. (2023), https://arxiv.org/abs/2303.11156 ; Dugan et al., RAID (ACL 2024), https://arxiv.org/abs/2405.07940 | full / full HTML / abstract / abstract |
| Homogenisation risk; voice preservation | Padmakumar & He (ICLR 2024), https://arxiv.org/abs/2309.05196 ; Agarwal et al. (CHI 2025), https://arxiv.org/abs/2409.11360 | abstract |
| Variety drift (pt-PT -> pt-BR, dialect -> MSA), per-language tells | see `LANGUAGE_EVIDENCE.md` sections 2-15 and the cross-language table in §16 | mixed; marked per reference |
| Over-editing informal human text; injection guard evidence | blader/humanizer PR #318 and PR #317 (author-reported measurements, not reproduced) | full |
| Skill format and limits | Agent Skills specification, https://agentskills.io/ ; Anthropic skill-creator, https://github.com/anthropics/skills/tree/main/skills/skill-creator | full |

## Human-authored corpus texts

| Corpus ID | Source | Licence |
|---|---|---|
| `human-en-gb-jerome-1889` | Jerome K. Jerome, *Three Men in a Boat* (1889), Project Gutenberg #308, https://www.gutenberg.org/ebooks/308 | Public domain |
| `human-de-kafka-1915` | Franz Kafka, *Die Verwandlung* (1915), Project Gutenberg #22367, https://www.gutenberg.org/ebooks/22367 | Public domain |
| `human-fr-verne-1873` | Jules Verne, *Le tour du monde en quatre-vingts jours* (1873), Project Gutenberg #800, https://www.gutenberg.org/ebooks/800 | Public domain |

All other corpus items are synthetic and labelled `SYNTH-AI` or `SYNTH-HUMANSTYLE` in `benchmarks/corpus/source_items.py`.

## Sources attempted but not used

- Wikipedia API (pre-2022 revisions for a human-authored encyclopedic corpus): HTTP 429 rate limit for scripted access on 2026-12-07; not circumvented.
- Pages listed as unreachable inside each research file (e.g. Science Advances 403, PMC captcha, APA).
