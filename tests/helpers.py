"""Shared helpers for the v2 tests."""
import re
import shlex
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "design-variety"
SCRIPTS = SKILL / "scripts"
FIX = Path(__file__).resolve().parent / "fixtures" / "lint"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import lint_design  # noqa: E402
import seed  # noqa: E402


def axes(b):
    """The comparable design axes of a brief."""
    p = b["palette"]
    return {
        "direction": b["direction"],
        "palette": p["name"] if p["source"] == "curated" else p["bg"] + p["accent"],
        "hue": p["hue_family"], "theme": b["theme"], "display": b["fonts"]["display"],
        "body": b["fonts"]["body"], "skeleton": b["skeleton"]["key"], "background": b["background"]["key"],
        "scale": b["type_scale"]["name"], "density": b["density"]["key"], "radius": b["tokens"]["radius"],
    }


def run_lint(paths, contract=None, brand=False):
    lt, _ = lint_design.lint([str(p) for p in paths], contract, brand)
    return lt


def rules(lt, level="error"):
    return {f.rule for f in lt.findings if f.level == level}


def errors(lt):
    return [str(f) for f in lt.findings if f.level == "error"]


def example_briefs():
    """(path, brief) for every example page that declares its seed command in a header comment."""
    out = []
    for path in sorted((ROOT / "examples").glob("*.html")):
        m = re.search(r"<!-- Brief: python3? \S*seed\.py (.*?) -->", path.read_text(encoding="utf-8"))
        if m:
            args = seed.build_parser().parse_args(shlex.split(m.group(1)))
            out.append((path, seed.build_brief(**seed.brief_kwargs(args))))
    return out
