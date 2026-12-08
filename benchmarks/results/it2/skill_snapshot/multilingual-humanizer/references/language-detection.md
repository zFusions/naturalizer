# Language and variety identification

## 1. Procedure

1. **Script**: Latin, Cyrillic, Arabic, Han, kana, Hangul, Devanagari, etc. Kana means Japanese; Hangul means Korean; Han without kana is usually Chinese (simplified vs traditional characters distinguish zh-CN/zh-SG from zh-TW/zh-HK).
2. **Language**: function words and morphology (fr "le, la, les, des, est, que"; es "el, los, que, es, por"; pt "o, os, não, é, você, ção"; it "il, gli, che, è, per, non"; de "der, die, das, und, ist, nicht"; nl "de, het, een, en, is, niet, ij"; pl "się, że, nie, jest, ą, ę, ł"; ru "и, в, не, что, это"). `scripts/analyze.py` gives a rough heuristic guess; your own reading takes priority.
3. **Variety**: only from positive evidence (see table). Absence of markers is not evidence.
4. **Confidence**: high (several independent markers), medium (one marker or genre cue), low (short text, no markers). State it in the notes.

## 2. Variety markers (non-exhaustive)

| Pair | Markers |
|---|---|
| en-US vs en-GB | -or/-our, -ize/-ise (Oxford spelling uses -ize in British text: weak), -er/-re, "program"/"programme", "toward"/"towards", date order 12/31 vs 31/12, "Mom"/"Mum", "apartment"/"flat", "fall"/"autumn", collective noun plural agreement (en-GB "the team are"), single quotes as primary (en-GB, common in publishing) |
| pt-BR vs pt-PT | pt-BR: "você" as default address, gerund progressive "estou fazendo", proclisis "me disse", "ônibus, trem, celular, time"; pt-PT: "estou a fazer", enclisis "disse-me", "tu" common informally, "autocarro, comboio, telemóvel, equipa", spelling "facto, receção" (post-1990 agreement still differs: "fato"/"facto") |
| es-ES vs es-MX (and Latin America) | es-ES: "vosotros" forms (habéis, tenéis), "ordenador, coche, móvil, vale, conducir"; es-MX: "ustedes" for plural you, "computadora, carro, celular, platicar, ahorita, padre (cool), ¿mande?"; voseo (vos tenés) points to Río de la Plata or Central America, not Mexico |
| fr-FR vs fr-CA vs fr-BE/CH | fr-CA: "courriel, magasiner, char, fin de semaine, présentement", different typography habits (fewer spaces before ? !); fr-BE/CH: "septante, nonante"; fr-CH: "huitante" |
| de-DE vs de-AT vs de-CH | de-CH: no ß (ss), "Velo, parkieren"; de-AT: "Jänner, heuer, Paradeiser" |
| zh-CN vs zh-TW/HK | simplified vs traditional characters; vocabulary "软件/軟體", "信息/資訊", "视频/影片" |
| ar | MSA vs dialect (Egyptian "ده، إزاي", Levantine "هيك، شو", Gulf "شلون", Maghrebi "واش، بزاف"); do not convert dialect to MSA unless asked |

## 3. Short and ambiguous texts

- Under about 15 words, or text of mostly names, numbers and loanwords: do not claim a variety. Keep every existing form; do not introduce markers of any variety.
- Closely related languages (es/pt/gl, cs/sk, sr/hr/bs, da/no/sv, ms/id): check carefully; state low confidence if unsure.
- Never "correct" a variety into another (pt-BR "você está fazendo" is not an error for pt-PT "estás a fazer").

## 4. Mixed-language text

- **Intentional code-switching** (Franglais in chat, Spanglish, English tech terms in French or German dev talk, Hinglish, Taglish): it is the author's voice. Keep the switches; do not translate the embedded words.
- **Quoted foreign material**: leave as quoted.
- **Document in two languages** (bilingual notice): edit each part in its own language with its own typography.
- **Accidental leakage** (an English sentence left in a French text by a generation tool, or a sentence calqued from English): this is a problem only if the context shows it is unintended (formal text, no other switching). Flag it in the notes; translate only if the user asked for a monolingual text.

## 5. Which profile to load

Use the most specific profile available: `pt-BR.md` for Brazilian Portuguese; for a variety without its own profile, load the closest profile of the same language and keep the variety's forms from the text itself (e.g. fr-CA text: load `fr-FR.md`, but keep Quebec vocabulary and typography). If no profile exists for the language, follow the fallback in `languages/README.md`.
