# Korean (ko-KR)

## Status
Status: **partial**
Evidence: partial (one ACL 2025 study on comments [LE-71], one study on student papers [LE-73], several Korean studies read as abstracts only [LE-74][LE-75][LE-76]; 국립국어원 punctuation rules [LE-77]). Phrase-level tells are untested hypotheses and the speech-level rules below are general knowledge, not sourced: prefer conservative edits. Benchmark coverage: 1 corpus item, variety ko-KR. Status stays partial: no native-speaker review, and 1 item does not evaluate the variety.

## Variety and detection
- Hangul means Korean. ko-KR follows the South Korean standard (표준어, 한글 맞춤법).
- North Korean (문화어) and Yanbian Korean differ in spelling and lexis (e.g. no 두음법칙: 로동, 리용 for 노동, 이용); never convert them to the southern norm unless asked [H].
- Regional dialect (경상도, 전라도 forms) in casual writing is the author's voice; keep it [H].
- Short or ambiguous text: keep every existing form.

## Typography and orthography
- 국립국어원 (2015): “ ” for direct speech and quotation, ‘ ’ for nested quotes and inner thought; 가운뎃점 ㆍ for paired or grouped items (comma allowed); 물결표 ∼ for ranges (hyphen allowed); 줄임표 …… or ... [D][LE-77].
- 띄어쓰기 follows 한글 맞춤법 and can change meaning; do not normalise spacing blindly, and keep casual spacing in chat [H].
- Korean internet conventions in comments and chat (ㅋㅋㅋ, ㅠㅠ, ㆍ, ♡, ★, repeated characters, line breaks) are human features: 26% of human comments contain formatting characters vs 1% of model comments; repeated characters 52% vs 12% [D][LE-71]. Keep them; **never insert them** if the author did not use them.
- Numbers: comma for thousands, decimal point; dates 2026년 12월 7일 or 2026. 12. 7. [H]. No letter case: title-case rules do not apply.

## Register and address
- Speech levels must be preserved: 하십시오체 (합니다체, formal), 해요체 (polite), 해체 (반말), 해라체 (plain written style of essays, news, academic text) [H]. Mixing levels toward one reader is P19 [H]. Do not convert 해라체 academic prose into 합니다체.
- Honorific -시- and 님 follow the relationship; keep them [H].
- Chat and comments use 해요체 or 반말 with internet conventions; model text defaults to formal expressions (「것 같다」, 「에 대해」) and more connectives [D][LE-71].
- Native formulas to keep: 안녕하세요, 감사합니다, 수고하세요, 잘 부탁드립니다, 확인 부탁드립니다 [H].

## Patterns in this language
- **P19** Formal, connective-heavy register in comments and chat. Strong in chat/comment genres [D][LE-71]. Lighten the register only toward what the author already uses.
- **P08** More and shorter sentences (48.7 vs 54.2 characters), lower lexical diversity [D][LE-73]; narrower distribution of sentence features [D][LE-74]. Weak alone.
- **P04 / P12** Example and emphasis connectives 특히, 예를 들어, 즉, 예컨대, 다시 말해 used more, conditional ones (한다면, 라면) less. Moderate (density) [D][LE-73].
- **P24 / P25** 개조식 outline style with Ⅰ→1→1)→(1)→① numbering in essay assignments. Strong in essays only [D][LE-73].
- **P15** English-language references and fabricated citations in papers. Strong; verify or flag, never invent a replacement [D][LE-73].
- **P17** Nominal style: more noun phrases and modifiers, fewer verb and adjective phrases. Moderate; turn the main noun back into a verb (「백업 진행을 하는 것」 → 「백업하는 것」) [D][LE-74].
- **P14 / P13** More positive sentiment; exaggerated narration, assertive tone, compulsive structural completeness, failure to omit information. Moderate [D][LE-74][LE-76] (abstracts).
- **P18** 번역투: double passive (되어지다, 보여지다), English prepositions rendered literally (~을 통해, ~에 대해, ~에 있어서), Japanese-origin particles. Moderate; documented in human writing too, and it has functions by genre [D][LE-75].
- **P12 / P02** 「~것이 중요합니다」, 「이를 통해」, 「결론적으로」, uniform 「-습니다」 endings. Weak to moderate, untested [H].
- **P01** 「단순한 X가 아니라 Y입니다」; **P27** 「물론입니다!」, 「도움이 되셨길 바랍니다」. Catalogue patterns [C].
- Model-specific comma and enumeration habits differ across GPT, Claude and Gemini versions [D][LE-76]: do not rely on fixed lists.
- Do not apply: English passive rules (single passives are native; only double passives are a tell); dash rules.

## False positives
- 개조식 is a legitimate genre in reports and government documents [H]; [LE-73] flags it only in essay assignments.
- 번역투 has functions and meanings by genre, e.g. in theses [D][LE-75].
- Formal 「-습니다」 is correct in announcements, notices and presentations [H]; 해라체 in academic writing.
- 「것 같다」 as genuine softening in speech-like text [H].

## Examples
Illustrative; 2 from the evidence file, 1 and 3 written for this profile.
1. Unnatural: 「따라서 정기적인 백업을 하는 것이 중요합니다.」
   Natural: 「그래서 백업은 정기적으로 해야 합니다.」
2. Unnatural (chat reply in announcement register): 「문의하신 내용에 대해 확인한 결과, 해당 문제는 해결되었음을 알려드립니다.」
   Natural (chat): 「확인해 보니 이제 해결됐어요!」
3. Unnatural (double passive): 「이 방법은 많이 사용되어지고 있습니다.」
   Natural: 「이 방법은 많이 쓰이고 있습니다.」

## Sources
- [LE-71] KAIST News, "AI가 여론 조작? 한국어 'AI 생성 댓글' 탐지 기술 개발" (XDAC, ACL 2025), 2025-06-24. https://www.kaist.ac.kr/news/html/news/?skey=keyword&sval=%EA%B1%B0%EB%8C%80%EC%96%B8%EC%96%B4%EB%AA%A8%EB%8D%B8
- [LE-73] 박종향, 김은영, 「생성형 AI 텍스트와 인간 텍스트의 내용 및 문체 비교 연구」, 교양교육연구 19(6), 2025. https://doi.org/10.46392/kjge.2025.19.6.71
- [LE-74] Park S. et al., "A Comparative Study of Korean Linguistic Patterns between Human and Artificial Intelligence", The Korean Language and Literature, 2024. https://doi.org/10.31889/kll.2024.3.206.5
- [LE-75] Choi Y., "On the Function and Meaning of Korean Translationese: Translationese in Thesis Writing", 어문론집, 2023. https://doi.org/10.15565/jll.2023.3.93.395
- [LE-76] 황석준, 「한국어 LLM의 개인 방언 규명과 서비스 작문 가이드라인 제안」, 2026. https://www.dbpia.co.kr/journal/articleDetail?nodeId=NODE12579657
- [LE-77] 국립국어원, 「한글 맞춤법」 문장 부호 개정 (2015) and 「문장 부호 해설」. https://www.korean.go.kr/nkview/nklife/2014_4/24_0413.pdf ; https://www.korean.go.kr/front/etcData/etcDataView.do?etc_seq=430&mn_id=46
