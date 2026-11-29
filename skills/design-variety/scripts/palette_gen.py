#!/usr/bin/env python3
"""Procedural palettes in OKLCH with harmony rules and a hard contrast guarantee.

Why: 49 hand-made palettes run out (and repeat) after a few projects. This
generator makes unlimited palettes that still obey the same rules:

- body text vs background >= 7:1 (WCAG AAA)
- accent vs background >= 3:1 (large text, borders, fills)
- muted text vs background >= 4.5:1
- text on an accent-filled button >= 4.5:1

Hue choice is weighted on purpose: blue/indigo/violet is the gravity well of
AI-made UIs, so those families get a low weight and memory can exclude them.

Standard library only. Python 3.8+.
"""
import math
import random

# ---------- color math (sRGB <-> OKLab <-> OKLCH) ----------


def _srgb_to_lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _lin_to_srgb(c):
    return 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1 / 2.4)) - 0.055


def hex_to_rgb(h):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def rgb_to_hex(rgb):
    return "#" + "".join(f"{max(0, min(255, round(c * 255))):02X}" for c in rgb)


def oklch_to_rgb(L, C, H):
    """Returns linear-unclamped sRGB (0..1 when in gamut)."""
    a = C * math.cos(math.radians(H))
    b = C * math.sin(math.radians(H))
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    r = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    bb = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    return tuple(_lin_to_srgb(c) if c >= 0 else -_lin_to_srgb(-c) for c in (r, g, bb))


def rgb_to_oklch(rgb):
    r, g, b = (_srgb_to_lin(c) for c in rgb)
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_, m_, s_ = (math.copysign(abs(v) ** (1 / 3), v) for v in (l, m, s))
    L = 0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_
    A = 1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_
    B = 0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_
    C = math.hypot(A, B)
    H = math.degrees(math.atan2(B, A)) % 360
    return L, C, H


def _in_gamut(rgb, eps=1e-4):
    return all(-eps <= c <= 1 + eps for c in rgb)


def oklch_hex(L, C, H):
    """OKLCH -> hex, reducing chroma until the color fits in sRGB."""
    L = max(0.0, min(1.0, L))
    lo, hi = 0.0, max(0.0, C)
    if _in_gamut(oklch_to_rgb(L, hi, H)):
        return rgb_to_hex(oklch_to_rgb(L, hi, H))
    for _ in range(24):
        mid = (lo + hi) / 2
        if _in_gamut(oklch_to_rgb(L, mid, H)):
            lo = mid
        else:
            hi = mid
    return rgb_to_hex(oklch_to_rgb(L, lo, H))


def luminance(hex_color):
    return 0.2126 * _srgb_to_lin(hex_to_rgb(hex_color)[0]) + \
        0.7152 * _srgb_to_lin(hex_to_rgb(hex_color)[1]) + \
        0.0722 * _srgb_to_lin(hex_to_rgb(hex_color)[2])


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


# ---------- hue families ----------
# OKLCH hue ranges (degrees). Weights are the *prior*: blue/indigo/violet is
# what AI UIs drift to, so it is deliberately rare.
HUE_FAMILIES = {
    "red":    ((15, 35), 1.0),
    "orange": ((35, 70), 1.0),
    "yellow": ((70, 105), 0.9),
    "olive":  ((105, 125), 0.8),
    "green":  ((125, 165), 1.0),
    "teal":   ((165, 215), 0.9),
    "blue":   ((215, 265), 0.35),
    "violet": ((265, 325), 0.25),
    "pink":   ((325, 360), 0.9),
    "crimson": ((0, 15), 0.9),
}
AI_GRAVITY = ("blue", "violet")


def family_of(hue):
    hue %= 360
    for name, ((a, b), _) in HUE_FAMILIES.items():
        if a <= hue < b:
            return name
    return "crimson"


def hex_family(hex_color):
    """Hue family of a hex color, or 'neutral' when it has almost no chroma."""
    L, C, H = rgb_to_oklch(hex_to_rgb(hex_color))
    if C < 0.035 or L < 0.12 or L > 0.97:
        return "neutral"
    return family_of(H)


