# English, United Kingdom (en-GB)

## Status
Status: **partial**
Evidence: strong for English LLM tells (corpus studies [LR-3][LR-4], Wikipedia field guide [LR-1], industry data [LR-24]); British conventions from GOV.UK [LR-47] and reference articles [LR-48]-[LR-52]. Almost all tell research is on US-dominated corpora; British-specific tells are unstudied. Benchmark coverage: 2 corpus items of variety en-GB (language en has 10). Status stays partial: no native-speaker review, and 2 items do not evaluate the variety.

## Variety and detection
- GB markers: -our (colour), -re (centre, theatre; "metre" unit vs "meter" device), -yse (analyse, even in Oxford spelling), -ll- (travelled), licence (noun) / license (verb), practice (noun) / practise (verb), defence, programme (but computer "program"), catalogue, anaemia; "got" not "gotten"; "Have you eaten yet?"; "on Thursday"; collective plural "the team are"; "4 July 2026"; Mr/Dr without a full stop [LR-47][LR-48][LR-49][LR-50].
- -ise vs -ize: GOV.UK uses -ise; Oxford spelling (OUP, OED) uses -ize with -our. A British text with "organize" + "colour" is consistent: do not convert [LR-47][LR-48].
- Models trained mostly on US text may leak -ize/-or, "gotten", inside-quote punctuation or MM/DD dates into a GB draft [H]. Fix only clear inconsistencies against the text's dominant forms.
- Irish, Scottish, Australian, New Zealand, South African, Indian English: load this profile for shared conventions but keep their own lexis and grammar [H].
- Short or marker-free text: introduce no variety marker. Never change spelling inside quotations, names or titles.

## Typography and orthography
- Quotes: single quotes primary is common in books, double inside single; journalism often uses double; GOV.UK uses double for direct quotes and single for terms and button names [LR-52][LR-47]. Keep the document's system.
- Logical quotation: comma or full stop inside the closing quote only if it belongs to the quotation [LR-52].
- Serial comma: OUP uses it, the Guardian is discretionary, the Economist omits it unless needed, the Times avoids it [LR-51]. Follow the document; add one only to remove ambiguity.
- Dashes: spaced en dash ( – ) is common in British typesetting; unspaced em dash also occurs [H]. Em-dash overuse is now a historical tell [LR-1][LR-24]. Never delete by rule; match the author's rate.
- Dates "4 July 2026" (GOV.UK: no ordinal, no comma); numeric DD/MM/YY; time 24-hour or GOV.UK "5:30pm", "midday" [LR-47][LR-49]. Decimal point, comma for thousands.
- "eg", "ie" or "e.g."; GOV.UK prefers "for example" [LR-47]. Numbers "one hundred and fifty-one" [LR-49].
- Headings: sentence case is common in British public-sector and publishing style [H]; title case in a sentence-case document is P25.

## Register and address
- No T/V distinction. Understatement and indirect requests ("Could you possibly...", "I wonder if...") are native politeness, not hedging to strip [H].
- GOV.UK avoids negative contractions; Microsoft-style voice uses them. This is a register choice: follow the author and genre [LR-47][LR-46].
- Native letter formulas to keep: "Dear Mr Smith," ... "Yours sincerely,"; "Dear Sir or Madam," ... "Yours faithfully,"; emails "Hi Sam," ... "Kind regards," "Best wishes," "Cheers," (informal) [H].
- "shall" and "I suggest he should go" are normal British usage, not over-formality [LR-50].
- LLM drafts drift toward an informational register and drop first person, contractions and exclamations [D][LR-28][LR-24]; never formalise informal input.

