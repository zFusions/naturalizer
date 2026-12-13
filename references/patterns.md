# Cross-language pattern catalogue

Each pattern describes a **mechanism**, not a word list. Surface forms differ by language; the language profiles in `languages/` list the forms that are typical there. Examples below are illustrative, written for this skill, and drawn from several languages on purpose.

Strength scale:

- **strong**: one clear occurrence justifies an edit.
- **moderate**: act when it recurs or when the genre makes it out of place.
- **weak alone**: humans do this often; act only when several other signs are present in the same passage.

Evidence tags (see `principles.md`): `[D]` documented in research, `[C]` community observation (e.g. Wikipedia editors), `[H]` hypothesis of this project. Full source lists live in the project repository (`docs/SOURCES.md`); they are not needed at run time.

Contents: A. Staging (P01-P06) · B. Rhythm and shape (P07-P11) · C. Inflation (P12-P17) · D. Language fit (P18-P23) · E. Formatting (P24-P26) · F. Leftovers and reader (P27-P31) · G. Variety (P32)

---

## A. Staging instead of stating

### P01 Staged contrast ("not X but Y") - strong `[C]`
**Mechanism**: a negated half that nobody claimed makes the positive half sound larger. Adds weight, not information.
**Forms**: en "It's not just X, it's Y"; fr "Ce n'est pas seulement X, c'est Y", "Il ne s'agit pas de X mais de Y"; es "No se trata solo de X, sino de Y"; de "Es geht nicht nur um X, sondern um Y"; pt "Não é apenas X, é Y"; it "Non si tratta solo di X, ma di Y"; ja 「単なるXではなく、Yなのです」; zh 「这不仅仅是X，更是Y」; ko "단순한 X가 아니라 Y입니다"; also split across two sentences, and clipped tails ("..., no guessing").
**Keep when**: the negated half corrects a belief the reader actually holds, or both halves carry information ("not in March but in May").
**Fix**: state Y directly; if X says something ("rest is not just recovery" tells the reader rest is also recovery), keep X too, as a plain clause or a separate fact. Dropping X is a fidelity loss when X was a claim.

**Example** (en): Before: "It's not just a song, it's a statement." → After: "It's a statement."

### P02 Echo closer - strong `[C]`
**Mechanism**: a final sentence or paragraph restates what was just said, or names the lesson of an example the reader just read ("This shows the importance of...", fr "Cela montre bien l'importance de...", es "Esto demuestra la importancia de...", zh 「这充分说明了……」).
**Also**: "In conclusion / En conclusion / En resumen / Zusammenfassend / 総じて / 总之 / 결론적으로" summaries in texts too short to need one; the same closer after every section; dramatic one-line paragraphs.
**Keep when**: the closer adds a consequence or decision; long reports, academic papers and school or exam essays whose genre requires a conclusion that restates the thesis.
**Fix**: cut, or end on the last concrete fact or the actual decision.

**Example** (en): Before: "Caching cuts repeat work. That is the real win." → After: "Caching cuts repeat work."

### P03 Pseudo-profound framing - strong `[C]`
**Mechanism**: an ordinary point dressed as a hidden truth or aphorism ("At its core...", "The real question is...", "X is the language of Y"; fr "Au fond, la vraie question est...", "X, c'est le langage de Y"; de "Im Kern geht es um...").
**Fix**: replace with the specific claim.

**Example** (de): Before: "Im Kern geht es um die Frage, ob das Team sich anpasst." → After: "Die Frage ist, ob das Team sich anpasst."

### P04 Announcing instead of saying - strong `[C]`
**Mechanism**: the text announces that a point is coming instead of making it. "Let's dive in", "Here's what you need to know", "It is important to note that"; fr "Il est important de noter que", "Plongeons dans..."; es "Es importante destacar que", "Vamos a sumergirnos en..."; de "Es ist wichtig zu beachten, dass"; it "È importante sottolineare che"; pt "Vale ressaltar que" (see profile: partly native); ja 「〜について見ていきましょう」; zh 「值得注意的是」; ko "~에 대해 알아보겠습니다".
**Keep when**: a genuine warning in technical or safety text ("Note: this deletes data"). In some languages a short signpost is a normal register marker (see profiles, false positives).
**Fix**: delete the announcement and start with the content.

