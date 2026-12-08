# Japanese (ja-JP)

## Status
Status: **partial**
Evidence: strong (peer-reviewed stylometry [LE-48][LE-49][LE-50], NLP2026 papers [LE-51][LE-52], official guidance 公用文作成の考え方 [LE-54], and abundant, partly measured practitioner evidence [LE-55]-[LE-62]; no Wikipedia list). Phrase-level tells are model-specific and age quickly. Benchmark coverage: 2 corpus items, both variety ja-JP. Status stays partial: no native-speaker review, and 2 items do not evaluate the variety.

## Variety and detection
- Kana means Japanese. One standard written variety; regional dialect (関西弁 etc.) in casual writing is the author's voice: keep it [H].
- Vertical writing (縦書き) uses kanji numerals and different punctuation placement; keep the layout's conventions [H].
- Distribution-level features (function-word rates, particle bigrams, 「は＋、」 comma placement, 「また」) separate model and human text statistically [D][LE-48][LE-49][LE-50], but humans judging from surface cues perform poorly [D][LE-50]. Do not edit single items because of these statistics.

## Typography and orthography
- Full-width 「、」「。」, brackets 「」『』（）; no spaces between words [H, consistent with LE-56].
- 読点 is 「、」 by principle in horizontal writing; 「，」 is tolerated if used consistently in a document [D][LE-54].
- Horizontal writing: Arabic numerals, comma every three digits (5,000), 兆・億・万 in kanji, full-/half-width digits used consistently [D][LE-54].
- Kana for できる・ない・もらう・いただく follows official norms; models and post-ChatGPT human authors converge on it [D][LE-52][LE-54]. Do not "humanise" them back to kanji.
- **Bold-label bullets with a half-width colon and space** (`**項目**: 説明`) are an English layout; markdown remnants `**`, `##` in plain text [C][LE-55][LE-56][LE-59].
- 「——」 is used in Japanese prose; it is a reliable chat-template sign only when overused [C][LE-57][LE-62].

## Register and address
- **です・ます体 vs だ・である体**: external and business documents use です・ます as the base [D][LE-54]. Mixing the two in one text, outside quotes and headings, is P19 [H].
- **Keigo** (尊敬語 / 謙譲語 / 丁寧語) defines the relationship: keep the author's level exactly; never downgrade a business email or upgrade a chat message [H].
- Business email formulas 「お世話になっております」「よろしくお願いいたします」 are mandatory genre formulas, not tells (P23 keep) [H].
- 「形容詞＋です」 (「大きいです」) is accepted plain polite form [C][LE-56].
- Heavy kango and unlearned vocabulary in text meant for beginners is a register mismatch (P19) [D][LE-53].

## Patterns in this language
- **P10 / P12** Hedged closers 「〜と言えるでしょう」「〜と考えられます」 and stock judgements 「重要です」「不可欠です」; counted highest in Claude Sonnet and GPT-4o among six models. Moderate, strong in clusters [C][LE-56][LE-57][LE-58][LE-61]. Keep a hedge only if the doubt is real.
- **P02** Blog closer 「いかがでしたか」. Strong [C][LE-57][LE-61][LE-62].
- **P12** 「これにより」 as near-diagnostic connector. Moderate [C][LE-59][LE-60].
- **P08** Short monotone sentences all ending 〜です。〜ます。; 「また」「さらに」「一方で」 at every sentence start; redundant 「したがって」. Moderate; vary with sentence length and connectors, use 体言止め only where the genre allows (blog, essay) [C][LE-55][LE-56][LE-60].
- **P04** 「結論から言うと」 preface, 「〜について見ていきましょう」. Moderate [C][LE-57].
- **P01** 「AではなくB」 staged contrast. Moderate only: a regex test found 〜ではなく fires on correct ordinary Japanese [C][LE-57][LE-62].
- **P24 / P25 / P26** Bold labels, headings and bullets in short answers, one sentence per line. Strong in prose [C][LE-56][LE-57][LE-59].
- **P27** Flattery 「素晴らしい質問ですね」, 「もちろんです！」. Strong [C][LE-57].
- **P18** Literal English metaphors 「〜の世界に飛び込んでみましょう」「価値を提供します」「可能性を最大限に引き出します」; 「チャンスを持ってくる」. Strong [C][LE-56] / [D][LE-53].
- **P21** Odd aspect forms 「初心者に向きます」 (natural 「向いています」); coined kanji compounds 「実用記事」. Moderate [C][LE-56].
- **P12** Abstract nouns 「対応」「改善」「最適化」「推進」 with no proper nouns or numbers. Moderate; flag missing specifics, never invent them [C][LE-60].
- **P29 / P27** Model-specific openers: polite request-style intros, conclusion-first numbered structures, 「ステップバイステップで説明します。」 [D][LE-51].
- Do not apply: English passive rules (〜られる and impersonal forms are native); title case; Oxford comma.

