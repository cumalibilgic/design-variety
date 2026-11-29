#!/usr/bin/env python3
"""Keep the token block of every example page in sync with its seed command.

Each example starts with
  <!-- Brief: python3 skills/design-variety/scripts/seed.py <args> -->
and has one <style> block delimited by
  /* dv:tokens:start */ ... /* dv:tokens:end */
This script rebuilds the brief from <args> and rewrites that block with
tokens.css_tokens(brief), exactly what `seed.py --out` would write to
design-contract/tokens.css. Run it after changing data.py or catalog.py.

  python tools/build_examples.py          rewrite
  python tools/build_examples.py --check  exit 1 if any example is stale
"""
import re
import shlex
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "design-variety" / "scripts"))
import seed  # noqa: E402
import tokens  # noqa: E402

HEADER = re.compile(r"<!-- Brief: python3? \S*seed\.py (.*?) -->")
BLOCK = re.compile(r"(/\* dv:tokens:start \*/\n)(.*?)(/\* dv:tokens:end \*/)", re.S)


def brief_for(text):
    m = HEADER.search(text)
    if not m:
        return None
    args = seed.build_parser().parse_args(shlex.split(m.group(1)))
    return seed.build_brief(**seed.brief_kwargs(args))


def rebuilt(text):
    b = brief_for(text)
    if b is None or not BLOCK.search(text):
        return text
    css = tokens.css_tokens(b)
    return BLOCK.sub(lambda m: m.group(1) + css + m.group(3), text, count=1)


def main(argv):
    check = "--check" in argv
    stale = []
    for path in sorted((ROOT / "examples").glob("*.html")):
        text = path.read_text(encoding="utf-8")
        new = rebuilt(text)
        if new != text:
            stale.append(path.name)
            if not check:
                with open(path, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(new)
    if check and stale:
        print("stale examples (run tools/build_examples.py): " + ", ".join(stale))
        return 1
    print(("updated: " if stale else "all examples in sync") + ", ".join(stale))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