**Example** (fr): Before: « Il est important de noter que le remboursement prend 5 jours. » → After: « Le remboursement prend 5 jours. »

### P05 Arguing with no one - moderate `[C]`
**Mechanism**: the text rebuts an objection or rejects an option nobody raised ("This isn't about X", "Some might say...", "One might be tempted to..."; fr "Certains diront que..."; es "Algunos podrían pensar que...").
**Keep when**: the objection is attributed or real in context; the rejected option is one readers would weigh.
**Fix**: keep the claim, drop the strawman.

**Example** (en): Before: "I'm not saying the old system was bad; the new one just fits the workflow better." → After: "The new system fits the workflow better."

### P06 Generic opener - strong in articles and posts `[C]`
**Mechanism**: a first sentence that fits any topic. "In today's fast-paced world", "In the ever-evolving landscape of"; fr "Dans un monde en constante évolution", "À l'ère du numérique"; es "En el mundo actual", "En la era digital"; de "In der heutigen schnelllebigen Welt"; pt "No mundo atual"; it "Nel mondo di oggi"; zh 「在当今快速发展的时代」; ja 「現代社会において」; ko "오늘날 빠르게 변화하는 세상에서".
**Fix**: start with the first specific point.

**Example** (es): Before: "En el mundo actual, el teletrabajo gana adeptos cada día." → After: "El teletrabajo gana adeptos cada día."

---

## B. Rhythm and shape by rule

### P07 Forced triads - moderate `[C]`
**Mechanism**: items arrive in threes to sound complete (adjectives, nouns, examples, short sentences), whatever the content. "innovation, inspiration et excellence".
**Keep when**: there really are three things.
**Fix**: keep the items that carry distinct information; vary the structure.

**Example** (en): Before: "The workshop covers slide design, color theory, and storytelling." → After: "The workshop covers slide design and color theory."

### P08 Uniform rhythm - moderate `[D][C]`
**Mechanism**: sentences of similar length and shape, paragraphs built on the same template (topic sentence, three supports, recap), repeated sentence openings. Human prose varies more in sentence length; this is documented for English and plausible elsewhere, but language and genre norms differ (Japanese and Chinese expository prose can be quite regular).
**Keep when**: deliberate anaphora or rhythm; lists of instructions; legal and technical text where uniformity aids clarity.
**Fix**: merge, split, reorder; let paragraph length follow content.

**Example** (fr): Before: « Il a ouvert la porte. Il a allumé la lumière. Il a posé ses clés. » → After: « Il a ouvert la porte, allumé la lumière et posé ses clés. »

### P09 Punctuation habit applied everywhere - moderate, language-dependent `[C]`
**Mechanism**: one connector used for every relation, often the English em dash or the colon "reveal" ("The result: a 40% gain."). Writers choose punctuation by relation (cause, contrast, apposition).
**Language matters**: in French, Russian, Polish and Spanish the dash has native uses (French incises and dialogue, Russian copula dash "Москва — столица России", Spanish dialogue raya). In German and English it is common in journalism. Judge frequency and function against the language profile, never delete dashes by rule. If a voice sample uses dashes, keep its rate.
**Fix**: pick the punctuation that names the relation; keep native-grammar dashes.

**Example** (en): Before: "The result: a 40% gain. The cost: one migration. The risk: minimal." → After: "The result is a 40% gain, at the cost of one migration and with minimal risk."

### P10 Stacked hedging - weak alone `[D][C]`
**Mechanism**: qualifiers piled up ("could potentially possibly"; fr "pourrait éventuellement peut-être"; de "könnte unter Umständen möglicherweise"), usually unrelated to real doubt. The opposite (overconfident absolutes) also appears.
**Keep when**: the author's uncertainty is real; academic hedging that marks evidence strength; legal, medical and safety qualifications. Never strip a hedge that carries meaning.
**Fix**: one qualifier, at the right strength.

