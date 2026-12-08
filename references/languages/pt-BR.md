# Portuguese, Brazil (pt-BR)

## Status
Status: **partial**
Evidence: partial. The pt.wikipedia signs essay [LE-6] is mostly translated from English and itself warns that English word lists do not transfer to Portuguese; variety markers come from the P3B3 benchmark [LE-45]. No Brazil-specific corpus study of LLM style was found. Benchmark coverage: 2 corpus items of variety pt-BR. Language pt has 4 items: 2 pt-BR, 1 pt-PT, and 1 with variety unset (short-ambiguous). Status stays partial: no native-speaker review, and 2 items do not evaluate the variety.

## Variety and detection
- pt-BR markers: "você" as default second person, proclisis ("me liga", "se trata"), gerund progressive ("estou fazendo"), Brazilian lexis ("ônibus", "geladeira") [LE-45]; also "celular", "trem", "time", "a gente" [H].
- pt-PT markers: "estou a fazer", enclisis ("liga-me"), "tu" with second-person verbs, "autocarro", "frigorífico", "telemóvel", "equipa", "facto" [LE-45][H].
- pt-BR dominates model output, so leakage into pt-BR targets is rare; the risk here is the opposite error: "correcting" Brazilian forms toward European ones [D][LE-45][LE-47].
- Using Brazilian, European, African or other Portuguese "is not a sign of AI" [LE-6]. Never treat variety features as tells; only inconsistency with the requested variety is a defect.
- Colloquial Brazilian features ("tu vai" in some regions, "pra", "tá", "a gente") are native in informal text [H]. Keep them.
- Short or ambiguous text: keep existing forms.

## Typography and orthography
- Decimal comma, point for thousands ("1.250,50"); "R$ 50,00" [H].
- Quotes: “ ” are the usual form in Brazil; « » are rare [H].
- Dates "7 de dezembro de 2026", months lowercase; numeric DD/MM/AAAA [H].
- Spelling under the 1990 Agreement as applied in Brazil: "fato", "ideia", "econômico" (circumflex, vs pt-PT "económico") [H].
- Travessão (U+2014) is native for dialogue and incisos [H]; judge density, never presence.
- Headings in sentence case; no serial comma before "e" [H].
- Informal chat often skips accents and capitals: do not "fix" (P20).

## Register and address
- "você" is the default; "o senhor / a senhora" for formal or respectful address. Keep the author's choice and its consistency [LE-45][H].
- Native email formulas: "Olá, Ana," / "Prezado Sr. Silva," / "Prezados," ... "Atenciosamente," "Abraços," "Abs," (informal); "Fico à disposição", "Qualquer dúvida, estou à disposição" are standard closings [H].
- Calqued: "Espero que este e-mail o encontre bem" (P23) [H].
- Formal synonyms in plain contexts are a register mismatch (P19): see Patterns [C][LE-6].

## Patterns in this language
- P16: copula avoidance, "serve como", "representa", "apresenta", "oferece", "ostenta", "refere-se a" for "é / são / tem". Moderate [C][LE-6].
- P01, P07: "não apenas X, mas também Y", "não X, mas Y", rule of three. Moderate [C][LE-6]. "Não só... mas também" is ordinary Portuguese: weak alone.
- P12, P19: formal synonyms where people use simple words: "foi autor de" (escreveu), "realocou-se" (mudou-se), "utilizou" (usou), "veio a falecer" (morreu). Moderate [C][LE-6].
- P13: "papel fundamental", "legado duradouro" standing in for missing facts. Moderate [C][LE-6].
- P18, P21: unnatural word order, false cognates, wrong regência [C][LE-6]. Examples: "eventualmente" used for "eventually" (it means "occasionally"), "aplicar para uma vaga" (candidatar-se a) [H]. "fazer sentido" is native, not a calque.
- P04: "É importante ressaltar/destacar", "Vale ressaltar". Weak to moderate; a short "vale lembrar" is a normal register marker in Brazilian journalism [H].
- P06: "No mundo atual", "Na era digital", "Em um mundo cada vez mais..." [H].
- P17: evaluative gerund tails ", evidenciando", ", destacando", ", refletindo" [H], by analogy with [LR-4]. The gerund itself is native in pt-BR (progressive, adverbial clauses): flag only unsupported interpretation.
- P27: "Claro! Aqui está...", "Espero ter ajudado", "Fique à vontade para..." in a document [H].
- Translated English vocabulary lists are unvalidated for Portuguese [LE-6]: density hints only.
- Passive: "foi feito", "se" passive and impersonal "se" are native; do not convert by rule [H].

## False positives
- Any pt-BR variety feature in a pt-BR text [LE-6].
- Formal text, perfect grammar, mixed register, isolated connectives ("além disso") are listed as ineffective indicators [LE-6].
- "Fico à disposição", "Atenciosamente" in business mail [H].
- Gerunds in progressive and adverbial use; "fazer sentido" [H].
- Colloquial forms ("pra", "tá", "a gente", "tu vai") in informal text [H].

## Examples
Illustrative: 1-2 researcher-written (LANGUAGE_EVIDENCE.md, pt-BR section), 3 written for this profile.
1. «É importante ressaltar que a plataforma desempenha um papel fundamental na otimização de processos.» -> «A plataforma corta o tempo de cada processo.» (keep the real figure from the source if there is one)
2. «O servidor serve como solução robusta que oferece desempenho.» -> «O servidor é rápido e aguenta picos de acesso.» (only if the source says so)
3. «O escritor veio a falecer em 1998, deixando um legado duradouro.» -> «O escritor morreu em 1998.»

## Sources
1. [LE-6] Wikipédia:Sinais de texto gerado por inteligência artificial. https://pt.wikipedia.org/wiki/Wikip%C3%A9dia:Sinais_de_texto_gerado_por_intelig%C3%AAncia_artificial
2. [LE-45] Ferreira et al., P3B3: A Multi-Turn Conversational Benchmark for Measuring European and Brazilian Portuguese Variety Bias in LLMs, MeLLM 2026. https://aclanthology.org/2026.mellm-1.23.pdf
3. [LE-47] ALBA: A European Portuguese Benchmark, arXiv, 2026. https://arxiv.org/html/2603.26516
4. [LR-4] Reinhart et al., Do LLMs write like humans? https://arxiv.org/abs/2410.16107
