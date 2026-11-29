"""Generated references, SKILL.md and README stay in sync with data.py."""
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers import ROOT, SCRIPTS, SKILL  # noqa: E402

import build_docs  # noqa: E402
import seed  # noqa: E402
from catalog import BACKGROUNDS, SKELETONS  # noqa: E402
from data import DIRECTIONS  # noqa: E402


def frontmatter_description():
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"---\nname: design-variety\ndescription: (.+?)\n---\n", text, re.S)
    return text, (m.group(1) if m else None)


class DocsV2(unittest.TestCase):
    def test_all_generated_docs_in_sync(self):
        for path, text in build_docs.generated_files().items():
            with self.subTest(path.name):
                self.assertTrue(path.exists(), f"{path} missing: run build_docs.py")
                self.assertEqual(path.read_text(encoding="utf-8"), text, f"{path.name} is stale: run build_docs.py")

    def test_skill_md_frontmatter_triggers(self):
        text, desc = frontmatter_description()
        self.assertIsNotNone(desc, "frontmatter must be: name, then a one-line description")
        self.assertNotIn("\n", desc)
        self.assertLessEqual(len(desc), 1024)
        self.assertNotIn(": ", desc, "a colon-space would break the YAML plain scalar")
        english = ("website", "landing page", "web app", "dashboard", "portfolio", "e-commerce", "UI",
                   "React", "Tailwind", "redesign")
        turkish = ("web sitesi", "açılış sayfası", "arayüz", "panel", "uygulama", "tasarım", "e-ticaret")
        for word in english + turkish:
            self.assertIn(word.lower(), desc.lower(), word)

    def test_skill_md_is_short(self):
        text, _ = frontmatter_description()
        self.assertLessEqual(len(text.splitlines()), 100)

    def test_skill_md_flags_and_paths_exist(self):
        text, _ = frontmatter_description()
        seed_flags = {o for a in seed.build_parser()._actions for o in a.option_strings}
        lint_src = (SCRIPTS / "lint_design.py").read_text(encoding="utf-8")
        cli_lines = "\n".join(ln for ln in text.splitlines() if "seed.py" in ln or "lint_design.py" in ln
                              or ln.lstrip().startswith("- `--"))
        for flag in set(re.findall(r"(?<![\w-])--[a-z][a-z-]+", cli_lines)):
            with self.subTest(flag):
                self.assertTrue(flag in seed_flags or f'"{flag}"' in lint_src, flag)
        for ref in set(re.findall(r"(?:references|scripts)/[\w./-]+\.(?:md|py)", text)):
            with self.subTest(ref):
                self.assertTrue((SKILL / ref).exists(), ref)
        self.assertIn(f"mod {len(DIRECTIONS)}", text, "fallback pick must match the direction count")

    def test_readme_numbers_match_data(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"{len(DIRECTIONS)} design directions", readme)
        self.assertIn(f"{len(SKELETONS)} page skeletons", readme)
        self.assertIn(f"{len(BACKGROUNDS)} CSS-only backgrounds", readme)
        palettes = sum(len(d["palettes"]) for d in DIRECTIONS.values())
        self.assertIn(f"{palettes} curated palettes", readme)

    def test_readme_lists_every_lint_rule(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        lint_src = (SCRIPTS / "lint_design.py").read_text(encoding="utf-8")
        found = set(re.findall(r'"(?:error|warning)", "([a-z-]+)"', lint_src))
        found |= set(re.findall(r'(?:lvl|level), "([a-z-]+)"', lint_src))
        found = {r for r in found if "-" in r}  # rule ids are kebab-case
        self.assertGreaterEqual(len(found), 10)
        for rule in found:
            self.assertIn(f"`{rule}`", readme, rule)


class TriggerScript(unittest.TestCase):
    def test_stream_parser(self):
        sys.path.insert(0, str(ROOT / "tools"))
        import check_trigger
        hit = '{"type":"assistant","message":{"content":[{"type":"tool_use","name":"Skill","input":{"skill":"design-variety"}}]}}'
        miss = '{"type":"assistant","message":{"content":[{"type":"tool_use","name":"Bash","input":{"command":"ls"}}]}}'
        self.assertTrue(check_trigger.triggered("noise\n" + hit))
        self.assertFalse(check_trigger.triggered(miss))
        self.assertEqual(sum(p[1] for p in check_trigger.PROMPTS), 8)


if __name__ == "__main__":
    unittest.main()
