# French, France (fr-FR)

## Status
Status: **partial**
Evidence: partial. A language-aware community page (fr.wikipedia [LE-2]), two corpus studies (English interference [LE-27]; nominal style in one genre [LE-20]), typography norms [LE-23][LE-24]. French phrase-level lists come from journalism derived from English [LE-21] and are not measured. Benchmark coverage: 12 corpus items, all variety fr-FR. Status stays partial: no native-speaker review, and 12 items are not enough to call the profile evaluated.

## Variety and detection
- fr-FR vs fr-CA: Quebec uses "courriel", "fin de semaine", "magasiner", "présentement" and no space (or a thin space) before ; ! ? [LE-23][H for lexis]. fr-BE / fr-CH: "septante", "nonante" (CH also "huitante") [H].
- Never apply the Quebec spacing rule to fr-FR text or the France rule to fr-CA text [LE-23][LE-24]. For fr-CA, BE or CH text, keep its own vocabulary and typography.
- English words in tech and hosting registers ("cloud", "backup", "ticket", "dev") are legitimate jargon; do not francise them in technical text. In general prose, Académie française and FranceTerme equivalents are the official preference [LE-25][LE-26].
- Ambiguous or short text: keep existing forms; introduce no regional marker.

## Typography and orthography
- Non-breaking space (U+00A0, or narrow U+202F) before : ; ! ? and inside « » in France [LE-24]. Before % and currency symbols: "50 %", "37,83 €" [LE-23][LE-24].
- Quotes: « » with inner spaces are primary; “ ” only as a secondary (inner) form [LE-24]. Mixing « » and " " in one text is a documented LLM defect [D][LE-27].
- Apostrophe: typographic ’ is preferred in edited French; straight ' is acceptable and is Wikipedia's own convention [LE-24][LE-2]. Keep whichever the text uses consistently.
- Dashes: the tiret cadratin (U+2014) and demi-cadratin (U+2013), spaced, are native for incises and dialogue [LE-2]. Only density and English-style use (a dash standing in for a colon or comma in every sentence) are suspicious.
- Headings in sentence case; English Title Case ("Comment Choisir Le Bon Serveur") is a reported tell [C][LE-2].
- Decimal comma, space as thousands separator ("1 250,5"); dates "7 décembre 2026", "07/12/2026"; days and months lowercase [H].
- No serial comma before "et" in a simple list [H].
- Casual chat (SMS, Discord): people often skip non-breaking spaces and capitals. Do not "fix" typography there (P20).

## Register and address
- Keep tu or vous exactly as the author chose; mixing within one text is a defect: use the majority form [H].
- Native letter formulas to keep: "Madame, Monsieur," ... "Je vous prie d'agréer, Madame, Monsieur, l'expression de mes salutations distinguées." Emails: "Bonjour," / "Bonjour Madame Martin," ... "Cordialement," "Bien à vous," "Bonne journée," [H].
- "N'hésitez pas à me contacter" is a standard closing in French business email; it is residue (P27) only in an article or document, or after a chatbot answer [H].
- Stacked courtesies are a tell: "Je vous prie d'agréer..." (or "salutations distinguées") followed by "Cordialement" and "N'hésitez pas à me contacter" in the same email doubles or triples the same move. Keep the one formula that fits the register; cut the rest (P11) [H].
- Calqued: "J'espère que ce message vous trouve en bonne santé" (from "I hope this finds you well"), "Merci pour votre patience et compréhension" (P23) [H].
- Academic and administrative "nous" (de modestie) is native [H].

