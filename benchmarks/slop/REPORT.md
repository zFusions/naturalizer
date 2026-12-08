# Slop benchmark — heavy-AI texts, 12 genres/languages

Date: 2026-10-08. Skill: `naturalizer` (post-rename, post-audit state).

## Protocol

- **Generators**: 12 isolated subagents, each told to write ONE text in a given
  language/genre *maximizing* classic AI tells (em-dashes, inflated vocabulary,
  rule-of-three, staged contrasts, "in conclusion" echo, emoji bullets,
  stacked courtesy formulas). No access to the skill or project files.
- **Executors**: 12 fresh subagents running the full skill workflow
  (SKILL.md + patterns.md + rewriting-process.md + language profile).
- **Detector**: ZeroGPT via `benchmarks/detector/score.py` (Playwright),
  one run per text. Scores in `scores/originals.json` and `scores/humanized.json`.

## Texts

| id | lang | genre |
|---|---|---|
| 01 | fr-FR | client email (late delivery) |
| 02 | fr-FR | blog (meditation at work) |
| 03 | fr-FR | LinkedIn post (AI dashboard launch) |
| 04 | en-US | blog (morning routines) |
| 05 | en-US | internal email (meeting moved) |
| 06 | es-ES | blog (e-commerce LatAm) |
| 07 | de-DE | blog (reading in digital age) |
| 08 | pt-BR | social post (fintech PIX refunds) |
| 09 | it-IT | blog (AI and work) |
| 10 | ru-RU | blog (remote work) |
| 11 | fr-FR | school essay (sport at school) |
| 12 | en-US | product page (KeyForge 75 keyboard) |

## Results (AI% as scored by ZeroGPT)

| id | original | humanized | delta |
|---|---|---|---|
| 01-fr-email | 86.3 | 97.4 | +11.1 |
| 02-fr-blog | 40.4 | 38.5 | -1.9 |
| 03-fr-linkedin | 84.2 | 96.9 | +12.7 |
| 04-en-blog | 100.0 | 100.0 | 0 |
| 05-en-email | 100.0 | 100.0 | 0 |
| 06-es-blog | 100.0 | 100.0 | 0 |
| 07-de-blog | 0.0 | 0.0 | 0 |
| 08-pt-br-social | 53.3 | 0.0 | **-53.3** |
| 09-it-blog | 83.8 | 70.2 | **-13.6** |
| 10-ru-blog | 88.6 | 92.9 | +4.3 |
| 11-fr-essay | 53.4 | 93.1 | **+39.7** |
| 12-en-product | 100.0 | 100.0 | 0 |

**Mean: original 74.2% → humanized 74.1%. Flat.**

## What the executors did (all verified in their reports)

- Levels chosen: 3 for slop-heavy blogs/posts/products, 2 for emails and the
  school essay — consistent with the genre ceilings.
- Essay scaffold preserved verbatim in 11-fr-essay; only inflated vocabulary
  and the pseudo-profound tail rewritten. Fidelity kept everywhere (order
  numbers, prices, specs, names, claims).
- Language-specific fixes fired correctly: stray English "embraces" removed
  from the Russian text, English leakage repaired in the German text, Italian
  typo fixed, pt-BR announcement wrapper cut.

## Honest reading

1. **The skill did its job as a writing tool** — every executor produced a
   level-appropriate, faithful, more natural text. That is what it promises.
2. **ZeroGPT scores did not reliably drop.** Wins: pt-br social (53→0),
   it-blog (84→70). Losses: fr-essay (53→93), fr-email (+11), fr-linkedin
   (+13), ru (+4). The en/es generic blogs and the product page stayed at 100%
   — the documented genericness ceiling.
3. **The fr-essay regression is the important finding**: the *original* slop
   essay (inflated AI vocabulary, pseudo-profound conclusion) scored 53%,
   while the cleaned school essay scored 93%. Making the text *better* made
   it *more detectable*. ZeroGPT responds to statistical texture, not to
   pattern counts — and polished generic school prose is squarely
   in-distribution for LLM output. The original's heavier slop apparently
   confused the detector.
4. **Detector variance remains large** (established in detector/REPORT.md):
   single runs on ~200-word texts cannot resolve deltas under ~30 points.
   The pt-br and fr-essay moves exceed that; the ±10 moves do not.
5. **No further skill patch is justified by this data.** The failure mode is
   not a missing pattern — it is that detector scores and writing quality
   are different objectives, and the skill explicitly optimizes the second.
   "Making text pass ZeroGPT" is not achievable without inventing specifics
   (banned) or degrading the text (banned).

## Iteration 2 — "human texture" guidance (3 texts re-run)

After adding texture rules to SKILL.md Step 5/Step 6 and a new
`rewriting-process.md` §8 (uneven effort, concrete over abstract, honest
moments, no manufactured texture), three executors re-ran the most telling
cases. Outputs in `humanized2/`, scores in `scores/humanized2.json`.

| id | original | humanized (v1) | humanized2 (texture) |
|---|---|---|---|
| 02-fr-blog | 40.4 | 38.5 | 63.6 |
| 04-en-blog | 100.0 | 100.0 | 100.0 |
| 11-fr-essay | 53.4 | 93.1 | 71.8 |

Detector deltas remain inside the established noise band (±30 pts); the
fr-essay move (93→72) is directionally good but still above its 53.4
original. **The qualitative difference is the point**: the texture versions
read visibly more human — uneven sentence effort, blunt short lines
("None of it is complicated, and that's roughly the point"), contractions,
concrete phrasing ("settles your head before the inbox does"), honest
judgements kept at full strength. One borderline case noted: 04-en-blog
softened the unsourced "Studies show" into "Studies on people who keep
morning routines report...", a slight P15 drift worth watching.

## Reproduce

```bash
# regenerate texts: 12 isolated generator agents (prompts in git history / WORKLOG)
# regenerate humanized: 12 executor agents pointed at SKILL.md
python -X utf8 benchmarks/detector/score.py benchmarks/slop/texts benchmarks/slop/scores/originals.json
python -X utf8 benchmarks/detector/score.py benchmarks/slop/humanized benchmarks/slop/scores/humanized.json
```
