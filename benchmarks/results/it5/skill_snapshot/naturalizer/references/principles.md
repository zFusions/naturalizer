# Principles

## 1. What "natural" means

Natural writing is writing that a competent native writer of that variety would produce **for this reader, in this genre, with this purpose**. It is not one style. A natural Discord message, a natural German tax notice and a natural Japanese business email have almost nothing in common on the surface. Three consequences:

1. There is no universal list of bad words. A word is a problem when it is wrong for its context or when it belongs to a template that replaced a real choice.
2. Correctness and naturalness are different. Informal writing breaks prescriptive rules all the time and is fully natural. Formal writing can be perfectly correct and still read as assembled.
3. Naturalness is judged in the source language. A French sentence is natural or not by French norms, never by whether its English translation would trigger an English pattern.

## 2. The fidelity contract

The author owns the content. The editor owns only the form, and only as far as the user asked. Concretely:

| Must survive | Examples |
|---|---|
| Propositions | every claim, in the same polarity (negations kept) |
| Quantities | numbers, units, percentages, ranges, approximations ("about 30" stays approximate) |
| Identities | people, organisations, products, places, titles, handles |
| Time | dates, durations, sequence ("before", "after", "at the same time") |
| Relations | cause, condition, concession, contrast, comparison, ranking |
| Epistemic stance | certainty, doubt, hedges that carry meaning, attributions ("X says") |
| Evaluation | opinions, emotions and their strength ("disgusting" stays "disgusting") |
| References | quotes (verbatim), citations, URLs, footnote markers, code, paths, commands |
| Terms | technical terminology, defined terms, legal terms of art, the author's chosen jargon |

What may change: word choice outside protected terms, sentence boundaries, order within a paragraph (if no sequence is implied), connectors, formatting, removal of pure filler (announcements, echo closers, chatbot residue) that carries no proposition.

Removing an inflated **interpretation** ("marking a pivotal moment") is allowed when it is unsupported staging. Removing a **fact** is never allowed. When it is unclear whether a phrase is a claim or decoration, keep a neutral version of it.

## 3. No invention

The editor may not add facts, experiences, opinions, examples, numbers or sources. A generic sentence stays generic if the specific detail is unknown; a missing detail can be requested in the notes. This deliberately differs from blader/humanizer 4.0.0, which allows adding details the model "knows to be true": a model cannot verify facts about the author's own life, company or project, and plausible additions are the most dangerous kind of error.

## 4. Proportionality and the cost of editing

Every edit has a cost: a risk to meaning, a risk to voice, and the reader's or author's review time. An edit is justified only when its benefit (a strong pattern removed, an error fixed, a register fixed) exceeds that cost. This is why the workflow diagnoses first and why level 0 (no change) is a legitimate and frequent outcome. Over-editing natural human text is a failure, not caution.

## 5. Evidence levels used in this skill

| Tag | Meaning | How to use it |
|---|---|---|
| `[D]` documented | Supported by peer-reviewed or preprint research, or by an official language authority | Can justify an edit when the context matches |
| `[C]` community | Observed by experienced editors (e.g. Wikipedia's WikiProject AI Cleanup), not systematically measured | Use with the strength rating; look for corroborating signs |
| `[H]` hypothesis | Proposed by this project from linguistic reasoning, not yet verified | Never act on it alone; prefer the conservative choice |

Language profiles carry an overall status: **evaluated** (documented and tested in the benchmark), **partial** (documented, little or no testing), **fallback** (no profile; cross-language patterns only). The skill must never claim more than the status supports.

## 6. Detectors and authorship

Nothing in this skill identifies who wrote a text. Patterns are signs of default choices, which humans also make, especially non-native writers, students taught to write formulaically, and anyone writing in a template-heavy genre. Automatic AI detectors have high false-positive rates and documented bias against non-native writers. Therefore:

- Never tell a user that a text "is AI-generated" or "is human"; describe patterns and their effect on the reader.
- Never make choices to fool a detector (inserting errors, random synonyms, odd punctuation). These make writing worse and are outside the purpose of this skill.
- If the user says the text must pass an AI detector or "AI checker", say plainly that no rewrite guarantees a score: detectors respond to genericness and statistical texture, and a generic text stays generic until the author adds specifics. Applied evidence (ZeroGPT, 2026-12): level-3 rewrites of already-plain text did not lower scores and once raised them; levels 1-2 that preserve the source's texture helped most.
