# Rewriting process: details and edge cases

Contents: 1. Calibrating the level · 2. Diagnosis format · 3. Rewriting techniques by pattern family · 4. Long texts and files · 5. Output templates · 6. When to ask instead of edit · 7. Purpose kept, in plainer words · 8. Human texture · 9. Self-check list

This file expands the workflow in `SKILL.md`. Read it when the level is hard to choose, the text is long, or the user wants a particular output mode.

## 1. Calibrating the level

Count the strong signs, the moderate signs, and how much of the text they cover.

| Observation | Typical level |
|---|---|
| No strong sign; 0-2 weak signs | 0 |
| Chatbot residue only (wrapper around otherwise good content) | 1 (strip wrapper) |
| 1-3 strong signs in different places, rest natural | 1 |
| Strong signs concentrated in an intro, a conclusion or one section | 2 |
| Template structure the genre does not require, paragraphs otherwise natural | 2 |
| Strong signs in most paragraphs, or template structure combined with pervasive inflation | 3 |
| Translationese throughout a non-English text | 3, keeping every proposition |
| Voice sample + the user wants "sounds like me" | 4 |

Adjust down for: informal genres, regulated genres, quoted material, text the user says is their own and only needs polishing, and any structure the genre requires (the school-essay scaffold, IMRaD sections, legal structure). A structure that looks templated but is mandated is not evidence for a higher level. Adjust up only when the user asks.

### Worked calibration examples (illustrative)

1. **Level 0.** "Petit retour sur la réunion de ce matin : on garde la date du 14, mais Julien veut revoir le budget avant vendredi. Je vous tiens au courant." Natural French work message: specific, correct register, typography fine. Return unchanged.
2. **Level 1.** "Thanks for the update! Moving the launch to the 14th works for us. I hope this helps and let me know if you need anything else!" Only the closing is residue-like, and even "let me know" is a normal human closing. Remove "I hope this helps" (it answers no question), keep the rest.
3. **Level 2.** A good technical paragraph followed by "In conclusion, robust caching is not just a performance optimization, it's a strategic imperative that underscores our commitment to excellence." Rewrite only the last sentence, or cut it.
4. **Level 3.** A Spanish blog post that opens "En el mundo actual, en constante evolución...", has three sections each ending with a one-line moral, and closes "En resumen, ...". Rewrite the post from its claims.
5. **Level 2.** A French school essay ("rédaction") whose paragraphs open with "Tout d'abord / Ensuite / Cependant / Pour conclure" and whose conclusion restates the thesis with one inflated tail ("...un animal qui a profondément marqué l'histoire de l'humanité"). The scaffold and the restatement are required genre moves: keep them verbatim. Fix only the inflated tail, in plainer words. Do not smooth the other paragraphs; their plain, repetitive school register is the author's voice.
6. **Level 2, not 3.** A blog post with "First / Second / Third" paragraph openers and an "In conclusion" closer, but otherwise plain sentences and no inflation. The template alone is level 2: remove or vary the scaffold, keep the sentences. A level-3 rewrite here replaces natural plain prose with smoother generic prose, which reads *more* generated, not less.

## 2. Diagnosis format (analysis mode or internal)

For each finding: `location | pattern | strength | why it reads unnatural here | proposed fix`. Then a verdict line: `level N because ...`. Also list "keep" items: details and quirks that carry the voice.

## 3. Rewriting techniques by pattern family

- **Staging (P01-P06)**: find the claim being staged and write it as the sentence. Delete announcements. Openers start with the first specific point. In a staged contrast ("not just X, but Y"), both X and Y are usually claims: keep them in a plain sentence ("X, and also Y").
- **Rhythm (P07-P11)**: merge two short sentences that share a subject; split a long one at its real joint; vary paragraph length by content. Do not insert artificial "burstiness"; vary only where meaning allows.
- **Inflation (P12-P17)**: replace evaluation with the fact under it. If there is no fact under it, cut it, unless it carries a point of the author's: an opinion, a positioning claim, a milestone, a feeling, a recommendation. Then keep the point in plainer words ("a real refuge for book lovers" -> "a place for people who love reading").
- **Language fit (P18-P23)**: rebuild the sentence in the language's own syntax: start from the meaning, not from the words. Check the profile for the native collocation and the variety's forms.
- **Formatting (P24-P26)**: decide what the target medium renders. Keep lists that are real lists.
- **Leftovers (P27-P31)**: delete wrappers; lead replies with the answer. A courtesy move that is normal in the genre (an offer to help at the end of a customer email, thanks in a work message) is not a wrapper: make it plain, do not delete it.

