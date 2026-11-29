#!/usr/bin/env python3
"""design-variety seed: picks a random, concrete, *coherent* design brief.

Left alone, an LLM converges on the same look every time. Randomness chosen
BEFORE designing breaks that habit. The pick is coherent: palette, fonts,
skeleton, background, type scale, density and signature all belong to the
chosen direction, and every palette passes a WCAG contrast check.

Usage:
  python3 seed.py                              random brief
  python3 seed.py --type dashboard             only directions/skeletons for this product type
  python3 seed.py --project "Karga Coffee"     same project -> same brief (seed from the name)
  python3 seed.py --context "law firm, serious" sector / audience / mood steer the pick (EN + TR)
  python3 seed.py --remember                   avoid recent directions, hue families, fonts,
                                               skeletons and backgrounds across projects
  python3 seed.py --out design-contract        also write the binding design contract
                                               (tokens.css, tailwind preset + v4 theme, brief)
  python3 seed.py --dark | --light             force theme
  python3 seed.py --direction brutalist        force direction (user asked for a style)
  python3 seed.py --palette generated          curated | generated | auto (default)
  python3 seed.py --skeleton bento --background dot-grid
  python3 seed.py --seed 42                    reproducible
  python3 seed.py --json | --list
  python3 seed.py --forget                     clear the cross-project memory

Memory lives in ~/.design-variety/history.json (override with DESIGN_VARIETY_HOME).
A missing or corrupt memory file is ignored silently.
"""
import argparse
import datetime
import hashlib
import json
import os
import random
import sys
import unicodedata
from pathlib import Path
from urllib.parse import quote_plus

sys.path.insert(0, str(Path(__file__).resolve().parent))
import palette_gen  # noqa: E402
from catalog import (BACKGROUNDS, BANNED_FONTS, CONTEXTS, DENSITIES, FALLBACKS, FONT_META,  # noqa: E402
                     FONT_WEIGHTS, MOODS, SINGLE_WEIGHT, SKELETONS, TYPE_SCALES)
from data import DIRECTIONS, LAYOUTS, TYPES  # noqa: E402,F401

HISTORY_LEN = 12          # entries kept on disk
AVOID = {                 # how many recent projects each axis looks back
    "direction": 5, "hue_family": 3, "fonts": 6, "skeleton": 4, "background": 4, "palette": 8,
}
CURATED_SHARE = 0.4       # in --palette auto, chance of a hand-made palette

FORBIDDEN = [
    "Purple-to-blue (indigo/violet -> blue) gradient anywhere",
    "Inter/Roboto/Arial/Helvetica/Open Sans/Poppins/system-ui as the primary font",
    "Centered hero (H1 + subtitle + two buttons) followed by three equal cards",
    "Three identical feature cards in a row (icon + title + text); grid-cols-3 of equal items",
    "Uniform rounded-2xl cards with shadow-lg on a gray-50 page",
    "Tailwind default palette classes (bg-indigo-500, text-gray-600...) instead of contract tokens",
    "Any color, font, radius or shadow that is not in the contract",
    "Emoji used as icons",
    "Glassmorphism on everything",
    "'Trusted by' strip with fake logos",
]


# ---------- color math (kept here for v1 API compatibility) ----------
def _lin(c):
    c /= 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex_color):
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def is_dark(bg):
    return luminance(bg) < 0.18


def on_accent(accent, bg, text):
    """Best text color for a button filled with the accent."""
    return bg if contrast(accent, bg) >= contrast(accent, text) else text


# ---------- fonts ----------
def fonts_url(*families):
    parts = []
    for f in dict.fromkeys(families):
        q = quote_plus(f)
        if f in SINGLE_WEIGHT:
            parts.append(f"family={q}")
        else:
            parts.append(f"family={q}:wght@{FONT_WEIGHTS.get(f, '400;700')}")
    return "https://fonts.googleapis.com/css2?" + "&".join(parts) + "&display=swap"


def font_stack(font):
    return f'"{font}", ' + FALLBACKS[FONT_META.get(font, "sans")]


