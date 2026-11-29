"""Every example page follows the contract of the seed command in its header."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from helpers import ROOT, errors, example_briefs, rules, run_lint  # noqa: E402

import tokens  # noqa: E402

sys.path.insert(0, str(ROOT / "tools"))
import build_examples  # noqa: E402


class ExampleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.examples = example_briefs()

    def test_enough_distinct_examples(self):
        self.assertGreaterEqual(len(self.examples), 6)
        self.assertEqual(len({b["direction"] for _, b in self.examples}), len(self.examples))
        self.assertGreaterEqual(len({b["skeleton"]["key"] for _, b in self.examples}), 6)
        self.assertGreaterEqual(len({b["background"]["key"] for _, b in self.examples}), 5)
        self.assertGreaterEqual(len({b["fonts"]["display"] for _, b in self.examples}), 6)
        self.assertIn("generated", {b["palette"]["source"] for _, b in self.examples})

    def test_examples_follow_their_contract(self):
        for path, b in self.examples:
            with self.subTest(path.name):
                self.assertEqual(errors(run_lint([path], dict(b, contract=tokens.contract_meta(b)))), [])

    def test_token_blocks_in_sync(self):
        for path, _ in self.examples:
            with self.subTest(path.name):
                text = path.read_text(encoding="utf-8")
                self.assertEqual(build_examples.rebuilt(text), text, "run tools/build_examples.py")

    def test_default_ai_example_is_caught(self):
        got = rules(run_lint([ROOT / "examples" / "00-default-ai.html"]))
        self.assertTrue({"banned-font", "ai-gradient", "three-equal-cards", "centered-hero"} <= got, got)


if __name__ == "__main__":
    unittest.main()
