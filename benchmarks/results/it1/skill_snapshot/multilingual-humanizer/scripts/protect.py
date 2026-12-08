#!/usr/bin/env python3
"""Check that protected content survived a rewrite.

Extracts protected tokens from a source text and a candidate rewrite, then
reports tokens that were lost (possible meaning change) or added (possible
invention). Standard library only, no network access, writes nothing to disk.

Usage:
  python scripts/protect.py --source original.txt --candidate rewrite.txt
  python scripts/protect.py --source original.txt --candidate rewrite.txt --json
  python scripts/protect.py --extract original.txt
  python scripts/protect.py --source a.txt --candidate b.txt --terms terms.txt

Exit codes: 0 = no error-level problem, 1 = error-level loss or addition,
2 = usage error. Warnings (names, short quotes) never change the exit code.

Part of the Multilingual Humanizer skill (AzurHOSTS). MIT licence.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

# ---------------------------------------------------------------- patterns

URL_RE = re.compile(r"(?:https?://|www\.)[^\s<>\"'«»「」()\[\]]+", re.I)
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
HANDLE_RE = re.compile(r"(?<![\w@])@[A-Za-z0-9_][A-Za-z0-9_.]{1,30}")
HASHTAG_RE = re.compile(r"(?<![\w#&])#[^\s#.,;:!?()\[\]{}\"'«»]{2,}")
FENCE_RE = re.compile(r"```.*?```", re.S)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
CITATION_RES = [
    re.compile(r"\[\d+(?:[,–-]\s*\d+)*\]"),  # [1], [2, 3], [4-6]
    re.compile(r"\((?:[A-Z][\w'’-]+(?: et al\.)?(?:,? (?:&|and|y|et|und|e) [A-Z][\w'’-]+)?),? (?:19|20)\d{2}[a-z]?(?:[,:] ?(?:p\. ?)?\d+(?:[–-]\d+)?)?\)"),
    re.compile(r"\[\^?[\w-]+\]"),  # markdown footnotes [^1]
]
# Quotations: (open, close) pairs. Single curly quotes are skipped on purpose:
# they double as apostrophes in many languages.
QUOTE_PAIRS = [("“", "”"), ("„", "“"), ("„", "”"), ("«", "»"), ("»", "«"), ("「", "」"), ("『", "』"), ('"', '"'), ("‹", "›")]
NUMBER_RE = re.compile(r"(?<![\w.])[-+−]?\d[\d\s  .,'’]*\d(?:\s?%)?|(?<![\w.])\d(?:\s?%)?")
# Proper-name candidates: tokens with inner capitals or digits (iPhone, GPT-4,
# PostgreSQL), acronyms, and runs of 2+ capitalised words.
MIXED_TOKEN_RE = re.compile(r"\b(?:[a-z]+[A-Z][\w-]*|[A-Z][a-z]*[A-Z][\w-]*|[A-Za-z]+-?\d[\w.-]*)\b")
ACRONYM_RE = re.compile(r"\b[A-Z]{2,}[0-9]*\b")
CAP_RUN_RE = re.compile(r"\b[A-ZÀ-ÖØ-ÞĀ-Ž][\w'’-]+(?:\s+(?:de|da|do|del|di|van|von|der|la|le|du|des|y|e)?\s*[A-ZÀ-ÖØ-ÞĀ-Ž][\w'’-]+)+")

SPACE_CHARS = "     "


def nfkc(text: str) -> str:
    return unicodedata.normalize("NFKC", text)


def norm_space(text: str) -> str:
    return re.sub(r"\s+", " ", text.replace(" ", " ").replace(" ", " ")).strip()


def strip_code(text: str) -> str:
    text = FENCE_RE.sub(" ", text)
    return INLINE_CODE_RE.sub(" ", text)


def canon_number(raw: str) -> str | None:
    """Reduce a number to its digits plus percent/sign, ignoring locale separators.

    "1 000,5", "1,000.5" and "1.000,5" all become "10005". Dates such as
    2024-03-01 become "20240301" in both texts, so a changed date still shows.
    """
    s = nfkc(raw).strip()
    pct = s.endswith("%")
    neg = s[:1] in "-−"
    digits = re.sub(r"\D", "", s)
    if not digits:
        return None
    return ("-" if neg else "") + digits + ("%" if pct else "")


def extract_quotes(text: str) -> list[str]:
    found = []
    for open_q, close_q in QUOTE_PAIRS:
        pattern = re.escape(open_q) + r"([^" + re.escape(open_q + close_q) + r"\n]{1,400}?)" + re.escape(close_q)
        for m in re.finditer(pattern, text):
            inner = norm_space(m.group(1)).strip(" .,;:!?")
            if inner:
                found.append(inner)
    return found


def is_cjk(text: str) -> bool:
    cjk = sum(1 for ch in text if "぀" <= ch <= "ヿ" or "一" <= ch <= "鿿" or "가" <= ch <= "힯")
    return cjk > max(20, len(text) * 0.2)


def extract(text: str, lang_hint: str | None = None, terms: list[str] | None = None) -> dict[str, list[str]]:
    prose = strip_code(text)
    out: dict[str, list[str]] = {}
    out["code"] = [m.group(0).strip() for m in FENCE_RE.finditer(text)] + [m.group(0) for m in INLINE_CODE_RE.finditer(FENCE_RE.sub(" ", text))]
    out["urls"] = [m.group(0).rstrip(".,;:!?") for m in URL_RE.finditer(text)]
    out["emails"] = EMAIL_RE.findall(prose)
    no_mail = EMAIL_RE.sub(" ", prose)
    no_url = URL_RE.sub(" ", no_mail)
    out["handles"] = HANDLE_RE.findall(no_url)
    out["hashtags"] = HASHTAG_RE.findall(no_url)
    cites = []
    for rx in CITATION_RES:
        cites += rx.findall(no_url)
    out["citations"] = cites
    numbers = []
    for m in NUMBER_RE.finditer(nfkc(no_url)):
        c = canon_number(m.group(0))
        if c:
            numbers.append(c)
    out["numbers"] = numbers
    quotes = extract_quotes(no_url)
    out["quotes_long"] = [q for q in quotes if len(q.split()) >= 3 or (is_cjk(q) and len(q) >= 6)]
    out["quotes_short"] = [q for q in quotes if q not in out["quotes_long"]]
    names: list[str] = []
    if not is_cjk(no_url):
        names += MIXED_TOKEN_RE.findall(no_url)
        names += ACRONYM_RE.findall(no_url)
        if not (lang_hint or "").lower().startswith("de"):
            # German capitalises every noun; capital runs are too noisy there.
            names += [norm_space(n) for n in CAP_RUN_RE.findall(no_url)]
    out["names"] = sorted(set(names))
    out["terms"] = list(terms or [])
    return out


ERROR_CATEGORIES = ["code", "urls", "emails", "handles", "hashtags", "citations", "numbers", "quotes_long", "terms"]
WARNING_CATEGORIES = ["quotes_short", "names"]


def present(token: str, haystack: str, category: str) -> bool:
    if category in ("quotes_long", "quotes_short"):
        return norm_space(token).lower() in norm_space(haystack).lower()
    return token in haystack


def compare(source: str, candidate: str, lang_hint: str | None = None, terms: list[str] | None = None) -> dict:
    src = extract(source, lang_hint, terms)
    cand = extract(candidate, lang_hint, terms)
    report: dict = {"errors": {}, "warnings": {}, "added": {}, "counts": {}}
    for cat in ERROR_CATEGORIES + WARNING_CATEGORIES:
        bucket = "errors" if cat in ERROR_CATEGORIES else "warnings"
        report["counts"][cat] = len(src[cat])
        if cat in ("numbers", "handles", "hashtags", "citations", "urls", "emails"):
            missing = list((Counter(src[cat]) - Counter(cand[cat])).elements())
            # Count only distinct losses: repeating a number fewer times is fine
            # if it still appears at least once.
            missing = sorted({t for t in missing if t not in cand[cat]})
        elif cat == "terms":
            missing = [t for t in src[cat] if t not in candidate]
        else:
            missing = sorted({t for t in src[cat] if not present(t, candidate, cat)})
        if missing:
            report[bucket][cat] = missing
    # Additions in fact-bearing categories suggest invention.
    for cat in ("numbers", "urls", "emails", "citations", "handles"):
        added = sorted(set(cand[cat]) - set(src[cat]))
        if added:
            report["added"][cat] = added
    report["ok"] = not report["errors"] and not report["added"]
    return report


def format_text(report: dict) -> str:
    lines = []
    if report["ok"]:
        lines.append("OK: no protected token lost or added.")
    for cat, items in report["errors"].items():
        lines.append(f"ERROR lost {cat}: {items}")
    for cat, items in report["added"].items():
        lines.append(f"ERROR added {cat} (check for invention): {items}")
    for cat, items in report["warnings"].items():
        lines.append(f"warning missing {cat}: {items}")
    return "\n".join(lines)


def read(path: str) -> str:
    try:
        return Path(path).read_text(encoding="utf-8")
    except OSError as err:
        print(f"Cannot read {path}: {err}", file=sys.stderr)
        sys.exit(2)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source")
    ap.add_argument("--candidate")
    ap.add_argument("--extract", metavar="FILE", help="print protected tokens of one file")
    ap.add_argument("--lang", help="language code hint, e.g. de-DE")
    ap.add_argument("--terms", help="file with one extra protected term per line")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    terms = [t.strip() for t in read(args.terms).splitlines() if t.strip()] if args.terms else None
    if args.extract:
        data = extract(read(args.extract), args.lang, terms)
        print(json.dumps(data, ensure_ascii=False, indent=1))
        return 0
    if not (args.source and args.candidate):
        ap.print_usage(sys.stderr)
        return 2
    report = compare(read(args.source), read(args.candidate), args.lang, terms)
    print(json.dumps(report, ensure_ascii=False, indent=1) if args.json else format_text(report))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
