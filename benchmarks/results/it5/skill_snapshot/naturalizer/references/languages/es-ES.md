# Spanish, Spain (es-ES)

## Status
Status: **partial**
Evidence: partial. One quantitative study of GPT-3.5/GPT-4 vs human Spanish (n=180, three genres) [LE-28], RAE norms [LE-30][LE-31][LE-32], variety-bias research [LE-33][LE-36], a community report of orthography slips [LE-29]. No Spanish Wikipedia signs list and no measured phrase list. Benchmark coverage: 2 corpus items of variety es-ES (language es has 4). Status stays partial: no native-speaker review, and 2 items do not evaluate the variety.

## Variety and detection
- es-ES markers: vosotros verb forms (podéis, tenéis, habéis), clitic "os", "ordenador", "móvil", "coche", "conducir", "vale", "zumo", "aparcamiento" [LE-30][LE-35][H for lexis].
- Latin American markers in a Spanish-from-Spain text: "ustedes" for informal group address, "computadora", "celular", "carro", "manejar", "platicar" [H]. Models identify and default to Peninsular Spanish best [D][LE-33][LE-36], so leakage into es-ES is less likely than the reverse, but check it.
- Canary Islands and western Andalusia use "ustedes" for all plural address [LE-30]. Do not convert "ustedes" to "vosotros" unless the text is inconsistent or the user asks for standard Peninsular forms.
- Voseo ("vos tenés") points to Río de la Plata or Central America: not es-ES; keep it if it is the author's variety.
- Short or ambiguous text: keep existing forms; introduce no variety marker.

## Typography and orthography
- Opening ¿ and ¡ are mandatory in running text; dropping the opening mark in question headlines is a reported slip [LE-29]. Interrogative accents stay (cómo, cuándo, qué) [LE-29].
- Period after the closing quotation mark: «...». [LE-29]. Angle quotes « » are the usual first level in edited Spanish, then “ ”, then ‘ ’ [H].
- Numbers: RAE accepts comma or point as decimal separator by country [LE-31][LE-32]; Spain uses the decimal comma in practice [H]. Thousands: RAE recommends a thin space, never point or comma; four-digit numbers unspaced (2458); years, pages, postcodes never take separators [LE-31]. A point as thousands separator ("1.000") is widespread in Spanish practice: keep the author's habit consistent rather than enforcing RAE [H].
- "guion" without accent; prefix "super-" joined (superrápido) [LE-29].
- Raya (U+2014) is native for dialogue and incisos [H]; an English-style dash in place of a comma or colon in every sentence is not.
- Headings in sentence case; dates "7 de diciembre de 2026", months and days lowercase [H].
- No serial comma before "y" [H].
- Informal chat often drops ¿ and accents: do not "fix" (P20).

## Register and address
- tú / usted / vosotros / ustedes: keep the author's choice. "usted" is correct formal address in Spain; do not switch it to "tú" to sound natural [LE-30].
- Spanish business and digital communication from Spain uses "tú" widely; do not formalise informal input [H].
- Native email formulas: "Hola, Marta:" / "Estimado señor García:" (colon after the greeting) ... "Un saludo," "Saludos," "Atentamente," [H].
- Calqued: "Espero que este correo te encuentre bien" (P23); "Querido/a" as a business greeting (from "Dear") [H].