## False positives
- **です・ます uniformity** is the required base of external and business text [D][LE-54].
- 「〜ではなく〜」, exclamation marks, short closing sentences, brackets and triplets fire on ordinary Japanese; only formula prefaces, blog closers, inflated adjectives, empty katakana, empty emphasis, dashes and bold labels were reliable in one test [C][LE-62].
- Kana spellings of auxiliaries [D][LE-52][LE-54]; business set phrases; 形容詞＋です.

## Examples
Illustrative; adapted from the evidence file's researcher-written pairs without added facts.
1. Unnatural: 「新しいサーバーを導入しました。これにより、パフォーマンスが大幅に向上したと言えるでしょう。」
   Natural: 「新しいサーバーの導入で、パフォーマンスが大幅に向上しました。」
2. Unnatural (English layout): `**速度**: 読み込みが高速化されました` / `**品質**: 品質が向上しました`
   Natural: 「読み込みが速くなり、品質も上がっています。」
3. Unnatural (business email flattened): 「こんにちは。資料を見てください。」
   Natural: 「お世話になっております。資料をご確認いただけますと幸いです。」

## Sources
- [LE-48] Zaitsu W., Jin M., "Distinguishing ChatGPT(-3.5, -4)-generated and human-written papers through Japanese stylometric analysis", PLOS One, 2023. https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0288453
- [LE-49] Zaitsu W. et al., "Can we spot fake public comments generated by ChatGPT(-3.5, -4)?", PLOS One, 2024. https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0299031
- [LE-50] Zaitsu W. et al., "Stylometry can reveal artificial intelligence authorship, but humans struggle", PLOS One, 2025. https://doi.org/10.1371/journal.pone.0335369
- [LE-51] 林美佐, 相澤彰子, 「LLM による日本語生成におけるモデル固有表現パターンの分析」, NLP2026. https://www.anlp.jp/proceedings/annual_meeting/2026/pdf_dir/B9-17.pdf
- [LE-52] 三浦唯華, 久保山哲二, 「生成AI はWeb 小説の文体に影響を及ぼしているのか？」, NLP2026. https://www.anlp.jp/proceedings/annual_meeting/2026/pdf_dir/P3-13.pdf
- [LE-53] Shibata T., "Application and Concerns of ChatGPT in Japanese Language Education", CAJLE 2023. https://www.cajle.ca/wp-content/uploads/2023/11/24-CAJLE2023Proceedings_YoshimuraYuki.pdf
- [LE-54] 文化審議会, 「公用文作成の考え方（建議）」, 文化庁, 2022. https://www.bunka.go.jp/seisaku/bunkashingikai/kokugo/hokoku/pdf/93651301_01.pdf
- [LE-55] 砂川桃吾, 「損する「AI構文」の見分け方」, 日経クロストレンド, 2026. https://xtrend.nikkei.com/atcl/contents/18/01415/00011/
- [LE-56] カッパログ, 「AIっぽい文章の特徴と見分け方」, 2025 (updated 2026). https://kappa-kobuta.com/how-to-detect-ai-writing/
- [LE-57] 株式会社一創, 「ChatGPT構文とは？AIっぽい文章の特徴と出させないプロンプト・カスタム指示」, 2026. https://www.issoh.co.jp/column/details/2736/
- [LE-58] robitan, 「「この日本語記事はどのAIが書いたのか？」をなんとなく見分ける１０の方法」, Qiita, 2026. https://qiita.com/robitan/items/b6cfe30492ba994ed83a
- [LE-59] Rapls, 「AIっぽい日本語は検出できる。31パターンに分けて分かった「消せるのは半分」」, Zenn, 2026. https://zenn.dev/rapls/articles/f7081e0808728a
- [LE-60] 中山順司, 「AIで作った文章を見抜くたった一つのフレーズ」, PRESIDENT Online, 2026. https://president.jp/articles/-/112658
- [LE-61] kenimo49, 「「なんとなくAIっぽい」の正体を180本の記事で特定した」, Qiita, 2026. https://qiita.com/kenimo49/items/f47bcf915e4e00140ddf
- [LE-62] toki, 「AIが書く日本語の癖12個を、正規表現で拾ってみた」, note, 2026. https://note.com/tokiclaude/n/n8c8541e15c86
