#!/usr/bin/env python3
"""Turn a brief into a binding design contract.

Files written by `seed.py --out DIR` (or `python3 tokens.py brief.json DIR`):

  design-brief.md          the brief, for humans and the model
  design-brief.json        the brief, read by lint_design.py
  tokens.css               CSS custom properties + base styles + background system
  tailwind.preset.cjs      Tailwind v3 preset that REPLACES colors, fonts, radii, shadows
                           and font sizes, so bg-indigo-500 / rounded-2xl / shadow-lg
                           simply do not exist in the project
  tailwind.theme.css       Tailwind v4 @theme block with the same resets

Everything else in the project must reference these tokens.
"""
import json
import sys
from pathlib import Path

COLOR_KEYS = ["bg", "surface", "text", "muted", "accent", "on_accent", "secondary", "line"]


def _css_name(k):
    return k.replace("_", "-")


def contract_meta(b):
    p = b["palette"]
    return {
        "direction": b["direction"],
        "colors": {_css_name(k): p[k] for k in COLOR_KEYS},
        "fonts": [b["fonts"]["display"], b["fonts"]["body"]],
        "radius": b["tokens"]["radius"],
        "shadow": b["tokens"]["shadow"],
        "skeleton": b["skeleton"]["key"],
        "centered_ok": b["skeleton"]["centered"],
        "banned_fonts": b.get("banned_fonts", []),
    }


def css_tokens(b):
    p, f, t = b["palette"], b["fonts"], b["tokens"]
    sc, dn = b["type_scale"], b["density"]
    roles = sc["roles"]
    lines = [
        f"/* design-variety contract: {b['direction']} / {p['name']} / seed {b.get('seed')}",
        "   Binding: no colors, fonts, radii or shadows outside these tokens. */",
        f'@import url("{f["google_fonts_url"]}");',
        "",
        ":root {",
    ]
    for k in COLOR_KEYS:
        lines.append(f"  --{_css_name(k)}: {p[k]};")
    lines += [
        f"  --font-display: {f['display_stack']};",
        f"  --font-body: {f['body_stack']};",
    ]
    for n, v in sc["steps"].items():
        lines.append(f"  --step-{n}: {v};")
    for k, v in dn["tokens"].items():
        lines.append(f"  --{k}: {v};")
    lines += [
        f"  --radius: {t['radius']};",
        f"  --border: {t['border']};",
        f"  --shadow: {t['shadow']};",
        f"  --h-case: {t['h_case']};",
        f"  --h-weight: {t['h_weight']};",
        f"  --h-tracking: {t['h_tracking']};",
        f"  --h-leading: {t['h_leading']};",
        "}",
        "",
        "*, *::before, *::after { box-sizing: border-box; }",
        "html { background: var(--bg); color: var(--text); }",
        "body { margin: 0; min-height: 100vh; font-family: var(--font-body); font-size: var(--step-0); line-height: var(--leading); }",
        "h1, h2, h3, h4 { font-family: var(--font-display); font-weight: var(--h-weight); text-transform: var(--h-case);",
        "  letter-spacing: var(--h-tracking); line-height: var(--h-leading); margin: 0 0 .4em; }",
        f"h1 {{ font-size: var(--step-{roles['h1']}); }}",
        f"h2 {{ font-size: var(--step-{roles['h2']}); }}",
        f"h3 {{ font-size: var(--step-{roles['h3']}); }}",
        "small, .small { font-size: var(--step--1); }",
        "p { max-width: var(--measure); }",
        "a { color: inherit; text-decoration-color: var(--accent); text-underline-offset: .2em; }",
        "::selection { background: var(--accent); color: var(--on-accent); }",
        ":focus-visible { outline: 3px solid var(--accent); outline-offset: 3px; }",
        "@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation: none !important; transition: none !important; scroll-behavior: auto !important; } }",
        "",
        f"/* background system: {b['background']['key']} ({b['background']['description']}) */",
        b["background"]["css"],
        "",
    ]
    return "\n".join(lines)


