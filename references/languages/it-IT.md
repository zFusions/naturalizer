# Italian (it-IT)

## Status
Status: **partial**
Evidence: partial, strong on punctuation and lexical calques (Italian corpus linguistics [LE-92][LE-93][LE-94]); no community-curated Italian list exists (it.wikipedia has only a guideline [LE-12]); phrase-level tells are hypotheses. Benchmark coverage: 1 corpus item, variety it-IT. Status stays partial: no native-speaker review, and 1 item does not evaluate the variety.

## Variety and detection
- Standard Italian of Italy. Swiss Italian (it-CH) has its own administrative and everyday vocabulary: keep it if present, do not "Italianise" it [H].
- Regional Italian (regional lexis, regional syntax in informal writing) and dialect passages are the author's voice, not errors [H].
- Traditional standard vs neo-standard is a register choice, not a variety: *egli/ella* vs *lui/lei*, *la Magnani* vs *Magnani*, euphonic *ed/ad* or not. Keep the source's choice; do not modernise or archaise [D][LE-92].
- Short or ambiguous text: keep every existing form, introduce none.

## Typography and orthography
- **No serial comma** before *e/o* in lists (*server, storage e backup*). The Oxford comma is an English calque [D][LE-92].
- Semicolons and colons are normal in Italian prose; do not strip them when simplifying [D][LE-92].
- Quotes: « » and “ ” are both used in Italian publishing; keep the document's choice, but straight quotes mixed with curly ones in the same text are a defect [H].
- Curly apostrophe ’ is correct typography, not a tell (it appeared in a chat sample [C][LE-13], but publishers use it too).
- Dashes: spaced U+2014 used as parenthesis appeared in a real Italian chat answer [C][LE-13]; Italian publishing does use the *lineetta* for incisi, so judge density and function, never delete by rule [H].
- Accents: *perché, poiché* (acute), *è* (grave), capital *È* not *E'* [H].
- Sentence-case headings; month and weekday names lowercase (*7 dicembre 2026*); decimal comma, thousands point (*1.250,5*) [H]. English Title Case in headings is P20.

## Register and address
- *tu / Lei / voi*: keep the author's choice. Mixing *tu* and *Lei* toward the same reader is P19; fix to the majority form [H]. Capital *Lei* in formal letters is an optional courtesy: keep it if used.
- Native formulas to keep: *Gentile Dott.ssa...*, *Buongiorno,* as email opener, *Cordiali saluti*, *Distinti saluti*, *Resto a disposizione per eventuali chiarimenti* in formal mail [H].
- Calqued formulas: *Spero che questa email ti trovi bene* (P23) [H].
- Bureaucratic and academic Italian legitimately uses nominal style and impersonal *si*; do not flatten it in those genres [H].

## Patterns in this language
- **P20 / P09** Serial comma *A, B, e C*: found only in GPT-4o texts in the corpus. Strong [D][LE-92].
- **P09** Punctuation poverty: synthetic biographies use almost only full stop and comma. Weak alone; do not insert semicolons to look "human", but keep or restore them where the relation calls for one [D][LE-92].
- **P18** Lexical calques: *accademico* for "scientific" (*riviste accademiche*, 26 of 49 uses inappropriate), *evidenze* for "evidence" (*prove, dati*), *danni statutari*, generalised *come* for "how/as" (*in che modo*), revived *essi*; about one calque per 53 tokens. Strong [D][LE-93]. *fare senso* (natural: *avere senso*) strong [C].
- **P18** English discourse habits: connective right after every full stop as a regular pattern; coordinated clauses with different subjects and the second subject left unexpressed; missing agreement or prepositions inside lists of noun phrases. Moderate [D][LE-92].
- **P18 / P21** *giocare un ruolo cruciale/chiave* stacked with other calques. Moderate; single uses are common in human journalism [H][LE-94].
- **P24 / P25 / P26** Chat formatting in prose: bold phrases, `---` separators, numbered `## 1.` headings. Strong in prose genres [C][LE-13].
- **P27** *Certo!* opener, *Ecco...* wrappers. Strong [C][LE-13].
- **P29** *Provo a riassumerli in modo sistematico*, *In questo articolo vedremo*. Moderate [C][LE-13] / [H].
- **P04** *È importante notare/sottolineare che*; **P02** *In conclusione*; **P12** *fondamentale, cruciale*. Not measured in Italian; act on density only [H].
- **P01** *Non si tratta solo di X, ma di Y*; **P17** *..., sottolineando* tails. Catalogue patterns, no Italian-specific measurement [H].
- Cultural transfer: US-specific content (institutions, school system, legal concepts) transposed to Italy [D][LE-93]. Flag in notes; never replace with invented Italian facts.
- Tells are stale fast: grammar slips and English interference dropped sharply between Nov 2023 and Jun 2025 [D][LE-95]. Prefer mechanisms over word lists.
- Do not apply: English rules on passives (Italian *si* passivante and impersonal constructions are native); dash bans.

## False positives
- Neo-standard features (*lui* as subject, unmarked appositive relatives, many *-mente* adverbs, no euphonic *-d*) are spreading in human Italian; tells only in combination [D][LE-92].
- Many anglicisms in model output also occur in human journalism [D][LE-94]. Established IT loanwords (*server, backup, cloud, storage*) are standard.
- Synonym variation (P22) is taught in Italian schools; weak alone.
- Semicolons, colons, « », curly apostrophes, formal letter formulas, *Lei* capitalised.

## Examples
Illustrative, adapted from the evidence file's researcher-written pairs.
1. Unnatural: «Offriamo server, storage, e backup gestiti.»
   Natural: «Offriamo server, storage e backup gestiti.»
2. Unnatural: «Le riviste accademiche forniscono evidenze che mostrano come il metodo funziona.»
   Natural: «Le riviste scientifiche riportano dati che mostrano in che modo funziona il metodo.»
3. Unnatural: «È importante notare che la migrazione gioca un ruolo cruciale.»
   Natural: «La migrazione è decisiva.» (keep any concrete reason the source gives; add none)

## Sources
- [LE-12] "Wikipedia:Intelligenza artificiale" (linea guida WP:IA), Wikipedia in italiano. https://it.wikipedia.org/wiki/Wikipedia:Intelligenza_artificiale
- [LE-13] "Wikipedia:Bar/Discussioni/Come ci si comporta se si trova una voce scritta con IA", Wikipedia in italiano, 2025-12-29. https://it.wikipedia.org/wiki/Wikipedia:Bar/Discussioni/Come_ci_si_comporta_se_si_trova_una_voce_scritta_con_IA
- [LE-92] Cerruti M., De Cesare A.-M., "L'italiano generato dai modelli linguistici: una (nuova) varietà di lingua?", 2026. https://doi.org/10.13092/vm9ets09
- [LE-93] Tavosanis M., "Valutare la qualità dei testi generati in lingua italiana", AI-Linguistica 1(1), 2024. https://doi.org/10.62408/ai-ling.v1i1.14
- [LE-94] De Cesare A.-M., "L'italiano generato dai Large Language Model: forma, frequenza e funzione delle interferenze con la lingua inglese", talk abstract, Università di Trento, 2025. https://eventi.unitn.it/sites/eventi/files/2025-03/CL_De_Cesare_Abstract.pdf
- [LE-95] "Storia brevissima (ma molto intensa) dell'IA-taliano", LCdM, Università di Milano. https://riviste.unimi.it/index.php/LCdM/article/download/29341/24571/85920
