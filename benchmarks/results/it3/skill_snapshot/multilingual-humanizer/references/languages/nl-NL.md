# Dutch (nl-NL)

## Status
Status: **partial**
Evidence: partial (one documented corpus study on English bias in Dutch [LE-27]; otherwise a nl.wikipedia brainstorm, a university guide and a web-agency list [LE-14][LE-96][LE-99]; anglicism judgement from Onze Taal [LE-97][LE-98]). Benchmark coverage: 1 corpus item, variety nl-NL. Status stays partial: no native-speaker review, and 1 item does not evaluate the variety.

## Variety and detection
- Netherlands Dutch. Belgian Dutch (nl-BE, Flemish) is a separate norm: forms such as *gij/ge*, *gsm*, *frigo*, *plezant*, *goesting*, and broader use of *u* are not errors; keep them and do not convert to Netherlands usage [H].
- Surinamese Dutch lexis likewise stays as written [H].
- When the variety is unclear (short text, no markers), keep every existing form and introduce none.

## Typography and orthography
- **Sentence-case headings**: only the first word and proper names capitalised. English Title Case (*Hoe Kiest U De Juiste Plugin?*) is a strong sign of English layout [C][LE-99].
- **Compounds are written as one word** (*klantenservice*, *websiteonderhoud*); split English-style compounds (*klant service*) are errors [C][LE-99] [H for the norm].
- One spelling per word in one text: alternating *rechts-extremisme* / *rechtsextremisme* was documented in model output [D][LE-27].
- Gedachtenstreepjes (dashes) are normal Dutch punctuation; the nl.wikipedia list names them only together with bold text [C][LE-14]. Some human writers now avoid dashes for fear of looking like AI [C][LE-96]: a single dash is not a tell.
- Quotes: „…” or “…”/‘…’ are all used; keep the document's choice and be consistent [H].
- Decimal comma, thousands point; dates *7 december 2026*, months and weekdays lowercase [H].

## Register and address
- *je/jij* vs *u*: choose once per text and keep it. Switching between *je* and *u* on one page is a documented defect (P19, strong) [C][LE-99]. Many Dutch companies address customers with *je*; government and formal letters use *u*. Never change the author's majority choice.
- Possessives follow address: *u/uw*, *je/jouw*; mismatches (*Hoe kiest u ... voor jouw bedrijf?*) are P19 [C][LE-99].
- Native formulas to keep: *Beste ...,*, *Geachte heer/mevrouw*, *Met vriendelijke groet*, *Groet,* in casual mail [H].
- Calqued formulas: *Ik hoop dat deze e-mail u goed bereikt* (P23) [H].

## Patterns in this language
- **P18** English interference: about 16% of annotated linguistic issues in model-written Dutch news were clearly English-linked; invented pseudo-Dutch words (*verkeerscongestatie* for *file*). Strong when a coined word replaces an existing one [D][LE-27].
- **P18** Translated formulas: *Dit gezegd hebbende*, *aan het einde van de dag* (figurative), *Laten we eens kijken naar*. Moderate to strong [C][LE-99].
- **P04** *Het is belangrijk om op te merken dat*. Strong as filler [C][LE-99].
- **P20** Title Case headings; split compounds; inconsistent spelling. Strong [C][LE-99] / [D][LE-27].
- **P19** *je/u* switching. Strong [C][LE-99].
- **P24 / P09** Bold text plus dashes as a formatting habit. Moderate [C][LE-14].
- **P14 / P15** Only promotional or enthusiastic text; weasel words, no sources. Moderate [C][LE-14].
- **P25 / P02** Colon-promise headings (*Snelheid: waarom het ertoe doet*), a final *Conclusie* heading in short texts. Moderate [C][LE-99].
- **P08** Little sentence variety, repeated words, boosters, uniform intros and conclusions. Weak alone: the guide applies English research to Dutch and says Dutch research is scarce [C][LE-96].
- **P01** *Het gaat niet alleen om X, maar om Y*; **P06** *In de huidige digitale wereld*. Catalogue patterns, not measured in Dutch [H].
- Anglicisms: replace only items Onze Taal classes as criticised; accepted and doubtful items stay. Taalunie's Taaladvies avoids the label "anglicisme" altogether [D][LE-97][LE-98].

## False positives
- Once-criticised calques now accepted: *meer en meer*, *je nek uitsteken*, *niet om over naar huis te schrijven* [D][LE-98].
- A single gedachtenstreepje [C][LE-96].
- *je* in commercial and web text; *u* in formal text: both native.
- Established English IT jargon in Dutch tech writing (*inloggen, updaten, deployen*) [H].
- Belgian Dutch forms (see above).

## Examples
Illustrative; 1 and 2 from the evidence file's researcher-written pairs.
1. Unnatural: «Het is belangrijk om op te merken dat onze Klant Service 24/7 beschikbaar is.»
   Natural: «Onze klantenservice is dag en nacht bereikbaar.»
2. Unnatural (heading): «Hoe Kiest U De Juiste Hosting Voor Jouw Bedrijf?»
   Natural: «Hoe kiest u de juiste hosting voor uw bedrijf?»
3. Unnatural: «Dit gezegd hebbende, laten we eens kijken naar de prijzen.»
   Natural: «Dan de prijzen.»

## Sources
- [LE-14] "Wikipedia:Wikiproject/AI/AI-slop", Nederlandstalige Wikipedia, 2026. https://nl.wikipedia.org/wiki/Wikipedia:Wikiproject/AI/AI-slop
- [LE-27] Rigouts Terryn A., de Lhoneux M., "Exploratory Study on the Impact of English Bias of Generative Large Language Models in Dutch and French", HumEval @ LREC-COLING 2024. https://lrec-conf.org/proceedings/lrec-coling-2024/humeval/pdf/2024.humeval-1.2.pdf
- [LE-96] Vrije Universiteit Amsterdam, "ALP Gids: AI-teksten herkennen". https://vu.nl/nl/over-de-vu/meer-over/alp-gids-ai-teksten-herkennen
- [LE-97] Genootschap Onze Taal, Taalloket "anglicismen (leenvertalingen uit het Engels)". https://onzetaal.nl/taalloket/anglicismen
- [LE-98] Coppen P.-A., "De bonte wereld van de hedendaagse anglicismen", Onze Taal, september 2022. https://onzetaal.nl/tijdschrift/september-2022/artikel/de-bonte-wereld-van-de-hedendaagse-anglicismen
- [LE-99] WebMaintor, "ChatGPT-tekst herkennen: de signalen die lezers zien", 2026-05-13. https://webmaintor.com/ai-tekst-herkennen/