HARMONIES = {
    # name: (secondary hue offset, accent chroma factor for secondary, description)
    "monochrome": "one hue; secondary is the same hue at low chroma",
    "analogous": "accent and secondary 25-40deg apart",
    "complementary": "secondary opposite the accent (180deg)",
    "split-complementary": "secondary at 150 or 210deg from the accent",
    "triadic": "secondary 120deg from the accent",
    "neutral-plus-one": "neutral background and secondary; one saturated accent",
    "tinted-ground": "background tinted with the accent hue; secondary analogous",
}

DEFAULT_PROFILE = {
    "themes": ["light", "dark"],
    "bg_l": {"light": (0.94, 0.985), "dark": (0.13, 0.22)},
    "bg_c": (0.006, 0.03),
    "accent_c": (0.12, 0.2),
    "harmonies": list(HARMONIES),
    "families": None,     # accent families; None = all, weighted by HUE_FAMILIES
    "bg_families": None,  # fix the ground hue (e.g. blueprint blue); None = derived from harmony
}


def _pick_family(rng, allowed=None, avoid=()):
    names = [n for n in HUE_FAMILIES if (allowed is None or n in allowed)]
    fresh = [n for n in names if n not in avoid] or names
    weights = [HUE_FAMILIES[n][1] for n in fresh]
    return rng.choices(fresh, weights=weights, k=1)[0]


def _fit_lightness(bg, L0, C, H, target, toward):
    """Move L toward 0 or 1 until contrast(color, bg) >= target. Returns hex."""
    L = L0
    step = 0.01 if toward > 0 else -0.01
    for _ in range(120):
        hx = oklch_hex(L, C, H)
        if contrast(hx, bg) >= target:
            return hx
        L += step
        if L <= 0 or L >= 1:
            break
    return "#FFFFFF" if toward > 0 else "#000000"


