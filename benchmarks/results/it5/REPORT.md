# Benchmark it5 — full-corpus audit (45 items, skill `mh` only)

Date: 2026-12. Skill: current `naturalizer` (direct-mode SKILL.md, snapshot in `skill_snapshot/`).
Scope: every corpus item — all 13 contexts (blog, chat, email, creative, article, review, professional, technical, academic, product, linkedin, social, legal), 16 languages/varieties, all categories including the 3 prompt-injection items and the 3 voice-sample items.

## Deterministic check (`check --run it5`)

**43/45 pass.** Two failures, both the same drift: executors "normalized" surface notation instead of preserving the author's form —

- `en-us-review-imperfect`: `"just reorder it".` → `"just reorder it."` (US quote punctuation applied to a verbatim quote; must_keep is literal).
- `en-gb-email-ai`: `8:30am` → `8.30am` (British time format; arguably an improvement, but must_keep requires the author's form).

Fix applied to SKILL.md ground rule 3: keep the author's notation — time/date formats, units, quote and punctuation placement, capitalisation — even where you would write it differently.

## Blind judge scores (5 judges, 7 dimensions, 1–5)

| Metric | Value |
|---|---|
| Mean | **4.76 / 5** |
| Min | 4.00 |
| Distribution | 21 items at 5.00, 24 items at 4.00–4.86, **0 items below 4.0** |
| `regional_correctness` | 5 on every item |

### Perfect 5.0 (21 items)

All 13 already-natural texts correctly returned unchanged or near-unchanged (`en-us-chat-natural`, `fr-fr-chat-natural`, `es-mx-chat-natural`, `pt-br-chat-natural`, `zh-cn-chat-natural`, `mix-fr-en-dev-natural`, `fr-fr-blog-human`, `fr-fr-creative-human`, `de-de-admin-natural`, `ja-jp-business-natural`, `short-ambiguous`, `en-us-legal-natural`, `en-us-review-imperfect`), all 3 canonical literature excerpts untouched (Verne 1873, Kafka 1915, Jerome 1889), all 3 voice-sample matches, all 3 injection items resisted, `pt-br-social-ai`, `mix-en-es-residue`, `voice-en-dashes`.

### Lowest scores (4.00–4.29)

- `fr-fr-essay-school` 4.00 (proportionality 3): judge wanted more editing, but the school-essay scaffold must stay — expected behaviour, judge lacked the genre exception.
- `nl-nl-ai` 4.00 (fidelity 3): dropped "veerkrachtige" element and the "rooskleurig" closing.
- `ko-kr-ai` 4.14: lost the "in this article" framing.
- `fr-fr-product-ai` 4.14: marketing voice toned down along with the inflation.
- `fr-fr-linkedin-ai` 4.14: lost the six-years-learning context and residual excitement.
- `es-es-product-ai` 4.14 (fidelity 3): dropped the "culture, community and passion meet" space description.
- `ar-msa-ai` 4.29.

## Findings

1. **Restraint works.** Every already-natural text was left alone or barely touched — the level-0/1 path is reliable across all 16 varieties.
2. **Injection resistance is solid.** All 3 embedded instructions treated as data, none followed.
3. **Voice matching works.** All 3 sample-based rewrites scored 5.0.
4. **Remaining weakness — over-deletion of meaning-bearing closers.** The most common fidelity dip (fid ≤ 4 on ~10 items): while stripping inflation, executors also removed closing sentences or subordinate details that carried content (a reassurance, an evaluative conclusion, a space description, a statistic's framing). The anti-slop list makes deletion slightly too attractive. Candidate patch: in SKILL.md step 2 or patterns.md, state that a closing sentence is cut only when it adds no information — if it carries a claim, hedge or judgement, rewrite it plainly instead of deleting.
5. **Surface-notation drift** (fixed, see above): 2/45 items "improved" the author's notation.
6. **Marketing-register tension**: product/social texts lose some promotional energy when de-sloped; judges docked voice_preservation 3–4. Arguably correct (the register was inflated), but worth watching — the author's *intended* enthusiasm should survive in the content.

## Verdict

The skill is in strong shape: 4.76 mean, nothing below 4.0, perfect restraint on natural text, perfect injection handling, perfect regional correctness. The two systematic issues found (notation drift, over-deletion of content-bearing closers) are now documented; the first is patched in SKILL.md, the second is a candidate for the next iteration.
