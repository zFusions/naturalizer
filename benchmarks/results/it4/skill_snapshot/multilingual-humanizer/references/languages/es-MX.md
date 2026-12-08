# Spanish, Mexico (es-MX)

## Status
Status: **partial**
Evidence: partial. Strong on variety bias (models default toward better-represented varieties and localise Mexican Spanish shallowly [LE-33][LE-36]), a dialect dataset with Mexican features [LE-34], RAE norms [LE-30][LE-31]; general Spanish style findings from one study [LE-28]. Nothing measured on Mexico-specific AI phrasing. Benchmark coverage: 2 corpus items of variety es-MX (language es has 4). Status stays partial: no native-speaker review, and 2 items do not evaluate the variety.

## Variety and detection
- The main check for es-MX is **variety leakage**: Peninsular forms in a Mexican text (vosotros forms, "os", "ordenador", "móvil", "coche", "zumo", "aparcamiento", "vale", "conducir", "coger" for "take") [D for the bias, LE-33][LE-36]; [H for the exact words, consistent with the test items in LE-35].
- Mexican markers: "ustedes" for all plural address; "computadora", "celular", "carro", "estacionamiento", "manejar", "platicar", "ahorita", "¿mande?"; "pararse" for "stand up"; enclitic "le" in exhortatives ("córrele", "ándale") [LE-30][LE-34][H for the common lexis].
- **Tokenistic localisation**: GPT-5 Mexican output had Mexican nouns but no stylistic differentiation, the highest lexical predictability of the varieties tested [D, abstract][LE-36]. Swapping nouns into neutral or Peninsular syntax is not Mexican Spanish.
- Over-neutral "español general" is a likely default [H]. Do not inject Mexican slang the author did not use; keep the author's level of localisation.
- Voseo, Rioplatense or Caribbean forms are not es-MX; if the author writes them, keep them.
- Short or ambiguous text: keep existing forms; introduce no variety marker.

## Typography and orthography
- Opening ¿ and ¡ in running text; interrogative accents (cómo, qué, cuándo) [LE-29].
- Decimal point is common in Mexico [H]; RAE accepts point or comma by country [LE-31]. Comma as thousands separator ("1,500") is common Mexican practice although RAE recommends a thin space [LE-31][H]. Keep the author's consistent habit.
- Dates "7 de diciembre de 2026", months lowercase; numeric DD/MM/AAAA [H].
- Quotes: “ ” are common in Mexican print and web text; « » also appear [H]. Period after the closing quote [LE-29].
- Headings in sentence case; no serial comma before "y" [H].
- Raya native for dialogue [H].
- Informal chat often drops ¿ and accents: do not "fix" (P20).

## Register and address
- "ustedes" for every plural, formal or informal; never introduce vosotros forms [LE-30].
- "usted" is common in service, business and with elders; "tú" among peers and in most brand copy. Keep the author's choice [H].
- Native email formulas: "Hola, Ana:" / "Estimado Lic. Pérez:" ... "Saludos," "Saludos cordiales," "Quedo atento/a a sus comentarios," "Quedo a sus órdenes," [H]. Titles such as "Lic.", "Ing." are normal in Mexican business address [H].
- Mexican politeness softeners ("¿Me podría...?", "¿Sería tan amable de...?", diminutives "un momentito") are native, not hedging to strip [H][LE-34].
- Calqued: "Espero que este correo te encuentre bien" (P23) [H].

## Patterns in this language
- Variety leakage (see above): strong when the target is es-MX; check first [D][LE-33][LE-36].
- Shallow localisation: Mexican nouns over Peninsular or neutral syntax and idiom. Moderate [D][LE-36].
- Adjective inflation, fewer adverbs and pronouns, more and shorter sentences, lower lexical richness: documented for Spanish generally (not Mexico-specific) [D][LE-28]. Moderate.
- P04, P02: "es importante destacar", "cabe destacar", "en conclusión" [H].
- P18: "jugar un rol clave", "tomar lugar", English adjective order, possessives for body parts [H]. "aplicar a/para un puesto" is common in Mexican usage: weak, keep it in informal or business text [H].
- P17: ", destacando su importancia", ", lo que refleja" evaluative tails [H], by analogy with [LR-4].
- P01: "No se trata solo de X, sino de Y" [H].
- P16: "se posiciona como", "se erige como", "cuenta con" [H].
- P19: register flattening; informal Mexican text with mexicanisms is natural and must stay informal [H].
- P20: missing ¿, Title Case headings (English typography) [C][LE-29][H].

## False positives
- "ustedes" in informal group address [LE-30].
- Enclitic "le" (ándale, córrele, órale), diminutives, "ahorita" [LE-34].
- Anglicisms common in Mexican tech and business speech ("checar", "aplicar", "agendar") [H].
- Decimal point and comma thousands separator [LE-31][H].
- Titles (Lic., Ing., Mtro.) and "Quedo a sus órdenes" in business mail [H].
- Short sentences in news prose [LE-28].

## Examples
Illustrative: 1-2 researcher-written (LANGUAGE_EVIDENCE.md, es-MX section), 3 written for this profile.
1. «Coged el ordenador y aparcad el coche en el aparcamiento.» -> «Tomen la computadora y estacionen el carro en el estacionamiento.»
2. (shallow localisation) «Vale, vuestra computadora ya está lista.» -> «Listo, su computadora ya quedó.»
3. «Es fundamental destacar que podéis cancelar vuestro plan en cualquier momento.» -> «Pueden cancelar su plan en cualquier momento.»

## Sources
1. [LE-28] Alonso Simón et al., ¿Tienen GPT-3.5 y GPT-4 un estilo de escritura diferente del estilo humano?, RAEL 23(1), 2024. https://matrix.aesla.org.es/RAEL/article/download/666/362
2. [LE-29] Urrea, Cuando la IA escribe mal y nosotros le creemos, ENTER.CO, 2025. https://www.enter.co/?p=579014
3. [LE-30] RAE y ASALE, DPD, «vosotros, vosotras». https://www.rae.es/dpd/vosotros
4. [LE-31] RAE y ASALE, DPD, «números». https://www.rae.es/dpd/números
5. [LE-33] Mayor-Rocher et al., Do LLMs distinguish Spanish varieties?, Procesamiento del Lenguaje Natural. http://journal.sepln.org/sepln/ojs/ojs/index.php/pln/article/view/6744
6. [LE-34] Martínez et al., Spanish is not just one: A dataset of Spanish dialect recognition for LLMs, Data in Brief, 2025. https://pmc.ncbi.nlm.nih.gov/articles/PMC12504998/
7. [LE-35] Oliver, Teaching a Multilingual Translation Model Regional Varieties, arXiv, 2026. https://arxiv.org/html/2611.33831
8. [LE-36] Hwang & Lee, Data Colonialism and the Suppression of Global South Spanish in LLM Generation, Estudios Hispánicos, 2026. https://doi.org/10.21811/eh.119.89
9. [LR-4] Reinhart et al., Do LLMs write like humans? https://arxiv.org/abs/2410.16107