**Example** (fr): Before: « Cela pourrait éventuellement peut-être arriver. » → After: « Cela pourrait arriver. »

### P11 Redundancy and doublets - moderate `[C][H]`
**Mechanism**: the same idea said twice ("clear and concise", "each and every", fr "clair et précis", "véritable et authentique", es "claro y conciso"), a definition followed by a paraphrase of itself, a summary of the paragraph inside the paragraph.
**Keep when**: legal doublets that are terms of art; deliberate emphasis in speech-like text.
**Fix**: keep the more precise word or sentence.

**Example** (en): Before: "a clear and concise guide" → After: "a clear guide"

---

## C. Inflation and borrowed authority

### P12 Overused vocabulary clusters - moderate (strong in clusters) `[D]`
**Mechanism**: models over-use certain words relative to human text. For English, excess-vocabulary studies found sharp post-2023 increases for words such as "delve", "intricate", "showcase", "underscore", "pivotal", "meticulous". Other languages have their own clusters (see profiles). A single word is weak; three in a paragraph is strong.
**Keep when**: the word is the precise or technical term (robust statistics, key in a database, landscape in painting).
**Fix**: use the plain word that says exactly what is meant; do not replace with a synonym from the same cluster.

**Example** (en): Before: "This pivotal, meticulous approach will delve into the intricate landscape of the problem." → After: "This careful approach will examine the problem in detail."

### P13 Inflated significance and legacy - strong `[C]`
**Mechanism**: ordinary facts said to mark turning points, prove legacies or promise bright futures ("marking a pivotal moment", "leaves an indelible mark"; fr "marquant un tournant décisif", "laisse une empreinte indélébile"; es "marcando un hito"; de "ein Meilenstein"; zh 「具有里程碑意义」; ja 「大きな転換点となった」).
**Also**: stock "Challenges and future outlook" sections; "Despite these challenges, X continues to thrive".
**Fix**: keep the fact, drop the significance unless the source states it.

**Example** (fr): Before: « En 1987, la ville adopte cette mesure, marquant un tournant décisif dans son histoire. » → After: « En 1987, la ville adopte cette mesure. »

### P14 Promotional register - strong outside marketing `[C]`
**Mechanism**: tourist-brochure and press-release language in informative text ("nestled", "vibrant", "breathtaking", "rich heritage"; fr "niché au cœur de", "un véritable joyau", "riche patrimoine"; es "enclavado en", "una auténtica joya"; it "un vero gioiello"; de "ein wahres Juwel").
**Keep when**: the text is advertising and the user wants it to stay persuasive; then make it specific instead of generic.
**Fix**: say what the thing is and what it has.

**Example** (fr): Before: « Nichée au cœur du Vieux-Port, notre auberge est un véritable joyau. » → After: « Notre auberge se trouve dans le Vieux-Port. »

### P15 Vague attribution - strong `[C]`
**Mechanism**: unnamed authorities ("experts say", "studies show"; fr "selon les experts", "de nombreuses études montrent"; es "según los expertos"; de "Experten zufolge"; zh 「专家指出」) or a list of prestigious outlets in place of what was said.
**Fix**: if the text names the source elsewhere, attach it. Otherwise soften to what the text can support or flag it in notes. Never invent a source.

**Example** (en): Before: "Experts say the new policy has been a success." → After: "The ministry reports a 12% drop in complaints." (only when the text names that source; otherwise soften or flag in notes)

### P16 Copula avoidance - moderate `[C]`
**Mechanism**: "is/has" replaced by inflated verbs: en "serves as, stands as, boasts, features"; fr "se positionne comme, constitue, s'impose comme, se veut"; es "se erige como, se posiciona como, cuenta con"; pt "se destaca como, conta com"; de "fungiert als, stellt ... dar"; it "si configura come, vanta".
**Keep when**: the verb is the precise one (a judge constitutes a court; "constituer" in legal French).
**Fix**: use the plain verb.

