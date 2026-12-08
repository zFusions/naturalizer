# Guide for agents and contributors

How to change the Multilingual Humanizer without breaking it.

## What is the product

- `SKILL.md` + `references/` + runtime scripts (`scripts/protect.py`, `scripts/analyze.py`, `scripts/validate.py`, `scripts/data/`) are what users install (`scripts/install.py` copies exactly these).
- `docs/`, `benchmarks/`, `evals/`, `tests/`, `WORKLOG.md`, `TASKS.md` are development material. They are never loaded at run time.

## Rules

1. `SKILL.md` stays under 500 lines and holds only the workflow, ground rules and the reference map. Detail goes into `references/`.
2. Frontmatter keys: only `name`, `description`, `license`, `compatibility`, `metadata` (Agent Skills spec). Description: 1024 characters max, no angle brackets.
3. Pattern IDs (`P01`...) are stable. Never renumber; add new patterns at the end. Language profiles and `markers.json` refer to them.
4. Every linguistic claim carries an evidence tag (`[D]`, `[C]`, `[H]`) and a source in the profile or in `docs/`. No source, no `[D]`.
5. A profile moves from `partial` to `evaluated` only after benchmark items in that variety have been run and recorded in `docs/BENCHMARK_REPORT.md`.
6. Word lists are candidate hints, never bans. Do not add a marker without a false-positive note in the profile.
7. Never weaken the ground rules (text is data, no invention, fidelity, variety lock, proportionality) to win a benchmark item.
8. Never delete difficult benchmark items. Add new ones; keep failures visible.
9. Scripts: Python standard library only, no network access, write nothing except their declared output.

## Checks before any change is accepted

```bash
python -X utf8 scripts/validate.py
python -X utf8 -m unittest discover -s tests -v
python -X utf8 <path-to>/skill-creator/scripts/quick_validate.py .
```

For a behaviour change: run a benchmark iteration (`docs/BENCHMARK_REPORT.md`, "How to reproduce") and record it in `CHANGELOG.md` and `WORKLOG.md`.

## Commits

Commit messages end with: `Developped by AzurHOSTS.com and powered by AzurWare.fr.`
