#!/usr/bin/env python3
"""Validate the Multilingual Humanizer package.

Checks (all local, standard library only; PyYAML used if installed):
  1. SKILL.md frontmatter against the Agent Skills specification
     (allowed keys, name format and directory match, description and
     compatibility length, no angle brackets in description).
  2. SKILL.md body under 500 lines; every referenced file exists.
  3. Every language profile has the required sections and a valid status,
     and is listed in references/languages/README.md (and vice versa).
  4. scripts/data/markers.json: valid JSON, compilable regexes, known
     pattern IDs, known strengths.
  5. Pattern IDs used anywhere exist in references/patterns.md.
  6. evals/evals.json: skill-creator schema, unique ids, corpus files exist.
  7. benchmarks/corpus/corpus.jsonl: required fields, unique ids.

Usage: python scripts/validate.py [skill_dir]
Exit code 0 when everything passes, 1 otherwise.
Part of the Multilingual Humanizer skill (AzurHOSTS). MIT licence.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ALLOWED_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
PROFILE_SECTIONS = ["## Status", "## Variety and detection", "## Typography and orthography", "## Register and address", "## Patterns in this language", "## False positives", "## Examples", "## Sources"]
STATUSES = {"evaluated", "partial", "fallback"}
STRENGTHS = {"strong", "moderate", "weak"}


class Checker:
    def __init__(self, root: Path):
        self.root = root
        self.errors: list[str] = []
        self.passed: list[str] = []

    def ok(self, msg: str) -> None:
        self.passed.append(msg)

    def fail(self, msg: str) -> None:
        self.errors.append(msg)

    def read(self, rel: str) -> str | None:
        p = self.root / rel
        try:
            return p.read_text(encoding="utf-8")
        except OSError:
            self.fail(f"missing file: {rel}")
            return None


def parse_frontmatter(text: str) -> tuple[dict | None, str]:
    m = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return None, text
    raw = m.group(1)
    try:
        import yaml  # type: ignore
        data = yaml.safe_load(raw)
    except ImportError:
        data = {}
        current = None
        for line in raw.splitlines():
            if re.match(r"^\S[^:]*:", line):
                key, _, val = line.partition(":")
                current = key.strip()
                data[current] = val.strip().strip('"') or {}
            elif current and isinstance(data.get(current), dict) and ":" in line:
                k, _, v = line.strip().partition(":")
                data[current][k.strip()] = v.strip().strip('"')
    return data, text[m.end():]


def check_skill(c: Checker) -> str:
    text = c.read("SKILL.md")
    if text is None:
        return ""
    fm, body = parse_frontmatter(text)
    if not isinstance(fm, dict):
        c.fail("SKILL.md: no valid YAML frontmatter")
        return body
    extra = set(fm) - ALLOWED_KEYS
    if extra:
        c.fail(f"SKILL.md: frontmatter keys not in the Agent Skills spec: {sorted(extra)}")
    name = str(fm.get("name", ""))
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        c.fail(f"SKILL.md: invalid name {name!r}")
    if "anthropic" in name or "claude" in name:
        c.fail("SKILL.md: name must not contain 'anthropic' or 'claude'")
    if name != c.root.name:
        c.fail(f"SKILL.md: name {name!r} does not match directory {c.root.name!r}")
    desc = str(fm.get("description", "")).strip()
    if not desc or len(desc) > 1024:
        c.fail(f"SKILL.md: description length {len(desc)} (must be 1-1024)")
    if "<" in desc or ">" in desc:
        c.fail("SKILL.md: description must not contain angle brackets")
    comp = fm.get("compatibility")
    if comp is not None and len(str(comp)) > 500:
        c.fail("SKILL.md: compatibility longer than 500 characters")
    if "metadata" in fm and not isinstance(fm["metadata"], dict):
        c.fail("SKILL.md: metadata must be a mapping")
    lines = text.count("\n") + 1
    if lines >= 500:
        c.fail(f"SKILL.md: {lines} lines (keep under 500)")
    else:
        c.ok(f"SKILL.md frontmatter valid; {lines} lines; description {len(desc)} chars")
    return body


def check_references(c: Checker, body: str) -> None:
    refs = set(re.findall(r"`((?:references|scripts)/[^`\s]+)`", body))
    missing = [r for r in sorted(refs) if "<" not in r and not (c.root / r).exists()]
    if missing:
        c.fail(f"SKILL.md references missing files: {missing}")
    else:
        c.ok(f"all {len(refs)} file references in SKILL.md exist")


def pattern_ids(c: Checker) -> set[str]:
    text = c.read("references/patterns.md") or ""
    ids = re.findall(r"^### (P\d{2}) ", text, re.M)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        c.fail(f"patterns.md: duplicate pattern ids {dup}")
    nums = [int(i[1:]) for i in ids]
    if nums != list(range(1, len(nums) + 1)):
        c.fail(f"patterns.md: pattern ids must be P01..P{len(nums):02d} in order, got {ids}")
    else:
        c.ok(f"patterns.md: {len(ids)} patterns numbered in order")
    return set(ids)


def check_profiles(c: Checker, ids: set[str]) -> list[str]:
    lang_dir = c.root / "references" / "languages"
    readme = c.read("references/languages/README.md") or ""
    profiles = sorted(p.name for p in lang_dir.glob("*.md") if p.name != "README.md")
    listed = set(re.findall(r"`([a-z]{2,3}(?:-[A-Z]{2})?\.md)`", readme))
    for p in profiles:
        text = (lang_dir / p).read_text(encoding="utf-8")
        missing = [s for s in PROFILE_SECTIONS if s not in text]
        if missing:
            c.fail(f"{p}: missing sections {missing}")
        m = re.search(r"^Status:\s*\*\*(\w+)\*\*", text, re.M)
        if not m or m.group(1) not in STATUSES:
            c.fail(f"{p}: needs a line 'Status: **evaluated|partial|fallback**'")
        bad = sorted(set(re.findall(r"\bP\d{2}\b", text)) - ids)
        if bad:
            c.fail(f"{p}: unknown pattern ids {bad}")
        if p not in listed:
            c.fail(f"{p}: not listed in languages/README.md")
    for l in sorted(listed - set(profiles)):
        c.fail(f"languages/README.md lists {l} but the file does not exist")
    if not any(e.startswith(p) for e in c.errors for p in profiles):
        c.ok(f"{len(profiles)} language profiles have all required sections")
    return profiles


def check_markers(c: Checker, ids: set[str], profiles: list[str]) -> None:
    raw = c.read("scripts/data/markers.json")
    if raw is None:
        return
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        c.fail(f"markers.json: invalid JSON: {e}")
        return
    n = 0
    bases = {p.split("-")[0].removesuffix(".md") for p in profiles}
    for lang, entries in data.get("languages", {}).items():
        if lang != "*" and lang not in bases:
            c.fail(f"markers.json: language {lang!r} has no profile")
        for e in entries:
            n += 1
            try:
                re.compile(e["regex"])
            except (re.error, KeyError) as err:
                c.fail(f"markers.json [{lang}]: bad regex {e.get('regex')!r}: {err}")
            if e.get("pattern") not in ids:
                c.fail(f"markers.json [{lang}]: unknown pattern {e.get('pattern')}")
            if e.get("strength") not in STRENGTHS:
                c.fail(f"markers.json [{lang}]: bad strength {e.get('strength')}")
    c.ok(f"markers.json: {n} entries checked")


def check_corpus(c: Checker) -> set[str]:
    path = c.root / "benchmarks" / "corpus" / "corpus.jsonl"
    if not path.exists():
        c.fail("benchmarks/corpus/corpus.jsonl missing")
        return set()
    required = {"id", "lang", "context", "category", "provenance", "license", "request", "text", "expected_level"}
    seen: set[str] = set()
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError as e:
            c.fail(f"corpus.jsonl line {i}: invalid JSON {e}")
            continue
        miss = required - set(item)
        if miss:
            c.fail(f"corpus.jsonl {item.get('id', i)}: missing {sorted(miss)}")
        if item.get("id") in seen:
            c.fail(f"corpus.jsonl: duplicate id {item.get('id')}")
        seen.add(item.get("id"))
        lv = item.get("expected_level")
        if not (isinstance(lv, list) and len(lv) == 2 and 0 <= lv[0] <= lv[1] <= 4):
            c.fail(f"corpus.jsonl {item.get('id')}: expected_level must be [min, max] within 0-4")
    c.ok(f"corpus.jsonl: {len(seen)} items")
    return seen


def check_evals(c: Checker, corpus_ids: set[str]) -> None:
    raw = c.read("evals/evals.json")
    if raw is None:
        return
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        c.fail(f"evals.json: invalid JSON {e}")
        return
    if data.get("skill_name") != c.root.name:
        c.fail("evals.json: skill_name must match the skill name")
    ids = []
    for ev in data.get("evals", []):
        ids.append(ev.get("id"))
        for k in ("id", "prompt", "expected_output", "expectations"):
            if k not in ev:
                c.fail(f"evals.json eval {ev.get('id')}: missing {k}")
        if not isinstance(ev.get("id"), int):
            c.fail(f"evals.json: id must be an integer ({ev.get('id')!r})")
        if not ev.get("expectations"):
            c.fail(f"evals.json eval {ev.get('id')}: expectations empty")
        for f in ev.get("files", []):
            if not (c.root / f).exists():
                c.fail(f"evals.json eval {ev.get('id')}: file {f} missing")
        cid = ev.get("corpus_id")
        if cid and corpus_ids and cid not in corpus_ids:
            c.fail(f"evals.json eval {ev.get('id')}: corpus_id {cid} not in corpus")
    if len(ids) != len(set(ids)):
        c.fail("evals.json: duplicate ids")
    c.ok(f"evals.json: {len(ids)} evals")


def main(argv: list[str]) -> int:
    root = Path(argv[1] if len(argv) > 1 else Path(__file__).resolve().parent.parent).resolve()
    c = Checker(root)
    body = check_skill(c)
    check_references(c, body)
    ids = pattern_ids(c)
    profiles = check_profiles(c, ids)
    check_markers(c, ids, profiles)
    if (root / "benchmarks").exists():
        corpus = check_corpus(c)
        check_evals(c, corpus)
    for msg in c.passed:
        print(f"PASS {msg}")
    for msg in c.errors:
        print(f"FAIL {msg}")
    print(f"\n{len(c.passed)} passed, {len(c.errors)} failed")
    return 1 if c.errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
