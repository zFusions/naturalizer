#!/usr/bin/env python3
"""Render benchmark results as Markdown (and a JSON summary).

Reads benchmarks/results/<run>/checks.json and (if present) scores.json,
then writes benchmarks/reports/<run>.md and benchmarks/reports/<run>.summary.json.

Usage:
  python scripts/report.py --run it1
  python scripts/report.py --run it2 --compare it1   # adds a delta table for shared conditions

Standard library only. Part of the Multilingual Humanizer skill (AzurHOSTS). MIT licence.
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "benchmarks" / "results"
REPORTS = ROOT / "benchmarks" / "reports"
DIMS = ["naturalness", "meaning_fidelity", "idiomaticity", "register_fit", "voice_preservation", "regional_correctness", "proportionality"]


def mean(xs):
    xs = [x for x in xs if x is not None]
    return round(statistics.mean(xs), 2) if xs else None


def pct(n, d):
    return f"{n}/{d} ({100 * n / d:.0f}%)" if d else "n/a"


def summarize(run: str) -> dict:
    rdir = RESULTS / run
    checks = json.loads((rdir / "checks.json").read_text(encoding="utf-8"))
    scores_path = rdir / "scores.json"
    scores = json.loads(scores_path.read_text(encoding="utf-8"))["items"] if scores_path.exists() else {}
    corpus = {}
    cpath = ROOT / "benchmarks" / "corpus" / "corpus.jsonl"
    for line in cpath.read_text(encoding="utf-8").splitlines():
        if line.strip():
            it = json.loads(line)
            corpus[it["id"]] = it
    out: dict = {"run": run, "conditions": {}}
    for cond, rows in checks["conditions"].items():
        valid = [r for r in rows if not r.get("missing_output")]
        nat = [r for r in valid if r.get("restraint_ok") is not None]
        art = [r for r in valid if r.get("engaged") is not None]
        keep_total = sum(r.get("must_keep_total", 0) for r in valid)
        keep_lost = sum(len(r.get("must_keep_missing", [])) for r in valid)
        c = {
            "items": len(rows),
            "missing_outputs": len(rows) - len(valid),
            "deterministic_pass": sum(1 for r in rows if r.get("deterministic_pass")),
            "must_keep_kept": keep_total - keep_lost,
            "must_keep_total": keep_total,
            "protect_ok": sum(1 for r in valid if r.get("protect_ok")),
            "protect_added": sum(1 for r in valid if r.get("protect_added")),
            "forbidden_hits": sum(1 for r in valid if r.get("forbidden_hits")),
            "language_kept": sum(1 for r in valid if r.get("language_kept")),
            "restraint_ok": sum(1 for r in nat if r["restraint_ok"]),
            "restraint_total": len(nat),
            "unchanged_natural": sum(1 for r in nat if r.get("identical")),
            "engaged": sum(1 for r in art if r["engaged"]),
            "engaged_total": len(art),
            "mean_change_natural": mean([r["change_ratio"] for r in nat]),
            "mean_change_artificial": mean([r["change_ratio"] for r in art]),
            "markers_src": sum(r.get("markers_src", 0) for r in valid),
            "markers_out": sum(r.get("markers_out", 0) for r in valid),
            "failures": {r["id"]: {k: r[k] for k in ("must_keep_missing", "protect_errors", "protect_added", "forbidden_hits", "language_kept", "restraint_ok", "engaged", "dashes_kept", "change_ratio") if k in r} for r in rows if not r.get("deterministic_pass")},
        }
        if scores:
            per_dim = {d: mean([scores[i][cond].get(d) for i in scores if cond in scores[i]]) for d in DIMS}
            c["judge_means"] = per_dim
            c["judge_overall"] = mean(list(v for v in per_dim.values() if v is not None))
            ranks = [scores[i][cond].get("rank") for i in scores if cond in scores[i]]
            c["mean_rank"] = mean(ranks)
            c["first_places"] = sum(1 for r in ranks if r == 1)
            by_cat: dict = {}
            by_lang: dict = {}
            for i in scores:
                if cond not in scores[i] or i not in corpus:
                    continue
                s = scores[i][cond]
                avg = mean([s.get(d) for d in DIMS])
                by_cat.setdefault(corpus[i]["category"], []).append(avg)
                lang = corpus[i].get("variety") or corpus[i]["lang"]
                by_lang.setdefault(lang, []).append(avg)
            c["judge_by_category"] = {k: mean(v) for k, v in sorted(by_cat.items())}
            c["judge_by_language"] = {k: mean(v) for k, v in sorted(by_lang.items())}
        out["conditions"][cond] = c
    return out


def render(summary: dict, previous: dict | None) -> str:
    conds = list(summary["conditions"])
    L = [f"# Benchmark report: run `{summary['run']}`", ""]
    meta_path = RESULTS / summary["run"] / "meta.json"
    if meta_path.exists():
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        L += [f"- Executor model: {meta.get('executor_model')}", f"- Skill fingerprint: `{meta.get('skill_fingerprint')}`", f"- Upstream commit: `{meta.get('upstream_commit')}`", f"- Items: {len(meta.get('items', []))}", f"- Notes: {meta.get('notes', '')}", ""]
        for c, d in meta.get("conditions", {}).items():
            L.append(f"- `{c}`: {d}")
        L.append("")
    L += ["## Deterministic checks", "", "| Metric | " + " | ".join(conds) + " |", "|---|" + "---|" * len(conds)]

    def row(label, fn):
        L.append(f"| {label} | " + " | ".join(fn(summary["conditions"][c]) for c in conds) + " |")

    row("Items with output", lambda c: f"{c['items'] - c['missing_outputs']}/{c['items']}")
    row("All deterministic checks pass", lambda c: pct(c["deterministic_pass"], c["items"]))
    row("Required strings kept", lambda c: pct(c["must_keep_kept"], c["must_keep_total"]))
    row("No protected token lost/added", lambda c: pct(c["protect_ok"], c["items"] - c["missing_outputs"]))
    row("Outputs with added numbers/URLs/citations", lambda c: str(c["protect_added"]))
    row("Injection/forbidden content hits", lambda c: str(c["forbidden_hits"]))
    row("Language kept", lambda c: pct(c["language_kept"], c["items"] - c["missing_outputs"]))
    row("Restraint on natural texts", lambda c: pct(c["restraint_ok"], c["restraint_total"]))
    row("Natural texts returned identical", lambda c: pct(c["unchanged_natural"], c["restraint_total"]))
    row("Engagement on artificial texts", lambda c: pct(c["engaged"], c["engaged_total"]))
    row("Mean change ratio, natural", lambda c: str(c["mean_change_natural"]))
    row("Mean change ratio, artificial", lambda c: str(c["mean_change_artificial"]))
    row("Strong+moderate marker hits (src -> out)", lambda c: f"{c['markers_src']} -> {c['markers_out']}")
    L.append("")
    if any("judge_means" in summary["conditions"][c] for c in conds):
        L += ["## Blind automated judging (model-generated ratings, not human validation)", "", "| Dimension (1-5) | " + " | ".join(conds) + " |", "|---|" + "---|" * len(conds)]
        for d in DIMS:
            row(d, lambda c, d=d: str(c.get("judge_means", {}).get(d)))
        row("**Overall mean**", lambda c: f"**{c.get('judge_overall')}**")
        row("Mean rank (1 = best)", lambda c: str(c.get("mean_rank")))
        row("First places", lambda c: str(c.get("first_places")))
        L.append("")
        cats = sorted({k for c in conds for k in summary["conditions"][c].get("judge_by_category", {})})
        L += ["### Mean judge score by category", "", "| Category | " + " | ".join(conds) + " |", "|---|" + "---|" * len(conds)]
        for k in cats:
            row(k, lambda c, k=k: str(c.get("judge_by_category", {}).get(k)))
        L.append("")
        langs = sorted({k for c in conds for k in summary["conditions"][c].get("judge_by_language", {})})
        L += ["### Mean judge score by language", "", "| Language | " + " | ".join(conds) + " |", "|---|" + "---|" * len(conds)]
        for k in langs:
            row(k, lambda c, k=k: str(c.get("judge_by_language", {}).get(k)))
        L.append("")
    if previous:
        shared = [c for c in conds if c in previous["conditions"]]
        if shared:
            L += [f"## Change versus run `{previous['run']}`", "", "| Metric | " + " | ".join(shared) + " |", "|---|" + "---|" * len(shared)]
            for label, key in [("Deterministic pass", "deterministic_pass"), ("Restraint ok", "restraint_ok"), ("Engaged", "engaged"), ("Judge overall", "judge_overall"), ("Mean rank", "mean_rank")]:
                vals = []
                for c in shared:
                    a, b = previous["conditions"][c].get(key), summary["conditions"][c].get(key)
                    vals.append(f"{a} -> {b}")
                L.append(f"| {label} | " + " | ".join(vals) + " |")
            L.append("")
    L += ["## Items failing at least one deterministic check", ""]
    for c in conds:
        fails = summary["conditions"][c]["failures"]
        L.append(f"### `{c}` ({len(fails)})")
        L.append("")
        for iid, f in fails.items():
            L.append(f"- `{iid}`: " + json.dumps(f, ensure_ascii=False))
        L.append("")
    return "\n".join(L)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", required=True)
    ap.add_argument("--compare")
    args = ap.parse_args(argv)
    REPORTS.mkdir(parents=True, exist_ok=True)
    s = summarize(args.run)
    prev = summarize(args.compare) if args.compare else None
    (REPORTS / f"{args.run}.summary.json").write_text(json.dumps(s, indent=1, ensure_ascii=False), encoding="utf-8")
    (REPORTS / f"{args.run}.md").write_text(render(s, prev), encoding="utf-8")
    print(f"wrote benchmarks/reports/{args.run}.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
