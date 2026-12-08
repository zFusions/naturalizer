# German, Germany (de-DE)

## Status
Status: **partial**
Evidence: strong. A language-aware, adapted Wikipedia page [LE-4], a corpus study of English interference in AI German word order [LE-37], a complexity study vs L1/L2 essays [LE-38], university and press guides [LE-39][LE-40][LE-41], a teaching-centre test of register flattening [LE-42], Duden on quotation marks [LE-44]. Several sources read as excerpts only. Benchmark coverage: 5 corpus items, all variety de-DE. Status stays partial: no native-speaker review, and 5 items are not enough to call the profile evaluated.

## Variety and detection
- de-AT: "Jänner", "heuer", "Paradeiser"; de-CH: no ß (always ss), "Velo", "parkieren", Swiss quotes «…» [H]. Keep these; never add ß to Swiss text or replace Austrian lexis.
- Gendering (Genderstern, Doppelpunkt "Kund:innen", Paarform) is a house-style choice: keep the source's choice; never add or remove gendering. de.wiki lists Genderzeichen among chatbot over-formatting, while a 2023 study found chatbots gender mostly only on request [LE-4][LE-40].
- Short or ambiguous text: keep existing forms.

## Typography and orthography
- Quotes: „…“ with ‚…‘ for nested quotes (Duden reference form) [LE-44]; »…« is legitimate in book typography [H]. English “…” or a mix of English and German quotes is a tell [C][LE-39]. Keep the source's German system, consistently.
- Gedankenstrich: spaced en dash ( – ). Unspaced em dash (U+2014) is English practice; frequent long dashes where German uses commas or brackets, dashes as bullets, and en dash for the hyphen are reported tells [C][LE-4][LE-39][LE-41]. de.wiki treats the en dash itself as a weak signal only [LE-4].
- Noun capitalisation. Compounds solid or hyphenated ("Kundenservice", "E-Mail-Adresse"), never English-style open compounds ("Kunden Service") [H].
- Headings: German sentence case (nouns capitalised, other words not). "Die Besten Tipps Für Ihren Server" is English title case [H].
- Obligatory commas before subordinate and infinitive clauses ("dass", "weil", "um ... zu"); removing them is an error [H]. No serial comma before "und" [H].
- Decimal comma; point or thin space for thousands ("1.250,50"); dates "7. Dezember 2026", "07.12.2026" [H].

## Register and address
- Keep du or Sie exactly; mixing within one text is a defect (use the majority form) [H]. Many tech and start-up brands use du [H].
- Native letter formulas to keep: "Sehr geehrte Damen und Herren," / "Sehr geehrte Frau Weber," ... "Mit freundlichen Grüßen" (no comma after, no full stop); less formal "Hallo Herr Weber," "Liebe Grüße", "Viele Grüße", "Beste Grüße" [H].
- Calqued: "Ich hoffe, diese Nachricht erreicht Sie wohlauf", "Lassen Sie mich wissen, ...", "Ich hoffe, das hilft" [C][LE-4].
- Register flattening: an LLM turned a B1 learner's WhatsApp message into formal email German [C][LE-42]. Never formalise informal input.

## Patterns in this language
- P18 word order: subject-first main clauses in 64.3% of AI sentences vs 45.5% in human newspaper text; the Vorfeld is rarely used for objects, adverbials or time [D][LE-37]. Strong when monotonous: front the element that links to the previous sentence.
- P18 sentence bracket: premature closing / unmotivated extraposition ("..., was es bedeutet für die Zukunft"; "ist geprägt von Unsicherheit") [D][LE-37]. Strong: put the verb at the end of the subordinate clause.
- Nominalisation and more conjunctions than human essays [D][LE-38]. Moderate in general prose; normal in administrative, legal and academic German.
- P17: Partizip-I chains ("gewährleistend", "hervorhebend", "widerspiegelnd") calqued from English -ing clauses. Strong [C][LE-4].
- P27, P23: "Natürlich!", "Sicherlich!", "Gerne! Hier ist...", "Möchten Sie...", "detailliertere Aufschlüsselung". Strong [C][LE-4].
- P04: "Es ist wichtig zu beachten, dass", "es ist bemerkenswert", "Vor diesem Hintergrund", "Grundsätzlich lässt sich festhalten". Moderate [C][LE-4][LE-39].
- Mechanical connectors "darüber hinaus", "zusätzlich", "außerdem", "ferner": moderate, density only; normal in academic text [C][LE-4].
- P02: "zusammenfassend", "abschließend", "insgesamt", a "Fazit" section even after short chapters. Strong in short texts [C][LE-4][LE-40].
- P01, P07: "nicht nur ..., sondern auch", "Es geht nicht nur um ...", tricolons, "Wenn ..., dann ..." frames. Moderate [C][LE-4][LE-41].
- P13, P14, P12: "reiches kulturelles Erbe", "im Herzen von", "eingebettet", "atemberaubend", "In der heutigen Zeit", "integraler Bestandteil", "auf das nächste Level heben"; pseudo-precise "maßgeblich", "ganzheitlich", "robust", "evidenzbasiert"; hyperbolic "formvollendet", "tiefgründig". Moderate [C][LE-4][LE-39][LE-40][LE-41].
- P24: many colons introducing lists ("Dabei sind drei Aspekte entscheidend:") [C][LE-39].
- P21: wrong technical term from English ("pädagogisch" for "didaktisch") [C][LE-40].
- P09, P20: dashes and quotes, see Typography.
- "Sinn machen": widely used now; "Sinn ergeben" is traditional. Weak; do not change in informal text [H].
- Passive voice: Vorgangspassiv, "man" and Nominalstil are normal; do not convert by rule [H][LR-4].
- Title case and the Oxford comma do not exist in German; English "AI word" lists do not transfer.

