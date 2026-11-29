"""Variety thresholds, generated palettes, data links, context, memory and the design contract."""
import json
import os
import random
import re
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from itertools import groupby
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers import SCRIPTS, axes  # noqa: E402

import palette_gen  # noqa: E402
import seed  # noqa: E402
import tokens  # noqa: E402
from catalog import (BACKGROUNDS, BANNED_FONTS, CONTEXTS, FONT_META, OVERUSED_FONTS,  # noqa: E402
                     SKELETONS)
from data import DIRECTIONS, TYPES  # noqa: E402

HEX = re.compile(r"^#[0-9A-F]{6}$")
N = 300


def simulate_projects(n, ptype=None):
    """n consecutive projects with an in-memory history (no file I/O)."""
    memory, out = [], []
    for i in range(n):
        b = seed.build_brief(seed=10000 + i, ptype=ptype, memory=memory)
        memory.append(seed.picks_of(b))
        out.append(b)
    return out


class VarietyThresholds(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = [axes(seed.build_brief(seed=i)) for i in range(N)]

    def share(self, key):
        c = Counter(r[key] for r in self.rows)
        return c.most_common(1)[0][1] / len(self.rows), c

    def test_no_direction_dominates(self):
        top, c = self.share("direction")
        self.assertEqual(len(c), len(DIRECTIONS))
        self.assertLessEqual(top, 0.08)

    def test_no_palette_dominates(self):
        top, c = self.share("palette")
        self.assertLessEqual(top, 0.05)
        self.assertGreaterEqual(len(c), 100)

    def test_hue_families_spread_and_blue_violet_rare(self):
        top, c = self.share("hue")
        self.assertLessEqual(top, 0.30)
        self.assertLessEqual((c["blue"] + c["violet"]) / N, 0.15)
        self.assertGreaterEqual(len(c), 7)

    def test_light_dark_balance(self):
        dark = sum(r["theme"] == "dark" for r in self.rows) / N
        self.assertTrue(0.3 <= dark <= 0.7, dark)

    def test_structure_axes_spread(self):
        self.assertGreaterEqual(len({r["skeleton"] for r in self.rows}), 22)
        self.assertEqual(len({r["background"] for r in self.rows}), len(BACKGROUNDS))
        self.assertLessEqual(self.share("skeleton")[0], 0.10)
        self.assertLessEqual(self.share("background")[0], 0.22)
        self.assertGreaterEqual(len({r["display"] for r in self.rows}), 80)

    def test_consecutive_briefs_share_few_axes(self):
        shared = [sum(a[k] == b[k] for k in a) for a, b in zip(self.rows, self.rows[1:])]
        self.assertLessEqual(sum(shared) / len(shared), 2.5)

    def test_each_product_type_is_varied(self):
        for t in TYPES:
            with self.subTest(t):
                c = Counter(seed.build_brief(seed=i, ptype=t)["direction"] for i in range(120))
                self.assertGreaterEqual(len(c), 4)
                self.assertLessEqual(c.most_common(1)[0][1] / 120, 0.3)


class MemoryVariety(unittest.TestCase):
    def test_consecutive_projects_never_repeat_main_axes(self):
        rows = [axes(b) for b in simulate_projects(80, "landing")]
        for a, b in zip(rows, rows[1:]):
            for k in ("direction", "display", "skeleton", "background"):
                self.assertNotEqual(a[k], b[k], k)
        for i in range(5, len(rows)):  # direction window of 5
            self.assertNotIn(rows[i]["direction"], [r["direction"] for r in rows[i - 5:i]])
        hue_repeats = sum(rows[i]["hue"] in {r["hue"] for r in rows[i - 3:i]} for i in range(3, len(rows)))
        self.assertLessEqual(hue_repeats / (len(rows) - 3), 0.1)
        shared = [sum(a[k] == b[k] for k in a) for a, b in zip(rows, rows[1:])]
        self.assertLessEqual(max(shared), 5)

    def test_theme_balance_with_memory(self):
        themes = [axes(b)["theme"] for b in simulate_projects(60)]
        self.assertLessEqual(max(len(list(g)) for _, g in groupby(themes)), 4)


class GeneratedPalettes(unittest.TestCase):
    def test_contrast_guaranteed_for_every_direction_and_theme(self):
        for name, d in DIRECTIONS.items():
            prof = d["palette_gen"]
            for th in prof["themes"]:
                for i in range(25):
                    p = palette_gen.generate(random.Random(i), prof, th)
                    with self.subTest(f"{name}/{th}/{i}"):
                        for k in ("bg", "surface", "text", "muted", "accent", "on_accent", "secondary", "line"):
                            self.assertRegex(p[k], HEX)
                        self.assertGreaterEqual(palette_gen.contrast(p["text"], p["bg"]), 7.0)
                        self.assertGreaterEqual(palette_gen.contrast(p["muted"], p["bg"]), 4.5)
                        self.assertGreaterEqual(palette_gen.contrast(p["accent"], p["bg"]), 3.0)
                        self.assertGreaterEqual(palette_gen.contrast(p["on_accent"], p["accent"]), 4.5)
                        self.assertEqual(seed.is_dark(p["bg"]), th == "dark")

    def test_curated_extras_contrast(self):
        for name, d in DIRECTIONS.items():
            for pname, bg, text, accent, _ in d["palettes"]:
                ex = palette_gen.derive_extras(bg, text, accent)
                with self.subTest(f"{name}/{pname}"):
                    self.assertGreaterEqual(palette_gen.contrast(ex["muted"], bg), 4.5)
                    self.assertGreaterEqual(palette_gen.contrast(ex["on_accent"], accent), 4.5)

    def test_profiles_are_valid(self):
        for name, d in DIRECTIONS.items():
            prof = d["palette_gen"]
            with self.subTest(name):
                self.assertTrue(prof["themes"] and set(prof["themes"]) <= {"light", "dark"})
                self.assertTrue(set(prof["harmonies"]) <= set(palette_gen.HARMONIES))
                for fam in (prof.get("families") or []) + (prof.get("bg_families") or []):
                    self.assertIn(fam, palette_gen.HUE_FAMILIES)

    def test_oklch_round_trip(self):
        for h in ("#3A7BD5", "#E8431F", "#111111", "#FFF1C9"):
            self.assertEqual(palette_gen.oklch_hex(*palette_gen.rgb_to_oklch(palette_gen.hex_to_rgb(h))), h)

    def test_brief_palette_modes(self):
        modes = Counter(seed.build_brief(seed=i)["palette"]["source"] for i in range(200))
        self.assertGreater(modes["generated"], 60)
        self.assertGreater(modes["curated"], 30)
        self.assertEqual(seed.build_brief(seed=1, palette_mode="curated")["palette"]["source"], "curated")
        self.assertEqual(seed.build_brief(seed=1, palette_mode="generated")["palette"]["source"], "generated")


class DataV2(unittest.TestCase):
    def test_direction_catalog_links(self):
        for name, d in DIRECTIONS.items():
            with self.subTest(name):
                self.assertGreaterEqual(len(d["layouts"]), 4, "each direction needs >= 4 skeletons")
                self.assertGreaterEqual(len(d["backgrounds"]), 3)
                self.assertGreaterEqual(len(d["fonts"]), 4)
                self.assertEqual(set(d["components"]), {"button", "card", "nav", "form", "table"})
                self.assertTrue(d["voice"] and d["imagery"] and d["scales"] and d["densities"])
                for k in d["layouts"]:
                    self.assertIn(k, SKELETONS)
                for k in d["backgrounds"]:
                    self.assertIn(k, BACKGROUNDS)

    def test_fonts_have_meta_and_are_not_banned(self):
        banned = {f.lower() for f in BANNED_FONTS + OVERUSED_FONTS}
        for name, d in DIRECTIONS.items():
            for pair in d["fonts"]:
                for f in pair:
                    with self.subTest(f"{name}/{f}"):
                        self.assertIn(f, FONT_META)
                        self.assertNotIn(f.lower(), banned)

    def test_every_catalog_entry_is_reachable(self):
        for k in SKELETONS:
            self.assertTrue(any(k in d["layouts"] for d in DIRECTIONS.values()), k)
        for k in BACKGROUNDS:
            self.assertTrue(any(k in d["backgrounds"] for d in DIRECTIONS.values()), k)

    def test_no_generic_centered_three_card_skeleton(self):
        self.assertEqual([k for k, v in SKELETONS.items() if v.get("centered")], ["centered-axis"])
        self.assertEqual([n for n, d in DIRECTIONS.items() if "centered-axis" in d["layouts"]], ["art-deco"])
        for k, v in SKELETONS.items():
            self.assertTrue(v["wireframe"].strip() and v["hero"] and v["css"], k)

    def test_backgrounds_use_tokens_only(self):
        for k, v in BACKGROUNDS.items():
            css = re.sub(r"url\(\"data:.*?\"\)", "", v["css"])
            self.assertIsNone(re.search(r"#[0-9a-fA-F]{3,8}\b", css), k)


class ContextTests(unittest.TestCase):
    def test_turkish_and_english_keywords(self):
        self.assertIn("kids", seed.match_context("Çocuklar için boyama uygulaması")[0])
        self.assertIn("legal", seed.match_context("İSTANBUL AVUKATLIK BÜROSU")[0])
        self.assertIn("legal", seed.match_context("boutique law firm")[0])
        self.assertIn("calm", seed.match_context("sakin ve huzurlu bir yoga stüdyosu")[1])
        self.assertEqual(seed.match_context("team dashboard")[0], [])  # 'tea' must not match 'team'

    def test_kids_and_law_never_share_a_direction(self):
        kids = {seed.build_brief(seed=i, context="kids learning app, çocuk")["direction"] for i in range(120)}
        law = {seed.build_brief(seed=i, context="law firm, hukuk bürosu")["direction"] for i in range(120)}
        self.assertFalse(kids & law, kids & law)
        self.assertFalse(kids & set(CONTEXTS["kids"]["avoid"]))
        self.assertFalse(law & set(CONTEXTS["legal"]["avoid"]))
        self.assertGreaterEqual(len(law), 4)  # still random inside the fit
        self.assertGreaterEqual(len(kids), 2)

    def test_project_seed_is_deterministic_and_distinct(self):
        a = seed.build_brief(project="Karga Coffee", ptype="landing")
        b = seed.build_brief(project="  karga   COFFEE ", ptype="landing")
        self.assertEqual(a["seed"], b["seed"])
        self.assertEqual(axes(a), axes(b))
        names = [f"Project {i} Studio" for i in range(60)]
        briefs = [seed.build_brief(project=n, ptype="landing") for n in names]
        self.assertGreaterEqual(len({x["direction"] for x in briefs}), 15)
        self.assertEqual(len({json.dumps(axes(x), sort_keys=True) for x in briefs}), len(names))

    def test_forced_direction_overrides_context(self):
        b = seed.build_brief(seed=1, direction="brutalist", context="calm luxury spa")
        self.assertEqual(b["direction"], "brutalist")


class MemoryFile(unittest.TestCase):
    def run_cli(self, home, *args):
        env = dict(os.environ, DESIGN_VARIETY_HOME=home)
        return subprocess.run([sys.executable, str(SCRIPTS / "seed.py"), *args],
                              capture_output=True, text=True, env=env, encoding="utf-8")

    def test_corrupt_or_foreign_memory_is_ignored(self):
        for junk in ("{not json", "42", '{"entries": "x"}', '[1, 2, {"a": 1}]', ""):
            with tempfile.TemporaryDirectory() as home, self.subTest(junk=junk):
                Path(home, "history.json").write_text(junk, encoding="utf-8")
                r = self.run_cli(home, "--remember", "--json")
                self.assertEqual(r.returncode, 0, r.stderr)
                data = json.loads(Path(home, "history.json").read_text(encoding="utf-8"))
                self.assertEqual(data["version"], 2)
                self.assertEqual(len(data["entries"]), 1)

    def test_v1_memory_is_migrated(self):
        with tempfile.TemporaryDirectory() as home:
            Path(home, "history.json").write_text(json.dumps(["brutalist", "swiss"]), encoding="utf-8")
            os.environ["DESIGN_VARIETY_HOME"] = home
            try:
                self.assertEqual(seed.load_history(), [{"direction": "brutalist"}, {"direction": "swiss"}])
            finally:
                del os.environ["DESIGN_VARIETY_HOME"]
            out = json.loads(self.run_cli(home, "--remember", "--json").stdout)
            self.assertNotIn(out["direction"], ("brutalist", "swiss"))

    def test_unwritable_memory_does_not_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            blocker = Path(tmp, "file")
            blocker.write_text("x")
            r = self.run_cli(str(blocker / "sub"), "--remember")  # parent is a file: cannot mkdir
            self.assertEqual(r.returncode, 0, r.stderr)

    def test_same_project_is_stable_across_other_projects(self):
        with tempfile.TemporaryDirectory() as home:
            first = json.loads(self.run_cli(home, "--remember", "--json", "--project", "Atlas").stdout)
            for name in ("Borealis", "Cobalt", "Dune"):
                self.run_cli(home, "--remember", "--json", "--project", name)
            again = json.loads(self.run_cli(home, "--remember", "--json", "--project", "Atlas").stdout)
            self.assertEqual(axes(first), axes(again))
            entries = json.loads(Path(home, "history.json").read_text(encoding="utf-8"))["entries"]
            self.assertEqual(sum(e.get("project") == "atlas" for e in entries), 1)

    def test_forget(self):
        with tempfile.TemporaryDirectory() as home:
            self.run_cli(home, "--remember")
            self.assertTrue(Path(home, "history.json").exists())
            self.run_cli(home, "--forget")
            self.assertFalse(Path(home, "history.json").exists())


class ContractTests(unittest.TestCase):
    def test_contract_files(self):
        b = seed.build_brief(seed=5, ptype="landing")
        with tempfile.TemporaryDirectory() as out:
            names = {p.name for p in tokens.write_contract(b, out)}
            self.assertEqual(names, {"design-brief.md", "design-brief.json", "tokens.css",
                                     "tailwind.preset.cjs", "tailwind.theme.css"})
            css = Path(out, "tokens.css").read_text(encoding="utf-8")
            for k in tokens.COLOR_KEYS:
                self.assertIn(f"--{k.replace('_', '-')}: {b['palette'][k]};", css)
            self.assertIn(b["fonts"]["display"], css)
            self.assertIn("--radius:", css)
            self.assertIn("prefers-reduced-motion", css)
            preset = Path(out, "tailwind.preset.cjs").read_text(encoding="utf-8")
            theme = preset.split("*/", 1)[1]
            self.assertIn("module.exports", theme)
            self.assertNotIn("extend: {\n    colors", theme)  # colors replace the defaults
            self.assertNotRegex(theme, r"indigo|violet|purple|gray")
            v4 = Path(out, "tailwind.theme.css").read_text(encoding="utf-8")
            for reset in ("--color-*: initial;", "--font-*: initial;", "--radius-*: initial;", "--shadow-*: initial;"):
                self.assertIn(reset, v4)
            meta = json.loads(Path(out, "design-brief.json").read_text(encoding="utf-8"))["contract"]
            self.assertEqual(meta["colors"]["accent"], b["palette"]["accent"])

    def test_cli_out(self):
        with tempfile.TemporaryDirectory() as out:
            r = subprocess.run([sys.executable, str(SCRIPTS / "seed.py"), "--seed", "2", "--out", out],
                               capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertTrue(Path(out, "tokens.css").exists())


if __name__ == "__main__":
    unittest.main()