## 4. Long texts and files

- Work section by section, but diagnose the whole document first: template structure is only visible at document scale.
- Keep headings, anchors and cross-references stable unless they are themselves the problem.
- In file mode, never touch code blocks, inline code, front matter, tables of data, link targets, HTML attributes, or templating syntax.
- Report which sections were reviewed, and any you could not cover.

## 5. Output templates

**Default**

```
<final text>

---
Notes: language: fr-FR (high confidence) · context: email · level 1
- Removed the closing formula calqued from English ("J'espère que ce message vous trouve bien").
- Kept the informal "on" and the abbreviation "RDV" (author's register).
```

Write the notes in the user's conversation language (which may differ from the text's language).

**Level 0**

```
<text, unchanged>

---
Notes: language: es-MX (medium confidence) · context: chat · level 0
The message already reads naturally; no changes made.
```

**Analysis only**: findings table + verdict + "what to keep". No rewrite unless asked.

## 6. When to ask instead of edit

Ask (briefly) only when a wrong guess would be costly and cannot be undone by the user easily: the language variety is ambiguous AND the user asked for a full rewrite; or the request conflicts with fidelity (e.g. "add some personal anecdotes": offer to include anecdotes the user provides, never invent them). Otherwise make the conservative choice and state the assumption in the notes.

## 7. Purpose kept, in plainer words

Marketing and social posts lose their point when the inflation is deleted and the claim goes with it. Keep the positioning and the invitation. Drop the empty intensifiers.

Shop page:

```
Before: Nestled in the heart of the old town, our bakery is so much more than a shop: it is a true haven for the neighbourhood. We bake 12 kinds of bread each morning. Come and see us on Mill Lane.
After:  Our bakery is a shop and a place the neighbourhood uses. We bake 12 kinds of bread each morning. Come and see us on Mill Lane.
```

Social post:

```
Before: In today's fast-paced world, rest is not just a luxury, it is a necessity. I slept 7 hours last night. In conclusion, start tonight.
After:  Rest is a luxury and a necessity. I slept 7 hours last night. Start tonight.
```

The number, the address, both halves of the contrast and the invitation are still there. "Nestled", "true haven", "fast-paced world" and "in conclusion" are not.

## 8. Human texture: what makes a rewrite read like a person

Removing patterns is half the job. The other half is leaving (or restoring) the unevenness that machines iron out. In a level 2-3 rewrite, check each paragraph against these:

- **Uneven effort.** Not every sentence deserves the best wording. If your rewrite gives a throwaway line the same care as the thesis, it reads generated. Let minor sentences stay plain.
- **Concrete over abstract.** Prefer the noun the author could point at, the verb that does something, the number they gave. Abstract elevation ("plays a crucial role", "contributes significantly") is inflation even when grammatically fine (see P13/P16).
- **Keep odd-but-clear choices.** A repeated word that is not a pattern, an unusual but correct collocation, a sentence that starts mid-thought, a blunt short sentence after a long one: these are voice. Do not normalize them.
- **Rhythm follows meaning.** A complicated point earns a longer sentence; a hard truth earns a short one. Uniform cadence is a tell (P08): vary it where meaning allows, not mechanically.
- **Honest moments stay honest.** A judgement, a complaint, an enthusiasm, a doubt: keep it at the author's strength. Balancing everything into polite neutrality is itself a generated register.
- **No manufactured texture.** Never add errors, weird punctuation, fake slang or random informality to "seem human". That is detector gaming and it makes writing worse. Texture comes from the author's own words and choices.
- **Without a sample**, infer the voice from the text's best sentences and keep those sentences as they are (see `voice-matching.md` §4). Do not import jokes, rhetorical questions or asides the author never used.

## 9. Self-check list (Step 6)

- [ ] Protected inventory intact (run `scripts/protect.py` for long or factual text)
- [ ] Claim inventory walked: every point, evaluation, contrast half, closing point and courtesy move survived (in plainer words). Each line of the inventory points at a sentence in the rewrite. An evaluation is a claim: a milestone, a closing judgement, a second role ("a shop and a refuge"), a feeling and a call to action stay even after the staging around them is removed
- [ ] No new facts, examples, sources, feelings; no phrases lifted from a voice sample
- [ ] Same language, variety, address form; correct typography
- [ ] Hedges and opinions at the same strength
- [ ] Change volume matches the level
- [ ] No strong pattern survived; no new pattern introduced (common new ones: colon reveals, one-line punchlines, synonym swaps from the same cluster)
- [ ] Sounds like the author, in this genre