# ---------- context ----------
def fold(text):
    """Lowercase, strip diacritics (Turkish included) for keyword matching."""
    text = (text or "").replace("I", "i").replace("İ", "i").replace("ı", "i")
    text = unicodedata.normalize("NFKD", text.casefold())
    return "".join(ch for ch in text if not unicodedata.combining(ch))


def _matches(words, joined, kw):
    kw = fold(kw)
    if " " in kw:
        return kw in joined
    if len(kw) <= 3:
        return kw in words
    return any(w.startswith(kw) for w in words)


def match_context(text):
    """Return (matched context names, matched mood names) for free text."""
    joined = " " + " ".join("".join(ch if ch.isalnum() else " " for ch in fold(text)).split()) + " "
    words = joined.split()
    ctx = [k for k, v in CONTEXTS.items() if any(_matches(words, joined, kw) for kw in v["keywords"])]
    moods = [k for k, v in MOODS.items() if any(_matches(words, joined, kw) for kw in v["keywords"])]
    return ctx, moods


def project_seed(project):
    key = " ".join(fold(project).split())
    return int(hashlib.sha256(key.encode("utf-8")).hexdigest()[:12], 16)


def project_key(project):
    return " ".join(fold(project).split()) if project else None


# ---------- scales and spacing ----------
def _fluid(min_rem, max_rem, vmin=375, vmax=1440):
    lo, hi = min(min_rem, max_rem), max(min_rem, max_rem)
    slope = (max_rem - min_rem) * 16 / (vmax - vmin)          # px per px
    vw = slope * 100
    intercept = min_rem - (slope * vmin) / 16
    sign = "+" if vw >= 0 else "-"
    return f"clamp({lo:.3f}rem, {intercept:.3f}rem {sign} {abs(vw):.3f}vw, {hi:.3f}rem)"


def type_scale(name):
    ratio = TYPE_SCALES[name]
    rmin = 1 + (ratio - 1) * 0.55
    steps = {}
    for n in range(-2, 7):
        steps[str(n)] = _fluid(1.0 * rmin ** n, 1.125 * ratio ** n)
    h1 = next((n for n in range(3, 7) if 1.125 * ratio ** n >= 4.5), 6)
    roles = {"h1": h1, "h2": max(2, h1 - 2), "h3": max(1, h1 - 3), "body": 0, "small": -1}
    return {"name": name, "ratio": ratio, "steps": steps, "roles": roles}


def density(key):
    d = DENSITIES[key]
    u = d["unit"]
    sizes = [0.25, 0.5, 1, 1.5, 2.5, 4]
    tokens = {f"space-{i + 1}": f"{s * u:g}rem" for i, s in enumerate(sizes)}
    tokens.update({"section": d["section"], "measure": d["measure"], "leading": d["leading"]})
    out = {"key": key, "description": d["description"], "tokens": tokens}
    if d.get("note"):
        out["note"] = d["note"]
    return out


# ---------- memory ----------
def history_path():
    base = os.environ.get("DESIGN_VARIETY_HOME") or os.path.join(os.path.expanduser("~"), ".design-variety")
    return Path(base) / "history.json"


def _read_history_file():
    """Raw entries (newest last). Old v1 format (list of names) is migrated. Never raises."""
    try:
        raw = json.loads(history_path().read_text(encoding="utf-8"))
    except (OSError, ValueError, UnicodeDecodeError):
        return []
    if isinstance(raw, list):  # v1: ["brutalist", "swiss", ...]
        return [{"picks": {"direction": x}} for x in raw if isinstance(x, str)]
    if isinstance(raw, dict) and isinstance(raw.get("entries"), list):
        return [e for e in raw["entries"] if isinstance(e, dict) and isinstance(e.get("picks"), dict)]
    return []


def load_history():
    """Recent picks (list of dicts, newest last) used to avoid repeats."""
    return [e["picks"] for e in _read_history_file()][-HISTORY_LEN:]