**Example** (fr): Before: « La plateforme se positionne comme un acteur incontournable du marché. » → After: « La plateforme est un acteur du marché. »

### P17 Participle or gerund tails - strong when evaluative `[D][C]`
**Mechanism**: a participial clause bolted onto a fact to add unearned interpretation. In English, instruction-tuned models use present participial clauses several times more often than human writers, and nominalizations about twice as often (Reinhart et al., PNAS 2025): en "..., highlighting its importance"; fr "..., soulignant ainsi son importance", "..., témoignant de"; es "..., destacando su importancia", "..., lo que pone de manifiesto"; pt "..., evidenciando"; it "..., sottolineando". Common calque into Romance languages.
**Fix**: keep the fact; keep the interpretation only if the source supports it, as its own sentence. Where nouns stack up ("the implementation of the optimization of..."), turn the main one back into a verb.

**Do not** convert passives to actives by rule. The same study found models use agentless passives *less* than humans; academic, technical and administrative genres in many languages rely on them. Change a passive only when it hides an actor the reader needs.

**Example** (en): Before: "The palette resonates with the region's beauty, symbolizing the Gulf of Mexico." → After: "The temple is painted blue, green and gold, colors meant to evoke the Gulf of Mexico."

---

## D. Language fit

### P18 Translationese and calques - strong in non-English text `[D][C]`
**Mechanism**: English syntax, idioms or collocations rendered word for word. Examples: fr "faire du sens" (make sense; natural: "avoir du sens"), "adresser un problème" (address; natural: "traiter, régler"), "être en charge de" (overused; "s'occuper de, être responsable de"); es "tomar lugar" (take place; natural: "tener lugar"), "aplicar para un trabajo" (apply; es-ES "solicitar", though "aplicar" is common in some American varieties: check the profile); de "Sinn machen" (widely used now, but "Sinn ergeben/haben" is the traditional form: weak); pt "fazer sentido" (native, not a calque!); it "fare senso" (calque; natural: "avere senso"). Also English word order of adjectives, overuse of the passive where the language prefers active or impersonal forms, possessives where the language uses articles ("I raised my hand" -> fr "j'ai levé la main", not "ma main").
**Keep when**: the loanword or structure is established in the variety (check the profile), or the author uses it deliberately.
**Fix**: use the native construction.

**Example** (fr): Before: « Il faut adresser ce problème rapidement. » → After: « Il faut régler ce problème rapidement. »

### P19 Register mismatch - strong `[H][C]`
**Mechanism**: the text's formality does not fit its situation: corporate prose in a chat message, slang in an academic abstract, "Dear Sir or Madam" in a Discord reply, Japanese 敬語 levels mixed within a message, tu and vous alternating.
**Fix**: align with the dominant register the author chose and the genre expects. Never change the address form the author chose unless it is inconsistent; then use the majority form.

**Example** (fr): Before: « Salut ! Pouvez-vous me confirmer le rendez-vous de demain ? Merci d'avance ! » → After: pick one address form and keep it (« Salut ! Tu peux me confirmer le rendez-vous de demain ? » or the vous form throughout)

### P20 Wrong typography for the language - moderate `[D]`
**Mechanism**: English punctuation conventions in another language: straight or English quotes in French (should be « » with spaces), missing non-breaking space before French ; : ! ?, English decimal points in a comma-decimal locale, half-width punctuation in Chinese or Japanese, missing inverted ¿ ¡ in Spanish, title case headings in languages that use sentence case.
**Keep when**: the target format (code, CSV, markdown for a specific site) or the author's consistent habit uses something else; casual chat where people often skip typographic niceties. Do not "fix" typography in informal messages.
**Fix**: use the language's standard, consistently, in edited passages.

**Example** (fr): Before: `Une question? Écrivez-nous: support@exemple.fr` → After: `Une question ? Écrivez-nous : support@exemple.fr` (non-breaking spaces before ? and :)

### P21 Unidiomatic collocation - moderate `[H]`
**Mechanism**: grammatical but unusual word combinations: a verb or adjective that a native speaker would not pair with that noun. Often the result of translating from an English plan.
**Fix**: use the collocation natives use; check the profile's examples.

