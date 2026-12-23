#!/usr/bin/env python3
"""Tests for skills/pitch-report/scripts/render_report.py.

Run:  python3 tests/test_render_report.py
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "pitch-report" / "scripts" / "render_report.py"
sys.path.insert(0, str(SCRIPT.parent))

import render_report as rr


def sample() -> dict:
    return {
        "lang": "en",
        "date": "2026-12-22",
        "agency": {
            "name": "E3 AI Technologies",
            "brand_color": "#0b8043",
            "cta_text": "Book a call",
            "cta_url": "https://example.com/book",
        },
        "business": {
            "name": "Bright Smile Dental",
            "city": "Houston, TX",
            "category": "Dentist",
        },
        "summary": "Customers find you, but few call.",
        "health_card": [
            {"label": "Rating", "value": "4.9 ★ (41)", "status": "fix"},
            {"label": "CALL NOW", "value": "Phone shows", "status": "pass"},
        ],
        "checks": [
            {
                "title": "Missing services",
                "score": 10,
                "status": "fix",
                "found": "3 of 8 listed",
                "evidence": [
                    {
                        "text": "Services page",
                        "source": "https://example.com/services",
                        "date": "2026-12-22",
                    }
                ],
            },
            {"title": "Primary category", "score": 20, "status": "pass"},
            {"title": "Review gaps", "score": 5, "status": "fix"},
            {"title": "Competitors", "score": 10, "status": "fix"},
            {"title": "Call blockers", "score": 12, "status": "blocker"},
        ],
        "competitors": {
            "keyword": "dentist houston",
            "rows": [
                {
                    "name": "Bright Smile Dental",
                    "rating": 4.9,
                    "reviews": 41,
                    "primary_category": "Dentist",
                    "is_client": True,
                },
                {
                    "name": "Main Street Dental",
                    "rating": 4.8,
                    "reviews": 312,
                    "primary_category": "Cosmetic dentist",
                },
            ],
        },
        "plan": [
            {"service": "Review campaign", "type": "upsell"},
            {"service": "GBP optimization", "type": "core", "price": "$300"},
        ],
        "next_30_days": ["Fix hours"],
        "needs_from_client": ["GBP manager access"],
        "disclaimer": "Not a Google metric.",
    }


class NormaliseTests(unittest.TestCase):
    def test_score_and_grade_are_computed_from_checks(self):
        r = rr.normalise(sample())
        self.assertEqual(r["score"], 57)  # 57 of 100
        self.assertEqual(r["grade"], "C")

    def test_given_score_and_grade_are_kept(self):
        data = sample() | {"score": 90, "grade": "a"}
        r = rr.normalise(data)
        self.assertEqual((r["score"], r["grade"]), (90, "A"))

    def test_grade_bands(self):
        self.assertEqual(
            [rr.grade_for(s) for s in (100, 85, 84, 70, 69, 55, 54, 40, 39, 0)],
            ["A", "A", "B", "B", "C", "C", "D", "D", "F", "F"],
        )

    def test_required_fields(self):
        for broken in (
            {**sample(), "business": {}},
            {**sample(), "date": ""},
            {**sample(), "checks": []},
            {**sample(), "checks": [{"score": 3}]},
            {**sample(), "score": 140},
            [],
        ):
            with self.assertRaises(rr.ReportError):
                rr.normalise(broken)

    def test_unsafe_values_are_dropped(self):
        data = sample()
        data["agency"]["brand_color"] = "red;}body{display:none"
        data["agency"]["cta_url"] = "javascript:alert(1)"
        data["agency"]["logo_url"] = "http://insecure.example/logo.png"
        data["checks"][0]["status"] = "great"
        data["lang"] = 'en" onload="x'
        r = rr.normalise(data)
        self.assertEqual(r["agency"]["brand_color"], rr.DEFAULT_COLOR)
        self.assertEqual(r["agency"]["cta_url"], "")
        self.assertEqual(r["agency"]["logo_url"], "")
        self.assertEqual(r["checks"][0]["status"], "not_verified")
        self.assertEqual(r["lang"], "en")

    def test_rtl_languages(self):
        self.assertEqual(rr.normalise(sample() | {"lang": "ur"})["dir"], "rtl")
        self.assertEqual(rr.normalise(sample() | {"lang": "ar-SA"})["dir"], "rtl")
        self.assertEqual(rr.normalise(sample() | {"lang": "de"})["dir"], "ltr")

    def test_labels_override_only_known_keys(self):
        r = rr.normalise(sample() | {"labels": {"summary": "خلاصہ", "bogus": "x"}})
        self.assertEqual(r["labels"]["summary"], "خلاصہ")
        self.assertNotIn("bogus", r["labels"])


class RenderTests(unittest.TestCase):
    def test_html_contains_sections_and_escapes(self):
        data = sample()
        data["business"]["name"] = "<script>alert(1)</script> Dental"
        out = rr.render_html(rr.normalise(data))
        self.assertNotIn("<script>alert(1)</script>", out)
        self.assertIn("&lt;script&gt;", out)
        for text in (
            "What customers see on Google",
            "Missing services",
            "Main Street Dental",
            "Recommended plan",
            "https://example.com/book",
            "#0b8043",
            "57",
        ):
            self.assertIn(text, out)
        self.assertLess(
            out.index("GBP optimization"), out.index("Review campaign")
        )  # core first

    def test_empty_sections_are_left_out(self):
        minimal = {
            "date": "2026-12-22",
            "business": {"name": "X"},
            "checks": [{"title": "Call blockers"}],
        }
        out = rr.render_html(rr.normalise(minimal))
        self.assertNotIn("How you compare", out)
        self.assertNotIn("Recommended plan", out)
        self.assertNotIn('class="ring"', out)

    def test_markdown(self):
        md = rr.render_md(rr.normalise(sample()))
        self.assertTrue(md.startswith("# Bright Smile Dental"))
        self.assertIn("| Bright Smile Dental (you) | 4.9 | 41 | Dentist |", md)
        self.assertIn("1. **GBP optimization** (Core) — $300", md)


class CliTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args], capture_output=True, text=True, check=False
        )

    def test_writes_html_and_md(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "data.json"
            src.write_text(json.dumps(sample() | {"lang": "ur"}), encoding="utf-8")
            res = self.run_cli(str(src), str(Path(tmp) / "out" / "report.html"), "--md")
            self.assertEqual(res.returncode, 0, res.stderr)
            html_text = (Path(tmp) / "out" / "report.html").read_text(encoding="utf-8")
            self.assertIn('dir="rtl"', html_text)
            self.assertTrue((Path(tmp) / "out" / "report.md").exists())

    def test_md_only_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "data.json"
            src.write_text(json.dumps(sample()), encoding="utf-8")
            res = self.run_cli(str(src), str(Path(tmp) / "report.md"))
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertFalse((Path(tmp) / "report.html").exists())

    def test_unwritable_output_exits_1(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "data.json"
            src.write_text(json.dumps(sample()), encoding="utf-8")
            blocker = Path(tmp) / "file"
            blocker.write_text("x", encoding="utf-8")
            res = self.run_cli(str(src), str(blocker / "r.html"))
            self.assertEqual(res.returncode, 1)
            self.assertIn("cannot write", res.stderr)

    def test_bad_input_exits_1(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "data.json"
            src.write_text("{not json", encoding="utf-8")
            res = self.run_cli(str(src), str(Path(tmp) / "r.html"))
            self.assertEqual(res.returncode, 1)
            self.assertIn("error:", res.stderr)


if __name__ == "__main__":
    unittest.main()