def find_project(project):
    key = project_key(project)
    if not key:
        return None
    for e in reversed(_read_history_file()):
        if e.get("project") == key:
            return e
    return None


def picks_of(brief):
    return {
        "direction": brief["direction"],
        "hue_family": brief["palette"].get("hue_family"),
        "theme": brief["theme"],
        "palette": brief["palette"]["name"],
        "fonts": [brief["fonts"]["display"], brief["fonts"]["body"]],
        "skeleton": brief["skeleton"]["key"],
        "background": brief["background"]["key"],
    }


def save_history(brief, project=None, memory_used=None):
    """Append (or update for the same project) an entry. Silent on any I/O error."""
    if isinstance(brief, str):  # v1 API: save_history("brutalist")
        entry = {"picks": {"direction": brief}}
    else:
        entry = {"picks": picks_of(brief), "date": datetime.date.today().isoformat()}
    key = project_key(project)
    if key:
        entry["project"] = key
        entry["memory"] = list(memory_used or [])[-HISTORY_LEN:]
    entries = [e for e in _read_history_file() if not (key and e.get("project") == key)]
    entries.append(entry)
    try:
        p = history_path()
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_suffix(".tmp")
        tmp.write_text(json.dumps({"version": 2, "entries": entries[-HISTORY_LEN:]}, indent=1), encoding="utf-8")
        os.replace(str(tmp), str(p))
    except OSError:
        pass


def forget_history():
    try:
        history_path().unlink()
    except OSError:
        pass


def _recent(memory, axis, n):
    vals = []
    for m in (memory or [])[-n:]:
        if isinstance(m, str):
            m = {"direction": m}
        v = m.get(axis)
        if isinstance(v, list):
            vals.extend(v)
        elif v:
            vals.append(v)
    return set(vals)


def _prefer_fresh(items, stale):
    fresh = [x for x in items if x not in stale]
    return fresh or list(items)


