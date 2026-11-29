"""lint_design.py catches known AI-look patterns and contract violations."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers import FIX, SCRIPTS, errors, rules, run_lint  # noqa: E402

import seed  # noqa: E402
import tokens  # noqa: E402

GOOD_PAGE = """<!DOCTYPE html><html><head>
<link rel="stylesheet" href="design-contract/tokens.css">
<style>
  .lead { display: grid; grid-template-columns: 2fr 1fr; gap: var(--space-4); }
  .btn { background: var(--accent); color: var(--on-accent); border-radius: var(--radius); }
  main { background: var(--bg); color: var(--text); font-family: var(--font-body); }
  h1 { font-family: var(--font-display); }
</style></head><body><main>
<section class="lead"><h1>Roasted on Monday</h1><p>Fresh beans, real farms.</p></section>
</main></body></html>"""


class LintTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.brief = seed.build_brief(seed=4, direction="editorial", ptype="landing", skeleton="asym-grid")
        cls.contract = dict(cls.brief, contract=tokens.contract_meta(cls.brief))

    def test_bad_fixtures_are_caught(self):
        expect = {
            "bad-gradient.html": {"ai-gradient"},
            "bad-cards.html": {"three-equal-cards"},
            "bad-fonts.css": {"banned-font"},
            "bad-tailwind.jsx": {"banned-font", "ai-gradient", "tailwind-palette", "centered-hero",
                                 "three-equal-cards", "rounded-overuse", "shadow-overuse"},
            "allowed-no-reason.html": {"three-equal-cards"},
        }
        for name, want in expect.items():
            with self.subTest(name):
                got = rules(run_lint([FIX / name]))
                self.assertTrue(want <= got, got)

    def test_contract_rules(self):
        got = rules(run_lint([FIX / "bad-fonts.css"], self.contract))
        self.assertTrue({"off-token-color", "contract-font", "contract-color", "banned-font"} <= got, got)

    def test_suppression_needs_a_reason(self):
        lt = run_lint([FIX / "allowed-three.html"])
        self.assertEqual(rules(lt), set())
        self.assertEqual(len(lt.suppressed), 1)

    def test_good_page_passes(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "index.html").write_text(GOOD_PAGE, encoding="utf-8")
            self.assertEqual(errors(run_lint([d], self.contract)), [])

    def test_missing_accent_is_reported(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "index.html").write_text(GOOD_PAGE.replace("var(--accent)", "var(--bg)"), encoding="utf-8")
            self.assertIn("contract-color", rules(run_lint([d], self.contract)))

    def test_rounded_classes_fail_when_contract_radius_is_zero(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "a.jsx").write_text('<div className="rounded-xl p-4" />', encoding="utf-8")
            self.assertIn("rounded-overuse", rules(run_lint([d], self.contract)))

    def test_brand_mode_allows_brand_fonts(self):
        self.assertNotIn("banned-font", rules(run_lint([FIX / "bad-fonts.css"], brand=True)))

    def test_contract_fonts_are_never_banned(self):
        b = dict(self.brief, fonts=dict(self.brief["fonts"], body="Inter"))
        c = dict(b, contract=dict(tokens.contract_meta(b), fonts=[b["fonts"]["display"], "Inter"]))
        with tempfile.TemporaryDirectory() as d:
            Path(d, "a.css").write_text("body { font-family: Inter, sans-serif; }", encoding="utf-8")
            self.assertNotIn("banned-font", rules(run_lint([d], c)))

    def test_centered_hero_allowed_for_centered_skeleton(self):
        b = seed.build_brief(seed=1, direction="art-deco", skeleton="centered-axis")
        c = dict(b, contract=tokens.contract_meta(b))
        page = '<section class="text-center"><h1>Grand opening</h1></section>'
        with tempfile.TemporaryDirectory() as d:
            Path(d, "a.html").write_text(page, encoding="utf-8")
            self.assertNotIn("centered-hero", rules(run_lint([d], c)))
            self.assertIn("centered-hero", rules(run_lint([d], self.contract)))

    def test_skips_contract_and_vendor_folders(self):
        with tempfile.TemporaryDirectory() as d:
            for sub in ("node_modules", "design-contract"):
                Path(d, sub).mkdir()
                Path(d, sub, "x.css").write_text("a { font-family: Inter; }", encoding="utf-8")
            self.assertEqual(rules(run_lint([d])), set())

    def test_malformed_markup_does_not_crash(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "a.html").write_text("<div><p><h3>x</div></span><<>>", encoding="utf-8")
            run_lint([d])

    def test_cli_exit_codes(self):
        lint = [sys.executable, str(SCRIPTS / "lint_design.py")]
        bad = subprocess.run(lint + [str(FIX / "bad-gradient.html")], capture_output=True, text=True)
        self.assertEqual(bad.returncode, 1)
        ok = subprocess.run(lint + [str(FIX / "allowed-three.html"), "--json"], capture_output=True, text=True)
        self.assertEqual(ok.returncode, 0)
        self.assertEqual(json.loads(ok.stdout)["errors"], 0)


if __name__ == "__main__":
    unittest.main()
