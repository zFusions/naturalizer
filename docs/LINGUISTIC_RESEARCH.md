# Linguistic research basis for the multilingual humanizer

Scope: general and cross-lingual findings, plus English (en-US / en-GB). Per-language profiles for other languages are maintained separately; this file only records cross-lingual evidence for them.

Goal of the skill: rewrite text so it reads naturally while keeping meaning and the author's voice. The goal is writing quality. Detector evasion is explicitly not a goal, and Section 5 explains why detectors must not be used as optimisation targets.

---

## 1. Method

- **Date of consultation:** 2026-12-07 (all sources).
- **Procedure:**
  1. Read the two primary community sources in full (Wikipedia "Signs of AI writing", in three passes because of length, and "WikiProject AI Cleanup").
  2. Extracted the Wikipedia reference list and opened the references that are research (arXiv / ACL Anthology / journal pages). Where only the abstract page could be opened, this is marked **(abstract only)**.
  3. Opened the academic papers named in the brief, verifying each one exists before citing it.
  4. Opened writing-quality authorities (plain-language guides, style guides) and register / discourse sources.
  5. Tagged every claim with an evidence type and a confidence level.
- **Evidence labels used throughout:**
  - **DOCUMENTED**: measured in a study that I opened. Sub-labels are *peer-reviewed*, *preprint* and *industry* (non-peer-reviewed, possible commercial interest).
  - **COMMUNITY**: editor or practitioner observation, mostly from Wikipedia "Signs of AI writing" [R1], not measured.
  - **HYPOTHESIS**: my own inference. It is not verified and should be tested in the skill's evals.
- **Confidence:** high / medium / low. This rates the claim *as a description of LLM-typical text*, which is a different question from whether a fix improves the writing.
- **Rule followed:** only sources I opened are cited. Secondary citations (for example Granger & Tyson 1996, seen only through a 2024 book chapter) are marked "via [Rx]". Sources I tried but could not open are listed in Section 10.2 and are not used as evidence.
- **Limitations:**
  - Many arXiv papers could only be read at abstract level.
  - PMC (captcha), science.org (403), apastyle.apa.org (empty render), the Chronicle (403) and an HKU repository (DNS failure) could not be fetched.
  - The Wikipedia page changes often. Its claims about 2026 model versions (GPT-5.6, GPT-6 Astra, Claude Opus 5 and so on) are reported as the page and Graphite [R24] state them.

---

## 2. Key conclusions for skill design (summary)

1. **Lexical tells are real but unstable.** Excess "AI vocabulary" is the most robustly documented phenomenon [R3, R5, R6, R7, R4, R22]. However, lists date within months [R21, R24], and humans now adopt the same words [R23]. Use word lists as *density hints*, never as hard bans, and keep them versioned.
2. **The strongest grammatical signal is not the passive.** Instruction-tuned models overuse present participial clauses (about 5x for GPT-4o), nominalizations (about 2x), phrasal coordination and "that"-subject clauses, and *under*use agentless passives (about 0.5x) [R4]. Blanket "convert passive to active" is therefore not a humanizing move. Removing tacked-on evaluative "-ing" clauses and denominalizing are humanizing moves.
3. **Rhetorical templates matter more than single words.** These include corrective framing ("not just X, but Y", "rather than merely"), triads, significance inflation, formulaic "challenges / outlook" endings and over-signposting [R1, R24]. They are cross-lingually plausible because they are rhetorical rather than lexical (HYPOTHESIS).
4. **Homogenisation is the deeper quality problem.** LLM-assisted text converges across writers and cultures [R16, R17, R7, R18, R4]. A humanizer that rewrites everyone toward one "clean" style reproduces the problem. Voice preservation needs an author-sample profile (Section 7).
5. **Over-correction harms real people.** Non-native writers [R9], learners who overuse connectors (via [R34]), cultures that teach lexical variation [R1], and neurodivergent or mixed-register writers [R1] all produce "AI-like" features. The skill must not "fix" legitimate variation.
6. **Never optimise against detectors.** They are unreliable, biased and evadable, and evading them is not quality [R9, R10, R11, R12, R14, R29]. Perplexity and burstiness are detector concepts, not writing virtues.

---

## 3. Primary community sources: what they are and how well they are backed

### 3.1 Wikipedia: Signs of AI writing [R1]

The page is a descriptive field guide written by editors. It is "descriptive, not prescriptive". It states that fixing surface signs does not fix the underlying problems, and that many signs also occur in human editorials, blogs and fan fiction. Its main caveats:

- **Detectors** have non-trivial error rates, can be fooled by paraphrasing or by markup and spacing changes, and a high detector score does not justify deletion.
- **Humans detect AI text at roughly chance level.** The exception is people who use LLMs heavily for writing (Russell et al. [R15]).
- **Convergence is one-directional:** human writing is moving toward LLM style, but LLM output is not moving toward human writing.

The taxonomy as it stood on 2026-12-07 is below. Backing: **R** = the page cites research I opened. **P** = it cites press or industry sources (Economist, NYT Magazine, Washington Post, Graphite). **E** = editor observation only.

| Section | Patterns | Backing |
|---|---|---|
| Content | Undue emphasis on significance, legacy, trends ("stands/serves as", "pivotal", "evolving landscape"); "has shaped conversations about" | R (Juzek & Ward [R5]; also Sun et al. [R19] and a Chronicle piece) |
| Content | Undue emphasis on notability and media coverage; "maintains an active digital presence" | E |
| Content | Superficial analyses via trailing "-ing" clauses ("highlighting", "fostering", "reflecting") | R (Reinhart et al. [R4]) |
| Content | Vague connection ("associated with", "in connection with") | E |
| Content | Vague attribution and overgeneralisation ("experts argue", "observers have cited") | E (the page itself marks its examples as outdated) |
| Content | Formulaic "challenges and future outlook" sections | E |
| Content | "Awards and recognition" and "X and Y" section headers | E (not exclusive to AI) |
| Language / grammar | High density of "AI vocabulary", listed by era (2023 to mid-2024, mid-2024 to mid-2025, mid-2025 to mid-2026, mid-2026 onward). "One word proves little" | R (Kobak [R3], Juzek & Ward [R5, R6], Geng & Trotta [R20, R21], Reinhart [R4], Russell [R15]) + P |
| Language / grammar | Copula avoidance ("serves as", "boasts", "features" instead of "is/has") | R: Geng & Trotta, "Human-LLM coevolution" [R21], reporting a more than 10% drop in "is/are" in 2023 academic writing (cited claim; the specific figure is not in the abstract I read) |
| Language / grammar | Negative parallelisms ("not just X but also Y", "not X but Y", "no X, no Y, just Z", and since 2026 "Y rather than X") | R (Russell [R15]) + P (Economist, Kriss, Washington Post); "rather than" variant E |
| Language / grammar | Leads that treat a list title as a proper noun ("X refers to...") | E |
| Language / grammar | Rule of three | R (Russell [R15]) + P |
| Style | Title case headings, overused boldface, inline-header vertical lists, wrong heading levels, emoji in headings or bullets, curly quotes | E |
| Communication intended for the user | "Certainly!", "I hope this helps", "Would you like...", pasted instructions | E |
| Communication intended for the user | Hedging disclaimers by era: "it's important to note" (2023-24); "not widely documented / not publicly available" (2024-25); "rather than", "does not establish", "should not be confused with" (mid-2026 on, linked by editors to the July 2026 GPT-5.6 release) | E |
| Communication intended for the user | Placeholders ("[Your Name]", "2025-XX-XX", INSERT_SOURCE_URL) | E (artifact, high reliability) |
| Markup | Markdown in wikitext, leaked "oaicite" markup, nonexistent templates | E |
| Citations | Broken links, invalid ISBN/DOI, DOIs pointing to unrelated papers, book citations without pages, unused named refs, the "↩" character, utm_source=chatgpt.com and similar | E (utm parameters prove a chatbot was involved, not that it wrote the text) |
| Edit summaries / comments | Canned policy-compliance claims, "preserved/retained" statements, customer-service tone, defensive replies | E |
| Miscellaneous | Sudden style shift; model differences (ChatGPT and Grok broader context, Gemini and Claude more concise); bias toward high-resource languages | E |
| Signs of human writing | Text predates 30 Nov 2022; editor can explain choices; plain "is/has", plain verbs ("wrote" not "authored"), qualifiers like "perhaps", wordy "in order to" | E |
| Ineffective indicators | Perfect grammar; mixed registers (technical background, youth, neurodivergence); "bland" or "fancy" prose; transition words alone ("Additionally", "Notably"); unsourced content; bizarre or correct wikitext | E |
| Historical indicators | Promotional tone (2023-25: "boasts", "vibrant", "nestled"); knowledge-cutoff statements; section summaries ("In conclusion", "Overall"); refusals; **em dash overuse (2022 to Sept 2026)**; abrupt cut-offs; outdated access dates; **elegant variation** (repetition penalty) | E, plus Graphite [R24] for em dashes |