## Patterns in this language
- P01: "It's not just X, it's Y", "not simply", "rather than merely", "less X, more Y". Strong [D][LR-24][LR-1][LR-15].
- P17: tacked-on ", highlighting / underscoring / reflecting ...". Strong when evaluative; 5.3x the human rate in GPT-4o; nominalisations about 2x [D][LR-4][LR-43].
- P12: delve, underscore, showcase, intricate, meticulous, tapestry, pivotal. Weak alone, moderate in clusters; lists date fast [D][LR-3][LR-4][LR-21][LR-23].
- P13, P14: "stands as a testament", "pivotal role", "nestled", "vibrant", "rich heritage". Strong outside marketing [C][LR-1].
- P16: "serves as, stands as, boasts" for is/has. Moderate [C][LR-1][LR-21].
- P04, P02: "It's important to note", "Additionally", "In conclusion", "Overall". Moderate; transition words alone prove nothing [C][LR-1][LR-3].
- P28, P10: "not widely documented", "information is limited", "does not establish" beside unhedged claims. Strong for the disclaimers [C][LR-1][LR-26].
- P07 triads, P08 uniform sentence length: moderate [C][D][LR-1][LR-24].
- P24-P27: bold labels, emoji headings, Markdown in Word or email, "Certainly!", "I hope this helps", placeholders. Strong [C][LR-1].
- Collective nouns: plural agreement ("the council are") is native, singular is also correct; GOV.UK gives organisations a singular verb and "they" as pronoun [LR-47][LR-49][LR-50]. Fix only agreement that flips within one passage.
- Passive voice: do not convert by rule; models under-use agentless passives (about 0.5x) [D][LR-4].
- P18: no calque issue, but US forms inside a GB text are a consistency defect (see Variety).
- P22 elegant variation: weak; repeat the term in technical text [C][LR-1][LR-45].

## False positives
- -ize spelling in Oxford-style British text; "program" for software; "dialog box" [LR-48].
- Single quotation marks; logical punctuation; omitted serial comma [LR-51][LR-52].
- Understatement, "quite", "rather", "I'm afraid", "shall" [H][LR-50].
- Formal letter closings; "Cheers" in informal email [H].
- Professional dashes, triads, nominal style in legal and public-sector text; perfect grammar; mixed registers [LR-1][LR-4].
- Text written before late 2022.

## Examples
Illustrative, written for this profile.
1. "The council has announced the new bin schedule, underscoring its dedication to residents." -> "The council has announced the new bin schedule."
2. (GB document) "The team is meeting Thursday to analyze the program." -> "The team is meeting on Thursday to analyse the programme." (keep "program" if it is software)
3. "Certainly! Here's the revised policy. I hope this helps." -> keep only the policy text.
4. "The library reopened in May after refurbishment. It's not merely a refurbishment, it's a reimagining of the space." -> "The library reopened in May after refurbishment."

## Sources
1. [LR-1] Wikipedia: Signs of AI writing. https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
2. [LR-3] Kobak et al., Delving into LLM-assisted writing in biomedical publications through excess vocabulary. https://arxiv.org/abs/2406.07016
3. [LR-4] Reinhart et al., Do LLMs write like humans? https://arxiv.org/abs/2410.16107
4. [LR-15] Russell, Karpinska, Iyyer, People who frequently use ChatGPT for writing tasks are accurate and robust detectors. https://arxiv.org/abs/2501.15654
5. [LR-21] Geng & Trotta, Human-LLM Coevolution. https://aclanthology.org/2025.findings-acl.657/
6. [LR-23] Yakura et al., Empirical evidence of LLM's influence on human spoken communication. https://arxiv.org/abs/2409.01754
7. [LR-24] Druck, Paredes, Smith, AI Tells (Graphite, industry). https://graphite.io/five-percent/research/ai-tells
8. [LR-26] Zhou et al., Relying on the Unreliable. https://arxiv.org/abs/2401.06730
9. [LR-28] Milička, Marklová, Cvrček, Benchmark of stylistic variation in LLM-generated texts. https://arxiv.org/abs/2509.10179v2
10. [LR-43] European Commission, How to write clearly. https://op.europa.eu/en/publication-detail/-/publication/725b7eb0-d92e-11e5-8fea-01aa75ed71a1
11. [LR-45] Google developer style guide, Writing for a global audience. https://developers.google.com/style/translation
12. [LR-46] Microsoft Writing Style Guide, brand voice. https://learn.microsoft.com/en-us/style-guide/brand-voice-above-all-simple-human
13. [LR-47] GOV.UK A to Z style guide. https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide/
14. [LR-48] American and British English spelling differences. https://en.wikipedia.org/wiki/American_and_British_English_spelling_differences
15. [LR-49] American and British English differences. https://en.wikipedia.org/wiki/American_and_British_English_differences
16. [LR-50] American and British English grammatical differences. https://en.wikipedia.org/wiki/American_and_British_English_grammatical_differences
17. [LR-51] Serial comma. https://en.wikipedia.org/wiki/Serial_comma
18. [LR-52] Quotation marks in English. https://en.wikipedia.org/wiki/Quotation_marks_in_English
