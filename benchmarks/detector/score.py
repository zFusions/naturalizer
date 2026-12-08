"""Score texts on ZeroGPT via Playwright. Dev tool only, not shipped.

Usage: python -X utf8 benchmarks/detector/score.py <dir-with-txt-files> [out.json]
Writes {filename: {"ai_pct": int, "label": str, "raw": str}} to JSON.
"""
import json
import re
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

URL = "https://www.zerogpt.com"


def score_file(pg, path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    pg.goto(URL, timeout=45000)
    pg.wait_for_selector("#textArea", timeout=20000)
    pg.wait_for_timeout(1500)
    pg.fill("#textArea", text)
    pg.click("button:has-text('Detect Text')")
    # wait for the result card
    pg.wait_for_selector(".final-result, .percentage-div", timeout=60000)
    pg.wait_for_timeout(3000)
    pct_el = pg.query_selector(".percentage-div")
    res_el = pg.query_selector(".final-result")
    raw = (res_el.inner_text() if res_el else "") .strip().replace("\n", " | ")
    pct_raw = (pct_el.inner_text() if pct_el else "").strip()
    m = re.search(r"(\d+(?:\.\d+)?)\s*%", pct_raw or raw)
    label_m = re.search(r"(AI/GPT Generated|Human Written|Mixed)", raw)
    return {
        "ai_pct": float(m.group(1)) if m else None,
        "label": label_m.group(1) if label_m else None,
        "raw": raw[:200],
        "pct_raw": pct_raw[:80],
    }


def main() -> int:
    src = Path(sys.argv[1])
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else src / "scores.json"
    files = sorted(src.glob("*.txt"))
    results = {}
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        pg = browser.new_page()
        for f in files:
            try:
                results[f.name] = score_file(pg, f)
            except Exception as e:  # keep going, record the failure
                results[f.name] = {"error": str(e)[:300]}
            print(f"{f.name}: {results[f.name]}", flush=True)
            time.sleep(2)
        browser.close()
    out.write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
    print("wrote", out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
