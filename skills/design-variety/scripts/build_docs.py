#!/usr/bin/env python3
"""Generate the reference docs from data.py and catalog.py.

  references/directions/<name>.md   one mini design system per direction
  references/directions/INDEX.md    table of all directions
  references/skeletons.md           page skeletons with ASCII wireframes
  references/backgrounds.md         CSS-only background systems
  references/fonts.md               every font pair, fallback stacks, banned fonts, type scales

Run after editing data.py or catalog.py:  python3 build_docs.py
Tests fail if these files are stale.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import palette_gen  # noqa: E402
import tokens  # noqa: E402
from catalog import (BACKGROUNDS, BANNED_FONTS, DENSITIES, FALLBACKS, FONT_META,  # noqa: E402
                     OVERUSED_FONTS, SKELETONS, TYPE_SCALES)
from data import DIRECTIONS  # noqa: E402
from seed import contrast, density, font_stack, fonts_url, is_dark, type_scale  # noqa: E402

REF = HERE.parent / "references"
OUT = REF / "directions"


def example_brief(name, d):
    """A deterministic brief from the FIRST palette / font pair / scale / density / background."""
    pname, bg, text, accent, sec = d["palettes"][0]
    ex = palette_gen.derive_extras(bg, text, accent)
    display, body = d["fonts"][0]
    return {
        "direction": name, "seed": None,
        "palette": {"name": pname, "bg": bg, "surface": ex["surface"], "text": text, "muted": ex["muted"],
                    "accent": accent, "on_accent": ex["on_accent"], "secondary": sec, "line": ex["line"]},
        "fonts": {"display": display, "body": body, "display_stack": font_stack(display),
                  "body_stack": font_stack(body), "google_fonts_url": fonts_url(display, body)},
        "tokens": d["tokens"],
        "type_scale": type_scale(d["scales"][0]),
        "density": density(d["densities"][0]),
        "background": {"key": d["backgrounds"][0], **BACKGROUNDS[d["backgrounds"][0]]},
    }


def gen_profile_line(g):
    parts = [f"themes {'/'.join(g.get('themes', []))}", f"harmonies {', '.join(g.get('harmonies', []))}"]
    if g.get("families"):
        parts.append(f"accent hues {', '.join(g['families'])}")
    if g.get("bg_families"):
        parts.append(f"ground hues {', '.join(g['bg_families'])}")
    return "; ".join(parts)


def build_one(name, d):
    L = [f"# {name}", "", f"> {d['vibe']}", ""]
    L += ["**Best for:** " + ", ".join(d["types"]), ""]
    L += ["## Palettes (contrast verified)", "",
          "| Name | bg | text | accent | secondary | text/bg | accent/bg |",
          "|---|---|---|---|---|---|---|"]
    for n, bg, tx, ac, se in d["palettes"]:
        L.append(f"| {n} | `{bg}` | `{tx}` | `{ac}` | `{se}` | {contrast(tx, bg):.1f}:1 | {contrast(ac, bg):.1f}:1 |")
    L += ["", "Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.",
          "Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.", "",
          f"Generated palettes (OKLCH): {gen_profile_line(d['palette_gen'])}.", ""]
    L += ["## Fonts (Google Fonts, with fallback)", ""]
    for disp, body in d["fonts"]:
        L.append(f"- display **{disp}** ({FONT_META[disp]}) + body **{body}** ({FONT_META[body]})")
    L += ["", "## Shape tokens", "", "| Token | Value |", "|---|---|"]
    for k, v in d["tokens"].items():
        L.append(f"| `{k}` | `{v}` |")
    L += ["", "## Rules (follow literally)", ""] + [f"- {r}" for r in d["rules"]]
    L += ["", "## Signature ideas (pick one, use it 3+ times)", ""] + [f"- {s}" for s in d["signatures"]]
    L += ["", "## Components", ""] + [f"- **{k}**: {v}" for k, v in d["components"].items()]
    L += ["", f"**Voice:** {d['voice']}", "", f"**Imagery:** {d['imagery']}", ""]
    L += ["## Skeletons that fit (wireframes in ../skeletons.md)", ""]
    for k in d["layouts"]:
        L.append(f"- **{k}**: {SKELETONS[k]['description']}")
    L += ["", "## Backgrounds that fit (CSS in ../backgrounds.md)", ""]
    for k in d["backgrounds"]:
        L.append(f"- **{k}**: {BACKGROUNDS[k]['description']}")
    L += ["", "**Type scales:** " + ", ".join(f"{s} ({TYPE_SCALES[s]})" for s in d["scales"]),
          "", "**Densities:** " + ", ".join(d["densities"]), ""]
    L += ["## Motion", "", d["motion"], ""]
    pal = d["palettes"][0]
    L += ["## CSS starter", "",
          f"First palette ({pal[0]}), first font pair, first scale, density and background. "
          "Your brief's `design-contract/tokens.css` replaces this.", "",
          "```css", tokens.css_tokens(example_brief(name, d)).rstrip("\n"), "```", ""]
    return "\n".join(L)


def build_index():
    L = ["# Directions index", "",
         "| Direction | Theme(s) | Best for | Vibe |", "|---|---|---|---|"]
    for n, d in DIRECTIONS.items():
        themes = sorted({"dark" if is_dark(p[1]) else "light" for p in d["palettes"]} |
                        set(d["palette_gen"].get("themes", [])))
        L.append(f"| [{n}]({n}.md) | {'/'.join(themes)} | {', '.join(d['types'])} | {d['vibe']} |")
    L.append("")
    return "\n".join(L)


def build_skeletons():
    L = ["# Page skeletons", "",
         "Generated from `scripts/catalog.py`. The brief picks one; build THIS structure, not a centered hero",
         "plus three equal cards. `centered-axis` is the only symmetric skeleton and only some directions use it.", ""]
    for k, s in SKELETONS.items():
        users = [n for n, d in DIRECTIONS.items() if k in d["layouts"]]
        L += [f"## {k}", "", s["description"] + ".", "",
              f"- **Product types:** {', '.join(s['types'])}",
              f"- **Directions:** {', '.join(users) or '(fallback only)'}",
              f"- **Hero:** {s['hero']}", "",
              "```text", s["wireframe"].strip("\n"), "```", "",
              "```css", s["css"], "```", ""]
    return "\n".join(L)


def build_backgrounds():
    L = ["# Background systems (CSS only)", "",
         "Generated from `scripts/catalog.py`. No image files; every value comes from the palette tokens.",
         "Cost `medium` means: do not animate it and do not stack it with another textured layer.", ""]
    for k, b in BACKGROUNDS.items():
        users = [n for n, d in DIRECTIONS.items() if k in d["backgrounds"]]
        L += [f"## {k} - {b['name']}", "", b["description"], "",
              f"- **Cost:** {b['cost']}", f"- **Directions:** {', '.join(users)}", "",
              "```css", b["css"], "```", ""]
    return "\n".join(L)


def build_fonts():
    L = ["# Fonts and type scales", "",
         "Generated from `scripts/data.py` and `scripts/catalog.py`.", "",
         "## Banned as the primary family", "",
         ", ".join(f"`{f}`" for f in BANNED_FONTS) + ".",
         "They are the default AI look. Allowed only when the user or an existing brand asks for them.", "",
         "Overused (lint warns): " + ", ".join(f"`{f}`" for f in OVERUSED_FONTS) + ".", "",
         "## Fallback stacks", "", "| Category | Stack |", "|---|---|"]
    for k, v in FALLBACKS.items():
        L.append(f"| {k} | `{v}` |")
    L += ["", "## Pairs by direction", "", "| Direction | Display | Body | Import |", "|---|---|---|---|"]
    for n, d in DIRECTIONS.items():
        for disp, body in d["fonts"]:
            L.append(f"| {n} | {disp} | {body} | `{fonts_url(disp, body)}` |")
    L += ["", "## Type scales", "",
          "Fluid steps from 375px to 1440px; mobile uses a gentler ratio (1 + (r - 1) * 0.55).", "",
          "| Name | Ratio | h1 step | h1 max |", "|---|---|---|---|"]
    for k, r in TYPE_SCALES.items():
        sc = type_scale(k)
        h1 = sc["roles"]["h1"]
        L.append(f"| {k} | {r} | {h1} | {1.125 * r ** h1:.2f}rem |")
    L += ["", "## Densities", "", "| Name | Unit | Section gap | Measure | Leading |", "|---|---|---|---|---|"]
    for k, v in DENSITIES.items():
        L.append(f"| {k} | {v['unit']}rem | `{v['section']}` | {v['measure']} | {v['leading']} |")
    L.append("")
    return "\n".join(L)


def generated_files():
    files = {OUT / f"{n}.md": build_one(n, d) for n, d in DIRECTIONS.items()}
    files[OUT / "INDEX.md"] = build_index()
    files[REF / "skeletons.md"] = build_skeletons()
    files[REF / "backgrounds.md"] = build_backgrounds()
    files[REF / "fonts.md"] = build_fonts()
    return files


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    known = {f"{n}.md" for n in DIRECTIONS} | {"INDEX.md"}
    for stale in OUT.glob("*.md"):
        if stale.name not in known:
            stale.unlink()
    files = generated_files()
    for path, text in files.items():
        with open(path, "w", encoding="utf-8", newline="\n") as fh:  # LF on every OS, py3.8 safe
            fh.write(text)
    print(f"wrote {len(files)} files under {REF}")


if __name__ == "__main__":
    main()