def tailwind_preset(b):
    p, f, sc, dn = b["palette"], b["fonts"], b["type_scale"], b["density"]
    colors = ",\n".join(f"      '{_css_name(k)}': 'var(--{_css_name(k)})'" for k in COLOR_KEYS)
    sizes = ",\n".join(f"      'step-{n}': 'var(--step-{n})'" for n in sc["steps"])
    spacing = ",\n".join(f"        '{k}': 'var(--{k})'" for k in dn["tokens"] if k.startswith("space-") or k == "section")
    return f"""/* design-variety contract: {b['direction']} / {p['name']}.
   Tailwind v3 preset. Use in tailwind.config.js:  presets: [require('./design-contract/tailwind.preset.cjs')]
   It REPLACES (not extends) colors, fonts, radii, shadows and font sizes, so default classes such as
   bg-indigo-500, text-gray-600, rounded-2xl, shadow-lg and text-xl no longer exist.
   Load tokens.css once in your global stylesheet. */
module.exports = {{
  theme: {{
    colors: {{
      transparent: 'transparent',
      current: 'currentColor',
{colors}
    }},
    fontFamily: {{
      display: ['var(--font-display)'],
      body: ['var(--font-body)'],
      sans: ['var(--font-body)']
    }},
    borderRadius: {{ none: '0', DEFAULT: 'var(--radius)', ui: 'var(--radius)', full: '9999px' }},
    boxShadow: {{ none: 'none', DEFAULT: 'var(--shadow)', ui: 'var(--shadow)' }},
    fontSize: {{
{sizes}
    }},
    extend: {{
      spacing: {{
{spacing}
      }},
      maxWidth: {{ measure: 'var(--measure)' }}
    }}
  }}
}};
"""


def tailwind_v4(b):
    p, f, t, sc = b["palette"], b["fonts"], b["tokens"], b["type_scale"]
    lines = [
        f"/* design-variety contract: {b['direction']} / {p['name']}. Tailwind v4:",
        '   @import "tailwindcss"; @import "./design-contract/tailwind.theme.css";',
        "   The resets remove the default palette, fonts, radii and shadows. */",
        "@theme {",
        "  --color-*: initial;",
    ]
    for k in COLOR_KEYS:
        lines.append(f"  --color-{_css_name(k)}: {p[k]};")
    lines += [
        "  --font-*: initial;",
        f"  --font-display: {f['display_stack']};",
        f"  --font-body: {f['body_stack']};",
        f"  --font-sans: {f['body_stack']};",
        "  --radius-*: initial;",
        f"  --radius-ui: {t['radius']};",
        "  --shadow-*: initial;",
        f"  --shadow-ui: {t['shadow']};",
        "  --text-*: initial;",
    ]
    for n, v in sc["steps"].items():
        lines.append(f"  --text-step-{n}: {v};")
    lines += ["}", ""]
    return "\n".join(lines)


def brief_markdown(b, rendered):
    return "\n".join([
        f"# Design contract - {b['direction']}",
        "",
        "Generated by design-variety. This is binding: build with these tokens only.",
        "",
        "```text",
        rendered,
        "```",
        "",
        "## Skeleton CSS starting point",
        "",
        "```css",
        b["skeleton"]["css"],
        "```",
        "",
        "## Files",
        "",
        "- `tokens.css`: link it first (plain CSS, React, Vue, Svelte...).",
        "- `tailwind.preset.cjs`: Tailwind v3 preset (replaces the default theme).",
        "- `tailwind.theme.css`: Tailwind v4 `@theme` with resets.",
        "- `design-brief.json`: read by `lint_design.py`.",
        "",
    ])


def write_contract(b, out_dir, rendered=None):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    if rendered is None:
        import seed
        rendered = seed.render(b)
    data = dict(b)
    data["contract"] = contract_meta(b)
    files = {
        "design-brief.md": brief_markdown(b, rendered),
        "design-brief.json": json.dumps(data, indent=2, ensure_ascii=False),
        "tokens.css": css_tokens(b),
        "tailwind.preset.cjs": tailwind_preset(b),
        "tailwind.theme.css": tailwind_v4(b),
    }
    written = []
    for name, text in files.items():
        (out / name).write_text(text, encoding="utf-8")
        written.append(out / name)
    return written


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("usage: tokens.py design-brief.json OUT_DIR", file=sys.stderr)
        sys.exit(2)
    brief = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    for w in write_contract(brief, sys.argv[2]):
        print(w)
