#!/usr/bin/env python3
"""Diagnostic statistics for a text, or for a source/rewrite pair.

Gives the model (or a benchmark) objective numbers to inform judgement:
rough language guess, sentence-length variation, typography checks, marker
candidates from scripts/data/markers.json, formatting counts, and in compare
mode the amount of change. Hits are CANDIDATES for human or model judgement,
never automatic edits: a marker can be perfectly natural in context.

Usage:
  python scripts/analyze.py text.txt [--lang fr-FR] [--json]
  python scripts/analyze.py --compare original.txt rewrite.txt [--lang fr-FR] [--json]

Standard library only, no network access, writes nothing to disk.
Part of the Multilingual Humanizer skill (AzurHOSTS). MIT licence.
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MARKERS_PATH = HERE / "data" / "markers.json"

STOPWORDS = {
    "en": "the and of to is that it for was with as on are this be not have you but by from they we".split(),
    "fr": "le la les des est que et une pour dans qui pas sur avec ce il nous vous du au sont".split(),
    "es": "el la los las que es y en por con para una del se no lo su como pero más".split(),
    "pt": "o os as que é e em não uma com para do da se um você mas por são ao".split(),
    "it": "il gli che è e di per non una con del della sono anche come ma più lo questo".split(),
    "de": "der die das und ist nicht ein eine mit für von auf den dem sich zu es auch wir".split(),
    "nl": "de het een en is niet van op dat met voor zijn er ook maar je wij ik naar".split(),
    "pl": "się że nie jest to na do w z jak ale tak co ze po od są dla przez".split(),
    "ru": "и в не что на это я с как по но он она мы вы так для от из".split(),
}
VARIETY_MARKERS = {
    "en-GB": r"\b(colour|favour|behaviour|centre|theatre|programme|organisation|realise|analyse|travelled|whilst|towards|mum|flat|lorry|autumn)\b",
    "en-US": r"\b(color|favor|behavior|center|theater|organization|realize|analyze|traveled|mom|apartment|truck|fall semester|zip code)\b",
    "pt-PT": r"\b(estou a \w+|telemóvel|autocarro|comboio|equipa|facto|receção|connosco|pequeno-almoço|\w+-me)\b",
    "pt-BR": r"\b(você|celular|ônibus|trem|time|fato|recepção|café da manhã|estou \w+ndo|a gente)\b",
    "es-ES": r"\b(vosotros|vosotras|habéis|tenéis|ordenador|coche|móvil|vale|os|zumo|conducir)\b",
    "es-MX": r"\b(ustedes|computadora|carro|celular|platicar|ahorita|chido|padrísimo|mande|güey|neta|jugo|manejar)\b",
}
SENT_SPLIT_RE = re.compile(r"(?<=[.!?。！？…])\s+|(?<=[。！？])|\n{2,}")
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF☀-➿]")


def script_profile(text: str) -> dict[str, int]:
    counts = {"latin": 0, "cyrillic": 0, "arabic": 0, "han": 0, "kana": 0, "hangul": 0}
    for ch in text:
        o = ord(ch)
        if ch.isascii() and ch.isalpha() or 0x00C0 <= o <= 0x024F:
            counts["latin"] += 1
        elif 0x0400 <= o <= 0x04FF:
            counts["cyrillic"] += 1
        elif 0x0600 <= o <= 0x06FF:
            counts["arabic"] += 1
        elif 0x3040 <= o <= 0x30FF:
            counts["kana"] += 1
        elif 0x4E00 <= o <= 0x9FFF:
            counts["han"] += 1
        elif 0xAC00 <= o <= 0xD7AF:
            counts["hangul"] += 1
    return counts


def guess_language(text: str) -> dict:
    sp = script_profile(text)
    total = sum(sp.values()) or 1
    words = re.findall(r"\w+", text.lower())
    if sp["kana"] > 0.05 * total:
        lang = "ja"
    elif sp["hangul"] > 0.3 * total:
        lang = "ko"
    elif sp["han"] > 0.3 * total:
        lang = "zh"
    elif sp["arabic"] > 0.3 * total:
        lang = "ar"
    elif sp["cyrillic"] > 0.3 * total:
        lang = "ru" if not re.search(r"[іїєґ]", text.lower()) else "uk"
    else:
        scores = {code: sum(1 for w in words if w in set(sw)) for code, sw in STOPWORDS.items() if code != "ru"}
        lang = max(scores, key=scores.get) if any(scores.values()) else "und"
    n = len(words) if lang not in ("ja", "zh") else len(text) // 2
    confidence = "high" if n >= 60 else "medium" if n >= 15 else "low"
    variety = None
    hits = {}
    for var, rx in VARIETY_MARKERS.items():
        if var.split("-")[0] == lang:
            hits[var] = len(re.findall(rx, text, re.I))
    if hits:
        best = max(hits, key=hits.get)
        others = [v for k, v in hits.items() if k != best]
        if hits[best] >= 2 and hits[best] > 2 * max(others or [0]):
            variety = best
    return {"language": lang, "variety": variety, "variety_marker_hits": hits, "confidence": confidence, "scripts": sp}


def sentences(text: str) -> list[str]:
    parts = [p.strip() for p in SENT_SPLIT_RE.split(text) if p and p.strip()]
    return [p for p in parts if not re.fullmatch(r"[#*\-\s>|]+", p)]


def sent_len(s: str, cjk: bool) -> int:
    return len(re.sub(r"\s", "", s)) if cjk else len(re.findall(r"\w+", s))


def load_markers() -> dict:
    try:
        return json.loads(MARKERS_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def marker_hits(text: str, lang: str) -> list[dict]:
    data = load_markers()
    base = lang.split("-")[0]
    hits = []
    seen_keys: list[str] = []
    for key in ["*", base] + ([lang] if lang != base else []):
        if key in seen_keys:
            continue
        seen_keys.append(key)
        for entry in data.get("languages", {}).get(key, []):
            for m in re.finditer(entry["regex"], text, re.I | re.M):
                hits.append({"pattern": entry["pattern"], "strength": entry.get("strength", "weak"), "match": m.group(0), "offset": m.start(), "source_lang": key})
    return hits


def typography(text: str, lang: str) -> dict:
    base = lang.split("-")[0]
    words = max(1, len(re.findall(r"\w+", text)))
    out = {
        "em_dash_per_1000w": round(text.count("—") * 1000 / words, 2),
        "en_dash_spaced": len(re.findall(r" – ", text)),
        "straight_double_quotes": text.count('"'),
        "curly_double_quotes": text.count("“") + text.count("”"),
        "guillemets": text.count("«") + text.count("»"),
        "colon_reveals": len(re.findall(r"(?m)^[^:\n]{1,40}: [A-ZÀ-Ý]", text)),
    }
    issues = []
    if base == "fr":
        missing = re.findall(r"\w[;:!?](?=\s|$)", text)
        if missing:
            issues.append(f"French: {len(missing)} high punctuation sign(s) without a preceding space")
        if out["straight_double_quotes"] or out["curly_double_quotes"]:
            if not out["guillemets"]:
                issues.append("French: English-style double quotes and no guillemets")
    if base == "es":
        q = len(re.findall(r"\?", text)); inv = text.count("¿")
        if q > inv:
            issues.append(f"Spanish: {q - inv} question mark(s) without opening ¿ (often fine in chat)")
    if base in ("zh", "ja"):
        half = len(re.findall(r"[぀-鿿][,.;:!?]", text))
        if half:
            issues.append(f"CJK: {half} half-width punctuation mark(s) after CJK characters")
    if base == "de" and out["straight_double_quotes"] and "„" not in text:
        issues.append("German: straight quotes and no „…“ (fine in many technical contexts)")
    out["issues"] = issues
    return out


def formatting(text: str) -> dict:
    return {
        "bold_spans": len(re.findall(r"\*\*[^*]+\*\*", text)),
        "headings": len(re.findall(r"(?m)^#{1,6} ", text)),
        "bullet_lines": len(re.findall(r"(?m)^\s*(?:[-*•]|\d+[.)]) ", text)),
        "bold_label_bullets": len(re.findall(r"(?m)^\s*(?:[-*•]|\d+[.)]) \*\*[^*]+:?\*\*:?", text)),
        "emojis": len(EMOJI_RE.findall(text)),
        "paragraphs": len([p for p in re.split(r"\n\s*\n", text) if p.strip()]),
    }


def analyze(text: str, lang: str | None = None) -> dict:
    guess = guess_language(text)
    lang = lang or guess["variety"] or guess["language"]
    cjk = lang.split("-")[0] in ("zh", "ja")
    sents = sentences(text)
    lens = [sent_len(s, cjk) for s in sents if sent_len(s, cjk) > 0]
    mean = statistics.mean(lens) if lens else 0
    sd = statistics.pstdev(lens) if len(lens) > 1 else 0
    openings = [re.findall(r"\w+", s.lower())[:1] for s in sents]
    openings = [o[0] for o in openings if o]
    repeated = sorted({o for o in openings if openings.count(o) >= 3})
    hits = marker_hits(text, lang)
    return {
        "language_guess": guess,
        "lang_used": lang,
        "words": len(re.findall(r"\w+", text)),
        "sentences": len(lens),
        "sentence_length": {"mean": round(mean, 1), "stdev": round(sd, 1), "cv": round(sd / mean, 2) if mean else 0, "unit": "chars" if cjk else "words"},
        "repeated_openings": repeated,
        "typography": typography(text, lang),
        "formatting": formatting(text),
        "marker_hits": hits,
        "marker_summary": {
            "strong": sum(1 for h in hits if h["strength"] == "strong"),
            "moderate": sum(1 for h in hits if h["strength"] == "moderate"),
            "weak": sum(1 for h in hits if h["strength"] == "weak"),
        },
    }


def tokens(text: str) -> list[str]:
    if re.search(r"[぀-鿿가-힯]", text):
        return [ch for ch in text if not ch.isspace()]
    return re.findall(r"\w+|[^\w\s]", text.lower())


def compare(src: str, dst: str, lang: str | None = None) -> dict:
    a, b = analyze(src, lang), analyze(dst, lang)
    ta, tb = tokens(src), tokens(dst)
    sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
    similarity = sm.ratio()
    changed = sum(max(i2 - i1, j2 - j1) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal")
    return {
        "source": a,
        "rewrite": b,
        "token_similarity": round(similarity, 3),
        "change_ratio": round(changed / max(1, len(ta)), 3),
        "length_ratio": round(len(tb) / max(1, len(ta)), 3),
        "identical": src.strip() == dst.strip(),
        "language_preserved": a["language_guess"]["language"] == b["language_guess"]["language"],
        "marker_delta": {k: b["marker_summary"][k] - a["marker_summary"][k] for k in a["marker_summary"]},
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", nargs="?")
    ap.add_argument("--compare", nargs=2, metavar=("SOURCE", "REWRITE"))
    ap.add_argument("--lang")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    if args.compare:
        res = compare(Path(args.compare[0]).read_text(encoding="utf-8"), Path(args.compare[1]).read_text(encoding="utf-8"), args.lang)
    elif args.file:
        res = analyze(Path(args.file).read_text(encoding="utf-8"), args.lang)
    else:
        ap.print_usage(sys.stderr)
        return 2
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        r = res.get("source", res)
        print(f"language: {r['language_guess']['language']} variety: {r['language_guess']['variety']} confidence: {r['language_guess']['confidence']}")
        print(f"sentences: {r['sentences']}  length mean {r['sentence_length']['mean']} sd {r['sentence_length']['stdev']} cv {r['sentence_length']['cv']}")
        for issue in r["typography"]["issues"]:
            print("typography:", issue)
        for h in r["marker_hits"]:
            print(f"candidate {h['pattern']} ({h['strength']}): {h['match']!r}")
        if "change_ratio" in res:
            print(f"change_ratio {res['change_ratio']} similarity {res['token_similarity']} length_ratio {res['length_ratio']} markers delta {res['marker_delta']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
