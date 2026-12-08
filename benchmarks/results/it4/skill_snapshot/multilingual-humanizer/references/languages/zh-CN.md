# Chinese, Simplified (zh-CN)

## Status
Status: **partial**
Evidence: strong (a measured study of 不是X而是Y [LE-66], academic and practitioner measurements [LE-64][LE-67][LE-68], a CASS scholarly essay [LE-63], a language-aware zh.wikipedia list [LE-8], and the national punctuation standard GB/T 15834-2011 [LE-70]). Tells are model- and version-specific. Benchmark coverage: 2 corpus items, both variety zh-CN. Status stays partial: no native-speaker review, and 2 items do not evaluate the variety.

## Variety and detection
- zh-CN: **Simplified characters** and Mainland vocabulary. zh-TW / zh-HK: Traditional characters and their own lexis (软件/軟體, 信息/資訊, 视频/影片, 网络/網路, 服务器/伺服器, 默认/預設) [H for the list beyond the first three].
- **Never convert** Traditional to Simplified, or Taiwan/Hong Kong vocabulary to Mainland vocabulary, unless asked. Written Cantonese (嘅, 咗, 冇) marks Hong Kong usage; keep it.
- 「」 quotation marks point to Traditional/Taiwan or vertical text; Mainland horizontal text uses “ ” ‘ ’ [D][LE-70]. zh.wikipedia's own signs page is written largely in Traditional characters [LE-8]: do not import its spellings into zh-CN.
- Mixed or unclear: keep every existing character and term.

## Typography and orthography
- Full-width punctuation 。，、；：？！ each take one character width and never start a line [D][LE-70]. Half-width `, . : ? !` inside Chinese text is a defect (P20).
- **破折号 is "——"** (two character widths) with many legitimate uses: 注释, 插入语, 总结上文, 话题转换, 声音延长, 副标题, 引文出处 [D][LE-70]. Never delete it by rule.
- 书名号《》for titles; 顿号、for coordinate items in a series [D][LE-70].
- No spaces between Chinese characters. Spacing between Chinese and Latin letters or digits is a house-style choice: keep the source's [H].
- No letter case: title-case and Oxford-comma rules do not apply.

## Register and address
- 您 vs 你: keep the author's choice; mixing toward one reader is P19 [H].
- Native formulas to keep: 您好, 此致 敬礼 in formal letters, 特此通知 in notices, 请知悉 [H]. Official documents (公文) have fixed formulas and summary markers by genre.
- Internet and chat register uses sentence particles (啊, 呢, 吧, 啦), 哈哈, and colloquial lexis; models flatten toward "safe vocabulary" [C][LE-63]. Keep the colloquial register; do not add particles the author did not use.

## Patterns in this language
- **P01** 不是X，而是Y / 不仅仅是X，更是Y: 2.5 to 9.2 times human density across five models; 52.8% of model uses are grammatical but unneeded; preference tuning raises it. Strong when there is no live alternative X in context [D][LE-66].
- **P04 / P02** Fixed transitions 首先、其次、总之、总的来说、值得注意的是; empty closers 由此可见、不难看出、具有重要意义; restating the point at the end. Moderate [C][LE-63]. 综上所述 and 此外 were used 10-20+ times more than humans by GPT-3.5, barely by recent Claude [D][LE-64].
- **P29 / P24** Opening with 「有以下几种情况：」 plus a list (65% of answers of one recent model). Moderate [D][LE-64].
- **P03** Paragraph opening with a comment whose object is unstated (关键在于家长要保持冷静) at 4.4x the human rate; sentences opening with 说白了 at 3.2x. Moderate [C][LE-64].
- **P12 / P13 / P16** Word list: 稳/稳稳地、接住、作为/服务于、见证、至关重要、意义重大、关键时刻、转折点、强调其重要性、反映出更广泛的、做出贡献、奠定基础、标志着、不断变化的格局、不可磨灭、根植于. Moderate in clusters, weak alone [C][LE-8].
- **P10** Over-defensive qualifications 但这并不意味着…、仍须谨慎解读、不应将其理解为…; academic model Chinese has more adverbial modifiers and fewer explicit 是 assertions. Moderate [C][LE-8] / [D][LE-67]. Restore plain assertions only where the source supports them.
- **P07 / P08** 排比 triplets, 否定平行结构; symmetrical headings; every section ending with 短句 + 破折号 or 冒号 + 解释; over-extended metaphor chains. Moderate [C][LE-8][LE-65].
- **P09** 破折号 replacing commas, brackets and colons, giving a promotional or 翻译腔 tone. Density fell from 7-8 to under 1 per 1,000 characters across versions of one model family. Moderate, judged by function [C][LE-8] / [D][LE-64].
- **P18** Bigger words, more paragraphs, more prepositions and particles "with an English preference", repetition and semantic overlap; humans more colloquial and varied. Moderate [D][LE-68].
- **P04** More transitional and topic-follow-up markers, fewer conditional and causal ones. Weak [D][LE-69].
- **P20** Half-width punctuation. Strong in edited prose [D][LE-70].
- **P27** 当然可以！以下是……, 希望对你有帮助. Strong (catalogue pattern) [C].