## False positives
- Nominalstil in administrative, legal and academic prose [LE-38].
- "Darüber hinaus", "ferner" in academic writing; "zusammenfassend" in abstracts and Fachaufsätze [LE-4].
- Correct „…“ and spaced en dashes from professional editing or Word/macOS auto-formatting [LE-4][LE-44].
- Formal letter formulas; "Mit freundlichen Grüßen" [H].
- Gendered forms the author chose [LE-40].
- Austrian and Swiss forms in their own texts [H].

## Examples
Illustrative: 1-3 researcher-written (LANGUAGE_EVIDENCE.md, de-DE section), 4 written for this profile.
1. „Wir prüfen, was die Änderung bedeutet für Ihre bestehenden Verträge.“ -> „Wir prüfen, was die Änderung für Ihre bestehenden Verträge bedeutet.“
2. „Das Update verbessert die Stabilität, gewährleistend eine höhere Verfügbarkeit und widerspiegelnd unser Engagement.“ -> „Das Update macht den Dienst stabiler, Ausfälle werden seltener.“
3. `Das "Zero Trust"-Modell spielt eine entscheidende Rolle. Zusammenfassend lässt sich sagen, dass Sicherheit wichtig ist.` -> `Beim „Zero Trust“-Modell bekommt jedes Gerät nur die Rechte, die es braucht.` (only if the source explains the model)
4. „Die Wartung findet am Montag statt. Die Server sind in dieser Zeit nicht erreichbar.“ -> „Die Wartung findet am Montag statt. In dieser Zeit sind die Server nicht erreichbar.“ (Vorfeld links to the previous sentence)

## Sources
1. [LE-4] Wikipedia:Anzeichen für KI-generierte Inhalte. https://de.wikipedia.org/wiki/Wikipedia:Anzeichen_f%C3%BCr_KI-generierte_Inhalte
2. [LE-37] Valentinelli, Tracing English interference in AI-generated German, AI-Linguistica 5(1), 2026. https://ai-ling.publia.org/ai_ling/article/download/36/32/507
3. [LE-38] Sun & Li, AI-generated, L2 learner, and native German writing, Glottotheory, 2025. https://doi.org/10.1515/glot-2025-2011
4. [LE-39] PMU Salzburg Wiki, Übersicht: Merkmale KI-generierter Inhalte. https://wiki.pmu.ac.at/books/ki-generierte-inhalte-erkennen-verdachts-und-plausibilitatsprufung/page/ubersicht-merkmale-ki-generierter-inhalte/export/pdf
5. [LE-40] Kepser, KI-Text in Prüfungsarbeiten erkennen, Zenodo, 2023. https://doi.org/10.5281/zenodo.10396373
6. [LE-41] Fuhrmann, Floskeln, Buzzwords, Gedankenstriche, t3n, 2026. https://t3n.de/news/ki-texte-erkennen-floskeln-buzzwords-gedankenstriche-chatgpt-1745388/
7. [LE-42] TUM Sprachenzentrum, KI-Newsletter Jan. 2026. https://www.sprachenzentrum.tum.de/fileadmin/w00buo/www/Qualitaetssicherung/KI_Newsletter_Jan26.pdf
8. [LE-44] Duden, Anführungszeichen. https://www.duden.de/sprachwissen/rechtschreibregeln/anfuehrungszeichen
9. [LR-4] Reinhart et al., Do LLMs write like humans? https://arxiv.org/abs/2410.16107
