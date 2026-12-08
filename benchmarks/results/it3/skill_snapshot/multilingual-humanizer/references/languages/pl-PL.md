# Polish (pl-PL)

## Status
Status: **partial**
Evidence: partial (one measured corpus comparison [LE-86], one dated pilot on GPT-3.5 errors [LE-85], practitioner lists with a small human baseline [LE-87][LE-88], PWN typography rules [LE-89][LE-90]). Benchmark coverage: 1 corpus item, variety pl-PL. Status stays partial: no native-speaker review, and 1 item does not evaluate the variety.

## Variety and detection
- One standard variety. Script markers: ą ę ł ś ż ź ć ń ó.
- Regional forms (Kraków *na pole* vs Warsaw *na dwór*, Silesian or Podhale lexis) and diaspora usage are the author's voice; never normalise them [H].
- Short or ambiguous text: keep every existing form.

## Typography and orthography
- **Quotation marks „…”** (low-high); « » or » « for nested quotes. Straight " " and English “…” are typographically incorrect in Polish [D][LE-89][LE-90].
- Sentence-case headings; English Title Case (*Jak Wybrać Najlepszy Hosting?*) is a tell [C][LE-87][LE-88].
- Dash: Polish uses a spaced dash (*myślnik*, usually the en dash –) natively. A long U+2014 dash pasted from an English interface is a community-reported tell [C][LE-87][LE-88]; judge by form and density, never strip native dashes [H].
- Commas before *że, który, ponieważ, aby, gdy* are obligatory; do not remove them when "lightening" the text [H].
- Decimal comma, space as thousands separator (*1 250,5*); dates *7 grudnia 2026 r.*, months lowercase [H].

## Register and address
- Formal: *Pan / Pani / Państwo* with third-person verbs (*Czy może Pan...*). Informal: *ty / wy*. Keep the author's choice; mixing within a message is P19 [H].
- Capitalised *Ty, Ciebie, Twój* in letters and customer messages is a deliberate courtesy; keep it if used [H].
- Native formulas to keep: *Szanowny Panie / Szanowna Pani*, *Dzień dobry,* as email opener, *Z poważaniem*, *Pozdrawiam* [H].
- Calqued formulas: *Mam nadzieję, że ten e-mail zastaje Cię w dobrym zdrowiu* (P23) [H].

## Patterns in this language
- **P18** Relative-clause chaining and explicit subjects: model text has many more relative pronouns (*który/która/które*) and nominative pronouns, fewer prepositions, than human documents. Polish is pro-drop: redundant *on/ona/oni/ja* are English-like. Moderate (density) [D][LE-86].
- **P18** Calques *w oparciu o*, *zaadresować problem*, *dostarczać wartość*, *na końcu dnia*, *dedykowany* (for "intended for"). Moderate to strong [C][LE-87]; linguists criticise semantic calques like *dedykować* and English-style nominative noun+noun compounds (*Miłosz Festiwal*) [D][LE-91].
- **P04 / P02** Sentence-initial *Ponadto, Co więcej, Warto zauważyć, Podsumowując*: in a 2012-2018 human archive *ponadto, co więcej, podsumowując, w dzisiejszych czasach, zagłębmy się* occurred 0 times. Moderate [C][LE-87][LE-88].
- **P16** *stanowi*, *odgrywa rolę* where *jest* suffices. Moderate [C][LE-88].
- **P12** *kompleksowy*; **P06** *w dzisiejszych czasach*, *w dzisiejszym cyfrowym świecie*. Moderate in clusters [C][LE-88].
- **P01** *To nie tylko X – to Y*; **P07** triplets. Moderate [C][LE-88].
- **P20** English quotes, U+2014 dashes, Title Case headings. Strong [C][LE-87][LE-88].
- **P21** Odd collocations, agreement errors in side constructions, a comma between subject and predicate; **P11** repetition of prompt phrases. Moderate, dated (GPT-3.5 essays) [D][LE-85].
- **P08** Lower burstiness, more uniform sentence length. Weak alone [D][LE-86].
- Do not apply: English passive rules (Polish impersonal *-no/-to* forms and *się* constructions are native); dash bans.

## False positives
- *warto*, *kluczowy* (*słowa kluczowe*), *nie tylko..., ale też* occurred in human texts before ChatGPT [C][LE-88]. Only *warto zauważyć*-type filler is suspect.
- Relative clauses are frequent in formal Polish; [LE-86] measured technical reports only.
- *serwer dedykowany* is the established market term for a dedicated server in hosting; keep it [H].
- Native spaced dashes, obligatory commas, *Pan/Pani* forms, *należy* in instructions [H].

## Examples
Illustrative, written for this profile.
1. Unnatural: «Warto zauważyć, że w oparciu o dane ta usługa odgrywa kluczową rolę.»
   Natural: «Dane pokazują, że ta usługa jest tu najważniejsza.»
2. Unnatural (heading, quotes): `Jak Wybrać Najlepszy Hosting? "Poradnik"`
   Natural: `Jak wybrać najlepszy hosting? „Poradnik”`
3. Unnatural: «Ona powiedziała, że ona przyjdzie jutro.»
   Natural: «Powiedziała, że przyjdzie jutro.»

## Sources
- [LE-85] Mazur R., "O poprawności językowej tekstów generowanych przez SI na przykładzie ChatuGPT", LingVaria, 2024. https://doi.org/10.12797/lv.19.2024.37.08
- [LE-86] Kutyła M. et al., "Feature comparison between human-written and LLM-generated documents - a case study", Poznań Studies in Contemporary Linguistics, 2026. https://doi.org/10.1515/psicl-2025-0063
- [LE-87] Krupiński M., "8 fraz, które zdradzają, że tekst napisało AI (po polsku)", 2026-07-07. https://krupinskiai.pl/blog/frazy-ktore-zdradzaja-tekst-ai
- [LE-88] Rybicki M., "Jak rozpoznać tekst napisany przez AI i ocenić jego jakość", copywriterzy.com, 2026-10-12. https://copywriterzy.com/jak-rozpoznac-tekst-napisany-przez-ai/
- [LE-89] Słownik języka polskiego PWN, Zasady pisowni, "Cudzysłów" (98). https://sjp.pwn.pl/zasady/cudzyslow;629866.html
- [LE-90] Wolański A., "Cudzysłów i kursywa" and "różne cudzysłowy", PWN Poradnia Językowa. https://sjp.pwn.pl/poradnia/haslo/cudzyslow-i-kursywa;19162.html ; https://sjp.pwn.pl/poradnia/haslo/rozne-cudzyslowy;8987.html
- [LE-91] Dunaj B., Mycawka M., "O potrzebnych i niepotrzebnych zapożyczeniach z języka angielskiego", Studia Linguistica XII, 2017. https://ruj.uj.edu.pl/server/api/core/bitstreams/014bf90e-e806-40e6-b95a-dc25910b86d5/content