Points that matter most for this skill:

- **Em dashes are now "historical".** Some 2026 models avoid them entirely. The page says, with an unsourced flag, that this makes plain commas and full stops a new tell because punctuation variety shrinks. This is a warning against replacing one tic with another.
- **Elegant variation** is a false-positive risk for non-native editors. The page notes that Italian schooling teaches writers to avoid repeating words.

### 3.2 Wikipedia: WikiProject AI Cleanup [R2]

- **Policy context:** Since March 2026, Wikipedia policy (WP:LLM) prohibits using LLMs to generate or rewrite article content, with exceptions for translation and basic copyediting. The project's job is cleanup: tagging, removal, and G15 speedy deletion for clearly LLM-generated pages.
- **Relevant warnings:**
  - Generated text "is often indistinguishable from human text".
  - Real sources do not prove human authorship. Recent models cite real sources that often do not support the claim.
- **What the page does not cover:** rewriting text to sound natural. It treats surface fixes as insufficient, which supports this skill's position that a humanizer must fix substance (vagueness, unsupported claims) and not only surface markers.

---

## 4. Taxonomy of unnatural / LLM-typical writing phenomena

How to read the entries. Each one gives:

- **Desc:** description
- **Mech:** linguistic mechanism, i.e. why it reads as unnatural
- **XL:** cross-lingual validity
- **FP:** false-positive risks
- **Ev:** evidence type and confidence
- **Src:** sources

Unless stated otherwise, the "fix" implied is a quality fix: say the specific thing plainly, in the author's register.

### A. Lexical level

**A1. Excess "AI vocabulary" (style words)**
- **Desc:** Elevated rates of a small set of mostly non-technical style words. Examples by source:
  - Biomedical abstracts: "delves" (frequency ratio 28.0 in 2024), "underscores" (13.8), "showcasing" (10.7), plus more common words such as "potential", "findings", "crucial", "additionally", "comprehensive", "notably", "particularly" [R3].
  - Peer reviews: "commendable", "meticulous" (about 34.7x), "intricate" [R7].
  - Fiction and general prose: "camaraderie" (162x in GPT-4o), "tapestry" (155x, present in 23% of GPT-4o outputs), "palpable", "amidst", "unease" [R4].
  - A 2026 snapshot: "dependable", "profound" [R24].