## Patterns in this language
- P18: English words and literal idiom transfers. Strong. GPT-4 French had a high share of English items not generally used in French; example calque "si vous ne pouvez pas les battre, alors rejoignez-les" [D][LE-27]. Also "faire du sens" (avoir du sens), "adresser un problème" (traiter, régler), "supporter un projet" (soutenir), "prendre place" for "take place" (avoir lieu), possessive for body parts ("j'ai levé ma main") [H].
- P20: mixed « » and " " [D][LE-27]; Title Case headings [C][LE-2]; missing non-breaking spaces in formal text [LE-24]. Moderate to strong in edited text.
- Nominal, standardised style: many nouns, possessive determiners and figures; few verbs, pronouns, adverbs; overuse of "devoir", "continuer", "nous" [D][LE-20], measured in one genre (presidential New Year addresses). Moderate; turn the main noun back into a verb. Normal in administrative and legal French.
- P04, P02, P29: "il est important de noter", "il est crucial de comprendre", "comme nous l'avons vu", "plonger dans les détails", "en conclusion". Moderate [C][LE-21].
- P27: "en tant qu'IA", "Je suis désolé, je ne peux pas...", "Pouvez-vous reformuler votre demande ?", "Bien sûr ! Voici...". Strong when present [C][LE-22].
- P24, P25, P02: sections of one to three paragraphs, question-form headings, a final "Conclusion" or "Héritage" section, heavy bullets, bold, bold+italics, tables [C][LE-2].
- P14, P19: "langue de bois", promotional or "politiquement correct" tone, empty stereotypes [C][LE-2].
- P06, P12: "Dans un monde en constante évolution", "véritable", "crucial", "incontournable", "En somme". Weak; no French source measured them [H].
- P17: tails such as ", soulignant ainsi son importance", ", témoignant de", ", reflétant" [H], by analogy with the English participial finding [LR-4]. Keep participles that carry a real cause or time relation.
- P01: "Ce n'est pas seulement X, c'est Y", "Il ne s'agit pas de X mais de Y" [H]. "Non seulement... mais aussi" is ordinary French: weak alone.
- P09: see Typography; never strip native dashes.
- P22: French schooling teaches avoiding repetition; synonym cycling is weak alone [H].
- Passive voice: French often prefers "on" or an active verb; models translating English plans may over-use "être + participe" [H]. Do not convert agentless passives by rule.

## False positives
- Typographic apostrophe ’ outside Wikipedia contexts [LE-24][LE-2].
- Tiret cadratin in incises and dialogue [LE-2].
- Formal letter formulas, "Cordialement", "N'hésitez pas à me contacter" in emails [H].
- Nominal style in administrative, legal and academic French [LE-20].
- Machine-translated text shows LLM-like defects; it is not evidence of a model [LE-2].
- English jargon in tech and dev registers; Quebec, Belgian, Swiss forms in their own texts [LE-23][LE-25].
- Heterogeneous style (polished passages next to rough ones) is a sign of pasting, not something to "fix" [LE-2].

## Examples
Illustrative: 1-3 researcher-written (LANGUAGE_EVIDENCE.md, fr-FR section), 4 written for this profile.
1. « Dans le paysage numérique actuel, il est important de noter que la sauvegarde joue un rôle crucial dans la sécurité de vos données. » -> « Sans sauvegarde hors site, une seule panne de disque peut vous faire perdre vos données. » (only if the source text supports "hors site")
2. `Une question? Écrivez-nous: "support@exemple.fr"` -> `Une question ? Écrivez-nous : « support@exemple.fr »` (non-breaking spaces)
3. « Comment Choisir Le Bon Serveur Pour Votre Projet » -> « Comment choisir le bon serveur pour votre projet »
4. « Ça fait du sens d'adresser ce problème maintenant. » -> « Il est logique de régler ce problème maintenant. »

## Sources
1. [LE-2] Aide:Identifier l'usage d'une IA générative, Wikipédia en français. https://fr.wikipedia.org/wiki/Aide:Identifier_l%27usage_d%27une_IA_g%C3%A9n%C3%A9rative
2. [LE-20] Labbé, Labbé, Savoy, ChatGPT as speechwriter for the French presidents. https://arxiv.org/abs/2411.18382
3. [LE-21] Missiaen, Si votre collègue emploie cette expression..., Journal du Net, 2025. https://www.journaldunet.com/management/emploi-cadres/1539365-im1-collegue-utilise-chatgpt/
4. [LE-22] Manach, Comment tenter d'identifier les textes émanant d'IA génératives ?, Next.ink, 2023. https://next.ink/article/71730/comment-tenter-didentifier-textes-emanant-dintelligences-artificielles-generatives
5. [LE-23] OQLF, Espacement avant et après les signes de ponctuation et les symboles. https://vitrinelinguistique.oqlf.gouv.qc.ca/22039/la-typographie/espacement/espacement-avant-et-apres-les-signes-de-ponctuation-et-les-symboles
6. [LE-24] Convention:Typographie, Wiktionnaire. https://fr.wiktionary.org/wiki/Convention:Typographie
7. [LE-25] Académie française, Dire, ne pas dire, DNP1413 (Anglicismes et néologismes). https://dictionnaire-academie.fr/article/DNP1413
8. [LE-26] Ministère de la Culture, FranceTerme. https://www.culture.fr/franceterme
9. [LE-27] Rigouts Terryn & de Lhoneux, Exploratory Study on the Impact of English Bias of Generative LLMs in Dutch and French, HumEval 2024. https://lrec-conf.org/proceedings/lrec-coling-2024/humeval/pdf/2024.humeval-1.2.pdf
10. [LR-4] Reinhart et al., Do LLMs write like humans? https://arxiv.org/abs/2410.16107
