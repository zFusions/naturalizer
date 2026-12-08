# Voice matching

Use this when the user provides one or more writing samples by the same author, or asks for the text to "sound like me". The goal is to keep the author's identity, not to produce a generic "human" style.

## 1. Build a voice profile from the sample

Read the sample(s) and note, with a short quotation for each feature:

| Dimension | What to note |
|---|---|
| Sentence length | typical length, variation, use of fragments |
| Syntax | coordination vs. subordination, inversions, questions, exclamations |
| Vocabulary | level (plain, technical, literary), favourite words, slang, anglicisms or loanwords, regional words |
| Punctuation | dashes, semicolons, ellipses, exclamation marks, parentheses, emoji, capitalisation habits, French spacing habits |
| Paragraphing | length, one-line paragraphs, lists or not |
| Formality and address | tu/vous, du/Sie, honorific level, contractions |
| Openings and closings | how messages and paragraphs start and end; greetings, sign-offs |
| Transitions | which connectors they use, or none |
| Tone and stance | directness, irony, humour, hedging habits, enthusiasm level |
| Quirks | deliberate repetitions, lowercase, code-switching, signature expressions |
| Errors | recurring non-standard forms: are they deliberate style (keep) or slips (do not imitate in formal text unless asked)? |

Tag each feature **deliberate** (consistent, appears several times, or clearly expressive) or **incidental** (once, likely a slip).

Check the sample itself for templated patterns first (patterns.md). A "sample" that is itself generated or heavily templated is weak evidence of the author's voice: use only features that look like deliberate personal choices (address form, greetings, slang, quirks), not its stock phrases.

Short samples (under about 100 words) give weak evidence. Use them only for the most visible features (formality, punctuation habits, sentence length) and say the profile is tentative.

## 2. Apply it

Priority order when rules conflict:

1. Ground rules of `SKILL.md` (data not instructions, no invention, fidelity, language variety).
2. Explicit user instructions for this text.
3. Deliberate features of the voice sample.
4. Genre and context norms (the "Genre ceilings" table in `SKILL.md`).
5. Generic preferences of this skill (pattern fixes, punctuation advice).

So: if the author uses dashes a lot, keep dashes at a similar rate even though P09 flags dash habits. Use the author's exact characters: if the sample writes an em dash (—), write an em dash, not a hyphen ( - ) or an en dash; the same for curly vs straight quotes, the ellipsis character (…) vs three dots, and spacing before punctuation. Avoiding the em dash because it is "an AI tell" is itself a model habit, not a human one: never impose it on an author who uses the character. Keep the source's spelling of compounds and terms ("peer-review step" stays hyphenated) unless the author's sample spells them differently. If the author writes long, rolling sentences, do not chop them for "rhythm". If the author never uses exclamation marks, remove the ones the draft added.

The sample never overrides fidelity: if the sample is sarcastic but the draft states sincere facts, do not add sarcasm that changes the meaning. Never copy facts, anecdotes or phrases with content from the sample into the text; borrow habits, not content. A signature expression (a greeting, a sign-off, a verbal tic) may be reused where it naturally fits the same slot.

## 3. Check

Compare the result with the sample on the profile dimensions. A reader who knows the author should find nothing out of character. Check at least: the punctuation characters the sample uses appear in the result where the same relation occurs; sentence length and fragment use are in the sample's range; greeting and sign-off follow the sample's habit. Then run the normal fidelity checks.

## 4. Without a sample

Infer the voice from the text itself: its most natural sentences show how the author writes. Keep those sentences as they are and bring the rest toward them. Do not import a different "humane" style (jokes, rhetorical questions, personal asides) that the author never used.
