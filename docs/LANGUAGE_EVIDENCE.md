# Language evidence for the multilingual humanizer

Status: research dossier, consulted 2026-12-07. Purpose: give each language profile of the skill an evidence base for (a) LLM-writing tells that are specific to that language, (b) native conventions a rewriter must preserve, and (c) false positives a naive rewriter would "fix" wrongly. The goal of the skill is natural, idiomatic text that keeps meaning and voice. It is not detector evasion, and nothing here should be used as a detector.

## How to read this file

Tags on each tell:

- **DOCUMENTED**: measured in a corpus study or peer-reviewed / conference paper that I opened (at least the abstract and the relevant result).
- **COMMUNITY**: listed by a Wikipedia project page, a university guide, an editor, a newsroom, or a practitioner blog that I opened. Observational, not measured (unless stated).
- **HYPOTHESIS**: my own inference or general linguistic knowledge, not backed by a source opened in this pass. Treat as a candidate rule to test.

Confidence (high / medium / low) is my judgement of how safely the skill can act on the item.

Source access notes: "full" = page or PDF read; "excerpt" = only the abstract or a search-engine extract of the relevant passage was read. Reference numbers in square brackets point to the numbered list at the end.

Typographic note for this file: in English prose the em dash character is written as "U+2014" to keep this document unambiguous. The actual character appears only inside native-language samples where it is correct punctuation (Russian тире, Chinese/Japanese 破折号 "——") and in one original Chinese reference title.

### Cross-cutting findings (apply to every profile)

1. **English interference is the main mechanism, not "AI words".** Studies on German [37], Italian [92][93][94], French and Dutch [27], Russian [79][81], Arabic [101] and Chinese [68] all find calques, English word order, or English punctuation habits in LLM output. A translated English "AI vocabulary" list is the wrong tool: the pt.wikipedia essay explicitly warns that English lexical results do not transfer automatically to Portuguese [6].
2. **Variety collapse.** Models drift to the dominant variety: pt-BR over pt-PT [45][46][47], MSA over Arabic dialects [100], and a reduced set of Spanish varieties under implicit cues [36]. A humanizer must lock the target variety, not just the language.
3. **Register flattening.** LLM revision pushes texts toward a neutral, formal, "standard" register (German learner WhatsApp message turned into an email [42]; Chinese "safe vocabulary" [63]; Japanese 「です・ます」 uniformity [55][60]). Preserving the source register is as important as removing tells.
4. **Model-specific and time-specific tells.** Japanese [51], Chinese [64] and Korean [76] studies show tells differ by model and change across versions (one Chinese study measured dash density dropping by an order of magnitude within months [64]). Fixed blacklists go stale.
5. **Many "tells" are legitimate in some genre.** Every Wikipedia page consulted warns against using surface signs as proof [2][4][6][7][8]. Several community tests show popular rules flag correct human text [62][64].

---

## 1. Wikipedia editions: equivalents of "Signs of AI writing" and "WikiProject AI Cleanup"

Method: interlanguage links of the English pages were pulled from the MediaWiki API on 2026-12-07 [1]; then each target-language wiki was searched (project namespace) for pages not linked via Wikidata.

| Wiki | "Signs of AI writing" equivalent | Cleanup project | Language-specific content? |
|---|---|---|---|
| fr | **Aide:Identifier l'usage d'une IA générative** [2] (help page, original, not a translation) | **Projet:Observatoire des IA** [3] | Yes, short and original (typography, structure, sources) |
| de | **Wikipedia:Anzeichen für KI-generierte Inhalte** [4] (started as translation of en, 2025-09, since adapted) | **Wikipedia:WikiProjekt KI** (exists; content not reviewed) | Yes, rich: German calques, Partizip I, Gedankenstrich, Genderzeichen, Fazit |
| pt | **Wikipédia:Sinais de texto gerado por inteligência artificial** [6] (translation and adaptation of en) | none linked | Partly: section on translation and Portuguese varieties; warning that English word lists do not transfer |
| ru | **Википедия:Признаки сгенерированности текста** [7] (essay, referenced by speedy-deletion rule C7) | none linked | Yes: деепричастные обороты, канцелярит, synonym cycling, тире abuse |
| zh | **Wikipedia:AI生成文的特徵** [8] | **WikiProject:人工智能清理** [9] (placeholder created 2026-09-29, work delegated to 機器生成內容維護專題) | Yes: Chinese word list (穩穩地, 接住, 至關重要...), 破折號, 「這不是……而是……」 |
| fi, he, sr, th | exist (not reviewed, out of scope) | fi has one | n/a |
| es | **No signs page.** Policy **Wikipedia:Redacción con modelos de lenguaje grandes** (WP:NOIA, adopted by 2026 vote) [10] and convention **Wikipedia:Comunicación mediante mensajes generados por inteligencia artificial** [11] | none | Only a general remark: AI messages are "con mucha pulcritud formal y llenos de lugares comunes" [11] |
| it | **No signs page.** Guideline **Wikipedia:Intelligenza artificiale** (WP:IA / WP:LLM) [12]; identification relies on hallucination checks | none | No stylistic list. A Bar discussion (2025-12-29) [13] pastes a real Italian ChatGPT answer showing bold, "---" rules, numbered headings, spaced U+2014 dashes, curly apostrophes |
| nl | **No signs page.** Brainstorm **Wikipedia:Wikiproject/AI/AI-slop** [14] (project started Oct 2026) | Wikipedia:Wikiproject/AI | Short list: unedited dump, no sources, "vetgedrukte teksten en gedachtenstreepjes", weasel words, only promotional/enthusiastic text |
| ja | **No signs page.** Guideline **Wikipedia:生成AIの利用** [15]; village-pump thread asks why jawp has no AI Cleanup project [16] | none | None |
| ko | **No signs page.** Information page **위키백과:인공지능** [17] | none | None |
| pl | **No signs page.** Proposed guideline **Wikipedia:Zalecenia zastosowania narzędzi SI w polskiej Wikipedii** [18] | none | None |
| ar | **No signs page.** Proposed guideline **ويكيبيديا:الذكاء الاصطناعي التوليدي** [19] | none | None (content-level only: fabricated sources, "أسلوب غير موسوعي") |

Practical consequence: only fr, de, pt, ru and zh have a community-maintained, language-aware list. For es, it, nl, ja, ko, pl and ar the Wikipedia layer gives nothing language-specific; evidence must come from research and practitioners.

---

## 2. fr-FR (French, France)

**Variety:** metropolitan French. Note Quebec differences where relevant (OQLF).

**Sources consulted:** fr.wikipedia help page [2] and project [3] (full); Labbé, Labbé & Savoy 2024, ChatGPT vs French presidential speeches [20] (abstract); Journal du Net 2025 [21] (full); Next.ink 2023 [22] (full); Rigouts Terryn & de Lhoneux 2024 (French and Dutch LLM output, English influence) [27] (excerpt incl. results); OQLF spacing table [23] (full); Wiktionnaire typography convention [24] (full); Académie française "Dire, ne pas dire" anglicisms entry [25] (full); FranceTerme [26] (home page).

### Documented / reported AI-writing tells

| Tell | Mechanism | Tag | Conf. |
|---|---|---|---|
| Nominal, standardised style: overuse of nouns, possessive determiners, numbers; underuse of verbs, pronouns, adverbs; overuse of *devoir*, *continuer*, *nous*; underuse of *être*, *vouloir*, *falloir* [20] | Genre-generic "speech" template; nominalisation | DOCUMENTED (one genre: New Year addresses) | medium |
| English words/phrases and literal idiom transfers in French output; GPT-4 French had a high share of English items not generally used in French; example calque *si vous ne pouvez pas les battre, alors rejoignez-les* [27] | English interference | DOCUMENTED (small corpus, news domain) | high |
| Inconsistent quotation marks in one text (French « » mixed with English " ") [27] | Mixed training typography | DOCUMENTED | high |
| Signposting/hedging openers: *il est important de noter*, *en conclusion*, *comme nous l'avons vu*, *il est crucial de comprendre*, *plonger dans les détails* [21] | Calque of "it is important to note", "delve into"; ranking was built on the English interface and only said to "resemble" French | COMMUNITY | medium |
| Chatbot residue: *en tant qu'IA*, *Je suis désolé, je ne peux pas...*, *Pouvez-vous reformuler votre demande ?* [22] | Copy-paste of assistant turns | COMMUNITY | high (when present) |
| Sections of 1-3 paragraphs, question-form headings, final "Conclusion" or "Héritage" section, heavy bullets, bold, tables, U+2014 dashes [2] | Chat formatting habits | COMMUNITY (fr.wiki) | medium |
| Superfluous capitals in headings (English Title Case) [2] | English typography | COMMUNITY | high |
| Bold+italic emphasis on words, "langue de bois", promotional and "politiquement correct" tone, empty stereotypes [2] | RLHF politeness and promotional training data | COMMUNITY | medium |
| Heterogeneous style: perfect passages next to error-ridden ones [2] | Partial pasting | COMMUNITY | medium |
| *Dans un monde en constante évolution*, *véritable*, *crucial*, *En somme* | Not found in any opened French source in this pass | HYPOTHESIS | low |

Note on calques: *impacter* is a long-standing purist target; I did not open the specific Académie fiche, so the skill should rely on the general Académie stance [25] and FranceTerme recommended terms [26] rather than a word list. Tag: HYPOTHESIS for any specific word.

### Native conventions to preserve

- Spacing: France usage places a non-breaking space before `:` `;` `!` `?` and inside « » (Wiktionnaire convention [24]). OQLF (Quebec) puts a non-breaking space before `:` and inside « », but **no space (or optional thin space) before `;` `!` `?`** [23]. A fr-FR rewrite must not apply the Quebec rule, and vice versa. On social media, OQLF tolerates omission when a non-breaking space cannot be typed [23].
- Quotation marks: « » with inner spaces as the primary form; English " " only as a secondary form [24].
- `%` and currency: non-breaking space before (`37,83 $`, `50 %`) [23][24].
- Apostrophe: Wiktionnaire prefers the typographic ’ (U+2019) [24]. See false positives.
- Decimal comma, space as thousands separator (general French practice; HYPOTHESIS for the skill, not sourced here).
- Address: *tu/vous* must be preserved exactly; mixing is a defect (HYPOTHESIS, general knowledge).
- Anglicisms: official bodies (Académie française [25], FranceTerme [26]) recommend French equivalents; tech registers (hosting, dev) legitimately keep many English terms. Do not francise established jargon in technical text.

### False positives

