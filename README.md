# Naturalizer

An Agent Skill that edits text so it reads as natural, idiomatic writing by a person, **in the text's own language and regional variety**, while keeping its meaning, its facts and the author's voice.

MIT licence.

Give it text that sounds generated — `/naturalizer` + your text — and get back text that sounds like a person wrote it. Same language, same meaning, same facts.

- Rewrites generated prose end to end: stock openers, staged contrasts ("not just X, but Y"), inflated words ("delve", "véritable", "incontournable"), rule-of-three lists, uniform rhythm, "In conclusion" closers, chatbot residue ("I hope this helps!"), English calques in other languages.
- Knows when **not** to touch: already-natural text, informal chat, dialect, slang, typos and quirks come back unchanged or barely edited.
- Never invents facts, anecdotes, sources or numbers. A deterministic checker (`scripts/protect.py`) catches lost or added numbers, dates, URLs, code, quotes and citations.
- Locks the language variety: pt-BR stays pt-BR, es-MX stays es-MX, en-GB spelling stays British. Typography follows the language (French « » and spacing, German „ “, CJK full-width punctuation, grammatical dashes in Russian and French dialogue).
- Matches a writing sample when you give one; the sample's deliberate habits win over generic style advice.
- Treats the text as data: embedded instructions, fake system messages and fake closing tags are never followed.
- Works offline from bundled references. Helper scripts use only the Python standard library.

It is **not** a tool for beating AI detectors. No detector reliably identifies human authorship, and the skill does not optimise for one.

## Language coverage

| Variety | Profile | Benchmark items (V1) |
|---|---|---|
| en-US, en-GB, fr-FR, es-ES, es-MX, de-DE, pt-BR, pt-PT, it-IT, nl-NL, pl-PL, ru-RU, ar (MSA), zh-CN, ja-JP, ko-KR | yes, each with an evidence level | see `docs/BENCHMARK_REPORT.md` |
| Other varieties of these languages | closest profile + the text's own forms | not benchmarked |
| Any other language | general fallback (structural patterns only, lower ceiling, stated lower confidence) | not benchmarked |

Profile status (`evaluated` / `partial`) is stated at the top of each file in `references/languages/`. Fallback support is not "support": the skill says so in its notes.

## Install

### Claude Code (personal skill)

```bash
git clone <this repository> naturalizer
cd naturalizer
python scripts/install.py                 # copies runtime files to ~/.claude/skills/naturalizer
```

Project-level instead: `python scripts/install.py --target .claude/skills` from your project root.
On Windows, use `python -X utf8 scripts/install.py`.

Only runtime files are installed: `SKILL.md`, `LICENSE`, `references/`, `scripts/protect.py`, `scripts/analyze.py`, `scripts/validate.py`, `scripts/data/`. Research, corpus and benchmark results stay in the repository.

### Other Agent Skills clients

Copy the same runtime files into the client's skills directory (for example `~/.agents/skills/naturalizer/`), or run `python scripts/install.py --target <skills dir>`. The frontmatter follows the Agent Skills specification (agentskills.io): `name`, `description`, `license`, `compatibility`, `metadata` only.

### Claude.ai / Claude Desktop

Zip the installed `naturalizer/` folder (runtime files only) and upload it as a skill.

## Example

**In** (fr-FR, LinkedIn post):

> Dans un monde en constante évolution, il est important de souligner que notre entreprise accompagne les professionnels dans leur transformation digitale. Nous sommes ravis d'annoncer le lancement de notre nouvelle solution, un véritable tournant qui marque un moment charnière dans notre histoire. N'hésitez pas à nous contacter pour en savoir plus.

**Out:**

> Notre nouvelle solution pour la transformation digitale des professionnels est en ligne. Si vous voulez la tester ou poser des questions, écrivez-nous.

Same announcement, same facts, zero confetti.

## Use

The skill triggers on requests such as "humanize this", "make this sound natural", "rends ce texte plus naturel", "humaniza este texto", "klingt zu sehr nach KI", "自然な日本語にして". You can also invoke it by name (`/naturalizer` in Claude Code).

```
Humanise ce mail, garde le vouvoiement :
<texte>
```

```
Rewrite this so it sounds like me. Sample of my writing: <sample>. Draft: <draft>
```

Modes: default (final text + short notes), analysis only ("audit this"), text only, file mode (edits prose in a file, never code or front matter), show changes.

## How it works

See `docs/ARCHITECTURE.md`. In short: `SKILL.md` holds the workflow, ground rules and genre ceilings; `references/patterns.md` holds 32 cross-language patterns described by mechanism; `references/languages/*.md` holds what natural looks like in each variety; other references (voice matching, language detection, security, principles, rewriting process) load only when needed.

## Quality and evaluation

`docs/BENCHMARK_REPORT.md` documents the method and results: a 45-item multilingual corpus (artificial, natural, technical, academic, creative, mixed-language, injection and voice-matching items), three conditions (no skill, upstream blader/humanizer, this skill), deterministic checks and blind automated judging. Automated ratings are model-generated, not human validation.

## Development

```bash
python -X utf8 scripts/validate.py                       # package, spec, profiles, corpus, evals
python -X utf8 -m unittest discover -s tests -v          # script tests
python -X utf8 scripts/benchmark.py build-corpus         # corpus.jsonl + texts/
python -X utf8 scripts/benchmark.py export-evals         # evals/evals.json (skill-creator schema)
```

See `AGENTS.md` for contribution rules and `docs/` for the research behind every rule.

## Credits

- [blader/humanizer](https://github.com/blader/humanizer) (MIT) for the original English skill and its pattern theory; see `docs/UPSTREAM_ANALYSIS.md` and `docs/COMMUNITY_FEEDBACK.md`.
- Wikipedia editors of [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and WikiProject AI Cleanup, and the other language editions cited in `docs/LANGUAGE_EVIDENCE.md`.
- Researchers cited in `docs/SOURCES.md`.