# ---------- the brief ----------
def build_brief(seed=None, direction=None, ptype=None, theme=None, avoid=(), memory=None,
                context=None, project=None, palette_mode="auto", skeleton=None, background=None):
    if seed is None and project:
        seed = project_seed(project)
    rng = random.Random(seed)
    if ptype and ptype not in TYPES:
        raise ValueError(f"Unknown type '{ptype}'. Choose from: {', '.join(TYPES)}")
    if palette_mode not in ("auto", "curated", "generated"):
        raise ValueError("palette must be auto, curated or generated")
    if skeleton and skeleton not in SKELETONS:
        raise ValueError(f"Unknown skeleton '{skeleton}'. Choose from: {', '.join(SKELETONS)}")
    if background and background not in BACKGROUNDS:
        raise ValueError(f"Unknown background '{background}'. Choose from: {', '.join(BACKGROUNDS)}")
    memory = list(memory or [])

    # ----- context -> weights -----
    ctx, moods = match_context(" ".join(x for x in (project, context) if x))
    profiles = [CONTEXTS[c] for c in ctx] + [MOODS[m] for m in moods]
    weights = {d: 1.0 for d in DIRECTIONS}
    for prof in profiles:
        for d in prof["prefer"]:
            weights[d] *= 3.0
    for prof in profiles:
        for d in prof["avoid"]:
            weights[d] = 0.0
    theme_pref = next((p["theme"] for p in profiles if p.get("theme")), None)
    density_pref = next((p["density"] for p in profiles if p.get("density")), None)

    def curated_for(d, th):
        pals = DIRECTIONS[d]["palettes"]
        if th == "dark":
            return [p for p in pals if is_dark(p[1])]
        if th == "light":
            return [p for p in pals if not is_dark(p[1])]
        return list(pals)

    def themes_for(d):
        gen = DIRECTIONS[d].get("palette_gen", {}).get("themes", [])
        cur = {"dark" if is_dark(p[1]) else "light" for p in DIRECTIONS[d]["palettes"]}
        if palette_mode == "curated":
            return cur
        if palette_mode == "generated":
            return set(gen)
        return cur | set(gen)

    def eligible(d):
        spec = DIRECTIONS[d]
        if ptype and ptype not in spec["types"]:
            return False
        return (theme in themes_for(d)) if theme else bool(themes_for(d))

    # ----- direction -----
    if direction:
        if direction not in DIRECTIONS:
            raise ValueError(f"Unknown direction '{direction}'. Use --list.")
        if theme and theme not in themes_for(direction):
            raise ValueError(f"Direction '{direction}' has no {theme} palette.")
        name = direction
    else:
        pool = [d for d in DIRECTIONS if eligible(d)]
        if not pool:
            raise ValueError("No direction matches those filters.")
        # context suitability outranks memory. A matched sector (kids, legal, ...) narrows the
        # pool to the directions it prefers; moods only re-weight. Then drop recent picks.
        # Several sectors (kids + education): the intersection is the most specific fit.
        prefs = [set(CONTEXTS[c]["prefer"]) for c in ctx]
        sector_ok = (set.intersection(*prefs) or set.union(*prefs)) if prefs else set()
        cands = [d for d in pool if d in sector_ok and weights[d] > 0] if sector_ok else []
        cands = cands or [d for d in pool if weights[d] > 0] or pool
        stale = set(avoid) | _recent(memory, "direction", AVOID["direction"])
        cands = _prefer_fresh(cands, stale)
        name = rng.choices(cands, weights=[weights[d] or 1.0 for d in cands], k=1)[0]
    d = DIRECTIONS[name]

    # ----- theme -----
    th = theme
    available = sorted(themes_for(name))
    if not th:
        recent_themes = [m.get("theme") for m in memory[-3:] if isinstance(m, dict)]
        if theme_pref in available and rng.random() < 0.8:
            th = theme_pref
        elif len(recent_themes) == 3 and len(set(recent_themes)) == 1 and recent_themes[0] in available \
                and len(available) > 1:
            th = [t for t in available if t != recent_themes[0]][0]   # balance light/dark
        else:
            th = rng.choice(available)

    # ----- palette -----
    stale_hues = _recent(memory, "hue_family", AVOID["hue_family"])
    stale_pals = _recent(memory, "palette", AVOID["palette"])
    curated = [p for p in curated_for(name, th)
               if p[0] not in stale_pals and palette_gen.hex_family(p[3]) not in stale_hues]
    gen_ok = th in d.get("palette_gen", {}).get("themes", [])
    use_curated = palette_mode == "curated" or (palette_mode == "auto" and curated and
                                                (not gen_ok or rng.random() < CURATED_SHARE))
    if use_curated:
        pool = curated or curated_for(name, th)
        if not pool:
            raise ValueError(f"Direction '{name}' has no curated {th} palette.")
        pname, bg, text, accent, secondary = rng.choice(pool)
        extras = palette_gen.derive_extras(bg, text, accent)
        palette = {"name": pname, "source": "curated", "harmony": "curated",
                   "hue_family": palette_gen.hex_family(accent),
                   "bg": bg, "surface": extras["surface"], "text": text, "muted": extras["muted"],
                   "accent": accent, "on_accent": extras["on_accent"], "secondary": secondary,
                   "line": extras["line"]}
    else:
        if not gen_ok:
            raise ValueError(f"Direction '{name}' cannot generate a {th} palette.")
        palette = palette_gen.generate(rng, d["palette_gen"], th, avoid_families=stale_hues)
        palette.pop("theme", None)
        palette["hue_family"] = palette_gen.hex_family(palette["accent"])
    palette["contrast_text"] = round(contrast(palette["text"], palette["bg"]), 1)
    palette["contrast_accent"] = round(contrast(palette["accent"], palette["bg"]), 1)
    palette["contrast_muted"] = round(contrast(palette["muted"], palette["bg"]), 1)
    palette["contrast_on_accent"] = round(contrast(palette["on_accent"], palette["accent"]), 1)

    # ----- fonts -----
    stale_fonts = _recent(memory, "fonts", AVOID["fonts"])
    pairs = [p for p in d["fonts"] if not (set(p) & stale_fonts)] or list(d["fonts"])
    display, body = rng.choice(pairs)

    # ----- skeleton -----
    if skeleton:
        skel_key = skeleton
    else:
        skel_pool = [k for k in d["layouts"] if not ptype or ptype in SKELETONS[k]["types"]]
        if not skel_pool:
            skel_pool = [k for k, v in SKELETONS.items()
                         if (not ptype or ptype in v["types"]) and not v.get("centered")]
        skel_key = rng.choice(_prefer_fresh(skel_pool, _recent(memory, "skeleton", AVOID["skeleton"])))
    sk = SKELETONS[skel_key]

    # ----- background -----
    bg_key = background or rng.choice(_prefer_fresh(d["backgrounds"],
                                                    _recent(memory, "background", AVOID["background"])))

    # ----- type scale -----
    scales = list(d["scales"])
    if ptype in ("dashboard", "tool"):
        scales = [s for s in scales if TYPE_SCALES[s] <= 1.34] or ["major-third"]
    scale = type_scale(rng.choice(scales))

    # ----- density -----
    dens = list(d["densities"])
    if density_pref in dens:
        dens_key = density_pref
    elif ptype in ("dashboard", "tool") and "compact" in dens:
        dens_key = "compact"
    else:
        dens_key = rng.choice(dens)

    signature = rng.choice(d["signatures"])
    t = d["tokens"]
    reasons = []
    if ctx or moods:
        reasons.append("context matched: " + ", ".join(ctx + moods))
    return {
        "version": 2,
        "seed": seed,
        "project": project,
        "context": {"text": context, "matched": ctx, "moods": moods, "notes": reasons},
        "direction": name,
        "vibe": d["vibe"],
        "product_type": ptype,
        "theme": "dark" if is_dark(palette["bg"]) else "light",
        "palette": palette,
        "fonts": {"display": display, "body": body,
                  "display_stack": font_stack(display), "body_stack": font_stack(body),
                  "google_fonts_url": fonts_url(display, body)},
        "type_scale": scale,
        "tokens": t,
        "shape": {"radius": t["radius"], "border": t["border"], "shadow": t["shadow"]},
        "density": density(dens_key),
        "layout": {"key": skel_key, "description": sk["description"]},
        "skeleton": {"key": skel_key, "description": sk["description"], "hero": sk["hero"],
                     "wireframe": sk["wireframe"].strip("\n"), "css": sk["css"],
                     "centered": bool(sk.get("centered"))},
        "background": {"key": bg_key, **BACKGROUNDS[bg_key]},
        "components": d["components"],
        "voice": d["voice"],
        "imagery": d["imagery"],
        "signature": signature,
        "motion": d["motion"],
        "rules": d["rules"],
        "forbidden": FORBIDDEN,
        "banned_fonts": BANNED_FONTS,
        "reference": f"references/directions/{name}.md",
    }