- **Curly apostrophe ’**: fr.wikipedia lists "apostrophes typographiques" as an AI sign [2] only because the wiki's own convention is the straight apostrophe; in edited French typography ’ is the preferred form [24]. Never "fix" ’ to ' outside Wikipedia contexts.
- **Tiret cadratin**: listed as a sign on fr.wiki [2], but U+2014 is a normal French mark for incises and dialogue; only density and English-style use (dash replacing a colon or comma in every sentence) is suspicious.
- **Formal letter formulas** (*Je vous prie d'agréer...*, *Veuillez agréer...*) are genre-mandatory in French correspondence (HYPOTHESIS, general knowledge; not sourced).
- **Machine translation** produces LLM-like defects; fr.wiki lists it as a confusion risk [2].
- **Nominal style** is normal in administrative and legal French; [20] measured one genre only.

### Illustrative example pairs (written by the researcher, not quoted)

1. Unnatural: « Dans le paysage numérique actuel, il est important de noter que la sauvegarde joue un rôle crucial dans la sécurité de vos données. »
   Natural: « Sans sauvegarde hors site, une seule panne de disque peut vous faire perdre vos données. »
2. Unnatural (English typography): `Une question? Écrivez-nous: "support@exemple.fr"`
   Natural (fr-FR): `Une question ? Écrivez-nous : « support@exemple.fr »` (non-breaking spaces before ? and :, and inside the guillemets).
3. Unnatural (heading): « Comment Choisir Le Bon Serveur Pour Votre Projet »
   Natural: « Comment choisir le bon serveur pour votre projet »

**Overall evidence level: partial.** Good community source (fr.wiki) and two corpus studies, but French phrase-level tells are mostly journalistic lists derived from English.

---

## 3. es-ES (Spanish, Spain)

**Sources consulted:** es.wikipedia policy [10] and convention [11] (full); Alonso Simón et al. 2024, RAEL, GPT-3.5/GPT-4 vs human Spanish (ROBOT-TALK corpus) [28] (full PDF); ENTER.CO 2025 on ChatGPT orthography errors per RAE norms [29] (full); RAE DPD *vosotros* [30], DPD *números* [31], Ortografía on the decimal separator [32] (full); Mayor-Rocher et al., "Do LLMs distinguish Spanish varieties?" [33] (abstract); Martínez et al. 2025 dialect dataset [34] (full); Oliver 2026, MT fine-tunes for es_ES vs es_419 [35] (excerpt with results table); Hwang & Lee 2026, GPT-5 and Spanish varieties [36] (abstract).

### Documented / reported AI-writing tells

| Tell | Mechanism | Tag | Conf. |
|---|---|---|---|
| More adjectives and more distinct adjectives than humans; fewer adverbs and pronouns (frequency and variety) [28] | Descriptive "polish", nominal style | DOCUMENTED (n=180, 3 genres) | high |
| Lower lexical richness (TTR) than humans [28] | Repetition of safe vocabulary | DOCUMENTED | medium |
| Fewer punctuation marks overall (quotes, colons, commas, parentheses, semicolons, slashes, hyphens) **but more full stops**, i.e. more and shorter sentences per text [28] | Simple sentence segmentation | DOCUMENTED | high |
| Slightly more canonical SVO order (GPT-3.5, low significance) [28] | English-like linearisation | DOCUMENTED (weak) | low |
| Orthography slips against RAE norms: drops opening ¿ in question-form headlines and the accent on *cómo/cuándo*; puts the period inside closing quotes; writes *súper* separate; accents *guion*; writes *jajaja* as one string [29] | English punctuation transfer, outdated norms | COMMUNITY (a grammar YouTuber via ENTER.CO) | medium |
| AI messages are formally immaculate and "llenos de lugares comunes" [11] | Generic phrasing | COMMUNITY (es.wiki) | medium |
| *En resumen*, *cabe destacar*, overuse of *fundamental* | No opened Spanish source measured them; [28]'s earlier work lists discourse markers as a discriminative category without frequencies | HYPOTHESIS | low |
| Default to Peninsular Spanish forms: Peninsular is the variety best identified by all tested models [33]; under implicit cues GPT-5 suppresses several varieties while generating all of them on explicit request [36] | Data imbalance and alignment | DOCUMENTED | medium |

### Native conventions to preserve

- Opening ¿ and ¡ are mandatory in running text (RAE norm cited in [29]; headlines may omit the marks, accents must stay).
- Plural informal address: **vosotros** in most of Spain; **ustedes** in the Americas, the Canary Islands and western Andalusia [30]. An es-ES casual text addressed to a group should normally use *vosotros* forms (*podéis*, *tenéis*).
- *usted/ustedes* for formal address in both Spain and America [30].
- Numbers: comma or point are both valid decimal separators "según las preferencias de cada zona o país" [31]; Ortografía 2010 recommended the point to promote unification [32]. Thousands: thin space only, never point or comma; four-digit numbers usually unspaced (2458); years, pages, postal codes never take separators [31]. Spain in practice uses the decimal comma (HYPOTHESIS; RAE only says it varies by country).
- Period after closing quotation marks: «...». (rule reported in [29]).

### False positives

- *usted* in Spain is correct for formal address; do not convert to *tú* to "sound natural".
- Short sentences and many full stops are normal in journalism; [28] found the news genre the hardest to separate.
- Discourse markers (*además*, *sin embargo*) are normal in academic Spanish; only density and paragraph-initial repetition are suspicious.

### Illustrative example pairs (researcher-written)

1. Unnatural (es-ES casual, group): «Ustedes pueden descargar la app en su celular y activar la cuenta.»
   Natural: «Podéis descargar la app en el móvil y activar la cuenta.»
2. Unnatural: «Es fundamental destacar que esta solución juega un rol clave en la optimización del rendimiento.»
   Natural: «Con esta solución, las páginas cargan más rápido.»
3. Unnatural headline: «Como elegir un servidor?»
   Natural: «¿Cómo elegir un servidor?»

**Overall evidence level: partial.** One solid quantitative study [28] and good variety research; no Spanish Wikipedia signs list and no measured phrase list.

---

## 4. es-MX (Spanish, Mexico)

**Sources consulted:** same as es-ES, especially [30][33][34][35][36].

### Documented / reported tells

| Tell | Mechanism | Tag | Conf. |
|---|---|---|---|
| Leakage of Peninsular forms into Mexican targets (*vosotros*, *ordenador*, *coche*, *móvil*, *zumo*, *aparcamiento*): the varieties differ on exactly these items (phone, computer, juice, parking lot were the test items in [35]) and models default toward better-represented varieties [33][36] | Variety imbalance | DOCUMENTED for the bias; HYPOTHESIS for the exact leaked words | medium |
| Mexican lexical markers present but "tokenistic": GPT-5 Mexican output had the highest lexical predictability but no stylistic differentiation [36] | Shallow localisation (swap nouns, keep Peninsular/neutral syntax) | DOCUMENTED (abstract only) | medium |
| Over-neutral "español general" | Alignment toward a pan-Hispanic standard | HYPOTHESIS | medium |

### Native conventions to preserve

- **ustedes** for all plural address, formal and informal [30]; no *vosotros* verb forms.
- Mexican lexical and morphosyntactic choices: *pararse* for "stand up" (vs Peninsular *levantarse*), exhortative enclitic *córrele* [34]; *computadora*, *celular*, *carro*, *estacionamiento* (HYPOTHESIS, standard knowledge, consistent with [35]'s test design).
- Decimal point is common in Mexico (HYPOTHESIS; RAE only says the choice varies by country [31]).

### False positives

- *ustedes* in informal group address is correct in Mexico; never "correct" to *vosotros*.
- Anglicisms common in Mexican tech and business speech are not automatically AI tells (HYPOTHESIS).
- Diminutives and *le* enclitics (*ándale*, *córrele*) are native, not errors [34].

### Illustrative example pairs (researcher-written)

1. Unnatural: «Coged el ordenador y aparcad el coche en el aparcamiento.»
   Natural: «Tomen la computadora y estacionen el carro en el estacionamiento.»
2. Unnatural (shallow localisation): «Vale, vuestra computadora ya está lista.»
   Natural: «Listo, su computadora ya quedó.»

**Overall evidence level: partial** (strong on variety bias, nothing measured on Mexico-specific AI phrasing).

---

## 5. de-DE (German, Germany)

**Sources consulted:** de.wikipedia signs page [4] (full); Valentinelli 2026, English interference in AI German (word order, Vorfeld) [37] (excerpt incl. results); Sun & Li 2025, AI vs L1/L2 German essays [38] (abstract); PMU Salzburg wiki "Merkmale KI-generierter Inhalte" [39] (excerpt); Kepser 2023, Univ. Bremen, KI-Text in Prüfungsarbeiten [40] (excerpt); t3n 2026 [41] (excerpt); TUM Sprachenzentrum newsletter 2026 [42] (excerpt); Irrgang et al. 2024 KONVENS [43] (abstract); Duden on Anführungszeichen [44] (full).

### Documented / reported AI-writing tells

| Tell | Mechanism | Tag | Conf. |
|---|---|---|---|
| Subject-first (SVO-like) main clauses 64.3% vs 45.5% in human newspaper text; less use of the Vorfeld for non-subjects; reduced syntactic variety [37] | English linear order | DOCUMENTED | high |
| Premature closing of the sentence bracket / unmotivated extraposition (*...analysieren, was es bedeutet für die Zukunft*; *ist geprägt von Unsicherheit*) [37] | English "is shaped by" continuity | DOCUMENTED (qualitative) | high |
| More formal: frequent nominalisations and more conjunctions than human essays [38] | Academic template | DOCUMENTED | medium |
| Calqued assistant phrases: *Ich hoffe, das hilft*, *Natürlich!*, *Sicherlich!*, *Möchten Sie...*, *lassen Sie mich wissen*, *detailliertere Aufschlüsselung*, *hier ist ein*; letter-style *Ich hoffe, diese Nachricht erreicht Sie wohlauf* [4] | Direct translation of English chatbot phrases | COMMUNITY (de.wiki) | high |
| Editorial commentary *es ist wichtig zu beachten/bemerken*, *es ist bemerkenswert* [4]; openers *Es ist wichtig zu beachten, dass...*, *Vor diesem Hintergrund...*, *Grundsätzlich lässt sich festhalten...* [39] | Over-signposting | COMMUNITY | medium |
| Mechanical connectors *darüber hinaus*, *zusätzlich*, *außerdem*, *ferner* [4] | Over-signposting | COMMUNITY | medium |
| Section-final summaries *zusammenfassend*, *abschließend*, *insgesamt*, a closing "Fazit" section [4]; "Closer" even after short chapters [40] | Chat answer template | COMMUNITY | high |
| Partizip-I chains (*gewährleistend*, *hervorhebend*, *widerspiegelnd*) [4] | Calque of English -ing participial clauses | COMMUNITY | high |
| *nicht nur ..., sondern auch*, *Es geht nicht nur um ...* parallelisms; tricolons [4]; *Wenn, dann* and *Nicht nur, sondern auch* frames [41] | Rhetorical template | COMMUNITY | medium |
| Promotional set phrases *reiches kulturelles Erbe*, *im Herzen von*, *eingebettet*, *atemberaubend* [4]; *In der heutigen Zeit*, *integraler Bestandteil*, *auf das nächste Level heben* [41]; "pseudo-precise" adjectives *maßgeblich*, *ganzheitlich*, *robust*, *evidenzbasiert* [39]; hyperbolic *formvollendet*, *tiefgründig* [40] | Marketing-text training data | COMMUNITY | medium |
| Many colons introducing a list (*Dabei sind drei Aspekte entscheidend:*) [39] | Chat formatting | COMMUNITY | medium |
| Gedankenstriche: frequent long dashes where German writers use commas or brackets [39][41]; Halbgeviertstrich instead of hyphen by newcomers [4]; dashes as list bullets [41] | English typographic habit | COMMUNITY | medium |
| Quotation marks: English “…” or mixed English/German forms [39] | Mixed training typography | COMMUNITY | high |
| Wrong technical term from English (*pädagogisch* for *didaktisch*) [40] | Translation | COMMUNITY | medium |
| Register flattening: a B1 learner's WhatsApp message "corrected" into a formal email register [42] | Regression to the mean | COMMUNITY (teaching centre test) | high |
| *Insgesamt lässt sich sagen*, *Nominalstil* as such | "insgesamt" listed [4]; the full phrase not measured | HYPOTHESIS (phrase) | low |

### Native conventions to preserve

- Quotation marks „…“ with ‚…‘ for nested quotes (Duden uses „…“ as reference form and notes other forms are common in print) [44]. French-style »…« is also legitimate in book typography (HYPOTHESIS for the skill: preserve whichever the source uses, consistently).
- Noun capitalisation; compound nouns written solid or hyphenated, never as English-style open compounds (*Kunden Service* is wrong) (HYPOTHESIS, standard orthography).
- Halbgeviertstrich with spaces ( – ) is the German Gedankenstrich; U+2014 without spaces is English practice (HYPOTHESIS, standard typography; de.wiki treats the en dash as a weak signal only [4]).
- Decimal comma, point or thin space for thousands (HYPOTHESIS).
- *du/Sie* must be preserved; mixing within a text is a defect (HYPOTHESIS).
- Gendering: whether to use Genderzeichen (*Kund:innen*) is a house-style choice. de.wiki lists Genderzeichen among chatbot over-formatting [4], while a 2023 study observed that chatbots gender "meist nur auf explizite Aufforderung" [40]. The skill must keep the source's choice, never add or remove gendering.

### False positives

- **Nominalstil** is normal in German academic, legal and administrative prose; [38] measures it as a difference against student essays, not against all genres.
- *Darüber hinaus*, *ferner* are normal in academic writing [4]; *zusammenfassend* is normal in scientific abstracts and Fachaufsätze [4].
- Typographically correct dashes and quotes appear in professionally edited text and in Word/macOS auto-formatting (the same caution as pt.wiki on curly quotes [6]).
- Formal letter conventions (*Sehr geehrte Damen und Herren*, *Mit freundlichen Grüßen*) are required in business mail (HYPOTHESIS).

### Illustrative example pairs (researcher-written)

1. Unnatural (bracket opened too early): „Wir prüfen, was die Änderung bedeutet für Ihre bestehenden Verträge.“
   Natural: „Wir prüfen, was die Änderung für Ihre bestehenden Verträge bedeutet.“
2. Unnatural (Partizip-I chain): „Das Update verbessert die Stabilität, gewährleistend eine höhere Verfügbarkeit und widerspiegelnd unser Engagement.“
   Natural: „Das Update macht den Dienst stabiler, Ausfälle werden seltener.“
3. Unnatural (quotes and closer): `Das "Zero Trust"-Modell spielt eine entscheidende Rolle. Zusammenfassend lässt sich sagen, dass Sicherheit wichtig ist.`
   Natural: `Beim „Zero Trust“-Modell bekommt jedes Gerät nur die Rechte, die es braucht.`

**Overall evidence level: strong** (language-aware Wikipedia page plus syntactic corpus evidence).

---

## 6. pt-BR (Portuguese, Brazil)

**Sources consulted:** pt.wikipedia signs essay [6] (full relevant sections); P3B3 benchmark [45] (full); AMALIA [46] (abstract); ALBA [47] (excerpt).

### Documented / reported tells

| Tell | Mechanism | Tag | Conf. |
|---|---|---|---|
| Avoidance of plain copula *é/são/tem*; replacement by *serve como*, *representa*, *apresenta*, *oferece*, *ostenta*, *refere-se a* [6] | Patterns measured in English, illustrated in Portuguese translation | COMMUNITY (pt.wiki, English-derived) | medium |
| Negative parallelisms *não apenas X, mas também Y*; *não X, mas Y*; rule of three [6] | Rhetorical template | COMMUNITY (English-derived) | medium |
| Formal synonyms where humans use simple words: *foi autor de* vs *escreveu*, *realocou-se* vs *mudou-se*, *utilizou* vs *usou*, *veio a falecer* vs *morreu* [6] | Over-formal "encyclopedic" register | COMMUNITY | medium |
| *papel fundamental*, *legado duradouro* standing in for missing facts [6] | Promotional filler | COMMUNITY | medium |
| Literal translations: unnatural word order, false cognates, wrong *regência* [6] | MT/LLM English interference | COMMUNITY | medium |
| Any Brazil-specific measured phrase list | None found | HYPOTHESIS | low |

The pt.wiki essay explicitly warns that its English vocabulary list (with Portuguese glosses) does not demonstrate the same frequency in Portuguese [6]. Treat translated word lists as unvalidated.

### Native conventions to preserve

- *você* as default second person in most of Brazil, proclisis (*me liga*, *se trata*), progressive with gerund (*estou fazendo*) [45] (listed there as pt-BR markers).
- Brazilian lexicon (*ônibus*, *geladeira*) [45].
- Decimal comma (HYPOTHESIS).

### False positives

- The pt.wiki essay states that using Brazilian, European, African or other Portuguese "não é indício de IA" [6]. Never treat variety features as tells.
- Formal text, perfect grammar, mixed register, isolated connectives (*além disso*) are listed as ineffective indicators [6].

### Illustrative example pairs (researcher-written)

1. Unnatural: «É importante ressaltar que a plataforma desempenha um papel fundamental na otimização de processos.»
   Natural: «A plataforma corta o tempo de cada processo.» (keep the real figure from the source if there is one)
2. Unnatural: «O servidor serve como solução robusta que oferece desempenho.»
   Natural: «O servidor é rápido e aguenta picos de acesso.»

**Overall evidence level: partial** (good Wikipedia essay, but mostly translated from English; no Brazil-specific corpus study found).

---

## 7. pt-PT (Portuguese, Portugal)

**Sources consulted:** [6][45][46][47].

### Documented tells

| Tell | Mechanism | Tag | Conf. |
|---|---|---|---|
| **pt-BR leakage**: most LLMs show a strong pt-BR bias with no variety instruction; even with a pt-PT instruction weaker models drift to pt-BR over turns [45] | pt-BR dominates training data | DOCUMENTED | high |
| Concrete leaked markers: proclisis, gerund constructions, *você*, pt-BR lexis (*geladeira*, *ônibus*), inconsistent orthography and accentuation, "hybrid outputs" mixing pt-BR grammar with partial pt-PT vocabulary [45] | Same | DOCUMENTED (expert human analysis) | high |
| Models "frequently default to pt-BR lexical, morphological, or syntactic patterns" even with pt-PT input [47] | Same | DOCUMENTED | high |

### Native conventions to preserve

- Enclisis in affirmative main clauses (*liga-me*, *trata-se*); *estar a + infinitivo* instead of the gerund; *tu* in informal address and third-person / *o senhor* forms in formal address; pt-PT lexis (*autocarro*, *frigorífico*) [45] for the contrast set; details beyond [45] are HYPOTHESIS.
- Spelling and accentuation consistent with pt-PT norms (e.g. *facto*, *receção* under the 1990 agreement as applied in Portugal) (HYPOTHESIS).

### False positives

- pt-BR features are not AI tells in a pt-BR text [6]; the defect is only *inconsistency with the requested variety*.

### Illustrative example pairs (researcher-written)

1. Unnatural (pt-PT requested): «Você está pegando o ônibus? Me liga quando chegar.»
   Natural: «Estás a apanhar o autocarro? Liga-me quando chegares.»
2. Unnatural (hybrid): «O técnico está verificando o frigorífico e vai te ligar.»
   Natural: «O técnico está a verificar o frigorífico e vai ligar-te.»

**Overall evidence level: strong** for variety leakage (the single most useful check for pt-PT); weak for other stylistic tells.

---

## 8. it-IT (Italian)

**Sources consulted:** it.wikipedia guideline [12] and Bar discussion [13] (full); Cerruti & De Cesare 2026, "IA-taliano" [92] (excerpt incl. results and conclusions); Tavosanis 2024, quality of Italian generated texts [93] (excerpt incl. calque section); De Cesare 2025 talk abstract [94] (full); "Storia brevissima (ma molto intensa) dell'IA-taliano" [95] (abstract).

### Documented tells

| Tell | Mechanism | Tag | Conf. |
|---|---|---|---|
| Punctuation poverty: synthetic biographies use almost only full stop and comma; semicolon and colon absent or rare [92] | Simplified segmentation | DOCUMENTED | high |
| **Serial (Oxford) comma** (*A, B, e C*): found only in GPT-4o texts [92] | English punctuation calque | DOCUMENTED | high |
| Connectives placed right after a full stop as a regular pattern; coordinated clauses with non-coreferent subjects and the second subject unexpressed [92] | English discourse habits | DOCUMENTED | medium |
| Occasional calques; omission of agreement targets in list-structured noun phrases; omission of prepositions in lists of prepositional phrases [92] | English interference | DOCUMENTED | medium |
| Neo-standard and "modern" features over traditional standard: unmarked appositive relatives, avoidance of euphonic -d, more -mente adverbs, *Magnani* rather than *la Magnani* [92] | Average contemporary usage across languages | DOCUMENTED | medium |
| Lexical calques: *accademico* for "scientific" (26 of 49 uses inappropriate), *evidenze*, *danni statutari*, generalised *come* for "how/as", revived pronoun *essi*; about one calque per 53 tokens [93] | English interference | DOCUMENTED (small corpus) | high |
| US-specific content transposed to Italy (op-eds, sample essays published by departments) [93] | Cultural transfer | DOCUMENTED | medium |
| Chat formatting in a real Italian answer: bold, "---" separators, numbered "## 1." headings, spaced U+2014 dashes as parenthesis, curly apostrophes, *Certo* opener, *Provo a riassumerli in modo sistematico* [13] | Chat template | COMMUNITY (one real sample) | medium |
| Trend: grammar slips and English interference decreased sharply between Nov 2023 and Jun 2025 [95] | Model improvement | DOCUMENTED (sampled tests) | medium |
| *È importante notare*, *In conclusione*, *fondamentale* | Not measured in opened sources | HYPOTHESIS | low |

### Native conventions to preserve

- No serial comma before *e* in Italian lists (implied by [92] treating it as an English calque).
- Semicolons and colons are normal in Italian prose; a rewrite should not strip them [92].
- Article before women's surnames in traditional standard (*la Magnani*) is a register choice; keep the source's (HYPOTHESIS beyond [92]).
- Quotation marks: « » and “ ” both used in Italian publishing (HYPOTHESIS, not sourced here).
- *tu/Lei* address preserved (HYPOTHESIS).

### False positives

- Neo-standard features are spreading in human Italian too [92]; they are tells only in combination.
- Several anglicisms in LLM output are also documented in human journalism [94].

### Illustrative example pairs (researcher-written)

1. Unnatural: «Offriamo server, storage, e backup gestiti.»
   Natural: «Offriamo server, storage e backup gestiti.»
2. Unnatural: «Le riviste accademiche forniscono evidenze che mostrano come il metodo funziona.»
   Natural: «Le riviste scientifiche riportano dati che mostrano in che modo funziona il metodo.»
3. Unnatural: «È importante notare che la migrazione gioca un ruolo cruciale.»
   Natural: «La migrazione va pianificata prima: un errore lì blocca tutto il resto.»

**Overall evidence level: partial, strong on punctuation and calques** (good Italian linguistics; nothing community-curated on Wikipedia).

---

## 9. nl-NL (Dutch, Netherlands)

**Sources consulted:** nl.wikipedia AI-slop brainstorm [14] (full); Rigouts Terryn & de Lhoneux 2024 [27] (excerpt incl. results); VU Amsterdam ALP guide [96] (excerpt); Onze Taal anglicisms list [97] (intro); Coppen 2022, Onze Taal [98] (excerpt); WebMaintor 2026 [99] (excerpt).

### Documented / reported tells

| Tell | Mechanism | Tag | Conf. |
|---|---|---|---|
| About 16% of annotated linguistic issues in LLM Dutch/French news texts clearly linked to English; invented pseudo-Dutch words (*verkeerscongestatie* for *file*); inconsistent spelling within one article (*rechts-extremisme* / *rechtsextremisme*) [27] | English interference, mixed training data | DOCUMENTED (small corpus) | high |
| Bold text and *gedachtenstreepjes*, weasel words, only promotional/enthusiastic text, no sources [14] | Chat formatting | COMMUNITY (nl.wiki brainstorm) | medium |
| Translated English formulas *Laten we eens kijken naar*, *Dit gezegd hebbende*, *Het is belangrijk om op te merken dat*, *aan het einde van de dag* [99] | Calques | COMMUNITY (web agency blog) | medium |
| English Title Case in headings (*Hoe Kiest U De Juiste Plugin?*) [99] | English typography | COMMUNITY | high |
| *je/u* switching within one page [99] | Default to most frequent form | COMMUNITY | high |
| Open compounds written apart (*klant service*) [99] | English compounding | COMMUNITY | high |
| Colon-promise headings, final "Conclusie" heading [99] | Template | COMMUNITY | medium |
| Less sentence variety, repeated words, boosters, few errors, uniform intros/conclusions [96] | Mostly research on English, applied to Dutch by the guide itself, which states Dutch research is scarce | COMMUNITY | low-medium |

### Native conventions to preserve

- Only the first word of a heading is capitalised (Dutch practice, per [99]).
- Compounds written as one word (*klantenservice*, *websiteonderhoud*) (HYPOTHESIS, standard spelling; consistent with [99]).
- *je/jij* vs *u* chosen once and kept (HYPOTHESIS for the norm; defect documented in [99]).
- Anglicism judgement is subjective and shifts over time; Taalunie's Taaladvies avoids the term "anglicisme" altogether [98]; Onze Taal labels each item accepted / doubtful / criticised [97][98]. The skill should only replace items in the criticised class.

### False positives

- *meer en meer*, *je nek uitsteken*, *niet om over naar huis te schrijven* were once criticised calques and are now accepted [98].
- Em dash avoidance by human writers out of fear of being taken for AI is noted [96]; a single dash is not a tell.

### Illustrative example pairs (researcher-written)

1. Unnatural: «Het is belangrijk om op te merken dat onze Klant Service 24/7 beschikbaar is.»
   Natural: «Onze klantenservice is dag en nacht bereikbaar.»
2. Unnatural (heading): «Hoe Kiest U De Juiste Hosting Voor Jouw Bedrijf?»
   Natural: «Hoe kiest u de juiste hosting voor uw bedrijf?»

**Overall evidence level: partial** (one documented study, otherwise community).

---

## 10. pl-PL (Polish)

**Sources consulted:** pl.wikipedia proposed guideline [18] (summary); Mazur 2024, LingVaria, correctness of ChatGPT Polish [85] (excerpt incl. conclusions); Kutyła et al. 2026, Polish student reports vs LLM [86] (excerpt incl. results); Krupiński 2026 blog [87] (excerpt); Rybicki 2026, copywriterzy.com [88] (excerpt incl. archive counts); PWN spelling rules on *cudzysłów* [89] and PWN Poradnia (Wolański) [90] (excerpts); Dunaj & Mycawka 2017 on English loans [91] (abstract).

### Documented / reported tells

| Tell | Mechanism | Tag | Conf. |
|---|---|---|---|
| Syntax errors are the largest error class (35%): unnatural syntactic schemes, wrong subject/predicate forms, agreement in side constructions; lexical errors 24% (odd collocations); punctuation errors 22% incl. a comma between subject and predicate; heavy repetition of prompt phrases (GPT-3.5, matura-level essays) [85] | Weak Polish grammar modelling (older model) | DOCUMENTED (pilot) | medium (dated) |
| LLM texts: lower perplexity and burstiness, fewer errors, more consistent sentence length; **many more relative pronouns (*który/która/które*) and nominative pronouns**, fewer adpositions [86] | Relative-clause chaining, English-like explicit subjects | DOCUMENTED (2,400 pairs, gpt-4o-mini) | high |
| Calques *w oparciu o*, *dedykowany*, *zaadresować problem*, *dostarczać wartość*, *na końcu dnia* [87] | English interference | COMMUNITY | medium |
| Connectors at sentence start *Ponadto*, *Co więcej*, *Warto zauważyć*, *Podsumowując* [87]; in a 2012-2018 human archive *ponadto*, *co więcej*, *podsumowując*, *w dzisiejszych czasach*, *kompleksowy*, *stanowi*, *odgrywa rolę*, *zagłębmy się* occurred 0 times, *warto* 20 times [88] | Over-signposting | COMMUNITY (small human baseline count) | medium |
| English quotation marks "…" instead of „…”, long dash U+2014, Title Case headings [87][88] | Copy-paste from English-typography interface | COMMUNITY | high |
| *To nie tylko X – to Y* negations, triplets, *stanowi/odgrywa rolę* where *jest* suffices [88] | Template | COMMUNITY | medium |

### Native conventions to preserve

- Quotation marks „…” (low-high); « » or » « for nested quotes; straight " " is typographically incorrect [89][90].
- Sentence-case headings (implied by [88]).
- Polish punctuation: commas before *że*, *który*, *ponieważ* are obligatory (HYPOTHESIS, standard rule; do not remove them when "lightening" text).
- Address: *Pan/Pani/Państwo* in formal contexts vs *ty/wy* (HYPOTHESIS).
- Anglicisms: Polish linguists distinguish necessary loans from redundant ones (*lewel*, *progres*, *look*) and criticise semantic calques like *dedykować* and English-style noun+noun nominative compounds (*Miłosz Festiwal*) [91].

### False positives

- *warto*, *kluczowy* (in *słowa kluczowe*), *nie tylko..., ale też* occurred in human texts before ChatGPT [88]; only *warto zauważyć*-type filler is suspicious.
- Relative clauses are frequent in formal Polish; [86] measured technical reports only.

### Illustrative example pairs (researcher-written)

1. Unnatural: «Warto zauważyć, że w oparciu o dane serwer dedykowany odgrywa kluczową rolę.»
   Natural: «Dane pokazują, że serwer przeznaczony tylko dla Ciebie lepiej znosi skoki ruchu.»
2. Unnatural: `Jak Wybrać Najlepszy Hosting? "Poradnik"`
   Natural: `Jak wybrać najlepszy hosting? „Poradnik”`

**Overall evidence level: partial.**

---

## 11. ru-RU (Russian)

**Sources consulted:** ru.wikipedia essay [7] (full relevant sections); Демьянов & Доронина 2026 [78] (full excerpt); Habr, Богданова 2026 [79] (excerpt); Масаева 2026, УрФУ master's thesis [80] (excerpt incl. tables); Черкасова & Тактарова 2024 [81] (excerpt incl. feature table); Лановая 2026 [82] (abstract); Грамота.ру on quotation marks [83] and on dash vs hyphen [84] (excerpts).

### Documented / reported tells

| Tell | Mechanism | Tag | Conf. |
|---|---|---|---|
| Long, sometimes ungrammatical **деепричастные обороты** detached from their subject (type *используя этот метод, результаты улучшаются*) [7]; chains of participles [79] | Calque of English -ing clauses; the model "loses" the subject | COMMUNITY (ru.wiki) | high |
| **Канцелярит**: *функционируют* for *работают*, *осуществляют контроль* for *контролируют*, *в рамках*; postpositive participial phrases [78] | Formal-neutral default | DOCUMENTED (small sample, 3 models) | medium |
| Meta-discourse clichés *следует отметить*, *важно подчеркнуть*, *в рамках данного исследования*, *представляется целесообразным* [80][81][82]; *важно/необходимо отметить*, *стоит учесть* [7] | Over-signposting; normative in academic Russian but over-concentrated | DOCUMENTED + COMMUNITY | medium |
| *играет ключевую роль* (calque of "plays a pivotal role"), *в заключение*, *на сегодняшний день*, *нельзя переоценить важность* [79]; inflated significance *служит напоминанием*, *неизгладимый след* [7] | English calques | COMMUNITY | medium |
| **Synonym cycling** to avoid repetition (*главный герой* / *ключевой игрок* / *ведущий персонаж*) [7] | Repetition penalty | COMMUNITY | high |
| Meaningless merisms *от ... до ...* [7] | Rhetorical template | COMMUNITY | medium |
| Parallelisms *не только..., но и...*, *Это не про..., это про...*; rule of three [7] | Template | COMMUNITY | medium |
| Dash overuse to create "chopped" promotional rhythm [7]; dash used to define and enumerate (*Метрополитен — действует в...*) [78] | English/markdown habit | COMMUNITY + DOCUMENTED (small) | medium |
| Uniform syntax: noun-noun predicates with dash (*Диабет – это...*), *который/что* clauses, chained *это*, direct word order, frequent *мочь*, long sentences full of participles; collocation errors (*иметь большую роль*) [81] | Template + weak collocation | DOCUMENTED (literature synthesis + experiment) | medium |
| Section *Заключение* / *В заключение*, *В целом* [7] | Chat template | COMMUNITY | high |

### Native conventions to preserve

- Quotation marks «ёлочки» in print; „лапки“ for nested quotes [83].
- **Тире is a core Russian punctuation mark** (between subject and predicate *Тире — знак пунктуации*, before *это*, after enumerations, between clauses expressing result) and is spaced on both sides except between digits [84]. A rewriter must never strip legitimate тире to "de-AI" a text.
- Hyphen vs dash distinction (дефис inside words, no spaces) [84].
- *ты/вы* address preserved; capitalised *Вы* in personal letters is a deliberate politeness choice (HYPOTHESIS).
- Letter ё: optional in most texts (HYPOTHESIS; do not add or remove systematically).

### False positives

- **Тире**: the em dash is mandatory in many Russian constructions [84]; the Habr author notes Russian effectively has one dash, the long one [79]. Only density and English-style parenthetical use are tells.
- Academic clichés are normative in Russian scientific style; [80] found the human theses used *важно отметить* more than some models.
- Participial phrases are normal in written Russian; only stacked or dangling ones are tells.

### Illustrative example pairs (researcher-written)

1. Unnatural: «Важно отметить, что данное решение играет ключевую роль в обеспечении стабильности функционирования сервиса.»
   Natural: «Без этого решения сервис падает при каждом всплеске нагрузки.»
2. Unnatural (dangling деепричастие): «Используя резервное копирование, данные восстанавливаются за час.»
   Natural: «С резервными копиями данные можно восстановить за час.»
3. Unnatural: `Тариф "Старт" — это — по сути — базовый вариант.`
   Natural: `Тариф «Старт» — базовый вариант.` (one legitimate тире, spaced)

**Overall evidence level: partial to strong** (language-aware Wikipedia essay plus several Russian academic papers, all small-sample).

---

## 12. ar (Modern Standard Arabic, with dialect notes)

**Sources consulted:** ar.wikipedia proposed guideline [19] (summary); AL-QASIDA, Robinson et al. 2025 [100] (excerpt incl. results); Ismail et al. 2026, grammatical error patterns in ChatGPT MSA [101] (excerpt); Al-Shaibani & Ahmed 2025, Arabic AI fingerprint [102] (excerpt); ALHD dataset [103] (abstract); Hamed et al. 2026, Arabic authorship and style transfer [104] (excerpt); W3C Arabic & Persian Layout Requirements [105] (intro and character tables); Unicode 18.0 core spec ch. 9 [106] (excerpt).

### Documented tells

| Tell | Mechanism | Tag | Conf. |
|---|---|---|---|
| **MSA by default when dialect is requested**: most failures to produce dialectal Arabic are responses in MSA; post-training can inhibit dialect generation; models understand dialects better than they generate them [100] | Alignment toward the formal standard | DOCUMENTED | high |
| English calque *يلعب ... دوراً كبيراً في* ("plays a big role in"); teachers call it grammatical but with "the flavor of a translation", preferring verbs like *يسهم* or *يؤثر* [101] | English interference | DOCUMENTED (qualitative, teacher focus groups) | medium |
| Recurrent MSA errors in agreement, case marking, long-distance dependencies, prepositions/transitivity [101] | Morphological complexity | DOCUMENTED (qualitative) | medium |
| Higher word repetition than human text [102] | Low lexical diversity | DOCUMENTED (excerpt) | medium |
| In news, LLM text resembles human style so closely that detectors fail across genres [103] | n/a (caution) | DOCUMENTED | n/a |
| *بالإضافة إلى ذلك*, *من المهم أن نلاحظ* overuse | Not found in opened sources | HYPOTHESIS | low |

### Native conventions to preserve

- Arabic-specific punctuation: ، (U+060C), ؛ (U+061B), ؟ (U+061F), ٪ (U+066A) [106]; Latin `?` and `,` in Arabic running text are a defect (HYPOTHESIS for frequency; the characters are standard per [106]).
- RTL with neutral characters (punctuation, spaces) taking direction from context; mixed Latin terms need correct bidi handling [105].
- Digits: Western Arab regions (North-West Africa) and Eastern regions differ greatly in numeral digits and formatting [105]. Keep the source's digit set.
- Diacritics are normally sparse in MSA prose (HYPOTHESIS); diacritics ratio is a measurable style feature [104].
- Code-switching with English or French is common in the Arab world and part of authentic informal style [104].

### Dialect issues for the skill

- Decide the variety explicitly (MSA vs Egyptian, Levantine, Gulf, Maghrebi...). LLMs fall back to MSA, so a "natural" casual Arabic rewrite must be checked for MSA leakage [100].
- Lower-resourced dialects (e.g. Kuwaiti) are much weaker than Egyptian or Moroccan [100]; the skill should not promise idiomatic output there.
- Informal dialect text contains letter repetition and heavy punctuation, which are human features [104].

### False positives

- MSA in formal, news, legal or religious contexts is correct, not a tell.
- *يلعب دوراً* is accepted in modern MSA [101]; only overuse is an issue.

### Illustrative example pairs (researcher-written)

1. Unnatural: «تلعب الخوادم دوراً محورياً في تعزيز الأداء, هل أنت مستعد?»
   Natural: «تُسهم الخوادم في تحسين الأداء. هل أنت مستعد؟»
2. Unnatural (Egyptian chat requested, MSA produced): «كيف حالك؟ أتمنى أن تكون بخير.»
   Natural (Egyptian): «إزيك؟ عامل إيه؟»

**Overall evidence level: partial for dialect behaviour, weak for stylistic tells.**

---

## 13. zh-CN (Chinese, Simplified, Mainland)

**Sources consulted:** zh.wikipedia signs page [8] and project [9] (full relevant sections); 简圣宇 2026, 中国社会科学网 via CASS Institute of Linguistics [63] (full excerpt); 少数派, 唐文稳 [64] (excerpt incl. measurements); 少数派, 小胡小胡0009 2026 [65] (excerpt); Peng et al. 2026, "Not X, but When" [66] (excerpt incl. results); Hu, Zhou & Zhu 2026 [67] (excerpt); 朱君辉 et al., CCL 2023 [68] (excerpt incl. conclusions); SHI 2024 [69] (abstract); GB/T 15834-2011 标点符号用法 [70] (full text reproduction).

Note: zh.wikipedia serves both Simplified and Traditional readers; the signs page is written largely in Traditional characters, and Taiwanese media are cited there. zh-CN output must use Simplified characters and Mainland vocabulary.

### Documented / reported tells

| Tell | Mechanism | Tag | Conf. |
|---|---|---|---|
| **不是X，而是Y** corrective construction: 2.5 to 9.2 times human density across five commercial models; 52.8% of uses are correct but unneeded; reward models and SFT/preference tuning raise its frequency [66] | RLHF preference | DOCUMENTED | high |
| Fixed transitions 首先、其次、总之, 总的来说, 值得注意的是; empty closers 由此可见、不难看出、具有重要意义; balanced sentence length; templated 3-4 part structure; restating the point at the end [63] | Template, "safe vocabulary" | COMMUNITY (scholarly essay, CASS) | high |
| 综上所述, 此外 used 10-20+ times more than humans by GPT-3.5; current Claude barely uses them, but 65% of answers open with "有以下几种情况：" plus a list [64] | Model-era specific | DOCUMENTED (practitioner measurement on HC3 Chinese) | medium |
| Paragraph opening with a comment whose object is unstated (*关键在于家长要保持冷静*) at 4.4x human rate; sentences opening with 说白了 3.2x [64] (citing the lieflat-less-ai-tone measurement) | Template | COMMUNITY (measured by a third party) | medium |
| Word list: 稳/稳稳地、接住、作为/服务于、见证、至关重要、意义重大、关键时刻、转折点、强调其重要性、反映出更广泛的、做出贡献、奠定基础、标志着、不断变化的格局、不可磨灭、根植于 [8] | Mix of calques of English "AI vocabulary" and Chinese GPT-4o-era fashion | COMMUNITY (zh.wiki) | medium |
| Over-defensive qualifications 但这并不意味着…、仍须谨慎解读、不应将其理解为… [8]; AI academic Chinese overuses adverbial modifiers and lacks explicit epistemic assertion (fewer 是 assertions), "cautious, vague tone" [67] | Hedging from alignment | DOCUMENTED + COMMUNITY | high |
| 排比 triplets, 否定平行结构 [8]; over-extended metaphor chains, symmetrical headings, every section ending "短句+破折号或冒号+解释" [65] | Template | COMMUNITY | medium |
| 破折号 overuse replacing commas, brackets, colons, giving promotional and 翻译腔 tone [8]; density dropped from 7-8 to under 1 per 1,000 characters across Claude versions [64] | English dash habit, version-dependent | COMMUNITY + DOCUMENTED (small) | medium |
| ChatGPT Chinese: bigger words, more paragraphs, more prepositions and particles "with an English preference", more repetition and semantic overlap; humans more colloquial and varied [68] | English interference | DOCUMENTED (GPT-3.5) | medium |
| More transitional and topic-follow-up markers, fewer conditional/causal markers (ERNIE essays) [69] | Discourse template | DOCUMENTED (small) | low |

### Native conventions to preserve

- Full-width punctuation: 。，、；：each take one character width and never start a line; quotation marks and brackets one width each [70].
- **破折号 is "——" and takes two character widths**; it has many legitimate uses (注释, 插入语, 总结上文, 话题转换, 声音延长, 副标题, 引文出处) [70].
- 书名号《》for titles; 顿号、for series of coordinate items [70].
- Mainland quotation marks “ ” and ‘ ’ (horizontal text) [70]; 「」 are Traditional/Taiwan or vertical-text usage.
- No spaces between Chinese characters; mixed Latin/digit spacing is a house-style question (HYPOTHESIS: keep the source's choice).
- Address: 您 vs 你 preserved (HYPOTHESIS).

### False positives

- 设问 (rhetorical questions) are used 17x more by humans than by AI, and metaphors 2.4x more; sentence-length uniformity showed no human/AI difference once a parsing bug was fixed [64]. Removing questions and metaphors makes text *less* human.
- 破折号 is standard punctuation [70]; zh.wiki itself says dash-based judgement is unreliable and Chinese evidence is lacking [8].
- 不是X而是Y is substantive in 45.9% of model uses and 63.6% of human uses [66]; delete only the unlicensed ones (no live alternative X in context).
- Summary markers are normal in exam essays and official documents.

### Illustrative example pairs (researcher-written)

1. Unnatural: 「这不仅仅是一次升级，更是一次革命。值得注意的是，它将为用户带来前所未有的体验。」
   Natural: 「这次升级主要改了部署流程，原来要手动做的三步现在自动完成。」
2. Unnatural (half-width punctuation): `注意:请在3天内完成,否则订单将被取消.`
   Natural: `注意：请在3天内完成，否则订单将被取消。`
3. Unnatural: 「综上所述，数据安全具有重要意义，由此可见，备份至关重要。」
   Natural: 「备份要做，而且要放在另一个机房。」

**Overall evidence level: strong.**

---

## 14. ja-JP (Japanese)

**Sources consulted:** ja.wikipedia guideline [15] and village pump [16] (summaries); Zaitsu & Jin 2023 [48], Zaitsu et al. 2024 [49], Zaitsu et al. 2025 [50] (PLOS One, excerpts incl. results); 林・相澤 NLP2026 [51] (full); 三浦・久保山 NLP2026 [52] (excerpt incl. results); Shibata, CAJLE 2023 [53] (excerpt); 文化庁「公用文作成の考え方」2022 [54] (full first pages + press release); 日経クロストレンド 2026 [55]; カッパログ 2025 [56]; 株式会社一創 column [57]; Qiita 2026 [58]; Zenn 2026 [59]; PRESIDENT Online 2026 [60]; Qiita 2026 (180-article measurement) [61]; note 2026 (regex false-positive test) [62] (all excerpts).

### Documented / reported tells

| Tell | Mechanism | Tag | Conf. |
|---|---|---|---|
| Function-word rates, POS bigrams, particle bigrams and phrase patterns separate GPT text from human text almost perfectly (RF up to 100%); important features include noun+particle, 「は＋、」 comma placement, 「本」 prefix [48]; 「verb+れ+ます」, 「noun+です」, 「や」 [49]; 「また」 conjunction [50] | Distributional style | DOCUMENTED | high (for distribution), low (for single items) |
| Humans judge mostly from superficial cues (phraseology, sentence endings, conjunctions, punctuation) and perform poorly; polished o1 text is more often judged human [50] | n/a | DOCUMENTED | high |
| Model-specific openers: ChatGPT polite request-style intros, Gemini conclusion-first numbered structures, LLM-jp 「ステップバイステップで説明します。」 [51] | Model idiolect | DOCUMENTED | medium |
| Kanji/kana choice converges: four LLMs write 「できる」「ない」「もらう」「いただく」 in kana almost 100%; human web-novel authors shifted the same way after ChatGPT; comma-preceding kana distribution stays model-specific [52] | Normative convergence (公用文 rules) | DOCUMENTED | medium (not a tell to fix) |
| Short, monotone sentences all ending in 〜です。〜ます。 [55][56][60]; redundant connectors 「したがって」 [55]; 「また」「さらに」「一方で」 at every sentence start [56] | Register uniformity | COMMUNITY | high |
| Hedged closers 「〜と言えるでしょう」「〜と考えられます」 [56][57][58]; 「いかがでしたか」 blog closer [57][61][62]; AI-frequent words 「重要です」「不可欠です」「〜と言えるでしょう」 counted highest in Claude Sonnet and GPT-4o among six models [61] | RLHF politeness and safety bias | COMMUNITY (one measured comparison [61]) | high |
| 「これにより」 as near-diagnostic connector [59][60] | Template | COMMUNITY | medium |
| 「AではなくB」 contrast, 「結論から言うと」 preface, 「——」 dash, headings and bullets in short answers, flattery (「素晴らしい質問ですね」), one sentence per line [57] | Chat template | COMMUNITY | medium |
| Bold-label bullets 「**項目**: 説明」 with **half-width colon plus space**, an English layout [56][59]; markdown remnants 「**」「##」 [55][56] | English/markdown typography | COMMUNITY | high |
| Literal English metaphors 「〜の世界に飛び込んでみましょう」「価値を提供します」「可能性を最大限に引き出します」 [56]; 「チャンスを持ってくる」 [53] | Calque | COMMUNITY + DOCUMENTED (one study) | high |
| Odd non-stative forms 「初心者に向きます」 vs 「向いています」; coined kanji compounds 「実用記事」 [56] | Aspect/lexicon errors | COMMUNITY | medium |
| Abstract nouns without specifics: 「対応」「改善」「最適化」「推進」, no proper nouns or numbers [60] | Safe vagueness | COMMUNITY | medium |
| Heavy kango and unlearned vocabulary even when asked for beginner level [53] | Register mismatch | DOCUMENTED (education study) | medium |

### Native conventions to preserve

- No spaces between Japanese words; full-width 「、」「。」 and full-width brackets (HYPOTHESIS for general text; consistent with [56]'s half-width colon remark).
- Official guidance: in horizontal writing the 読点 is 「、」 by principle (「，」 tolerated if consistent in one document) [54].
- Numbers: Arabic numerals in horizontal writing, comma every three digits (5,000), 兆・億・万 written in kanji, full-/half-width used consistently in a document [54].
- External documents use 「です・ます」体 as the base [54]; kana for auxiliary verbs (「〜していただく」) per 公用文 rules cited in [52].
- Keigo level must be kept exactly: 尊敬語/謙譲語/丁寧語 choices define the relationship (HYPOTHESIS for the skill rule).

### False positives

- **です・ます uniformity** is the required base register for external and business documents [54]; vary rhythm with sentence length and 体言止め only where the genre allows (blog, essay), not in formal notices.
- 「形容詞＋です」 (「大きいです」) is accepted as plain polite form since the 「これからの敬語」 recommendation, as cited in [56].
- Business email set phrases (「お世話になっております」「よろしくお願いいたします」) are mandatory genre formulas, not tells (HYPOTHESIS, general knowledge).
- A regex test found that 「〜ではなく〜」, exclamation, short closing sentences, brackets and triplets fire on correct ordinary Japanese; only formula prefaces, blog closers, inflated adjectives, empty katakana, empty emphasis, dashes and bold labels were reliable [62].
- Kana spellings 「できる」「いただく」 follow official norms; do not "humanize" them back to kanji [52][54].

### Illustrative example pairs (researcher-written)

1. Unnatural: 「新しいサーバーを導入しました。これにより、パフォーマンスが大幅に向上したと言えるでしょう。」
   Natural: 「新しいサーバーに切り替えてから、ページの表示が目に見えて速くなりました。」
2. Unnatural (English layout): `**速度**: 読み込みが高速化されました` / `**品質**: 品質が向上しました`
   Natural: 「読み込みが速くなり、出力の質も上がっています。」
3. Unnatural (business email flattened): 「こんにちは。資料を見てください。」
   Natural: 「お世話になっております。資料をお送りしますので、ご確認いただけますと幸いです。」

**Overall evidence level: strong** (peer-reviewed stylometry plus abundant, partly measured, practitioner evidence; no Wikipedia list).

---

## 15. ko-KR (Korean)

**Sources consulted:** ko.wikipedia information page [17] (summary); KAIST news on XDAC (ACL 2025) [71] (full news text); 조신 2024 [72] (abstract); 박종향·김은영 2025 [73] (full excerpt incl. results); Park et al. 2024 [74] (abstract); Choi 2023 on Korean translationese [75] (abstract); 황석준 2026 [76] (abstract); 국립국어원 문장 부호 rules and commentary [77] (excerpts).

### Documented / reported tells

| Tell | Mechanism | Tag | Conf. |
|---|---|---|---|
| AI news comments use formal expressions 「것 같다」「에 대해」 and more connectives; humans use ㅋㅋㅋㅋ, emotion, line breaks, Korean-specific symbols (ㅠ, ㆍ, ♡, ★); 26% of human comments contain formatting characters vs 1% of AI; repeated characters 52% vs 12%; AI prefers standardized emoji [71] | Formal default, missing Korean internet conventions | DOCUMENTED (ACL 2025) | high (chat/comment register) |
| AI-assisted student papers: more, shorter sentences (48.7 vs 54.2 characters), lower lexical diversity; more example/emphasis connectives (특히, 예를 들어, 즉, 예컨대, 다시 말해), fewer conditional ones (한다면, 라면); 개조식 outline style with Ⅰ→1→1)→(1)→① numbering; English-language references and fabricated citations [73] | Template, outline format | DOCUMENTED | high |
| GPT-4 essays: narrower distribution of sentence features; more NP and modifiers, fewer VP/AP; more positive sentiment; avoidance of gendered or hateful vocabulary [74] | Nominal style, alignment | DOCUMENTED | medium |
| High self-similarity, fixed sentence patterns, failure to omit information, exaggerated narration, assertive tone, compulsive structural completeness, model-specific comma and enumeration habits (GPT-5.1, Claude 4.5 Sonnet, Gemini 3 Pro) [76] | RLHF overfitting | DOCUMENTED (abstract) | medium |
| 번역투 (translationese): double passive, English prepositions rendered literally, Japanese-origin particles [75] | Translation interference (general, not LLM-specific) | DOCUMENTED (human writing) | medium |
| 「~것이 중요합니다」, 「결론적으로」, uniform 「-습니다」 endings | Not measured in opened sources | HYPOTHESIS | low-medium |

### Native conventions to preserve

- Punctuation per 국립국어원 (2015): “ ” for direct speech and quotation, ‘ ’ for nested quotes and inner thought; 가운뎃점 (ㆍ) for paired or grouped items (comma allowed); 물결표 (∼) for ranges (hyphen allowed); 줄임표 …… or ... [77].
- Spacing (띄어쓰기) follows 한글 맞춤법; it carries meaning and must not be normalised blindly (HYPOTHESIS for the skill rule).
- Speech level (하십시오체 / 해요체 / 해체 etc.) must be preserved; chat and comments use 해요체 or 반말 and Korean internet conventions [71] for the register contrast; the level system itself is HYPOTHESIS (general knowledge, not sourced here).

### False positives

- 개조식 outline style is a legitimate genre in Korean reports and government documents (HYPOTHESIS); [73] flags it only in essay assignments.
- 번역투 is discussed as having functions and meanings by genre, not as errors per se [75].
- Formal 「-습니다」 is correct in announcements, notices and presentations (HYPOTHESIS).

### Illustrative example pairs (researcher-written)

1. Unnatural: 「이를 통해 사용자는 더 나은 경험을 가질 수 있게 됩니다. 따라서 정기적인 백업을 하는 것이 중요합니다.」
   Natural: 「백업을 정기적으로 해 두면 장애가 나도 바로 복구할 수 있어요.」
2. Unnatural (chat reply in announcement register): 「문의하신 내용에 대해 확인한 결과, 해당 문제는 해결되었음을 알려드립니다.」
   Natural (chat): 「확인해 보니 이제 해결됐어요!」

**Overall evidence level: partial** (several Korean studies, mostly abstracts; phrase-level tells untested).

---

## 16. Cross-language summary

| Variety | Wikipedia signs page | Strongest documented tell(s) | Key convention a rewriter must not break | Main false-positive risk | Evidence level |
|---|---|---|---|---|---|
| fr-FR | Yes (original) [2] | English items and calques; mixed « » and " " [27]; nominal style [20] | NBSP before : ; ! ? and inside « » (France), not the Quebec rule [23][24] | Curly ’ and tiret cadratin are correct French typography | partial |
| es-ES | No (policy only) | More adjectives, fewer adverbs/pronouns, more full stops, less punctuation [28] | ¿¡, *vosotros* for informal plural [30] | Short sentences in news; formal *usted* | partial |
| es-MX | No | Default to better-represented varieties; tokenistic Mexican localisation [33][36] | *ustedes* for all plurals; Mexican lexis [30][34] | Treating *ustedes* or enclitic *le* as errors | partial |
| de-DE | Yes (adapted) [4] | SVO bias, broken sentence bracket [37]; nominalisation [38]; Partizip-I calques [4] | „…“ quotes, noun capitals, keep gendering choice [44][4][40] | Nominalstil in academic/legal text | strong |
| pt-BR | Yes (translated) [6] | Copula avoidance, formal synonyms (English-derived) [6] | *você*, proclisis, BR lexis [45] | Treating any variety feature as a tell [6] | partial |
| pt-PT | Yes (same page) | pt-BR leakage: proclisis, gerund, *você*, BR lexis [45][47] | Enclisis, *estar a + inf.*, *tu*, PT lexis | Over-correcting legitimate shared forms | strong (variety) |
| it-IT | No (guideline only) | Serial comma, only . and , , calques like *accademico* [92][93] | Semicolons/colons, no Oxford comma | Neo-standard features also human [92] | partial (strong on punctuation) |
| nl-NL | No (brainstorm) | English influence ~16% of issues, pseudo-words [27] | Sentence-case headings, solid compounds, consistent je/u [99] | Accepted old calques [98] | partial |
| pl-PL | No (proposal) | More relative and nominative pronouns, fewer prepositions [86] | „…” quotes [89][90], obligatory commas | *warto*, *kluczowy* in human text [88] | partial |
| ru-RU | Yes (original) [7] | Dangling деепричастия, канцелярит, synonym cycling [7][78][81] | «ёлочки», legitimate тире [83][84] | Stripping mandatory тире; academic clichés | partial to strong |
| ar | No (proposal) | MSA instead of requested dialect [100]; *يلعب دوراً* calque [101] | ، ؛ ؟ [106], RTL, regional digits [105] | MSA in formal genres is correct | partial (dialect) / weak (style) |
| zh-CN | Yes (original) [8] | 不是X而是Y 2.5-9.2x [66]; hedging, fewer 是 assertions [67]; 值得注意的是 / 综上所述 (model-era) [63][64] | Full-width punctuation, 破折号 —— two widths [70] | Removing 设问 and metaphors (humans use more) [64] | strong |
| ja-JP | No (guideline only) | Function-word/particle distribution [48][49][50]; 〜と言えるでしょう, 重要です, これにより [58][59][61] | 「、」読点, です・ます in external docs, keigo [54] | です・ます in business text; correct 〜ではなく [62] | strong |
| ko-KR | No (info page) | Formal 것 같다 / 에 대해, no Korean internet conventions in comments [71]; short sentences, example/emphasis connectives, 개조식 [73] | 국립국어원 punctuation, speech level [77] | 개조식 in reports; 합쇼체 in notices | partial |

### Rules that generalise (for SKILL.md)

1. Lock language **and variety** first (pt-PT vs pt-BR, es-ES vs es-MX, MSA vs dialect, zh-CN vs zh-TW). Variety leakage is the best-documented non-English tell.
2. Fix English interference before style: word order (de), participial -ing calques (de, ru), serial comma (it), Title Case headings (fr, nl, pl), English quotes (de, pl, ru, fr), half-width punctuation (ja, zh, ar).
3. Never remove a mark that is native punctuation in that language (Russian тире, Chinese 破折号, French tiret cadratin, typographic ’).
4. Preserve register and address form exactly (tu/vous, du/Sie, tú/usted/vosotros/ustedes, você/tu, ты/вы, keigo, Korean speech levels, Japanese です・ます in external documents).
5. Prefer density-based judgement over single-word bans: most listed phrases are normal in some genre, and several are used more by humans than by models [62][64][80][88].
6. Do not add facts, numbers or personal anecdotes to make text "human": a Chinese practitioner documented popular de-AI rule sets inventing cases and figures [64]. Any example sentence above that sounds more concrete must take its specifics from the source.

---

## 17. References

All consulted 2026-12-07. "Full" = page or PDF read; "excerpt" = abstract or search-engine extract of the relevant passage only. Wikipedia pages were read as raw wikitext through the public API or via page fetch.

1. MediaWiki API, langlinks of "Wikipedia:Signs of AI writing" and "Wikipedia:WikiProject AI Cleanup", English Wikipedia. https://en.wikipedia.org/w/api.php?action=query&titles=Wikipedia:Signs_of_AI_writing|Wikipedia:WikiProject_AI_Cleanup&prop=langlinks&lllimit=500&format=json (also used for "Wikipedia:Large language models", "Wikipedia:Writing articles with large language models", "Wikipedia:Artificial intelligence"). Content of the English pages was not reviewed in this pass.
2. "Aide:Identifier l'usage d'une IA générative", Wikipédia en français, community. https://fr.wikipedia.org/wiki/Aide:Identifier_l%27usage_d%27une_IA_g%C3%A9n%C3%A9rative (full)
3. "Projet:Observatoire des IA", Wikipédia en français. https://fr.wikipedia.org/wiki/Projet:Observatoire_des_IA (full)
4. "Wikipedia:Anzeichen für KI-generierte Inhalte", deutschsprachige Wikipedia (imported 2025-09-09, revised since). https://de.wikipedia.org/wiki/Wikipedia:Anzeichen_f%C3%BCr_KI-generierte_Inhalte (full)
5. (unused number, kept for stable numbering)
6. "Wikipédia:Sinais de texto gerado por inteligência artificial", Wikipédia em português (essay, translation and adaptation of en). https://pt.wikipedia.org/wiki/Wikip%C3%A9dia:Sinais_de_texto_gerado_por_intelig%C3%AAncia_artificial (relevant sections full)
7. "Википедия:Признаки сгенерированности текста", Русская Википедия (essay, ВП:ПРГЕН). https://ru.wikipedia.org/wiki/%D0%92%D0%B8%D0%BA%D0%B8%D0%BF%D0%B5%D0%B4%D0%B8%D1%8F:%D0%9F%D1%80%D0%B8%D0%B7%D0%BD%D0%B0%D0%BA%D0%B8_%D1%81%D0%B3%D0%B5%D0%BD%D0%B5%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%BE%D1%81%D1%82%D0%B8_%D1%82%D0%B5%D0%BA%D1%81%D1%82%D0%B0 (relevant sections full)
8. "Wikipedia:AI生成文的特徵", 中文维基百科 (information page). https://zh.wikipedia.org/wiki/Wikipedia:AI%E7%94%9F%E6%88%90%E6%96%87%E7%9A%84%E7%89%B9%E5%BE%B5 (relevant sections full)
9. "WikiProject:人工智能清理", 中文维基百科 (created 2026-09-29). https://zh.wikipedia.org/wiki/WikiProject:%E4%BA%BA%E5%B7%A5%E6%99%BA%E8%83%BD%E6%B8%85%E7%90%86 (full)
10. "Wikipedia:Redacción con modelos de lenguaje grandes" (WP:NOIA, policy, 2026 vote), Wikipedia en español. https://es.wikipedia.org/wiki/Wikipedia:Redacci%C3%B3n_con_modelos_de_lenguaje_grandes (full)
11. "Wikipedia:Comunicación mediante mensajes generados por inteligencia artificial" (convention), Wikipedia en español. https://es.wikipedia.org/wiki/Wikipedia:Comunicaci%C3%B3n_mediante_mensajes_generados_por_inteligencia_artificial (full)
12. "Wikipedia:Intelligenza artificiale" (linea guida WP:IA), Wikipedia in italiano. https://it.wikipedia.org/wiki/Wikipedia:Intelligenza_artificiale (full)
13. "Wikipedia:Bar/Discussioni/Come ci si comporta se si trova una voce scritta con IA", Wikipedia in italiano, 2025-12-29. https://it.wikipedia.org/wiki/Wikipedia:Bar/Discussioni/Come_ci_si_comporta_se_si_trova_una_voce_scritta_con_IA (full)
14. "Wikipedia:Wikiproject/AI/AI-slop", Nederlandstalige Wikipedia, 2026. https://nl.wikipedia.org/wiki/Wikipedia:Wikiproject/AI/AI-slop (full)
15. "Wikipedia:生成AIの利用" (guideline), 日本語版ウィキペディア. https://ja.wikipedia.org/wiki/Wikipedia:生成AIの利用 (summary via fetch)
16. "Wikipedia:井戸端/subj/WikiProject AI Cleanupについて", 日本語版ウィキペディア. https://ja.wikipedia.org/wiki/Wikipedia:井戸端/subj/WikiProject_AI_Cleanupについて (summary via fetch)
17. "위키백과:인공지능" (정보문), 한국어 위키백과. https://ko.wikipedia.org/wiki/위키백과:인공지능 (summary via fetch)
18. "Wikipedia:Zalecenia zastosowania narzędzi SI w polskiej Wikipedii" (proposal), polska Wikipedia. https://pl.wikipedia.org/wiki/Wikipedia:Zalecenia_zastosowania_narzędzi_SI_w_polskiej_Wikipedii (summary via fetch)
19. "ويكيبيديا:الذكاء الاصطناعي التوليدي" (proposed guideline), ويكيبيديا العربية. https://ar.wikipedia.org/wiki/ويكيبيديا:الذكاء_الاصطناعي_التوليدي (summary via fetch)
20. Labbé D., Labbé C., Savoy J., "ChatGPT as speechwriter for the French presidents", arXiv:2411.18382, 2024-11-27. https://arxiv.org/abs/2411.18382 (abstract)
21. Missiaen I., "Si votre collègue emploie cette expression, vous pouvez être sûr qu'il utilise ChatGPT", Journal du Net, 2025-02-25. https://www.journaldunet.com/management/emploi-cadres/1539365-im1-collegue-utilise-chatgpt/ (full)
22. Manach J.-M., "Comment tenter d'identifier les textes émanant d'intelligences artificielles génératives ?", Next.ink, 2023-05-31. https://next.ink/article/71730/comment-tenter-didentifier-textes-emanant-dintelligences-artificielles-generatives (full)
23. Office québécois de la langue française, "Espacement avant et après les signes de ponctuation et les symboles", Vitrine linguistique. https://vitrinelinguistique.oqlf.gouv.qc.ca/22039/la-typographie/espacement/espacement-avant-et-apres-les-signes-de-ponctuation-et-les-symboles (full)
24. "Convention:Typographie", Wiktionnaire. https://fr.wiktionary.org/wiki/Convention:Typographie (full)
25. Académie française, "Dire, ne pas dire", entry DNP1413 (Anglicismes et néologismes), 2025-06-19. https://dictionnaire-academie.fr/article/DNP1413 (full)
26. Ministère de la Culture, FranceTerme. https://www.culture.fr/franceterme (home page)
27. Rigouts Terryn A., de Lhoneux M., "Exploratory Study on the Impact of English Bias of Generative Large Language Models in Dutch and French", HumEval @ LREC-COLING 2024, pp. 12-27. https://lrec-conf.org/proceedings/lrec-coling-2024/humeval/pdf/2024.humeval-1.2.pdf (excerpt incl. results)
28. Alonso Simón L., Fernández-Pampillón Cesteros A. M., Fernández Trinidad M., Márquez Cruz M., "¿Tienen GPT-3.5 y GPT-4 un estilo de escritura diferente del estilo humano? Un estudio exploratorio para el español", RAEL 23(1), 2024, doi:10.58859/rael.v23i1.666. https://docta.ucm.es/entities/publication/cc22d450-cf76-41fa-93c9-ecdd52d227da/full ; PDF https://matrix.aesla.org.es/RAEL/article/download/666/362 (full PDF)
29. Urrea D. I., "Cuando la IA escribe mal y nosotros le creemos: los errores de ChatGPT según la RAE", ENTER.CO, 2025-12-23. https://www.enter.co/?p=579014 (full)
30. RAE y ASALE, Diccionario panhispánico de dudas, 2.ª ed., "vosotros, vosotras". https://www.rae.es/dpd/vosotros (full)
31. RAE y ASALE, Diccionario panhispánico de dudas, "números". https://www.rae.es/dpd/números (full relevant part)
32. RAE y ASALE, Ortografía de la lengua española, "Los números decimales y el separador decimal". https://www.rae.es/ortografía/los-números-decimales-y-el-separador-decimal (excerpt)
33. Mayor-Rocher M., del Pozo Huerta C., Melero N., Martínez G., Grandury M., Reviriego P., "It's the same but not the same: Do LLMs distinguish Spanish varieties?", Procesamiento del Lenguaje Natural. http://journal.sepln.org/sepln/ojs/ojs/index.php/pln/article/view/6744 (abstract)
34. Martínez G., Mayor-Rocher M., Pozo Huertas C., Melero N., Grandury M., Reviriego P., "Spanish is not just one: A dataset of Spanish dialect recognition for LLMs", Data in Brief 63:112088, 2025-09-18. https://pmc.ncbi.nlm.nih.gov/articles/PMC12504998/ (full)
35. Oliver A., "Teaching a Multilingual Translation Model Regional Varieties: Castilian and Latin American Spanish, Asturian, Aragonese and Aranese with MADLAD-400-3B-MT", arXiv, 2026-11-25. https://arxiv.org/html/2611.33831 (excerpt incl. results table)
36. Hwang K., Lee J., "Data Colonialism and the Suppression of Global South Spanish in LLM Generation: Evidence from GPT-5", Estudios Hispánicos, 2026-06-30, doi:10.21811/eh.119.89. https://doi.org/10.21811/eh.119.89 (abstract)
37. Valentinelli P., "Tracing English interference in AI-generated German. An analysis of word order and syntactic fronting", AI-Linguistica 5(1), 2026, doi:10.62408/ai-ling.v5i1.36. https://ai-ling.publia.org/ai_ling/article/download/36/32/507 (excerpt incl. results and conclusion)
38. Sun S., Li Y., "AI-generated, L2 learner, and native German writing: a comparative analysis of linguistic complexity", Glottotheory, 2025-10-30. https://doi.org/10.1515/glot-2025-2011 (abstract)
39. Paracelsus Medizinische Privatuniversität, Wiki "Übersicht: Merkmale KI-generierter Inhalte". https://wiki.pmu.ac.at/books/ki-generierte-inhalte-erkennen-verdachts-und-plausibilitatsprufung/page/ubersicht-merkmale-ki-generierter-inhalte/export/pdf (excerpt)
40. Kepser M. (Universität Bremen), "KI-Text in Prüfungsarbeiten erkennen. Probleme und Lösungen", Zenodo, 2023-12-15. https://doi.org/10.5281/zenodo.10396373 (excerpt)
41. Fuhrmann M., "Floskeln, Buzzwords, Gedankenstriche: So erkennst du KI-Texte auf den ersten Blick", t3n, 2026-08-14. https://t3n.de/news/ki-texte-erkennen-floskeln-buzzwords-gedankenstriche-chatgpt-1745388/ (excerpt)
42. TUM Sprachenzentrum, KI-Newsletter Jan. 2026, "„Hey GPT, bitte korrigieren“ - wie KI Texte glättet". https://www.sprachenzentrum.tum.de/fileadmin/w00buo/www/Qualitaetssicherung/KI_Newsletter_Jan26.pdf (excerpt)
43. Irrgang V., Solopova V., Zeiler S., Nickel R., Kolossa D., "Features and Detectability of German Texts Generated with Large Language Models", KONVENS 2024, pp. 264-280. https://aclanthology.org/2024.konvens-main.27.pdf (abstract)
44. Duden, "Anführungszeichen" (Rechtschreibregeln D 5-D 12). https://www.duden.de/sprachwissen/rechtschreibregeln/anfuehrungszeichen (full first part)
45. Ferreira R. et al. (NOVA University of Lisbon), "P3B3: A Multi-Turn Conversational Benchmark for Measuring European and Brazilian Portuguese Variety Bias in LLMs", MeLLM 2026, pp. 240-248. https://aclanthology.org/2026.mellm-1.23.pdf (full)
46. Simplício A., Vinagre G., Moura Ramos M., Tavares D., Ferreira R., "AMALIA: A Fully Open Large Language Model for European Portuguese", PROPOR 2026. https://aclanthology.org/2026.propor-1.38/ (abstract)
47. "ALBA: A European Portuguese Benchmark for Evaluating Language and Linguistic Dimensions in Generative LLMs", NOVA University of Lisbon, arXiv, 2026-03-27. https://arxiv.org/html/2603.26516 (excerpt)
48. Zaitsu W., Jin M., "Distinguishing ChatGPT(-3.5, -4)-generated and human-written papers through Japanese stylometric analysis", PLOS One, 2023-08-09. https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0288453 (excerpt incl. results)
49. Zaitsu W., Jin M., Ishihara S., Tsuge S., Inaba M., "Can we spot fake public comments generated by ChatGPT(-3.5, -4)?", PLOS One, 2024-03-13. https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0299031 (excerpt incl. results)
50. Zaitsu W., Jin M., Ishihara S., Tsuge S., Inaba M., "Stylometry can reveal artificial intelligence authorship, but humans struggle", PLOS One, 2025-10-27. https://doi.org/10.1371/journal.pone.0335369 (excerpt)
51. 林美佐, 相澤彰子, 「LLM による日本語生成におけるモデル固有表現パターンの分析」, 言語処理学会第32回年次大会, 2026-03. https://www.anlp.jp/proceedings/annual_meeting/2026/pdf_dir/B9-17.pdf (full)
52. 三浦唯華, 久保山哲二, 「生成AI はWeb 小説の文体に影響を及ぼしているのか？」, 言語処理学会第32回年次大会, 2026-03. https://www.anlp.jp/proceedings/annual_meeting/2026/pdf_dir/P3-13.pdf (excerpt incl. results)
53. Shibata T., "Application and Concerns of ChatGPT in Japanese Language Education", CAJLE 2023 Proceedings. https://www.cajle.ca/wp-content/uploads/2023/11/24-CAJLE2023Proceedings_YoshimuraYuki.pdf (excerpt)
54. 文化審議会, 「公用文作成の考え方（建議）」, 2022-01-07, 文化庁. https://www.bunka.go.jp/seisaku/bunkashingikai/kokugo/hokoku/pdf/93651301_01.pdf (first sections) ; press release https://www.bunka.go.jp/koho_hodo_oshirase/hodohappyo/pdf/93650002_02.pdf (excerpt)
55. 砂川桃吾, 「損する「AI構文」の見分け方」, 日経クロストレンド（日経トレンディ）, 2026-07-21. https://xtrend.nikkei.com/atcl/contents/18/01415/00011/ (excerpt)
56. カッパログ, 「AIっぽい文章の特徴と見分け方｜ChatGPT履歴500件から拾ったチャッピー構文一覧」, 2025-11-21 (updated 2026-12-02). https://kappa-kobuta.com/how-to-detect-ai-writing/ (excerpt, long)
57. 株式会社一創, 「ChatGPT構文とは？AIっぽい文章の特徴と出させないプロンプト・カスタム指示」, updated 2026-11-01. https://www.issoh.co.jp/column/details/2736/ (excerpt)
58. robitan, 「「この日本語記事はどのAIが書いたのか？」をなんとなく見分ける１０の方法」, Qiita, 2026-02-26. https://qiita.com/robitan/items/b6cfe30492ba994ed83a (excerpt)
59. Rapls, 「AIっぽい日本語は検出できる。31パターンに分けて分かった「消せるのは半分」」, Zenn, 2026-06-27. https://zenn.dev/rapls/articles/f7081e0808728a (excerpt)
60. 中山順司, 「AIで作った文章を見抜くたった一つのフレーズ」, PRESIDENT Online, 2026-05-07. https://president.jp/articles/-/112658 (excerpt)
61. kenimo49, 「「なんとなくAIっぽい」の正体を180本の記事で特定した」, Qiita, 2026-03-24. https://qiita.com/kenimo49/items/f47bcf915e4e00140ddf (excerpt)
62. toki, 「AIが書く日本語の癖12個を、正規表現で拾ってみた」, note, 2026-12-03. https://note.com/tokiclaude/n/n8c8541e15c86 (excerpt)
63. 简圣宇, 「智能写作的"AI味"问题」, 中国社会科学网, reposted by 中国社会科学院语言研究所, 2026-07-03. http://ling.cass.cn/news/xuejie/202607/t20260703_6057568.html (excerpt)
64. 唐文稳, 「我测了一遍中文"去 AI 味"的规则，一半是错的」, 少数派. https://pwa.sspai.com/post/115346 (excerpt; refers to the lieflat-less-ai-tone measurement and the chinese-de-ai-writing repository, not opened)
65. 小胡小胡0009, 「AI + Skill，能够让生成的文章去除 AI 味吗？」, 少数派, 2026-04-30. https://sspai.com/post/109288 (excerpt)
66. Peng Y., Jing Y., Liu D., Meng W., Liu Y., "Not X, but When: Diagnosing a Mandarin LLM Writing Tic through Contextual Appropriateness", arXiv, 2026-10-15. https://doi.org/10.48550/arxiv.2610.22249 (excerpt incl. results)
67. Hu C., Zhou W., Zhu Y., "Is AI truly proficient in academic writing? Evidence from a multidimensional analysis of academic Chinese", Research Square preprint, 2026-04-28. https://doi.org/10.21203/rs.3.rs-9070095/v1 (excerpt)
68. 朱君辉, 王梦焰, 杨尔弘 et al., 「人工智能生成语言与人类语言对比研究——以ChatGPT为例」, CCL 2023. https://tianlinyang.github.io/papers/ccl23_zjh.pdf (excerpt incl. conclusions)
69. SHI Ren-wen, "A Comparative Study on the Meta-functions of Artificial Intelligence and Human Discourse Markers", 2024-10-28. https://doi.org/10.17265/2159-5836/2024.10.008 (abstract)
70. GB/T 15834-2011《标点符号用法》, full text reproduced by 张掖市史志办, 2018-11-29. https://www.zhangye.gov.cn/szb/dzdt/zsbx/201811/t20181129_138125.html (full) ; partial English translation, W3C, 2013-12-02. https://www.w3.org/zh-hans/news/2013/translation-of-gb-t-15834-2011-part-5/ (excerpt)
71. KAIST News, "AI가 여론 조작? 한국어 'AI 생성 댓글' 탐지 기술 개발" (XDAC, ACL 2025), 2025-06-24. https://www.kaist.ac.kr/news/html/news/?skey=keyword&sval=%EA%B1%B0%EB%8C%80%EC%96%B8%EC%96%B4%EB%AA%A8%EB%8D%B8 (excerpt)
72. 조신, 「ChatGPT 생성 텍스트의 문체적 특성 연구 - 학술논문의 서론을 중심으로」, 텍스트언어학 56, 2024. https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART003101327 (abstract)
73. 박종향, 김은영, 「생성형 AI 텍스트와 인간 텍스트의 내용 및 문체 비교 연구」, 교양교육연구 19(6), 2025-12-31. https://doi.org/10.46392/kjge.2025.19.6.71 (excerpt incl. results)
74. Park S. et al., "A Comparative Study of Korean Linguistic Patterns between Human and Artificial Intelligence", The Korean Language and Literature, 2024-03-31. https://doi.org/10.31889/kll.2024.3.206.5 (abstract)
75. Choi Y., "On the Function and Meaning of Korean Translationese: Translationese in Thesis Writing", 어문론집, 2023-03-31. https://doi.org/10.15565/jll.2023.3.93.395 (abstract)
76. 황석준, 「한국어 LLM의 개인 방언 규명과 서비스 작문 가이드라인 제안: 문체 측정학적 접근을 중심으로」, 한국정보기술진흥원 학술지 3(1), 2026-03. https://www.dbpia.co.kr/journal/articleDetail?nodeId=NODE12579657 (abstract)
77. 국립국어원, 「한글 맞춤법」 문장 부호 개정 (2014-12-05 고시, 2015-01-01 시행) and 「문장 부호 해설」. https://www.korean.go.kr/nkview/nklife/2014_4/24_0413.pdf ; https://www.korean.go.kr/front/etcData/etcDataView.do?etc_seq=430&mn_id=46 (excerpts)
78. Демьянов М. С., Доронина И. М. (НИУ МИЭТ), «Устоявшиеся русскоязычные словосочетания как маркер ИИ», 2026. https://www.sgu.ru/sites/default/files/page/files/demyanov.pdf (excerpt)
79. Богданова Л., «Ваш текст воняет GPT. 12 мест, откуда несёт и почему», Хабр, 2026-04-13. https://habr.com/ru/articles/1022906/ (excerpt)
80. Масаева Е. Д., «Выявление признаков сгенерированного искусственным интеллектом текста (на примере ВКР магистрантов)», магистерская диссертация, УрФУ, 2026. https://elar.urfu.ru/bitstream/10995/154014/1/m_th_e.d.masaeva_2026.pdf (excerpt incl. tables)
81. Черкасова М. Н., Тактарова А. В., «Признаки сгенерированного текста в академическом дискурсе: проблема идентификации», Филологические науки. Вопросы теории и практики 17(7), 2024, doi:10.30853/phil20240307. https://philology-journal.ru/article/phil20240307/pdf (excerpt incl. feature table)
82. Лановая Т. В., «Искусственный интеллект как квазисубъект лингвистических исследований», 2026-04-28. https://doi.org/10.37972/chgpu.2026.130.1.015 (excerpt)
83. Грамота.ру, Письмовник, «В чем разница между разными типами кавычек?»; and «Правила русской орфографии и пунктуации», § 145. https://gramota.ru/biblioteka/spravochniki/pismovnik/v-chem-raznitsa-mezhdu-kavychkami-raznogo-risunka (excerpt)
84. Кантуров М., «Дефис и тире: как выбрать и поставить правильный знак в тексте», Грамота.ру, 2024-12-21. https://gramota.ru/journal/stati/pravila-i-normy/defis-i-tire-kak-vybrat-i-postavit-pravilnyy-znak-v-tekste (excerpt)
85. Mazur R., "O poprawności językowej tekstów generowanych przez SI na przykładzie ChatuGPT", LingVaria, 2024-05-06, doi:10.12797/lv.19.2024.37.08. https://doi.org/10.12797/lv.19.2024.37.08 (excerpt incl. conclusions)
86. Kutyła M., Gryka P., Kozłowski M., Gradoń K., Janicki A., "Feature comparison between human-written and LLM-generated documents - a case study", Poznań Studies in Contemporary Linguistics, 2026-05-11. https://doi.org/10.1515/psicl-2025-0063 (excerpt incl. results)
87. Krupiński M., "8 fraz, które zdradzają, że tekst napisało AI (po polsku)", 2026-07-07. https://krupinskiai.pl/blog/frazy-ktore-zdradzaja-tekst-ai (excerpt)
88. Rybicki M., "Jak rozpoznać tekst napisany przez AI i ocenić jego jakość", copywriterzy.com, 2026-10-12. https://copywriterzy.com/jak-rozpoznac-tekst-napisany-przez-ai/ (excerpt)
89. Słownik języka polskiego PWN, Zasady pisowni, "Cudzysłów" (98). https://sjp.pwn.pl/zasady/cudzyslow;629866.html (excerpt)
90. Wolański A., "Cudzysłów i kursywa", PWN Poradnia Językowa, 2019-01-24; "różne cudzysłowy", 2008-02-27. https://sjp.pwn.pl/poradnia/haslo/cudzyslow-i-kursywa;19162.html ; https://sjp.pwn.pl/poradnia/haslo/rozne-cudzyslowy;8987.html (excerpts)
91. Dunaj B., Mycawka M., "O potrzebnych i niepotrzebnych zapożyczeniach z języka angielskiego", Studia Linguistica XII, 2017. https://ruj.uj.edu.pl/server/api/core/bitstreams/014bf90e-e806-40e6-b95a-dc25910b86d5/content (abstract)
92. Cerruti M., De Cesare A.-M., "L'italiano generato dai modelli linguistici: una (nuova) varietà di lingua?", 2026-11-14, doi:10.13092/vm9ets09. https://doi.org/10.13092/vm9ets09 (excerpt incl. results and conclusions)
93. Tavosanis M., "Valutare la qualità dei testi generati in lingua italiana", AI-Linguistica 1(1), 2024-08-08. https://doi.org/10.62408/ai-ling.v1i1.14 (excerpt incl. calque section)
94. De Cesare A.-M. (TU Dresden), "L'italiano generato dai Large Language Model: forma, frequenza e funzione delle interferenze con la lingua inglese", talk abstract, Università di Trento, 2025. https://eventi.unitn.it/sites/eventi/files/2025-03/CL_De_Cesare_Abstract.pdf (full)
95. "Storia brevissima (ma molto intensa) dell'IA-taliano", rivista LCdM, Università di Milano. https://riviste.unimi.it/index.php/LCdM/article/download/29341/24571/85920 (abstract)
96. Vrije Universiteit Amsterdam, "ALP Gids: AI-teksten herkennen". https://vu.nl/nl/over-de-vu/meer-over/alp-gids-ai-teksten-herkennen (excerpt)
97. Genootschap Onze Taal, Taalloket "anglicismen (leenvertalingen uit het Engels)". https://onzetaal.nl/taalloket/anglicismen (intro)
98. Coppen P.-A., "De bonte wereld van de hedendaagse anglicismen", Onze Taal, september 2022. https://onzetaal.nl/tijdschrift/september-2022/artikel/de-bonte-wereld-van-de-hedendaagse-anglicismen (excerpt)
99. WebMaintor, "ChatGPT-tekst herkennen: de signalen die lezers zien", 2026-05-13. https://webmaintor.com/ai-tekst-herkennen/ (excerpt)
100. Robinson N. R., Abdelmoneim S., Marchisio K., Ruder S., "AL-QASIDA: Analyzing LLM Quality and Accuracy Systematically in Dialectal Arabic", Findings of ACL 2025, doi:10.18653/v1/2025.findings-acl.1137. https://doi.org/10.18653/v1/2025.findings-acl.1137 (excerpt incl. results)
101. Ismail A. F., Alqudah R. A., Al-Saliti R. A. M. N., Hamid A. A., "Grammatical Error Patterns in ChatGPT-Generated Modern Standard Arabic Texts", Languages 11(5):86, 2026-04-30. https://doi.org/10.3390/languages11050086 (excerpt)
102. Al-Shaibani M. S., Ahmed M., "The Arabic AI Fingerprint: Stylometric Analysis and Detection of Large Language Models Text", arXiv:2505.23276, 2025. https://arxiv.org/pdf/2505.23276v2.pdf (excerpt)
103. Khairallah A., Zubiaga A., "ALHD: A Large-Scale and Multigenre Benchmark Dataset for Arabic LLM-Generated Text Detection", arXiv:2510.03502, 2025-10-03. https://arxiv.org/abs/2510.03502 (abstract)
104. Hamed I., Alhafni B., Habash N., Solorio T., "Benchmarking Arabic Authorship Attribution and Style Transfer with Large Language Models", LREC 2026. https://aclanthology.org/2026.lrec-1.576.pdf (excerpt)
105. W3C Internationalization WG, "Arabic & Persian Layout Requirements", Group Draft Note, 2025-10-02 (ed. R. Ishida). https://www.w3.org/TR/alreq/ (intro and character tables)
106. The Unicode Consortium, The Unicode Standard 18.0.0, Core Specification, Chapter 9 (9.2 Arabic, punctuation). http://www.unicode.org/versions/Unicode18.0.0/core-spec/chapter-9/ (excerpt)

### Known gaps (honest list)

- Spanish (both varieties): no measured list of Spanish discourse-marker overuse; FundéuRAE has no opened guidance on AI text.
- Brazilian Portuguese: no Brazil-specific corpus study of LLM style found.
- Korean: phrase-level tells (「~것이 중요합니다」, uniform 「-습니다」) are untested hypotheses; speech-level rules are not sourced here.
- Arabic: stylistic (non-dialect) tells rest on one qualitative study and stylometry excerpts.
- French: phrase lists come from English-derived journalism; no measured French AI-vocabulary study found.
- Wikipedia: fi, he, sr, th signs pages exist but were out of scope; de "WikiProjekt KI" content was not reviewed.
- Several sources were read only as abstracts or search-engine excerpts; they are marked "excerpt" above and should be re-read in full before being turned into hard rules.
