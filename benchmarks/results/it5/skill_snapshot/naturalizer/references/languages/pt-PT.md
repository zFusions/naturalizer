# Portuguese, Portugal (pt-PT)

## Status
Status: **partial**
Evidence: strong for variety leakage (models default to pt-BR and drift toward it even with pt-PT instructions [LE-45][LE-46][LE-47]); weak for other stylistic tells, which come from the shared, English-derived pt.wikipedia essay [LE-6]. Benchmark coverage: 1 corpus item of variety pt-PT. Language pt has 4 items: 2 pt-BR, 1 pt-PT, and 1 with variety unset (short-ambiguous). Status stays partial: no native-speaker review, and 1 item does not evaluate the variety.

## Variety and detection
- **First check: pt-BR leakage.** Most LLMs show a strong pt-BR bias; weaker models drift to pt-BR over turns even when told to write pt-PT, producing "hybrid outputs" with pt-BR grammar and partial pt-PT vocabulary [D][LE-45][LE-47].
- Leaked markers: proclisis in affirmative main clauses ("me liga"), gerund progressive ("está fazendo"), "você" as default address, pt-BR lexis ("ônibus", "geladeira"), inconsistent spelling and accentuation [D][LE-45]. Also "celular", "time", "trem", "tela", "café da manhã", "banheiro" [H].
- pt-PT forms: enclisis in affirmative main clauses ("liga-me", "trata-se"); "estar a + infinitivo" ("estou a fazer"); "tu" with second-person verbs informally; "autocarro", "frigorífico" [LE-45]; "telemóvel", "equipa", "comboio", "ecrã", "pequeno-almoço", "casa de banho", "rato" [H].
- **Do not over-correct clitics.** Proclisis is required in pt-PT after negation, many adverbs ("já", "também", "ainda"), subordinators ("que", "quando", "se") and wh-questions: "não me disse", "já se foi", "o que te disse" [H]. Mesoclisis ("dir-lhe-ei") is formal and correct [H].
- The gerund is native in pt-PT outside the progressive (adverbial "Chegando a casa, ligou-me") and in southern and island varieties [H]. Only the progressive "estar + gerúndio" is a leak in standard pt-PT.
- Shared forms (most vocabulary, "fazer sentido") are not variety markers. Never treat pt-BR features as AI tells in a pt-BR text [LE-6]: the defect is only inconsistency with the requested variety.
- African and Asian Portuguese varieties: keep their own forms [H].

## Typography and orthography
- Spelling as applied in Portugal: "facto", "contacto", "receção", "económico" (acute), "anónimo" [LE-45 for orthographic inconsistency; H for the items].
- Quotes: « » are common in Portuguese print and press; “ ” also used [H]. Keep the text's system.
- Decimal comma; space or point for thousands; "50 €" or "50,00 €" [H].
- Dates "7 de dezembro de 2026" (months lowercase under the 1990 Agreement); numeric DD/MM/AAAA [H].
- Travessão native for dialogue and incisos [H]. Headings in sentence case; no serial comma before "e" [H].

## Register and address
- "tu" for informal address; formal address by third person, "o senhor / a senhora", or title ("o Sr. Engenheiro", "a Dra. Ana") [LE-45][H].
- "você" is delicate in Portugal (can sound distant or impolite); never introduce it where the author used "tu" or a third-person form [H].
- Native email formulas: "Olá Ana," / "Caro João," / "Exmo. Senhor," ... "Cumprimentos," "Com os melhores cumprimentos," "Atentamente," "Um abraço," [H]. "Atenciosamente" and "Prezado" lean Brazilian [H].
- Calqued: "Espero que este e-mail o encontre bem" (P23) [H].

## Patterns in this language
- Variety leakage (above): strong; fix before any style work [D][LE-45][LE-47].
- P16: "serve como", "representa", "apresenta", "ostenta" for "é / tem". Moderate [C][LE-6].
- P01, P07: "não apenas X, mas também Y", "não X, mas Y", triads. Moderate [C][LE-6].
- P12, P19: formal synonyms ("veio a falecer" for "morreu", "utilizou" for "usou", "foi autor de" for "escreveu"). Moderate [C][LE-6].
- P13: "papel fundamental", "legado duradouro" in place of facts. Moderate [C][LE-6].
- P18, P21: word order, false cognates, wrong regência [C][LE-6]; "eventualmente" for "eventually" [H].
- P04, P06: "É importante salientar/sublinhar", "No mundo atual", "Num mundo cada vez mais..." [H].
- P17: evaluative gerund tails (", evidenciando", ", refletindo") are doubly marked in pt-PT: an English pattern and a Brazilian construction. Prefer a separate sentence or a relative clause [H][LR-4].
- P27: "Claro! Aqui está...", "Espero ter ajudado" in a document [H].
- English-derived word lists do not transfer to Portuguese [LE-6]: density hints only.

## False positives
- Proclisis after negation, adverbs, subordinators and wh-words [H].
- Non-progressive gerunds; regional gerund use (Alentejo, Algarve, islands) [H].
- Mesoclisis and formal title-based address [H].
- Shared vocabulary and forms common to both varieties [LE-6].
- Formal text, perfect grammar, isolated connectives ("além disso") [LE-6].

## Examples
Illustrative: 1-2 researcher-written (LANGUAGE_EVIDENCE.md, pt-PT section), 3 written for this profile.
1. (pt-PT requested) «Você está pegando o ônibus? Me liga quando chegar.» -> «Estás a apanhar o autocarro? Liga-me quando chegares.»
2. (hybrid) «O técnico está verificando o frigorífico e vai te ligar.» -> «O técnico está a verificar o frigorífico e vai ligar-te.»
3. (clitic over-correction) «Ele não disse-me nada.» -> «Ele não me disse nada.» (negation requires proclisis)

## Sources
1. [LE-6] Wikipédia:Sinais de texto gerado por inteligência artificial. https://pt.wikipedia.org/wiki/Wikip%C3%A9dia:Sinais_de_texto_gerado_por_intelig%C3%AAncia_artificial
2. [LE-45] Ferreira et al., P3B3: A Multi-Turn Conversational Benchmark for Measuring European and Brazilian Portuguese Variety Bias in LLMs, MeLLM 2026. https://aclanthology.org/2026.mellm-1.23.pdf
3. [LE-46] Simplício et al., AMALIA: A Fully Open Large Language Model for European Portuguese, PROPOR 2026. https://aclanthology.org/2026.propor-1.38/
4. [LE-47] ALBA: A European Portuguese Benchmark, arXiv, 2026. https://arxiv.org/html/2603.26516
5. [LR-4] Reinhart et al., Do LLMs write like humans? https://arxiv.org/abs/2410.16107