## Patterns in this language
- Adjective inflation: more adjectives and more distinct adjectives than humans, fewer adverbs and pronouns. Moderate [D][LE-28]. Cut evaluative adjectives that carry no information (P12, P14); do not add adverbs to compensate.
- P08: fewer punctuation marks overall (commas, colons, semicolons, parentheses, quotes) but more full stops, i.e. more and shorter sentences [D][LE-28]. Moderate; merge where ideas belong together. News prose is legitimately short-sentenced.
- P12: lower lexical richness, safe repeated vocabulary [D][LE-28]. Specific words ("fundamental", "crucial", "clave", "panorama", "potenciar") are [H]: density hints only.
- P11, P19: formally immaculate text "lleno de lugares comunes" [C][LE-11].
- P04, P02: "es importante destacar", "cabe destacar", "en resumen", "en definitiva". Weak to moderate [H]; discourse markers are normal in academic Spanish.
- P20: missing ¿, missing interrogative accents, period inside quotes [C][LE-29].
- P18: English order and collocations: "jugar un rol clave" (desempeñar un papel / ser clave), "tomar lugar" (tener lugar), "aplicar para un puesto" (solicitar), possessives for body parts, periphrastic passive "fue lanzado por" where Spanish prefers "se lanzó" or active [H]. Slightly more canonical SVO order: weak [D][LE-28].
- P17: ", destacando su importancia", ", lo que pone de manifiesto" as evaluative tails [H], by analogy with [LR-4].
- P01: "No se trata solo de X, sino de Y". Strong when nobody claimed X [H].
- P16: "se erige como", "se posiciona como", "cuenta con" for "es / tiene" [H].
- P09: keep raya in dialogue and incisos; judge density, not presence.
- Title Case headings are English typography (P25) [H].

## False positives
- "usted" in formal Spanish-from-Spain text; "ustedes" in Canarian or western Andalusian text [LE-30].
- Short sentences in journalism [LE-28].
- "además", "sin embargo", "por otro lado" in academic text; judge density and paragraph-initial repetition only [LE-28].
- Point as thousands separator; decimal comma or point by origin [LE-31].
- Raya dialogue and incisos [H].
- Formal letter formulas ("Atentamente", "Le saluda atentamente") [H].

## Examples
Illustrative: 1-3 researcher-written (LANGUAGE_EVIDENCE.md, es-ES section), 4 written for this profile.
1. (es-ES, casual, group) «Ustedes pueden descargar la app en su celular y activar la cuenta.» -> «Podéis descargar la app en el móvil y activar la cuenta.»
2. «Es fundamental destacar que esta solución juega un rol clave en la optimización del rendimiento.» -> «Con esta solución, las páginas cargan más rápido.» (only if the source says what improves)
3. «Como elegir un servidor?» -> «¿Cómo elegir un servidor?»
4. «El evento tomó lugar en Valencia, destacando la importancia de la ciudad.» -> «El evento tuvo lugar en Valencia.»

## Sources
1. [LE-11] Wikipedia:Comunicación mediante mensajes generados por inteligencia artificial. https://es.wikipedia.org/wiki/Wikipedia:Comunicaci%C3%B3n_mediante_mensajes_generados_por_inteligencia_artificial
2. [LE-28] Alonso Simón et al., ¿Tienen GPT-3.5 y GPT-4 un estilo de escritura diferente del estilo humano?, RAEL 23(1), 2024. https://matrix.aesla.org.es/RAEL/article/download/666/362
3. [LE-29] Urrea, Cuando la IA escribe mal y nosotros le creemos, ENTER.CO, 2025. https://www.enter.co/?p=579014
4. [LE-30] RAE y ASALE, DPD, «vosotros, vosotras». https://www.rae.es/dpd/vosotros
5. [LE-31] RAE y ASALE, DPD, «números». https://www.rae.es/dpd/números
6. [LE-32] RAE y ASALE, Ortografía, Los números decimales y el separador decimal. https://www.rae.es/ortografía/los-números-decimales-y-el-separador-decimal
7. [LE-33] Mayor-Rocher et al., Do LLMs distinguish Spanish varieties?, Procesamiento del Lenguaje Natural. http://journal.sepln.org/sepln/ojs/ojs/index.php/pln/article/view/6744
8. [LE-35] Oliver, Teaching a Multilingual Translation Model Regional Varieties, arXiv, 2026. https://arxiv.org/html/2611.33831
9. [LE-36] Hwang & Lee, Data Colonialism and the Suppression of Global South Spanish in LLM Generation, Estudios Hispánicos, 2026. https://doi.org/10.21811/eh.119.89
10. [LR-4] Reinhart et al., Do LLMs write like humans? https://arxiv.org/abs/2410.16107
