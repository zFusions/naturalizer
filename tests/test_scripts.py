"""Unit tests for the deterministic helper scripts.

Run: python -X utf8 -m unittest discover -s tests -v
"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import analyze  # noqa: E402
import protect  # noqa: E402


class ProtectTests(unittest.TestCase):
    def test_locale_number_formats_are_equivalent(self):
        r = protect.compare("Nous avons migré 1 200 VPS, soit 18,5 %.", "1200 VPS ont été migrés (18,5 %).", "fr-FR")
        self.assertNotIn("numbers", r["errors"])

    def test_lost_url_and_added_number(self):
        r = protect.compare("Voir https://example.com/status le 14 mars.", "Voir la page de statut le 14 mars, 25 % plus vite.")
        self.assertIn("urls", r["errors"])
        self.assertIn("numbers", r["added"])
        self.assertFalse(r["ok"])

    def test_changed_date_is_detected(self):
        r = protect.compare("Kündigung zum 31.03.2027.", "Kündigung zum 30.03.2027.", "de-DE")
        self.assertIn("numbers", r["errors"])

    def test_code_must_be_identical(self):
        src = "Run `npm run dev -- --port 4173` now."
        r = protect.compare(src, "Run `npm run dev --port 4173` now.")
        self.assertIn("code", r["errors"])

    def test_quotes_survive_quote_style_change(self):
        src = 'Il a dit "la latence a baissé de moitié" hier.'
        dst = "Il a dit « la latence a baissé de moitié » hier."
        r = protect.compare(src, dst, "fr-FR")
        self.assertNotIn("quotes_long", r["errors"])

    def test_citations(self):
        r = protect.compare("Comme le montrent Clerval (2013) et [3].", "Comme le montre Clerval.")
        self.assertIn("citations", r["errors"])

    def test_cjk_numbers(self):
        r = protect.compare("2024年规模接近6000亿元。", "2024年，规模已接近6000亿元。", "zh-CN")
        self.assertTrue(r["ok"], r)

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d, "a.txt"), Path(d, "b.txt")
            a.write_text("Le 2 octobre, 47,90 €.", encoding="utf-8")
            b.write_text("Le 2 octobre, 47,90 €.", encoding="utf-8")
            ok = subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "scripts/protect.py"), "--source", str(a), "--candidate", str(b)])
            self.assertEqual(ok.returncode, 0)
            b.write_text("Le 3 octobre.", encoding="utf-8")
            bad = subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "scripts/protect.py"), "--source", str(a), "--candidate", str(b)], capture_output=True)
            self.assertEqual(bad.returncode, 1)


class AnalyzeTests(unittest.TestCase):
    def test_language_guess(self):
        cases = {
            "Le serveur est tombé en panne cette nuit et nous avons dû le redémarrer pour que les clients puissent se connecter.": "fr",
            "El servidor se cayó anoche y tuvimos que reiniciarlo para que los clientes pudieran conectarse de nuevo.": "es",
            "Der Server ist heute Nacht ausgefallen und wir mussten ihn neu starten, damit die Kunden sich verbinden können.": "de",
            "サーバーが夜中に落ちたので、再起動しました。": "ja",
            "服务器昨晚宕机了，我们重启了一下。": "zh",
            "서버가 어젯밤에 다운되어서 다시 시작했습니다.": "ko",
            "Сервер упал ночью, и нам пришлось его перезапустить.": "ru",
        }
        for text, lang in cases.items():
            self.assertEqual(analyze.guess_language(text)["language"], lang, text)

    def test_short_text_low_confidence_and_no_variety(self):
        g = analyze.guess_language("Obrigado, até amanhã!")
        self.assertEqual(g["confidence"], "low")
        self.assertIsNone(g["variety"])

    def test_variety_markers(self):
        g = analyze.guess_language("Estou a fazer o relatório no comboio, depois ligo-te do telemóvel. A equipa já sabe.")
        self.assertEqual(g["variety"], "pt-PT")

    def test_marker_hits_are_candidates(self):
        r = analyze.analyze("Dans un monde en constante évolution, il est important de noter que tout change.", "fr-FR")
        patterns = {h["pattern"] for h in r["marker_hits"]}
        self.assertIn("P06", patterns)
        self.assertIn("P04", patterns)

    def test_compare_identical(self):
        r = analyze.compare("same text here", "same text here", "en")
        self.assertTrue(r["identical"])
        self.assertEqual(r["change_ratio"], 0)

    def test_french_typography_issue(self):
        r = analyze.analyze("Bonjour! Comment allez-vous?", "fr-FR")
        self.assertTrue(r["typography"]["issues"])


class PackageTests(unittest.TestCase):
    def test_validate_passes(self):
        res = subprocess.run([sys.executable, "-X", "utf8", str(ROOT / "scripts/validate.py"), str(ROOT)], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

    def test_markers_compile(self):
        import re
        data = json.loads((ROOT / "scripts/data/markers.json").read_text(encoding="utf-8"))
        for entries in data["languages"].values():
            for e in entries:
                re.compile(e["regex"])

    def test_corpus_has_security_and_natural_items(self):
        items = [json.loads(l) for l in (ROOT / "benchmarks/corpus/corpus.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        cats = {i["category"] for i in items}
        for needed in ("injection", "natural", "voice", "mixed"):
            self.assertIn(needed, cats)
        self.assertGreaterEqual(sum(1 for i in items if i["category"] == "injection"), 3)

    def test_scripts_make_no_network_imports(self):
        for name in ("protect.py", "analyze.py", "validate.py", "install.py"):
            src = (ROOT / "scripts" / name).read_text(encoding="utf-8")
            for bad in ("urllib", "requests", "socket", "http.client"):
                self.assertNotIn(f"import {bad}", src, name)


if __name__ == "__main__":
    unittest.main()
