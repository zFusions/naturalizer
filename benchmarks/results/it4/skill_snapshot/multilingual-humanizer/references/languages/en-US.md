# English, United States (en-US)

## Status
Status: **partial**
Evidence: strong (peer-reviewed corpus studies of English LLM output [LR-3][LR-4], the Wikipedia editors' field guide [LR-1], 2026 industry measurements [LR-24]; US conventions from [LR-48]-[LR-52]). Lexical findings go stale within months. Benchmark coverage: 8 corpus items of variety en-US (language en has 10). Status stays partial: no native-speaker review, and the sample is too small to call the profile evaluated.

## Variety and detection
- US markers: -or (color), -ize/-yze (organize, analyze), -er (center), single -l- (traveled, canceled), license/defense/offense, program, catalog, "gotten", "Did you eat yet?", "resigned Thursday", MM/DD dates and "July 4, 2026", 12-hour time, Mr./Dr. with a period, commas and periods inside closing quotes [LR-48][LR-49][LR-50][LR-52].
- Weak alone: -ize (British Oxford spelling also uses it), "dialog" (standard in computing everywhere), "-ll-" (also acceptable in US) [LR-48].
- Never convert to en-GB. Never change spelling inside quotations, names, titles or product names.
- Other Englishes (Canadian, Indian, Nigerian, Singaporean...) keep their own lexis and grammar; do not "correct" them toward US norms [H].
- Short or marker-free text: keep existing forms and introduce no variety marker. Mixed spellings: unify toward the majority only in passages you edit, unless an author sample shows the mix is habitual.

## Typography and orthography
- Quotes: double primary, single inside double; commas and periods go inside the closing quote; ? and ! follow logic [LR-52]. Straight vs curly: keep the source's choice; curly quotes are not a sign (word processors convert them) [LR-1].
- Serial comma: Chicago and APA use it; AP and NYT omit it in simple series [LR-51]. Follow the document; add one only to remove ambiguity.
- Em dash (U+2014): unspaced is standard US typesetting. Wikipedia editors now class em-dash overuse as historical (2022 to Sept 2026), and some 2026 models use it far below the human rate [LR-1][LR-24]. Never delete dashes by rule; match the author's rate; do not leave only commas and full stops (impoverished punctuation is itself a new tell) [LR-1].
- Headings: title case (headline style) is a legitimate US convention; Microsoft and Google documentation use sentence case [LR-46]. Change case only to match the document's own or house style.
- Numbers: decimal point, comma for thousands. Dates "July 4, 2026"; keep numeric MM/DD/YY unless asked [LR-49]. "e.g.," and "i.e.," with periods [LR-47].

## Register and address
- No T/V distinction; register lives in contractions, pronouns, sentence length and word choice.
- LLM drafts drift toward an informational, explicit register: fewer first/second-person pronouns, contractions and exclamation marks than human web writing [D][LR-28][LR-24]. Restore involvement only to the level the author or genre shows; never add contractions or exclamations the author would not use [LR-24][LR-46].
- Native email formulas to keep: "Hi Sam," / "Dear Ms. Lee," ... "Thanks," "Best," "Sincerely," [H].
- Calqued or stock: "I hope this email finds you well" in a message with no relationship behind it (P23); "I hope this helps", "Let me know if you'd like..." in a document (P27) [C][LR-1].

## Patterns in this language
- P01: "It's not just X, it's Y", "not simply", "rather than merely", "less X, more Y", "no X, no Y, just Z". Strong. 2026 models used some of these at 18x to 160x the human rate [D][LR-24][LR-1][LR-15].
- P17: sentence-final ", highlighting / underscoring / reflecting / fostering ...". Strong when evaluative; GPT-4o used present participial clauses at 5.3x the human rate [D][LR-4]. Nominalizations run about 2x: turn the main noun back into a verb [D][LR-4][LR-43].
- P12: delve, underscore, showcase, intricate, meticulous, commendable, tapestry, camaraderie, palpable, pivotal. Weak alone, moderate in clusters. Lists date ("delve" fell after being flagged), and humans now use these words in speech [D][LR-3][LR-4][LR-7][LR-21][LR-23].
- P13, P14: "stands as a testament", "pivotal role", "evolving landscape", "setting the stage for", "nestled", "vibrant", "rich heritage". Strong outside marketing [C][LR-1]. Promotional tone has declined since 2024; promotional content selection persists [LR-1].
- P16: "serves as, stands as, boasts, features" for is/has. Moderate [C][LR-1][LR-21]. Keep real functional roles ("the gym serves as a polling station").
- P04, P02: "It's important to note", "Additionally", "Notably", "In conclusion", "Overall". Moderate; transition words alone are an ineffective indicator [C][LR-1][LR-3].
- P28, P10: ritual meta-hedges ("not widely documented", "information is limited", since mid-2026 "does not establish", "should not be confused with") next to unhedged claims. Strong for the disclaimers [C][LR-1][LR-26]. Keep hedges that carry real doubt; do not impose Anglophone hedge density on other writers [D][LR-32].
- P07 triads: low-moderate [C][LR-1][LR-15]. P08 uniform sentence length: moderate [D][LR-24].
- P22 elegant variation: weak, now historical; in technical text repeat the term [C][LR-1][LR-45].
- P24-P26: bold labels, inline-header lists, emoji headings, Markdown in non-Markdown targets. Strong in prose [C][LR-1].
- P27: "Certainly!", "Great question", "Would you like me to...", placeholders ("[Your Name]", "2025-XX-XX"), leaked "oaicite" or "utm_source=chatgpt.com". Strong [C][LR-1].
- Passive voice: do not convert by rule. Models use agentless passives at about 0.5x the human rate [D][LR-4].
- P18 does not apply as calque here. Non-native English (plain vocabulary, sentence-initial "Moreover", "In fact") is not a tell: never "enrich" vocabulary [D][LR-9][LR-34].
- P19: corporate prose in chat, or chat tone in a report [H][LR-28].

## False positives
- Em dashes, triads, participial clauses and nominal style in professional, news, legal and scientific prose [LR-31][LR-4][LR-1].
- Title case headings in US publishing; curly quotes; perfect grammar; bland or fancy prose; mixed registers (technical, young or neurodivergent writers) [LR-1].
- Plain "is/has", "perhaps", wordy "in order to" are listed as signs of human writing [LR-1].
- "serves as" for a real function; "has been featured" [LR-1].
- Customer-support replies where "Thanks for reaching out" is expected (make it specific, keep it) [H].
- Text written before late 2022.

## Examples
Illustrative, written for this profile.
1. "The plan includes daily backups. It's not just a backup, it's peace of mind." -> "The plan includes daily backups."
2. "The city opened a second bridge in 2019, highlighting its commitment to sustainable growth." -> "The city opened a second bridge in 2019."
3. "While specific details are limited, the company was likely founded in the early 2000s." -> "The sources do not give a founding date."
4. (Document otherwise en-US) "We analysed the colour data." -> "We analyzed the color data."

## Sources
1. [LR-1] Wikipedia: Signs of AI writing. https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
2. [LR-3] Kobak et al., Delving into LLM-assisted writing in biomedical publications through excess vocabulary. https://arxiv.org/abs/2406.07016
3. [LR-4] Reinhart et al., Do LLMs write like humans? Variation in grammatical and rhetorical styles. https://arxiv.org/abs/2410.16107
4. [LR-7] Liang et al., Monitoring AI-Modified Content at Scale. https://arxiv.org/abs/2403.07183
5. [LR-9] Liang et al., GPT detectors are biased against non-native English writers. https://arxiv.org/abs/2304.02819
6. [LR-15] Russell, Karpinska, Iyyer, People who frequently use ChatGPT for writing tasks are accurate and robust detectors. https://arxiv.org/abs/2501.15654
7. [LR-21] Geng & Trotta, Human-LLM Coevolution: Evidence from Academic Writing. https://aclanthology.org/2025.findings-acl.657/
8. [LR-23] Yakura et al., Empirical evidence of LLM's influence on human spoken communication. https://arxiv.org/abs/2409.01754
9. [LR-24] Druck, Paredes, Smith, AI Tells (Graphite, industry). https://graphite.io/five-percent/research/ai-tells
10. [LR-26] Zhou et al., Relying on the Unreliable. https://arxiv.org/abs/2401.06730
11. [LR-28] Milička, Marklová, Cvrček, Benchmark of stylistic variation in LLM-generated texts. https://arxiv.org/abs/2509.10179v2
12. [LR-31] Biber & Conrad, Register, Genre, and Style, ch. 1. https://assets.cambridge.org/97811084/44088/excerpt/9781108444088_excerpt.pdf
13. [LR-32] Dontcheva-Navratilova, Cross-Cultural Variation in the Use of Hedges and Boosters. https://webkajl.pedf.cuni.cz/documents/journal/volume-5/PJES2016-0009.pdf
14. [LR-34] Zufferey & Degand, Mastering Connectives in a Second Language. https://www.cambridge.org/core/product/2899EB20655C0836430BEDE40280550E/core-reader
15. [LR-43] European Commission, How to write clearly. https://op.europa.eu/en/publication-detail/-/publication/725b7eb0-d92e-11e5-8fea-01aa75ed71a1
16. [LR-45] Google developer style guide, Writing for a global audience. https://developers.google.com/style/translation
17. [LR-46] Microsoft Writing Style Guide, brand voice. https://learn.microsoft.com/en-us/style-guide/brand-voice-above-all-simple-human
18. [LR-47] GOV.UK A to Z style guide. https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide/
19. [LR-48] American and British English spelling differences. https://en.wikipedia.org/wiki/American_and_British_English_spelling_differences
20. [LR-49] American and British English differences. https://en.wikipedia.org/wiki/American_and_British_English_differences
21. [LR-50] American and British English grammatical differences. https://en.wikipedia.org/wiki/American_and_British_English_grammatical_differences
22. [LR-51] Serial comma. https://en.wikipedia.org/wiki/Serial_comma
23. [LR-52] Quotation marks in English. https://en.wikipedia.org/wiki/Quotation_marks_in_English