**Example** (en): Before: "We discussed about the budget." → After: "We discussed the budget."

### P22 Synonym cycling - weak alone `[C]`
**Mechanism**: the same entity renamed in each sentence (the city, the metropolis, the urban center) to avoid repetition. Wikipedia editors now classify this as also common in human writing; school writing in some languages (French, Italian) teaches avoiding repetition.
**Fix**: only when the variation causes ambiguity; prefer a pronoun or the plain repeated noun.

**Example** (en): Before: "Lyon is beautiful. The metropolis offers great food. This urban center also has parks." → After: "Lyon is beautiful and has good food and parks."

### P23 Uniform politeness formulas - moderate in messages `[C][H]`
**Mechanism**: stock openings and closings that do not match the relationship ("I hope this email finds you well", fr "J'espère que ce message vous trouve en bonne santé" (calque), es "Espero que este correo te encuentre bien" (calque)).
**Keep when**: the formula is native and fits (fr "Je vous prie d'agréer..." in a formal letter; ja business email 「お世話になっております」 is standard, not a tell).
**Fix**: native formula of the right formality, or none.

**Example** (fr): Before: « J'espère que ce message vous trouve en bonne santé. Je vous écris au sujet de votre commande. » → After: « Je vous écris au sujet de votre commande. »

---

## E. Formatting by rule

### P24 Decorative bold and labelled lists - strong in prose genres `[C]`
**Mechanism**: bold on random phrases; every bullet starts with a bold label and colon; lists replace connected reasoning.
**Keep when**: reference documentation, UI labels, documents whose format requires it.
**Fix**: prose for reasoning, lists for real enumerations, no decorative bold.

**Example** (en): Before: "- **Speed:** pages load faster. - **Security:** data is encrypted. - **Design:** the interface is cleaner." → After: "The update makes pages load faster, encrypts data, and cleans up the interface."

### P25 Headings and emojis by rule - moderate `[C]`
**Mechanism**: headings in a short message, title case in languages that do not use it, emojis as bullet markers, horizontal rules between sections.
**Fix**: match the genre; remove decoration that carries no meaning.

**Example** (en): Before: "## 🚀 Launch Phase: The Q3 Rollout" → After: "## Launch phase" (sentence case, no emoji)

### P26 Markdown where none is rendered - moderate `[C]`
**Mechanism**: asterisks and pound signs in an email, a Word document, a chat that does not render markdown.
**Fix**: plain formatting for the target.

**Example** (en): Before (in an email): "Run `npm install` **then** restart the service" → After: "Run npm install, then restart the service"

---

## F. Leftovers and the wrong reader

### P27 Chatbot residue - strong everywhere `[C]`
**Mechanism**: assistant wrappers left in the text: "Certainly! Here's...", "I hope this helps", "Let me know if you'd like...", "Great question!"; fr "Bien sûr ! Voici...", "N'hésitez pas si vous avez d'autres questions"; es "¡Claro! Aquí tienes..."; de "Gerne! Hier ist..."; zh 「当然可以！以下是……」, 「希望对你有帮助」; ja 「もちろんです！」, 「お役に立てれば幸いです」; ko "물론입니다!", "도움이 되셨길 바랍니다".
**Keep when**: the text is a real email or customer-service reply where a closing offer or thanks is expected; then keep the move and make it plain or specific ("N'hésitez pas à me contacter" in a French business email is a normal closing, not residue).
**Fix**: remove the wrapper, keep the content.

**Example** (de): Before: "Natürlich! Hier sind die Schritte zur Einrichtung. Ich hoffe, das hilft!" → After: "Hier sind die Schritte zur Einrichtung."

### P28 Knowledge-limit disclaimers and gap-filling guesses - strong `[C]`
**Mechanism**: "As of my last update", "While specific details are limited", "not widely documented", "it is likely that she grew up..."; equivalents in all languages. Often combined with overconfident claims elsewhere in the same text: throwaway caution next to unhedged assertions.
**Fix**: state what is known; cut the speculation. Never replace it with invented facts.