def render(b):
    p, t, f = b["palette"], b["tokens"], b["fonts"]
    sc, dn, sk, bg = b["type_scale"], b["density"], b["skeleton"], b["background"]
    head = f"Theme     : {b['theme']}" + (f"   (for a {b['product_type']})" if b["product_type"] else "")
    out = [
        "=== DESIGN BRIEF (binding contract; do not drift to defaults) ===",
        f"Direction : {b['direction']} - {b['vibe']}",
        head,
    ]
    if b.get("project") or b["context"]["notes"]:
        out.append(f"Context   : {b.get('project') or '-'}; " + ("; ".join(b["context"]["notes"]) or "no keywords matched"))
    out += [
        f"Palette   : {p['name']} ({p['source'] if p['source'] == 'curated' else p['harmony']}, "
        f"accent hue {p['hue_family']})",
        f"            bg {p['bg']}  surface {p['surface']}  text {p['text']}  muted {p['muted']}",
        f"            accent {p['accent']}  on-accent {p['on_accent']}  secondary {p['secondary']}  line {p['line']}",
        f"Contrast  : text {p['contrast_text']}:1, muted {p['contrast_muted']}:1, accent {p['contrast_accent']}:1, "
        f"on-accent {p['contrast_on_accent']}:1 (verified)",
        f"Fonts     : display = {f['display']} | body = {f['body']}",
        f"Fonts URL : {f['google_fonts_url']}",
        f"Type scale: {sc['name']} ({sc['ratio']}), h1 = --step-{sc['roles']['h1']}, h2 = --step-{sc['roles']['h2']}",
        f"Shape     : radius {t['radius']} | border {t['border']} | shadow {t['shadow']}",
        f"Headings  : case {t['h_case']}, weight {t['h_weight']}, tracking {t['h_tracking']}, leading {t['h_leading']}",
        f"Density   : {dn['key']} - {dn['description']}",
        f"Background: {bg['key']} - {bg['description']}",
        f"Skeleton  : {sk['key']} - {sk['description']}",
        f"Hero      : {sk['hero']}",
        "Wireframe :",
        *["   " + line for line in sk["wireframe"].splitlines()],
        f"Signature : {b['signature']}  (use it in 3+ places)",
        f"Motion    : {b['motion']}",
        f"Voice     : {b['voice']}",
        f"Imagery   : {b['imagery']}",
        "Components:",
        *[f"  - {k}: {v}" for k, v in b["components"].items()],
        "Direction rules:",
        *[f"  - {r}" for r in b["rules"]],
        "Forbidden:",
        *[f"  x {x}" for x in b["forbidden"]],
        f"Next: read {b['reference']}, wire the contract tokens first, build, then run lint_design.py.",
        "Bend the brief only if the product genuinely needs it; say what you changed and why.",
    ]
    return "\n".join(out)