- **Mech:**
  - Of 379 excess style words in 2024, 66% were verbs and 14% adjectives. Earlier excess vocabulary, such as Covid-era words, was mostly content nouns [R3]. So the shift is a stylistic register shift, not a change in topic.
  - The proposed cause is preference learning. LHF raters measurably prefer text variants containing these words [R6]. Architecture and training data were not found to explain it [R5].
  - Whole semantic clusters shift together, which suggests a semantic or pragmatic change rather than one-for-one synonym swaps [R22].
  - Readers perceive these words as evaluative inflation and a register mismatch: Latinate or literary words appear where plain words are expected (compare Orwell's "pretentious diction" [R39]).
- **XL:** The *phenomenon* of a model-preferred lexicon is likely universal, because the LHF mechanism is language-independent (HYPOTHESIS). The *word list* is English-specific. Non-English outputs also show English-influenced lexical choices [R27].
- **FP:**
  - Every one of these words is legitimate.
  - Humans have adopted them in unscripted speech since ChatGPT's release [R23].
  - "One word proves little" [R1].
  - Lists go stale: "delve" fell sharply after it was flagged in early 2024 while "significant" kept rising [R21]. Between 55% and 72% of 2026 tells are unique to one of the two latest model versions in each family [R24].
- **Ev:** DOCUMENTED (peer-reviewed + preprint + industry). High for existence, low for any fixed list being current.
- **Src:** R3, R4, R5, R6, R7, R20, R21, R22, R23, R24, R1.

**A2. Significance inflation and puffery**
- **Desc:** Stock framing that asserts importance without evidence: "stands as a testament", "plays a pivotal role", "in the evolving landscape of", "setting the stage for", "vibrant", "rich", "nestled", "has shaped conversations about".
- **Mech:** The writer evaluates without supporting the evaluation. Generic, high-probability framing replaces specific facts (R1's "regression to the mean" description). Promotional prose in a neutral register is a register mismatch.
- **XL:** The rhetorical move (inflated evaluation) is likely universal (HYPOTHESIS). The phrases themselves are English-specific.
- **FP:** Marketing copy, tourism writing, eulogies, award citations and grant applications legitimately evaluate. The problem is unsupported evaluation in an informational register.
- **Ev:** COMMUNITY plus partial DOCUMENTED (the evaluative adjectives in A1). Medium. R1 says the promotional *tone* has declined since 2024 while promotional *content selection* persists.
- **Src:** R1, R4, R24.

**A3. Copula avoidance**
- **Desc:** "serves as", "stands as", "functions as", "boasts", "features", "offers", where "is" or "has" is meant.
- **Mech:** Elegant verb substitution raises the register and adds vague agency to inanimate subjects. R1 lists plain "is/has" among signs of *human* writing.
- **XL:** Unknown. Some languages have no present-tense copula (for example Russian) or use different copula systems, so the mechanism may not transfer. Needs per-language checking (HYPOTHESIS).
- **FP:** "serves as" is correct for actual functional roles ("the hall serves as a polling station"). Present perfect "has been featured" is not a sign [R1].
- **Ev:** DOCUMENTED at corpus level (R1 citing Geng & Trotta [R21]: is/are decline). Medium.
- **Src:** R1, R21.

**A4. Elegant variation / synonym cycling (high within-text lexical diversity)**
- **Desc:** Referring to the same entity or concept with rotating synonyms ("the city... the metropolis... the urban centre").
- **Mech:**
  - Older decoders applied repetition penalties [R1].
  - 2026 AI articles have *higher* within-article lexical diversity (MTLD) and longer words (5.2 to 5.7 characters versus 4.9 for humans) [R24].
  - Synonym cycling weakens lexical cohesion: Halliday & Hasan's repetition chains, via [R35]. It can also make readers wonder whether different referents are meant.
  - Google's style guide explicitly recommends repeating words where that improves comprehension [R45].
- **XL:** It is a strong *false-positive* risk across languages. Italian schooling teaches avoiding repetition [R1], and many school traditions reward variation (HYPOTHESIS beyond Italian).
- **FP:** Very high: literary prose, learner writing, some national style norms.
- **Ev:** COMMUNITY (historical) + DOCUMENTED (industry: MTLD, word length). Medium-low as a current tell, but useful as a quality issue in technical text.
- **Src:** R1, R24, R35, R45.

**A5. Vague attribution and vague association**
- **Desc:** "Experts argue", "observers note", "industry reports suggest"; "associated with", "in connection with" instead of naming the actual relation.
- **Mech:** Unattributed authority (weasel wording) and underspecified relations. Both are information loss.
- **XL:** Universal rhetorical move (HYPOTHESIS).
- **FP:** Genuine summaries of a broad consensus. Journalism protecting sources.
- **Ev:** COMMUNITY. Medium.
- **Src:** R1.

### B. Grammatical / syntactic level

**B1. Tacked-on present participial clauses ("superficial analysis")**
- **Desc:** A sentence-final ", highlighting its importance", ", underscoring the need for", ", reflecting a broader trend", ", fostering collaboration".
- **Mech:**
  - GPT-4o uses present participial clauses at 5.3x the human rate (Cohen's d = 1.38). Instruction-tuned models range from 2x to 5x [R4].
  - The clause attaches an unsupported interpretive claim to a factual one. The interpretation is presented as backgrounded, so the reader is not invited to question it.
  - Dense informational packaging.
- **XL:** HYPOTHESIS. The equivalent "appended evaluative non-finite clause" likely appears in languages with productive participial or gerund adjuncts (for example French "-ant" forms, Spanish gerundio). Frequency baselines differ by language, so this needs per-language baselines.
- **FP:** News and academic prose use participial clauses legitimately, especially for real causal or temporal relations. Flag only *evaluative* ones without support.
- **Ev:** DOCUMENTED (peer-reviewed). High.
- **Src:** R4, R1.

**B2. Nominalization density**
- **Desc:** "the implementation of", "provide an assessment of", "make a recommendation that...".
- **Mech:**
  - About 2.1x the human rate in GPT-4o, 1.5 to 2x across instruction-tuned models [R4].
  - Abstract nouns hide agents and actions. Plain-language guidance targets this: EU "How to write clearly" hint 6, "Cut out excess nouns: verb forms are livelier" [R43]. Orwell's "verbal false limbs" are the same issue [R39].
- **XL:** The phenomenon is cross-lingual. Bureaucratic and academic nominal style is a known register feature in many languages (the EU guide addresses all 24 EU languages [R43]).
- **FP:** Legal, scientific and administrative registers legitimately use high nominalization. Respect the register of the source and of the author sample.
- **Ev:** DOCUMENTED (peer-reviewed) + authority guidance. High.
- **Src:** R4, R43, R39.

**B3. Coordination and clause packaging**
- **Desc:**
  - Phrasal coordination ("X and Y" chains) at 1.9x and "that"-clauses as subjects at 2.6x in GPT-4o [R4].
  - Llama variants overuse clausal coordination, while GPT-4o avoids it.
  - Downtoners vary: GPT-4o overuses them, Llama avoids them [R4].
- **Mech:** Model-specific packaging habits. The direction differs by model family, so no universal rule applies.
- **XL:** Unknown.
- **FP:** High. Use as a profile comparison against the author sample, not as a rule.
- **Ev:** DOCUMENTED. Medium (model-specific).
- **Src:** R4.

**B4. Passive voice: under-use, not over-use**
- **Desc:** GPT-4o uses agentless passives at about 0.5x the human rate [R4].
- **Mech:** A naive "humanizer" that converts passives to actives pushes text *further* from human distributions in some registers.
  - The EU guide recommends active voice that names the agent, but states that passives are fine when the agent is obvious or unimportant [R43].
  - Orwell's rule 4 ("never use the passive where you can use the active") is the kind of dogmatic advice Pullum criticises in Strunk & White, including the authors' own inconsistency [R40].
- **XL:** Passive frequency and function vary strongly by language (HYPOTHESIS: impersonal constructions such as French "on" or German "man" fill similar roles).
- **FP:** Not applicable. This entry is a guard against over-correction.
- **Ev:** DOCUMENTED. Medium-high.
- **Src:** R4, R43, R39, R40.

**B5. Register drift toward "informational / explicit"**
- **Desc:** In Biber's multidimensional analysis, most LLMs shift English text toward the informational pole of Dimension 1 and, most consistently, toward explicit reference on Dimension 3. Narrative dimensions shift little [R28].
- **Mech:** Texts lose involvement markers (first and second person, contractions, hedges typical of speech) and situation-dependent reference. In Czech the shifts were much larger, and base models often fell back into English [R28]. A long ChatGPT-style system prompt caused large stylistic shifts [R28].
- **XL:** DOCUMENTED for English and Czech. Shifts are larger in a lower-resource language.
- **FP:** Informational genres are supposed to be informational.
- **Ev:** DOCUMENTED (preprint, journal version listed as IJCL 2026). Medium.
- **Src:** R28, R31.

**B6. Corrective framing / negative parallelism**
- **Desc:** "It's not just X, it's Y", "not only... but also", "not X, but Y", "no X, no Y, just Z", "rather than merely", "less X, more Y".
- **Mech:**
  - The writer refutes a position nobody stated (a strawman contrast) to manufacture insight. It is a rhetorical template.
  - Graphite (2026): "not simply" at 157x the human rate (GPT-6 Astra); "rather than merely" at 160x and "less X, more Y" at 82x (Claude Opus 5); "is not just" at 18x (Gemini 3.1 Pro) [R24].
- **XL:** HYPOTHESIS: likely universal, since the template exists in most languages ("non seulement... mais aussi", "nicht nur... sondern auch"). Per-language baselines are needed.
- **FP:** Legitimate when correcting an actual, stated or common misconception. Normal in persuasive and argumentative writing.
- **Ev:** DOCUMENTED (industry) + press via R1. Medium-high.
- **Src:** R24, R1, R15.

**B7. Rule of three (tricolon)**
- **Desc:** Habitual triads of adjectives, short phrases or bullet points.
- **Mech:** The classic tricolon used as a default rhythm rather than chosen for content. It signals completeness without adding content.
- **XL:** Universal rhetorical device (HYPOTHESIS), which makes false positives very likely.
- **FP:** Very high. Rhetoric, speeches and lists that genuinely have three members.
- **Ev:** COMMUNITY + press (R1 citing Russell [R15], Economist, Kriss). Graphite did not measure it. Low-medium.
- **Src:** R1, R15.

**B8. Uniform sentence rhythm (low length variance)**
- **Desc:** Sentences of similar length and structure throughout.
- **Mech:** Lower sentence-length variation in AI text [R24]. The detector concept of "burstiness" originally referred to variance in per-sentence perplexity, not length [R30].
- **XL:** Plausibly universal (HYPOTHESIS).
- **FP:** Instructions, legal clauses and lists are legitimately uniform.
- **Design note:** vary rhythm only when meaning and emphasis call for it. Do not inject variance to hit a metric (Section 5).
- **Ev:** DOCUMENTED (industry). Medium.
- **Src:** R24, R30.

**B9. Missing involvement features: contractions, exclamations, first person**
- **Desc:** Human web writers use exclamation marks more than 100x as often as current models. Contractions nearly disappear across Gemini versions [R24].
- **Mech:** Formal default register (Biber Dimension 1, [R28]). Microsoft's guide recommends contractions and "talk like a person" for its voice [R46]. GOV.UK forbids negative contractions [R47]. These are register decisions, not universal virtues.
- **XL:** Contraction systems are language-specific. Exclamation norms vary by culture (HYPOTHESIS).
- **FP:** Formal registers. Never add contractions or exclamations the author would not use.
- **Ev:** DOCUMENTED (industry). Medium.
- **Src:** R24, R46, R47.

### C. Discourse / rhetorical level

**C1. Over-signposting (excess interactive metadiscourse)**
- **Desc:**
  - "It's important to note that", "Additionally", "Moreover", "Notably", "In summary", "Overall".
  - Paragraph-final mini-summaries and a "Conclusion" that restates every point.
- **Mech:**
  - Hyland's interactive metadiscourse (transitions, frame markers) organises text for the reader, as distinct from interactional metadiscourse, which conveys stance (via [R32]).
  - When signposting exceeds what the reader needs, it announces content instead of delivering it. It is cohesion by explicit marking instead of by lexical and referential chains (Halliday & Hasan, via [R35]).
  - "Additionally" and "notably" are among the 2024 excess words [R3]. Section summaries are a "historical" sign [R1].
- **XL:** HYPOTHESIS. Connector density norms differ by language and genre. Some academic traditions expect more explicit connectives. Per-language baselines are needed.
- **FP:** High.
  - R1 lists "transition words alone" as an *ineffective* indicator.
  - L2 learners overuse sentence-initial connectors such as "indeed", "in fact" and "moreover" and underuse "however", "yet" and "thus" (Granger & Tyson 1996, via [R34]). They also strongly prefer the sentence-initial position [R34].
  - Long reports legitimately need frame markers.
- **Ev:** DOCUMENTED for specific words [R3]. COMMUNITY for the pattern. Theory-grounded. Medium.
- **Src:** R3, R1, R32, R34, R35.

**C2. Formulaic genre templates**
- **Desc:**
  - "Despite its success, X faces several challenges..." followed by vague optimism or a "Future outlook" section.
  - Definitional leads ("X refers to...").
  - "Awards and recognition" sections.
- **Mech:** Genre-level templates (genre perspective in Biber & Conrad: conventional text structures at beginnings and endings, [R31]) applied regardless of content.
- **XL:** Likely universal (HYPOTHESIS).
- **FP:** Real reports do have outlook sections. Encyclopedic leads do define.
- **Ev:** COMMUNITY. Medium.
- **Src:** R1, R31.

**C3. Misplaced hedging: meta-hedges on, propositional hedges off**
- **Desc:** Boilerplate caveats about the *information environment* ("not widely documented", "information is limited", "the available sources do not establish...", "it should not be confused with...") [R1], while the actual claims are stated with unwarranted certainty.
- **Mech:**
  - Research shows deployed LMs are *reluctant* to express uncertainty even when wrong. 47% of their confident answers were errors, and human preference data is biased against uncertain text [R26].
  - Sycophancy is a general behaviour of preference-trained assistants [R25].
  - Hyland's framework treats hedges as functional and "polypragmatic": they mark commitment and attitude to readers (via [R32]).
  - My synthesis (HYPOTHESIS): LLM text tends to hedge at the *wrong level*, with ritual disclaimers instead of calibrated qualification of specific claims. A good rewrite moves hedges onto the claims that need them and deletes ritual ones.
- **XL:** Hedging density varies culturally. Anglophone linguists used 13.91 hedges plus boosters per 1,000 words versus 7.84 for Czech linguists writing in English, and non-Anglophone authors often use more boosters and fewer hedges (via [R32]).
- **FP:** Do not normalise hedge density to Anglophone academic norms. Use the author's own rate.
- **Ev:** COMMUNITY (disclaimer phrases) + DOCUMENTED (overconfidence [R26], cultural variation [R32]). Medium.
- **Src:** R1, R25, R26, R32.

**C4. Chatbot / service register leaking into text**
- **Desc:** "Certainly!", "Great question", "I hope this helps", "Let me know if...", "Would you like me to...", "Here is a...", customer-service tone, canned compliance claims ("I have preserved the original meaning").
- **Mech:** The text addresses the requester instead of the reader (a pragmatic frame error). Sycophancy has been documented as a trained tendency [R25].
- **XL:** Universal in assistant output (HYPOTHESIS: the same frame appears in every output language).
- **FP:** Genuine correspondence, customer support and FAQs.
- **Skill rule:** the humanizer's own output must never contain these. Do not append "Here is the rewritten text" inside the deliverable.
- **Ev:** COMMUNITY (high reliability as an artifact) + DOCUMENTED behaviour [R25]. High.
- **Src:** R1, R25.

**C5. Homogenised and culturally flattened content**
- **Desc:** Content and phrasing converge on a generic, often Western, default.
- **Mech:**
  - Writing with InstructGPT (not base GPT-3) significantly reduced content diversity across essays. The reduction came from the model's contributions [R16].
  - AI suggestions pushed Indian writers toward Western styles and reduced cultural nuance [R17].
  - LLM-assisted peer reviews cluster near the average review ("convergent") [R7].
  - Recursive training on synthetic text lowers lexical, syntactic and semantic diversity [R18].
  - LLMs "struggle to match human stylistic variation" [R4].
- **XL:** DOCUMENTED for an India/US comparison [R17] and for English-accented multilingual output [R27]. Cross-lingual by nature.
- **FP:** Not applicable. This is a risk the *humanizer itself* creates, and it is the main argument for author-sample voice matching.
- **Ev:** DOCUMENTED (peer-reviewed / accepted). High.
- **Src:** R16, R17, R7, R18, R4, R27.

**C6. "English accent" in non-English output**
- **Desc:** Lexical and syntactic patterns calqued from English in LLM output in other languages. Studied for French and Chinese [R27].
- **Mech:** English-centric training. Translationese-like lexical and syntactic choices.
- **XL:** By definition affects non-English languages. The rewriting should prefer native constructions over English-shaped ones (detailed per-language guidance belongs to the per-language profiles).
- **FP:** Bilingual communities and technical domains legitimately borrow English terms.
- **Ev:** DOCUMENTED (ACL 2025). Medium-high.
- **Src:** R27, R28.

### D. Formatting / typography

**D1. Markdown and chat formatting outside chat**
- **Desc:**
  - Bold scattered through prose; "**Label:** text" bullet lists.
  - Title Case Headings; emoji bullets; wrong heading levels.
  - Markdown syntax in non-Markdown targets.
- **Mech:** Chat-interface conventions transferred to documents. The text is chunked for scanning when the genre expects prose.
- **XL:**
  - Mostly universal.
  - **Title case is an English (mostly US) convention.** Most other languages use sentence case, and German capitalises all nouns. So "title case = AI" is English-only (HYPOTHESIS based on general typographic knowledge, not verified in a source here).
  - Microsoft and Google style guides prescribe sentence-style capitalisation for headings [R46].
- **FP:** Documentation, slide notes and Slack/README contexts legitimately use Markdown and lists.
- **Ev:** COMMUNITY. Medium. Graphite reports list-use measures declining in new models [R24].
- **Src:** R1, R24, R46.

**D2. Em dash density**
- **Desc:** Dashes used where commas, parentheses or colons would be normal, often with spaces around them.
- **Mech:** A punctuation-preference artifact.
  - R1 classifies it as **historical** (2022 to September 2026).
  - Graphite (2026): GPT-6 Astra uses em dashes at about 1/8 of the human rate, Gemini 3.1 Pro has almost stopped, and Claude Opus 5 is near the human rate [R24].
  - Over-correction produces a new tell: impoverished punctuation (R1, flagged as unsourced).
- **XL:** Dash conventions are language-specific: spaced en dash versus unspaced em dash; French dialogue dashes. The per-language profile must decide.
- **FP:** Very high. Professional writers and typesetters use em dashes.
- **Skill rule:** match the author's own punctuation profile. Do not blanket-delete dashes.
- **Ev:** COMMUNITY + DOCUMENTED (industry). Low as an indicator in late 2026.
- **Src:** R1, R24.

**D3. Curly quotes, "↩", leaked citation tokens, tracking parameters**
- **Desc:**
  - Curly quotes (a weak sign).
  - Leaked tokens: "oaicite", "contentReference".
  - Tracking parameters: "utm_source=chatgpt.com".
  - Placeholders.
- **Mech:** Pipeline artifacts, not style.
- **XL:** Universal.
- **FP:**
  - Curly quotes: very high, because word processors auto-convert them.
  - Leaked tokens and placeholders: low.
- **Ev:** COMMUNITY. High for leaked tokens and placeholders, low for curly quotes.
- **Skill rule:** remove artifacts, but never change quote style away from the author's or locale's convention.
- **Src:** R1.

### E. Content integrity (relevant as constraints, not as stylistic fixes)

**E1. Fabricated or mismatched citations, invented specifics**
- **Desc:** Real or fake sources that do not support the claim, invalid DOIs or ISBNs [R1, R2].
- **Skill rule:** never add facts, citations, numbers, names or anecdotes to make text "feel human". Specificity must come from the source text or from the author.
- **Ev:** COMMUNITY. High.

### F. Global statistical properties (describe; do not target)

**F1. Low perplexity / predictable token choice**
- **Desc:** Text that a language model would easily predict.
- **Mech:** The basis of zero-shot detectors such as DetectGPT's probability curvature [R13] and of the original GPTZero perplexity and burstiness scores. GPTZero moved to a deep-learning classifier in autumn 2023 [R30].
- **FP:** Severe. Non-native writing has lower perplexity and was flagged at a 61.22% average false-positive rate. Simplifying native essays' vocabulary raised their misclassification rate from 5.19% to 56.65% [R9].
- **Skill rule:** never inject rare words to raise perplexity. That is detector gaming and also degrades clarity (Orwell rule 2 [R39]; Google "use simple words" [R45]).
- **Ev:** DOCUMENTED. High.

**F2. Cross-document homogeneity versus within-document variety**
- **Desc:** Across documents, LLM text is more homogeneous [R16, R7, R4]. Within one document it can be *more* lexically diverse (MTLD) than human text [R24].
- **Mech:** "Diversity" is not one dimension. A humanizer should not raise within-text synonym variety (that is A4) and should not lower the author's own idiosyncrasy either.
- **Ev:** DOCUMENTED. Medium.

**F3. Model fingerprints survive paraphrase and translation**
- **Desc:** Classifiers identify the source LLM family with 97.1% accuracy in a 5-way task. The idiosyncrasies persist after rewriting, translation and summarisation, so they live partly in semantic content and word-level distributions [R19].
- **Implication:** Surface word swaps do not make text "human". Real quality gains come from content-level choices: specificity, the author's own framing and stance. This supports a quality-first design and is another reason evasion is a pointless target.
- **Ev:** DOCUMENTED (ICML 2025). High.

---

## 5. Why detectors are unreliable and must not be optimisation targets

1. **Low accuracy and withdrawal.** OpenAI's own classifier caught 26% of AI text and mislabelled 9% of human text. It was unreliable under 1,000 characters and worse outside English, and it was withdrawn on 20 July 2023 "due to its low rate of accuracy" [R11].
2. **Bias against non-native writers.** Across seven detectors:
   - The average false-positive rate on 91 TOEFL essays was 61.22%. 97.8% of essays were flagged by at least one detector, and 19.78% by all seven.
   - US 8th-grade essays were classified near-perfectly.
   - Prompting essays to "enhance word choices" cut false positives to 11.77%.
   [R9]
3. **Easy evasion.** The DIPPER paraphraser cut DetectGPT's detection from 70.3% to 4.6% at a 1% false-positive rate [R12]. Recursive paraphrasing defeats watermarking, neural, zero-shot and retrieval detectors, and watermarks can be spoofed onto human text [R10]. RAID (6M+ generations, 11 attacks): detectors are "easily fooled" and fail to generalise to unseen models, sampling settings or repetition penalties [R14]. M4: detectors misclassify machine text from unseen domains or generators as human [R29].
4. **A theoretical ceiling.** As model and human distributions converge, the best possible detector's AUROC is bounded by their total variation distance [R10].
5. **Moving targets on both sides.** Humans adopt LLM vocabulary in speech and writing [R23, R21]. Tells shift between model versions [R24]. A detector-trained humanizer therefore chases noise.
6. **Human judgement is also weak, except for experienced users.** R1 reports studies finding near-chance human detection (not opened here). Russell et al. found that frequent LLM users, by majority vote of five, misclassified only 1 of 300 articles. They relied on "AI vocabulary" plus formality, originality and clarity [R15]. **HYPOTHESIS:** the useful target is what those expert readers find unnatural (quality), not what a classifier scores.
7. **Wikipedia's practice.** Detector scores are not grounds for speedy deletion [R1]. Even Graphite, which publishes tell lists, says tells should not be used to classify authorship [R24].
8. **Goodhart's law (HYPOTHESIS, standard reasoning).** Optimising for low detector scores rewards adding rare words (hurting clarity), injecting random rhythm, and introducing errors. All of these lower writing quality and disproportionately mimic or penalise non-native writing.

**Skill rules derived from this section:**
- No detector score in evals, prompts or success criteria.
- Evaluate with meaning preservation, author-voice similarity (Section 7) and blind human or rubric preference for naturalness and clarity.

---

## 6. Human writing diversity: avoiding over-correction

| Population / text type | Feature that can look "AI-like" | Evidence | Implication for the skill |
|---|---|---|---|
| Non-native English writers | Lower lexical variety, lower perplexity, constrained phrasing | DOCUMENTED [R9] | Do not "enrich" vocabulary. Keep plain words. Fix only real errors that impede meaning, and only if the user asked for copyediting. |
| L2 learners | Overuse of "moreover / indeed / in fact", sentence-initial connectors, mixed formal and informal connectors | DOCUMENTED, via [R34] (Granger & Tyson 1996; persists at advanced levels) | Connector trimming is allowed when it improves flow. It must not be justified as "de-AI-ing", and it should be lighter for author-sample-confirmed habits. |
| Writers from traditions that reward lexical variation (for example Italian schooling) | Elegant variation | COMMUNITY [R1] | Treat synonym cycling as a clarity issue only in technical or referential contexts. |
| Non-Anglophone academics | Fewer hedges and more boosters than Anglophone norms | DOCUMENTED, via [R32] | Do not impose Anglophone hedge density. Follow the author's sample. |
| Writers in other cultures | Culture-specific content and manner, flattened by AI suggestions | DOCUMENTED [R17] | Never replace culturally specific references, idioms or examples with "neutral" ones unless asked. |
| Technical writers, young writers, neurodivergent writers | Mixed registers, "perfect grammar", bland prose | COMMUNITY: listed as *ineffective* indicators [R1] | Register mixing is not an error by default. |
| Professional writers | Em dashes, triads, participial clauses, nominal style in legal and scientific registers | DOCUMENTED register variation [R31, R4] + COMMUNITY [R1] | Calibrate against genre and author, not against an "anti-AI" list. |
| Informal text (chat, social, email) | Fragments, exclamation marks, contractions, lowercase, emoji | DOCUMENTED: humans use far more exclamation marks [R24] | Never formalise informal input. Never remove the author's emoji or exclamation habit. |
| Dialects and World Englishes (Indian, Nigerian, Singaporean, Scottish English and others) | Non-US/UK lexis and grammar | No dedicated source opened. HYPOTHESIS, supported indirectly by [R17] | Preserve dialect features. Do not "correct" them toward en-US or en-GB unless the user asks for a standard variety. |
| Non-English text generally | English-shaped syntax from models | DOCUMENTED [R27, R28] | Rewrite toward native constructions. Never translate into English mentally and back. |

General principle (HYPOTHESIS, derived from Biber & Conrad's register view [R31]): a linguistic feature is "unnatural" only *relative to a register and an author*. The same participial clause is normal in a news report and odd as a reflex in a product FAQ. Every rule in the skill should therefore be conditioned on register, and when available on the author sample.

---

## 7. Voice / stylometry features worth measuring in an author sample

Background:
- Stylometry relies on high-frequency function words, a "writer invariant" relatively independent of topic [R38].
- Distance measures such as Burrows's Delta compare these profiles [R37, R38].
- Content words and personal pronouns are often removed because they correlate with topic and genre [R37, R38].
- Samples must be long. The stylo paper's examples use 10,000 to 20,000-word samples [R37].
- Styles change over time and with revision. Adversarial paraphrase can obscure style [R38].
- A typical humanizer author sample (a few hundred to a few thousand words) is far below research-grade size. Use the features below as soft guidance, not as identification (HYPOTHESIS).

Recommended features. "Measurable" means the feature can be computed with simple scripts and needs no model.

| # | Feature | Why | Measurable | Notes / source |
|---|---|---|---|---|
| 1 | Most-frequent function words (relative frequency profile) | Core stylometric signal | Yes | [R37, R38]. Needs about 1k+ words to be meaningful (HYPOTHESIS). |
| 2 | Sentence length: mean, SD, share of fragments | Rhythm; AI text has lower variance [R24] | Yes | Match the author, not an arbitrary target. |
| 3 | Mean word length / Latinate share | Diction level | Yes | AI 5.2 to 5.7 vs human 4.9 characters in web articles [R24]. |
| 4 | Punctuation profile per 1,000 words: comma, semicolon, colon, dash type, parentheses, "!", "?", ellipsis | Highly individual; em dash debate | Yes | [R38] lists punctuation habits; [R24]. |
| 5 | Contraction rate | Register (Biber Dimension 1) | Yes | [R24, R28, R46, R47]. |
| 6 | Pronoun stance: I / we / you rates | Involvement versus informational | Yes | [R28]. Removed for authorship ID [R37] but *essential* for voice. |
| 7 | Hedges and boosters per 1,000 words, and which items | Stance and commitment, culturally variable | Approximately (lexicon-based) | Hyland via [R32]. |
| 8 | Connector inventory and position (sentence-initial vs medial) | Signposting habits; L2 profile | Yes | [R34], [R3]. |
| 9 | Nominalization rate (-tion, -ment, -ness, -ity per 1,000 words) | Nominal style | Approximately | [R4, R43]. |
| 10 | Present participial adjunct rate | Main LLM-overused clause type | Approximately (needs a POS tagger) | [R4]. |
| 11 | Passive rate (agentless) | LLMs under-use it [R4] | Approximately | Do not reduce below the author's rate. |
| 12 | Paragraph length; heading, list and bold usage | Formatting voice | Yes | [R1]. |
| 13 | Variety conventions: spelling (US/GB/Oxford -ize), quote style, punctuation inside or outside quotes, serial comma, date format | Locale consistency | Yes | Section 8. |
| 14 | Idiosyncratic recurring phrases, idioms, humour markers, emoji | Personal voice | Partly | Preserve. Never "clean". |
| 15 | Lexical repetition tolerance (MTLD or type-token ratio over a fixed window) | Elegant variation versus repetition | Yes | [R24]. Compare to the author, not to a norm. |
| 16 | Opening and closing habits (greeting, sign-off, summary or no summary) | Genre and voice | Partly | Biber & Conrad genre features occur at text edges [R31]. |

Operational suggestion (HYPOTHESIS): compute the profile for the author sample and for the draft rewrite, and flag features whose rewrite value moves away from the author's value by more than a tolerance. This makes "preserve voice" testable without any detector.

---

## 8. en-US vs en-GB conventions

Sources: [R47]-[R52]. "Common" means widely documented as the majority convention. Individual publishers' house styles override it, and both varieties show variation.

| Area | en-US (common) | en-GB (common) | Notes |
|---|---|---|---|
| -or / -our | color, honor, behavior | colour, honour, behaviour | [R48] |
| -er / -re | center, theater, fiber | centre, theatre, fibre | GB: "metre" for the unit, "meter" for the device [R48] |
| -ize / -ise | organize, realize | organise, realise (GOV.UK [R47]); **Oxford spelling uses -ize** (OUP, OED) | -ize is the older form [R48]. Follow the author's sample. |
| -yze / -yse | analyze, paralyze | analyse, paralyse | -yse stays even in Oxford spelling [R48] |
| Doubling of l | traveled, labeled, canceled | travelled, labelled, cancelled | -ll- also acceptable in US [R48] |
| -se / -ce | license (noun and verb), defense, offense, practice (noun and verb) | licence (noun) / license (verb); defence; offence; practice (noun) / practise (verb) | [R48] |
| -og / -ogue | catalog, dialog (US also dialogue); analog | catalogue, dialogue; analogue | "dialog box" standard in computing [R48] |
| ae/oe | anemia, estrogen, pediatric, fetus | anaemia, oestrogen, paediatric, foetus | [R48] |
| program(me) | program | programme (but computer "program") | [R48] |
| Collective nouns | singular verb: "The committee is meeting" (sports teams often plural) | singular or plural by emphasis: "The committee are unable to agree" | GOV.UK: organisations take a singular verb but "they" as pronoun [R47, R49, R50] |
| gotten | "has gotten better" common | "has got better"; gotten not used | [R50] |
| -t / -ed past forms | learned, spelled, burned | both; "smelt", "leapt" strongly preferred; "learned", "dreamed" more common | [R50] |
| Present perfect with already / yet | "Did you eat yet?" acceptable | "Have you eaten yet?" | [R50] |
| shall | rare outside legal text | more common; "shan't" | [R50] |
| Mandative subjunctive | "I suggest he go" | more often "I suggest he should go" (subjunctive also used formally) | [R50] |
| Days / prepositions | "resigned Thursday" possible | "on Thursday" | [R49, R50] |
| Primary quotation marks | double, single inside double | single common in books, double inside single (journalism often double; GOV.UK uses double for direct quotes, single for terms and button names) | [R52, R47] |
| Comma / full stop with quotes | inside the closing quote ("typesetters' quotation") | logical quotation: inside only if part of the quote | Question marks follow logic in both [R52] |
| Serial (Oxford) comma | recommended by Chicago, APA, GPO; omitted by AP and NYT for simple series | OUP uses it; Guardian discretionary; Economist omits unless needed; Times avoids | Both: add it when ambiguity demands it [R51] |
| Date format | "July 4, 2026"; numeric MM/DD/YY | "4 July 2026" (GOV.UK: no ordinal, no comma); numeric DD/MM/YY | ISO 8601 is unambiguous [R47, R49] |
| Time | 12-hour, "11:15 PM"; 24-hour mostly military or medical | 24-hour common; "11.15 pm" also seen; GOV.UK "5:30pm", "midday", "midnight" | [R47, R49] |
| Abbreviations with titles | Mr., Mrs., Dr. | Mr, Mrs, Dr (no full stop) | GOV.UK lists "Mr", "Ms", "Dr" without full stops [R47]. Wider practice: general knowledge, not fully verified in an opened source. |
| eg / ie | "e.g.," "i.e.," | "eg", "ie" or "e.g."; GOV.UK says avoid them and write "for example" | [R47] |
| Number words | "one hundred fifty-one" or "...and fifty-one" | "one hundred and fifty-one" | [R49] |
| Contractions in official prose | allowed by Microsoft voice [R46] | GOV.UK avoids negative contractions [R47] | A register decision, not a variety rule |
| Punctuation terms | period | full stop | [R49] |

Skill rules:
- Detect the variety from the author sample or source text and never switch it silently.
- Keep internal consistency (do not mix "organize" and "colour" unless the source uses Oxford spelling).
- Never change spelling inside quotations, names or titles.

---

## 9. Writing-quality authorities: what to borrow and with what caution

**Orwell, "Politics and the English Language" (1946)** [R39]
- Six rules: avoid stale figures; short words over long; cut words; active over passive; everyday words over jargon; break any rule rather than write something barbarous.
- Critique categories: dying metaphors, verbal "false limbs" (operators), pretentious diction, meaningless words.
- *Use:* the false limbs and pretentious diction categories map directly onto B2 and A1/A2.
- *Caution:* rule 4 conflicts with corpus evidence that LLMs under-use agentless passives [R4]. Rule 6 is the important one.

**Pullum, "The Land of the Free and *The Elements of Style*" (2010)** [R40]
- Strunk & White's grammar advice is inaccurate and dogmatic, and the authors break their own rules (passives, adjectives).
- *Use:* a warning not to encode prescriptivist myths (bans on split infinitives, singular "they", sentence-initial "however") as humanizer rules.

**Pinker, *The Sense of Style* (2014)** [R41]
- I verified only the publisher description: cognitive-science-based style advice, the "curse of knowledge" (writers' difficulty imagining not knowing what they know), and separating usage myths from rules that improve clarity.
- *Use:* framing. The rewrite should restore what a reader needs, not just strip markers.

**US federal plain language (plainlanguage.gov now redirects to digital.gov)** [R42]
- Plain language is content "written for its specific audience". The Plain Writing Act of 2010 requires it for public content.
- I could only open the overview page; the detailed "writing for understanding" rules were not verified.

**European Commission, *How to write clearly*** [R43]
- Ten hints:
  1. Think before you write.
  2. Focus on the reader.
  3. Get your document into shape.
  4. KISS.
  5. Structure sentences.
  6. Cut excess nouns (verb forms are livelier).
  7. Be concrete, not abstract.
  8. Prefer active verbs and name the agent, but passives are fine when the agent is obvious.
  9. Beware of false friends, jargon and abbreviations.
  10. Revise and check.
- Framed as "hints, not rules", and available in 24 languages. This makes it the most useful **cross-lingual** clarity authority for this skill. Hint 9's warning about false friends between working languages is directly relevant to C6.

**Google developer documentation style guide** [R44, R45]
- Voice and tone: conversational, friendly, respectful, "knowledgeable friend". Avoid "please note", buzzwords, "simply / easy", figurative language, cultural references, and starting every sentence the same way. Read aloud. Use transitions where they help flow, but not where they make text stiff.
- Global audience: short sentences, active voice, simple words ("use" not "utilize / leverage"), avoid ambiguous "-ing" constructions, repeat words when it aids comprehension, keep terminology consistent.

**Microsoft Writing Style Guide** [R46]
- "Warm and relaxed, crisp and clear, ready to lend a hand".
- Get to the point fast; talk like a person (short everyday words, contractions, sentence-style capitalisation); simpler is better; prune excess words.
- *Caution:* this is a brand voice for UI and documentation, not a universal norm.

**GOV.UK style guide** [R47]
- The en-GB public-sector reference (Section 8). It avoids negative contractions, which is again a register decision.

**APA Style**
- Not used as a source: apastyle.apa.org pages returned empty content to the fetcher.
- The only APA fact used here (APA uses the serial comma) comes via [R51].
- Academic-register guidance should be verified directly before it is encoded.

---

## 10. References

### 10.1 Sources opened (all consulted 2026-12-07)

| # | Authors (year). Title. Venue | URL | Access level | Used for |
|---|---|---|---|---|
| R1 | Wikipedia editors (live page, as of 2026-12-07). Wikipedia:Signs of AI writing | https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing | Full page (3 passes) | Pattern taxonomy, caveats, reference list, historical and ineffective indicators |
| R2 | Wikipedia editors (live page). Wikipedia:WikiProject AI Cleanup | https://en.wikipedia.org/wiki/Wikipedia:WikiProject_AI_Cleanup | First ~100k characters | Project scope, WP:LLM policy context, "indistinguishable" caveat |
| R3 | Kobak, D., González-Márquez, R., Horvát, E.-Á., Lause, J. (2024 preprint; 2025 *Science Advances* 11(27)). Delving into LLM-assisted writing in biomedical publications through excess vocabulary | https://arxiv.org/abs/2406.07016 ; https://arxiv.org/html/2406.07016v5 | Abstract + full HTML (v5). Journal page returned 403 | Excess words and ratios, style vs content words, 13.5% lower bound, country/field variation |
| R4 | Reinhart, A., Markey, B., Laudenbach, M., Pantusen, K., Yurko, R., Weinberg, G., Brown, D. W. (2024 preprint; 2025 *PNAS* 122(8)). Do LLMs write like humans? Variation in grammatical and rhetorical styles | https://arxiv.org/abs/2410.16107 ; https://arxiv.org/html/2410.16107v2 | Abstract + full HTML (v2). PMC blocked by captcha | Biber-feature rates (participial clauses, nominalizations, passives), overused words, limitations |
| R5 | Juzek, T. S., Ward, Z. B. (2024 preprint; COLING 2025). Why Does ChatGPT "Delve" So Much? Exploring the Sources of Lexical Overrepresentation in LLMs | https://arxiv.org/abs/2412.11385 | Abstract only | Focal words; RLHF as a plausible cause |
| R6 | Juzek, T. S., Ward, Z. B. (2025). Word Overuse and Alignment in Large Language Models: The Influence of Learning from Human Feedback (BIAS 2025 @ ECML PKDD) | https://arxiv.org/abs/2508.01930 | Abstract only | LHF raters prefer texts with "delve"-type words |
| R7 | Liang, W., Izzo, Z., Zhang, Y., et al. (2024). Monitoring AI-Modified Content at Scale: A Case Study on the Impact of ChatGPT on AI Conference Peer Reviews (ICML 2024) | https://arxiv.org/abs/2403.07183 ; https://arxiv.org/html/2403.07183 | Abstract + first ~100k characters of HTML | 6.5-16.9% of review text modified; adjective shifts; convergence / homogenisation; deadline and "et al." correlates |
| R8 | Liang, W., Zhang, Y., Wu, Z., et al. (2024). Mapping the Increasing Use of LLMs in Scientific Papers | https://arxiv.org/abs/2404.01268 | Abstract only | Field differences (CS up to 17.5%), correlates. Context only |
| R9 | Liang, W., Yuksekgonul, M., Mao, Y., Wu, E., Zou, J. (2023). GPT detectors are biased against non-native English writers (*Patterns*, Cell Press) | https://arxiv.org/abs/2304.02819 ; https://arxiv.org/html/2304.02819v3 | Abstract + full HTML | 61.22% FPR on TOEFL essays; perplexity link; prompting effects |
| R10 | Sadasivan, V. S., Kumar, A., Balasubramanian, S., Wang, W., Feizi, S. (2023; TMLR). Can AI-Generated Text be Reliably Detected? | https://arxiv.org/abs/2303.11156 | Abstract only | Recursive paraphrasing, spoofing, AUROC / total-variation bound |
| R11 | OpenAI (2023). New AI classifier for indicating AI-written text (with 20 July 2023 update) | https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/ | Full page | 26% TPR, 9% FPR, limitations, withdrawal |
| R12 | Krishna, K., Song, Y., Karpinska, M., Wieting, J., Iyyer, M. (2023; NeurIPS 2023). Paraphrasing evades detectors of AI-generated text, but retrieval is an effective defense | https://arxiv.org/abs/2303.13408 | Abstract only | DetectGPT 70.3% to 4.6% under DIPPER |
| R13 | Mitchell, E., Lee, Y., Khazatsky, A., Manning, C. D., Finn, C. (2023; ICML 2023). DetectGPT: Zero-Shot Machine-Generated Text Detection using Probability Curvature | https://arxiv.org/abs/2301.11305 | Abstract only | Likelihood-based detection principle |
| R14 | Dugan, L., Hwang, A., Trhlik, F., et al. (2024; ACL 2024). RAID: A Shared Benchmark for Robust Evaluation of Machine-Generated Text Detectors | https://arxiv.org/abs/2405.07940 | Abstract only | Detectors fooled by attacks, sampling and repetition-penalty changes, unseen models |
| R15 | Russell, J., Karpinska, M., Iyyer, M. (2025; ACL 2025). People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text | https://arxiv.org/abs/2501.15654 | Abstract only | Expert readers' cues (vocabulary, formality, originality, clarity) |
| R16 | Padmakumar, V., He, H. (2023; ICLR 2024). Does Writing with Language Models Reduce Content Diversity? | https://arxiv.org/abs/2309.05196 | Abstract only | Homogenisation with InstructGPT, driven by model contributions |
| R17 | Agarwal, D., Naaman, M., Vashistha, A. (2024; CHI 2025). AI Suggestions Homogenize Writing Toward Western Styles and Diminish Cultural Nuances | https://arxiv.org/abs/2409.11360 | Abstract only | Cultural homogenisation (India / US, N=118) |
| R18 | Guo, Y., Shang, G., Vazirgiannis, M., Clavel, C. (2023; NAACL 2024 Findings). The Curious Decline of Linguistic Diversity: Training Language Models on Synthetic Text | https://arxiv.org/abs/2311.09807 | Abstract only | Diversity decline under recursive training |
| R19 | Sun, M., Yin, Y., Xu, Z., Kolter, J. Z., Liu, Z. (2025; ICML 2025). Idiosyncrasies in Large Language Models | https://arxiv.org/abs/2502.12150 | Abstract only | 97.1% model-family attribution; persists after rewriting and translation |
| R20 | Geng, M., Trotta, R. (2024). Is ChatGPT Transforming Academics' Writing Style? | https://arxiv.org/abs/2404.08627 | Abstract only | ~35% LLM-style CS abstracts |
| R21 | Geng, M., Trotta, R. (2025). Human-LLM Coevolution: Evidence from Academic Writing. Findings of ACL 2025, pp. 12689-12696 | https://aclanthology.org/2025.findings-acl.657/ | Abstract only | "delve" drop after being flagged; other words keep rising |
| R22 | Galpin, R., Anderson, B., Juzek, T. S. (2025). Exploring the Structure of AI-Induced Language Change in Scientific English. FLAIRS-38 | https://arxiv.org/abs/2506.21817 | Abstract only | Semantic clusters shift together; "important" declines |
| R23 | Yakura, H., Lopez-Lopez, E., Brinkmann, L., et al. (2024, rev. 2026). Empirical evidence of Large Language Model's influence on human spoken communication | https://arxiv.org/abs/2409.01754 | Abstract only | Humans adopt "delve", "meticulous" and similar words in podcasts; experiment N=496 |
| R24 | Druck, G., Paredes, J. L., Smith, E. (2026, 16 Sept). AI Tells. Graphite (industry research; the company sells SEO services) | https://graphite.io/five-percent/research/ai-tells | Full page | 2026 model tells: corrective framing ratios, em dash rates by model, MTLD, word length, exclamations, sentence-length variance, tell drift |
| R25 | Sharma, M., Tong, M., Korbak, T., et al. (2023). Towards Understanding Sycophancy in Language Models | https://arxiv.org/abs/2310.13548 | Abstract only | Sycophancy as a general trained behaviour |
| R26 | Zhou, K., Hwang, J. D., Ren, X., Sap, M. (2024; ACL 2024). Relying on the Unreliable: The Impact of Language Models' Reluctance to Express Uncertainty | https://arxiv.org/abs/2401.06730 | Abstract only | LMs under-express uncertainty; preference data biased against uncertainty |
| R27 | Guo, Y., Conia, S., Zhou, Z., Li, M., Potdar, S., Xiao, H. (2024; ACL 2025). Do Large Language Models Have an English Accent? Evaluating and Improving the Naturalness of Multilingual LLMs | https://arxiv.org/abs/2410.15956 | Abstract only | English-influenced lexis and syntax in French and Chinese output |
| R28 | Milička, J., Marklová, A., Cvrček, V. (2025; *Int. J. of Corpus Linguistics* 2026). Benchmark of stylistic variation in LLM-generated texts | https://arxiv.org/abs/2509.10179v2 ; https://arxiv.org/html/2509.10179v2 | Abstract + HTML results | Biber MDA shifts in English and Czech; base vs instruct; system-prompt effect |
| R29 | Wang, Y., Mansurov, J., Ivanov, P., et al. (2023). M4: Multi-generator, Multi-domain, and Multi-lingual Black-Box Machine-Generated Text Detection | https://arxiv.org/abs/2305.14902 | Abstract only | Poor generalisation to unseen domains and generators |
| R30 | GPTZero support (n.d., accessed 2026). How do I interpret burstiness or perplexity? | https://support.gptzero.me/hc/en-us/articles/15130070230551-How-do-I-interpret-burstiness-or-perplexity | Full page | Definitions; move to deep-learning classifier in autumn 2023 |
| R31 | Biber, D., Conrad, S. (2019). *Register, Genre, and Style*, 2nd ed., Cambridge University Press, ch. 1 excerpt | https://assets.cambridge.org/97811084/44088/excerpt/9781108444088_excerpt.pdf | Chapter 1 excerpt (PDF text extracted) | Register / genre / style definitions; functional, pervasive features; genre features at text edges |
| R32 | Dontcheva-Navratilova, O. (2016). Cross-Cultural Variation in the Use of Hedges and Boosters in Academic Discourse. *Prague Journal of English Studies* 5(1), doi 10.1515/pjes-2016-0009 | https://webkajl.pedf.cuni.cz/documents/journal/volume-5/PJES2016-0009.pdf | Full text (PDF extracted) | Hyland's interactive / interactional metadiscourse (secondary); hedge and booster rates, Anglophone vs Czech |
| R33 | Wikipedia editors. Metadiscourse | https://en.wikipedia.org/wiki/Metadiscourse | Full page | Background on hedges, boosters and attitude markers; pointers to Hyland 2007 and 2017. Background only |
| R34 | Zufferey, S., Degand, L. (2024). Mastering Connectives in a Second Language. In *Connectives and Discourse Relations*, Cambridge University Press, ch. 9, pp. 188-208 | https://www.cambridge.org/core/product/2899EB20655C0836430BEDE40280550E/core-reader | Full chapter (reader view) | L2 connector overuse, sentence-initial preference, Granger & Tyson 1996 (secondary) |
| R35 | Wikipedia editors. Cohesion (linguistics) | https://en.wikipedia.org/wiki/Cohesion_(linguistics) | Full page | Halliday & Hasan (1976) cohesive devices (secondary) |
| R36 | Wikipedia editors. Information structure | https://en.wikipedia.org/wiki/Information_structure | Full page | Given / new, topic / comment, focus; cross-linguistic marking (secondary). Background |
| R37 | Eder, M., Rybicki, J., Kestemont, M. (2016). Stylometry with R: A Package for Computational Text Analysis. *The R Journal* 8(1) | https://journal.r-project.org/archive/2016/RJ-2016-007/index.html | First ~100k characters | MFW features, Delta, culling, pronoun removal, sample sizes |
| R38 | Wikipedia editors. Stylometry | https://en.wikipedia.org/wiki/Stylometry | First ~100k characters | Writer invariant, typical features, limitations, adversarial stylometry (secondary) |
| R39 | Orwell, G. (1946). Politics and the English Language. *Horizon*; Orwell Foundation text | https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-works/politics-and-the-english-language/ | Full text | Six rules; critique categories |
| R40 | Pullum, G. K. (2010). The Land of the Free and *The Elements of Style*. *English Today* 26(2), 34-44 (author's site) | https://pullum.ppls.ed.ac.uk/LandOfTheFree.html | Full text | Critique of Strunk & White's dogmatism and inaccuracy |
| R41 | Pinker, S. (2014). *The Sense of Style*. Penguin / Allen Lane (publisher page) | https://www.penguin.co.uk/books/183573/the-sense-of-style/9781846145513/ | Publisher description only | Curse of knowledge; myths vs clarity rules |
| R42 | Digital.gov / GSA. Plain language guides (redirect target of plainlanguage.gov/guidelines) | https://digital.gov/guides/plain-language | Overview page only | Plain Writing Act 2010; guide structure |
| R43 | European Commission, DG Translation. *How to write clearly* (2015 edition record; text read from an earlier-edition English PDF copy hosted by the University of Craiova library) | https://op.europa.eu/en/publication-detail/-/publication/725b7eb0-d92e-11e5-8fea-01aa75ed71a1 ; https://biblio.central.ucv.ro/bib_web/bib_pdf/EU_books/0024.pdf | Publication record + full PDF text of a copy (edition with 2010 examples) | Ten hints; nominalisation and passive examples; 24 languages |
| R44 | Google. Developer documentation style guide: Voice and tone | https://developers.google.com/style/tone | Full page | Tone guidance; avoid filler; read aloud; transitions |
| R45 | Google. Developer documentation style guide: Writing for a global audience | https://developers.google.com/style/translation | Full page | Simple words, repeat words for clarity, avoid ambiguous -ing, idioms |
| R46 | Microsoft. Microsoft's brand voice: above all, simple and human (Microsoft Writing Style Guide; page updated 2026-10-15) | https://learn.microsoft.com/en-us/style-guide/brand-voice-above-all-simple-human | Full page | Voice principles; contractions; sentence-style capitalisation |
| R47 | GOV.UK / Government Digital Service. A to Z style guide | https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide/ | Full page | en-GB dates, times, quotes, abbreviations, contractions, -ise, collective nouns |
| R48 | Wikipedia editors. American and British English spelling differences | https://en.wikipedia.org/wiki/American_and_British_English_spelling_differences | First ~100k characters | Spelling table |
| R49 | Wikipedia editors. American and British English differences | https://en.wikipedia.org/wiki/American_and_British_English_differences | Full page (2 passes) | Collective nouns, dates, times, quotes, numbers |
| R50 | Wikipedia editors. American and British English grammatical differences | https://en.wikipedia.org/wiki/American_and_British_English_grammatical_differences | Full page | gotten, -t pasts, present perfect, shall, subjunctive, collective nouns |
| R51 | Wikipedia editors. Serial comma | https://en.wikipedia.org/wiki/Serial_comma | Full page | Style-guide positions (Chicago, APA, AP, OUP, Guardian, Economist, Times) |
| R52 | Wikipedia editors. Quotation marks in English | https://en.wikipedia.org/wiki/Quotation_marks_in_English | Full page | Single vs double; typesetters' vs logical quotation |

### 10.2 Attempted but not opened, or known only second-hand (not used as evidence)

- **Science Advances page for Kobak et al.** (https://www.science.org/doi/10.1126/sciadv.adt3813): HTTP 403. The arXiv version R3 was used instead.
- **PMC copy of Reinhart et al.** (https://pmc.ncbi.nlm.nih.gov/articles/PMC11874169/): captcha. The arXiv version R4 was used instead.
- **APA Style pages** (https://apastyle.apa.org/...): empty render. Not used.
- **Pullum, "50 Years of Stupid Grammar Advice"** (Chronicle of Higher Education, 2009): HTTP 403. R40 was used instead.
- **Hyland's primary works and Granger & Tyson (1996)**: cited only "via" R32 and R34. Hyland & Tse (2004), *Applied Linguistics* 25(2), was seen only in search results. The HKU repository and the Benjamins page failed (DNS error / 403).
- **Halliday & Hasan (1976), Mosteller & Wallace (1964), Burrows (2002), Lambrecht (1994)**: known only through R35, R36, R37, R38.
- **Studies cited by R1 that were not opened:** Cheng et al. 2025 (human detection), Fiedler & Döpke 2025, Dik et al. 2025 (GPTZero accuracy), Huang et al. (Wikipedia in the LLM era), Kousha & Thelwall 2025, Sussman & Carter 2025, Ju et al. 2025.
- **Press pieces cited by R1, not opened (paywalled, not research):** The Economist, "How to spot AI writing" (30 July 2026); Kriss, "Why Does A.I. Write Like ... That?" (NYT Magazine, 3 Dec 2025); Merrill et al. (Washington Post, 13 Nov 2025). Claims attributed to them here are only "as cited by R1".