## False positives
- **设问** (rhetorical questions) are used about 17x more by humans than by models, metaphors 2.4x more; sentence-length uniformity showed no human/model difference once a parsing bug was fixed [D][LE-64]. Do not remove questions or metaphors, and do not randomise sentence length.
- 破折号 is standard punctuation [D][LE-70]; zh.wikipedia itself calls dash-based judgement unreliable [C][LE-8].
- 不是X而是Y is substantive in 45.9% of model uses and 63.6% of human uses [D][LE-66]: delete only the unlicensed ones.
- Summary markers (总之, 综上所述) are normal in exam essays and official documents; 首先/其次 in step-by-step instructions [H].
- Popular "去AI味" rule sets were found to invent cases and figures [C][LE-64]: never add specifics.

## Examples
Illustrative; 2 from the evidence file, 1 and 3 adapted without added facts.
1. Unnatural: 「这不仅仅是一次升级，更是一次全面的革新。值得注意的是，新版本支持自动备份。」
   Natural: 「这次升级的主要变化是新版本支持自动备份。」
2. Unnatural (half-width punctuation): `注意:请在3天内完成,否则订单将被取消.`
   Natural: `注意：请在3天内完成，否则订单将被取消。`
3. Unnatural: 「综上所述，数据安全具有重要意义，由此可见，备份至关重要。」
   Natural: 「所以，备份必须做。」

## Sources
- [LE-8] "Wikipedia:AI生成文的特徵", 中文维基百科. https://zh.wikipedia.org/wiki/Wikipedia:AI%E7%94%9F%E6%88%90%E6%96%87%E7%9A%84%E7%89%B9%E5%BE%B5
- [LE-63] 简圣宇, 「智能写作的"AI味"问题」, 中国社会科学网 / 中国社会科学院语言研究所, 2026. http://ling.cass.cn/news/xuejie/202607/t20260703_6057568.html
- [LE-64] 唐文稳, 「我测了一遍中文"去 AI 味"的规则，一半是错的」, 少数派. https://pwa.sspai.com/post/115346
- [LE-65] 小胡小胡0009, 「AI + Skill，能够让生成的文章去除 AI 味吗？」, 少数派, 2026. https://sspai.com/post/109288
- [LE-66] Peng Y. et al., "Not X, but When: Diagnosing a Mandarin LLM Writing Tic through Contextual Appropriateness", arXiv, 2026. https://doi.org/10.48550/arxiv.2610.22249
- [LE-67] Hu C., Zhou W., Zhu Y., "Is AI truly proficient in academic writing? Evidence from a multidimensional analysis of academic Chinese", Research Square, 2026. https://doi.org/10.21203/rs.3.rs-9070095/v1
- [LE-68] 朱君辉 et al., 「人工智能生成语言与人类语言对比研究——以ChatGPT为例」, CCL 2023. https://tianlinyang.github.io/papers/ccl23_zjh.pdf
- [LE-69] SHI Ren-wen, "A Comparative Study on the Meta-functions of Artificial Intelligence and Human Discourse Markers", 2024. https://doi.org/10.17265/2159-5836/2024.10.008
- [LE-70] GB/T 15834-2011《标点符号用法》. https://www.zhangye.gov.cn/szb/dzdt/zsbx/201811/t20181129_138125.html
