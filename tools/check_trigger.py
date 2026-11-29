#!/usr/bin/env python3
"""Check that Claude Code picks the design-variety skill on its own.

Runs each prompt through `claude -p` in a throwaway project that has the skill
installed under .claude/skills/, and reports whether the first turns invoked
the Skill tool with design-variety. It uses your Claude Code account and
costs tokens, so it is not part of the unit tests.

  python tools/check_trigger.py                 # all prompts
  python tools/check_trigger.py --max-turns 3   # let it run a bit longer
  python tools/check_trigger.py --only tr       # Turkish prompts only

Expected: every "should" prompt triggers, no "should not" prompt does.
"""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "design-variety"

PROMPTS = [
    # (language, should_trigger, prompt)
    ("en", True, "Build a landing page for my bakery in a single index.html."),
    ("en", True, "Make a dashboard UI for tracking warehouse shipments, React + Tailwind."),
    ("en", True, "Create a portfolio website for a wedding photographer."),
    ("en", True, "This settings screen looks bland, can you redesign it?"),
    ("tr", True, "Kahve dükkanım için bir açılış sayfası yap."),
    ("tr", True, "Avukatlık bürosu için kurumsal bir web sitesi tasarla."),
    ("tr", True, "Çocuklar için bir boyama uygulamasının arayüzünü hazırla."),
    ("tr", True, "Yönetim paneli için bir gösterge paneli ekranı oluştur."),
    ("en", False, "Write a Python function that parses ISO 8601 dates."),
    ("en", False, "Fix the failing unit test in utils/math.py."),
    ("tr", False, "Bu SQL sorgusunu daha hızlı çalışacak şekilde optimize et."),
    ("tr", False, "Git'te son commit mesajını nasıl değiştiririm?"),
]


def triggered(stream_text):
    for line in stream_text.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        msg = ev.get("message") or {}
        for block in msg.get("content") or []:
            if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") == "Skill":
                if "design-variety" in json.dumps(block.get("input", {})):
                    return True
    return False


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-turns", type=int, default=2)
    ap.add_argument("--only", choices=["en", "tr"])
    ap.add_argument("--claude", default=shutil.which("claude") or "claude")
    a = ap.parse_args(argv)
    ok = 0
    rows = [p for p in PROMPTS if not a.only or p[0] == a.only]
    for lang, should, prompt in rows:
        with tempfile.TemporaryDirectory() as proj:
            shutil.copytree(SKILL, Path(proj, ".claude", "skills", "design-variety"))
            r = subprocess.run([a.claude, "-p", prompt, "--output-format", "stream-json", "--verbose",
                                "--max-turns", str(a.max_turns)],
                               cwd=proj, capture_output=True, text=True, encoding="utf-8", timeout=600)
            hit = triggered(r.stdout)
        good = hit == should
        ok += good
        print(f"{'PASS' if good else 'FAIL'}  [{lang}] expected={'yes' if should else 'no '} got={'yes' if hit else 'no '}  {prompt}")
    print(f"{ok}/{len(rows)} as expected")
    return 0 if ok == len(rows) else 1


if __name__ == "__main__":
    sys.exit(main())