def build_parser():
    ap = argparse.ArgumentParser(description="Random, coherent, binding design brief.")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--direction")
    ap.add_argument("--type", dest="ptype", help="/".join(TYPES))
    ap.add_argument("--project", help="project name; also the seed when --seed is not given")
    ap.add_argument("--context", help="sector / audience / mood, free text (EN or TR)")
    ap.add_argument("--palette", dest="palette_mode", default="auto", choices=["auto", "curated", "generated"])
    ap.add_argument("--skeleton", help="force a page skeleton (see references/skeletons.md)")
    ap.add_argument("--background", help="force a background system (see references/backgrounds.md)")
    ap.add_argument("--remember", action="store_true", help="avoid recent picks on every axis")
    ap.add_argument("--forget", action="store_true", help="clear the memory file and exit")
    ap.add_argument("--out", help="write the design contract into this folder")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--list", action="store_true")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--dark", action="store_true")
    g.add_argument("--light", action="store_true")
    return ap


def brief_kwargs(a, memory=()):
    """build_brief() keyword arguments from parsed CLI args."""
    return dict(seed=a.seed, direction=a.direction, ptype=a.ptype,
                theme="dark" if a.dark else "light" if a.light else None, memory=list(memory),
                context=a.context, project=a.project, palette_mode=a.palette_mode,
                skeleton=a.skeleton, background=a.background)


def main(argv=None):
    a = build_parser().parse_args(argv)

    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

    if a.forget:
        forget_history()
        print("memory cleared")
        return 0
    if a.list:
        for k, v in DIRECTIONS.items():
            print(f"{k:18} {', '.join(v['types']):50} {v['vibe']}")
        return 0

    memory = []
    if a.remember:
        prev = find_project(a.project)
        memory = prev.get("memory", []) if prev else load_history()
    try:
        brief = build_brief(**brief_kwargs(a, memory))
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if a.remember:
        save_history(brief, a.project, memory)
    if a.out:
        import tokens
        written = tokens.write_contract(brief, a.out, render(brief))
        print("contract: " + ", ".join(str(w) for w in written), file=sys.stderr)
    print(json.dumps(brief, indent=2, ensure_ascii=False) if a.json else render(brief))
    return 0


if __name__ == "__main__":
    sys.exit(main())
