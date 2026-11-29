#!/usr/bin/env python3
"""Measure how varied seed.py briefs are. Standard library only.

Usage (repo root):
  python tools/measure_variety.py               # 500 seeds, no product type
  python tools/measure_variety.py --n 1000 --type landing
  python tools/measure_variety.py --remember    # simulate N consecutive projects with memory
  python tools/measure_variety.py --json

Works against any seed.py that exposes build_brief(seed=..., ptype=...) returning
the brief dict, so the same script produced the "before" and "after" numbers.
"""
import argparse
import colorsys
import inspect
import json
import math
import os
import sys
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "design-variety" / "scripts"))
import seed  # noqa: E402


def hue_family(hex_color):
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hh, ll, ss = colorsys.rgb_to_hls(r, g, b)
    if ss < 0.18 or ll < 0.06 or ll > 0.96:
        return "neutral"
    deg = hh * 360
    for limit, name in ((15, "red"), (45, "orange"), (70, "yellow"), (160, "green"),
                        (195, "teal"), (250, "blue"), (290, "purple"), (335, "pink"), (361, "red")):
        if deg < limit:
            return name
    return "red"


def axes(b):
    """Flatten a brief into comparable axes (missing axes are None, i.e. old briefs)."""
    p = b["palette"]
    fonts = b["fonts"]
    lay = b.get("layout") or {}
    skel = b.get("skeleton") or {}
    bgsys = b.get("background") or {}
    shape = b.get("shape") or {}
    return {
        "direction": b["direction"],
        # generated palettes share a descriptive name, so identify them by their colors
        "palette": p.get("name") if p.get("source", "curated") == "curated" else p["bg"] + p["accent"],
        "accent_hue": hue_family(p["accent"]),
        "bg_hue": hue_family(p["bg"]),
        "theme": b["theme"],
        "font_display": fonts["display"],
        "font_body": fonts["body"],
        "layout": skel.get("key") or lay.get("key"),
        "background": bgsys.get("key"),
        "radius": (shape.get("radius") if shape else b.get("tokens", {}).get("radius")),
        "scale": (b.get("type_scale") or {}).get("name"),
        "density": (b.get("density") or {}).get("key"),
    }


AXES_FOR_OVERLAP = ["direction", "palette", "accent_hue", "theme", "font_display", "font_body",
                    "layout", "background", "radius", "scale", "density"]


def entropy_ratio(counter):
    n = sum(counter.values())
    if n == 0 or len(counter) < 2:
        return 0.0
    h = -sum(c / n * math.log(c / n) for c in counter.values())
    return h / math.log(len(counter))


def summarize(briefs):
    rows = [axes(b) for b in briefs]
    n = len(rows)
    out = {"n": n, "axes": {}}
    for k in ["direction", "palette", "font_display", "layout", "background", "accent_hue",
              "bg_hue", "theme", "radius", "scale", "density"]:
        c = Counter(r[k] for r in rows if r[k] is not None)
        if not c:
            out["axes"][k] = None
            continue
        top, topn = c.most_common(1)[0]
        out["axes"][k] = {"unique": len(c), "top": top, "top_share": round(topn / n, 3),
                          "evenness": round(entropy_ratio(c), 3),
                          "dist": dict(c.most_common())}
    # bluish/purple pull
    hues = Counter(r["accent_hue"] for r in rows)
    out["blue_purple_accent_share"] = round((hues["blue"] + hues["purple"]) / n, 3)
    out["dark_share"] = round(sum(r["theme"] == "dark" for r in rows) / n, 3)
    combo = Counter((r["direction"], r["palette"], r["font_display"], r["layout"]) for r in rows)
    out["unique_full_combos"] = len(combo)
    out["top_combos"] = [[list(k), v] for k, v in combo.most_common(5)]
    # consecutive similarity
    present = [a for a in AXES_FOR_OVERLAP if any(r[a] is not None for r in rows)]
    shared = []
    for a, b in zip(rows, rows[1:]):
        shared.append(sum(a[k] == b[k] and a[k] is not None for k in present))
    out["consecutive_axes_compared"] = len(present)
    out["consecutive_shared_mean"] = round(sum(shared) / len(shared), 2)
    out["consecutive_shared_max"] = max(shared)
    out["consecutive_same_direction"] = round(
        sum(a["direction"] == b["direction"] for a, b in zip(rows, rows[1:])) / (n - 1), 3)
    return out


def run(n, ptype=None, remember=False):
    if not remember:
        return [seed.build_brief(seed=i, ptype=ptype) for i in range(n)]
    with tempfile.TemporaryDirectory() as home:
        os.environ["DESIGN_VARIETY_HOME"] = home
        briefs = []
        for i in range(n):
            hist = seed.load_history()
            if "memory" in inspect.signature(seed.build_brief).parameters:  # v2: multi-axis memory
                b = seed.build_brief(seed=i, ptype=ptype, memory=hist)
                seed.save_history(b)
            else:  # v1: list of direction names
                b = seed.build_brief(seed=i, ptype=ptype, avoid=hist)
                seed.save_history(b["direction"])
            briefs.append(b)
        return briefs


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=500)
    ap.add_argument("--type", dest="ptype")
    ap.add_argument("--remember", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    s = summarize(run(a.n, a.ptype, a.remember))
    if a.json:
        print(json.dumps(s, indent=2, ensure_ascii=False))
        return 0
    print(f"n={s['n']} type={a.ptype} remember={a.remember}")
    for k, v in s["axes"].items():
        if v is None:
            print(f"  {k:13} (axis not in brief)")
            continue
        print(f"  {k:13} unique={v['unique']:4} top={str(v['top'])[:24]:24} share={v['top_share']:.3f} "
              f"evenness={v['evenness']:.3f}")
    print(f"  accent hue dist: {s['axes']['accent_hue']['dist']}")
    print(f"  blue+purple accent share: {s['blue_purple_accent_share']}")
    print(f"  dark share: {s['dark_share']}")
    print(f"  unique (direction,palette,font,layout) combos: {s['unique_full_combos']}")
    print(f"  top combos: {s['top_combos'][:3]}")
    print(f"  consecutive: shared axes mean {s['consecutive_shared_mean']} / "
          f"{s['consecutive_axes_compared']}, max {s['consecutive_shared_max']}, "
          f"same direction {s['consecutive_same_direction']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