**Example** (en): Before: "While specific details are limited, she likely grew up in a middle-class household." → After: "The sources say nothing about her early life."

### P29 Writing about the text - moderate `[C]`
**Mechanism**: the text describes itself ("This article will explore", "In this section we will see", fr "Dans cet article, nous allons voir", es "En este artículo veremos"), its method or its layout.
**Keep when**: academic papers and long documents where a roadmap helps; README sections that explain navigation.
**Fix**: start with the content.

**Example** (en): Before: "In this section we will see how caching works in Next.js." → After: "Next.js caches data at several layers: request memoization, the data cache, and the router cache."

### P30 Re-explaining what the reader knows - moderate in replies `[C]`
**Mechanism**: a reply rebuilds context the other person supplied, burying the answer at the end.
**Fix**: lead with the answer or decision; keep only reasoning the reader lacks. Act only when the conversation context is visible.

**Example** (en): Before: "You're right that this is a workaround. The real fix is in MergeService, which should update pipeline_id with parent_id. I checked QA: 123 merges, 6 rows wrong. I'd rather open a separate ticket." → After: "Agreed, it's a workaround. The fix is in MergeService: it should set pipeline_id from parent_id. QA shows 123 merges, 6 rows wrong. I'd rather open a separate ticket." (answer first, facts kept)

### P31 Empty personalisation - moderate `[H]`
**Mechanism**: generic warmth or enthusiasm without content ("I'm thrilled to share", "Excited to announce" in every post; fr "Je suis ravi de partager"; es "Me complace compartir").
**Keep when**: the author's own register on that platform, but keep the *news and the stance*, not necessarily the wrapper. On LinkedIn, "Nous sommes ravis d'annoncer" / "I'm thrilled to announce" is itself the pattern (P31); state the news directly and keep the author's enthusiasm in the content, not in the formula.
**Fix**: lead with the news.

**Example** (en): Before: "I'm thrilled to announce that we just crossed 1,000 users!" → After: "We crossed 1,000 users this week."

---

## G. Variety

### P32 Variety leakage - strong when the variety is established `[D]`
**Mechanism**: forms of a dominant variety slip into a text written in another one, because models are trained mostly on the dominant variety: Brazilian forms (você as default, "estou fazendo", proclisis "me disse", "ônibus, time, celular") in a European Portuguese text; peninsular "vosotros", "ordenador", "coche" in a Mexican text, or neutral/peninsular levelling of Mexican wording; American spelling in a British text; Modern Standard Arabic replacing a dialect the author wrote in; simplified-character vocabulary in a traditional-character text.
**Keep when**: the author mixes varieties consistently (e.g. a Brazilian living in Lisbon writing informally), or the text is too short to establish a variety.
**Fix**: bring stray forms back to the variety the rest of the text establishes. Never convert the whole text to another variety. In your own rewrite, check that you did not introduce leakage.

**Example** (pt-PT): Before (in a European Portuguese text): "Você está fazendo isso errado, eu acho." → After: "Estás a fazer isso mal, acho eu." (tu + gerundio pessoal, matching the rest of the text)

---

## Not patterns (do not "fix")

- The scaffold a genre requires: the five-paragraph school essay with its announced parts and concluding restatement, IMRaD sections in a paper, the moves of a eulogy or a wedding speech.
- Voice details a careful writer keeps on purpose: a specific, unusual detail; mixed feelings or unresolved tension; dated references that map to a time and place; a first-person choice the writer can explain; a genuine aside, parenthetical or self-correction.
- Typos and fragments in casual chat, regional and dialectal forms, non-native features that do not hinder understanding, unless correction is requested.
- Genre conventions: academic hedging, legal doublets, formal letter formulas, Japanese business keigo, German Nominalstil in administrative text, French formal "nous" in academic writing.
- A quotation, a title, a proper name, or a passage that discusses a phrase rather than uses it.
- Text written before late 2022 is not model output; it may still have style problems, but do not describe them as AI patterns.