def generate(rng=None, profile=None, theme=None, avoid_families=(), name_hint=None):
    """Return a palette dict with verified contrast. Deterministic for a seeded rng."""
    rng = rng or random.Random()
    prof = dict(DEFAULT_PROFILE)
    prof.update(profile or {})
    themes = prof["themes"]
    if theme and theme in themes:
        th = theme
    elif theme:
        raise ValueError(f"profile has no {theme} theme")
    else:
        th = rng.choice(themes)
    harmony = rng.choice(prof["harmonies"])
    fam = _pick_family(rng, prof.get("families"), avoid_families)
    (h0, h1), _ = HUE_FAMILIES[fam]
    acc_h = rng.uniform(h0, h1) % 360

    # background
    bl0, bl1 = prof["bg_l"][th]
    bg_l = rng.uniform(bl0, bl1)
    bgc = prof["bg_c"]
    bg_c = rng.uniform(*(bgc[th] if isinstance(bgc, dict) else bgc))
    if prof.get("bg_families"):
        # the ground hue is part of the direction (blueprint blue, newsprint paper)
        (g0, g1), _ = HUE_FAMILIES[rng.choice(prof["bg_families"])]
        bg_h = rng.uniform(g0, g1) % 360
    elif harmony == "neutral-plus-one":
        bg_c = min(bg_c, 0.008)
        bg_h = acc_h
    elif harmony == "tinted-ground":
        bg_c = max(bg_c, 0.025)
        bg_h = acc_h
    else:
        # warm or cool ground, independent of the accent (paper vs. slate)
        bg_h = rng.choice([acc_h, (acc_h + 180) % 360, rng.uniform(40, 95)])
    bg = oklch_hex(bg_l, bg_c, bg_h)
    dark = th == "dark"

    # text: near-neutral, tinted with the bg hue, pushed to >= 7.5:1
    text = _fit_lightness(bg, 0.25 if not dark else 0.88, min(0.03, bg_c + 0.01), bg_h,
                          7.5, -1 if not dark else 1)
    muted = _fit_lightness(bg, bg_l + (-0.35 if not dark else 0.35), min(0.04, bg_c + 0.015), bg_h,
                           4.8, -1 if not dark else 1)

    # accent: saturated, pushed to >= 3.2:1 against bg
    acc_c = rng.uniform(*prof["accent_c"])
    acc_l = rng.uniform(0.5, 0.66) if not dark else rng.uniform(0.7, 0.85)
    accent = _fit_lightness(bg, acc_l, acc_c, acc_h, 3.2, -1 if not dark else 1)

    # secondary by harmony (decorative only, no contrast promise beyond 1.5:1)
    if harmony == "monochrome":
        sec_h, sec_c = acc_h, acc_c * 0.35
    elif harmony == "analogous":
        sec_h, sec_c = acc_h + rng.choice([-1, 1]) * rng.uniform(25, 40), acc_c * 0.8
    elif harmony == "complementary":
        sec_h, sec_c = acc_h + 180, acc_c * 0.7
    elif harmony == "split-complementary":
        sec_h, sec_c = acc_h + rng.choice([150, 210]), acc_c * 0.75
    elif harmony == "triadic":
        sec_h, sec_c = acc_h + rng.choice([120, 240]), acc_c * 0.75
    elif harmony == "neutral-plus-one":
        sec_h, sec_c = bg_h, 0.01
    else:  # tinted-ground
        sec_h, sec_c = acc_h + rng.uniform(20, 35), acc_c * 0.6
    sec_h %= 360
    # keep the secondary out of the purple-blue well unless the accent already lives there
    if family_of(sec_h) in AI_GRAVITY and fam not in AI_GRAVITY and harmony not in ("monochrome",):
        sec_h = (sec_h + 90) % 360
    sec_l = rng.uniform(0.55, 0.75) if not dark else rng.uniform(0.45, 0.65)
    secondary = _fit_lightness(bg, sec_l, sec_c, sec_h, 1.6, -1 if not dark else 1)

    surface = oklch_hex(bg_l + (-0.035 if not dark else 0.045), bg_c * 1.2, bg_h)
    line = oklch_hex(bg_l + (-0.16 if not dark else 0.18), bg_c, bg_h)

    on_acc = max([bg, text, "#000000", "#FFFFFF"], key=lambda c: contrast(c, accent))

    return {
        "name": name_hint or f"Generated {fam} {harmony}",
        "source": "generated",
        "harmony": harmony,
        "hue_family": fam,
        "bg": bg, "surface": surface, "text": text, "muted": muted,
        "accent": accent, "on_accent": on_acc, "secondary": secondary, "line": line,
        "oklch_accent": f"oklch({rgb_to_oklch(hex_to_rgb(accent))[0]:.3f} "
                        f"{rgb_to_oklch(hex_to_rgb(accent))[1]:.3f} {acc_h:.1f})",
        "theme": th,
    }


def derive_extras(bg, text, accent):
    """surface / muted / line / on_accent for a curated palette (keeps the v1 palettes useful)."""
    L, C, H = rgb_to_oklch(hex_to_rgb(bg))
    dark = luminance(bg) < 0.18
    surface = oklch_hex(L + (-0.035 if not dark else 0.045), C * 1.2, H)
    line = oklch_hex(L + (-0.16 if not dark else 0.18), C, H)
    tL, tC, tH = rgb_to_oklch(hex_to_rgb(text))
    muted = _fit_lightness(bg, (L + tL) / 2, tC, tH, 4.8, -1 if not dark else 1)
    on_acc = bg if contrast(accent, bg) >= contrast(accent, text) else text
    if contrast(on_acc, accent) < 4.5:
        on_acc = max(["#000000", "#FFFFFF", bg, text], key=lambda c: contrast(c, accent))
    return {"surface": surface, "muted": muted, "line": line, "on_accent": on_acc}


if __name__ == "__main__":
    import sys
    r = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else None)
    for _ in range(6):
        p = generate(r)
        print(f"{p['name']:40} bg {p['bg']} text {p['text']} accent {p['accent']} "
              f"sec {p['secondary']}  {contrast(p['text'], p['bg']):.1f}:1 / {contrast(p['accent'], p['bg']):.1f}:1")
