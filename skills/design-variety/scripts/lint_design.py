#!/usr/bin/env python3
"""lint_design: catch the default "AI look" and contract violations in UI code.

Usage:
  python3 lint_design.py [PATH ...] [--contract design-contract/design-brief.json] [--json] [--strict] [--brand]

PATH can be files or folders (default: current folder). Scans .html .htm .css .scss
.sass .less .js .jsx .ts .tsx .vue .svelte .astro .mdx and tailwind.config.*;
skips node_modules, .git, dist, build, .next, out, vendor, coverage and the
contract folder itself. When --contract is not given it looks for
design-contract/design-brief.json in the current folder.

Rules (error unless noted):
  banned-font         Inter/Roboto/Arial/Helvetica/Open Sans/Poppins/system-ui as PRIMARY family
  overused-font       Montserrat/Lato/Raleway/... as primary (warning)
  ai-gradient         purple/indigo/violet <-> blue gradients (CSS or Tailwind from-/via-/to-)
  tailwind-palette    default Tailwind palette classes (bg-indigo-500, text-gray-600...)
  off-token-color     a color literal that is not in the contract palette
  rounded-overuse     rounded-xl/2xl/3xl 3+ times, or any of them when the contract radius is 0
  shadow-overuse      shadow-md/lg/xl/2xl 3+ times, or soft shadows when the contract has none
  three-equal-cards   grid-cols-3 / repeat(3, 1fr) / 3 identical sibling cards with headings
  centered-hero       text-center hero with an h1 (allowed only for a centered skeleton)
  contract-font       a contract font is never referenced
  contract-color      bg / text / accent token never used
  emoji-icon          emoji used in markup (warning)
  raw-radius          border-radius literal instead of var(--radius) (warning)

Suppress a rule for one file with a comment that gives a reason:
  /* dv-allow: three-equal-cards -- pricing tiers really are three equal options */
A dv-allow without a reason does not count.

Exit code: 1 if any error (or any warning with --strict), else 0.
Standard library only, Python 3.8+.
"""
import argparse
import colorsys
import json
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from catalog import BANNED_FONTS, OVERUSED_FONTS  # noqa: E402

EXTS = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".js", ".jsx", ".ts", ".tsx", ".vue",
        ".svelte", ".astro", ".mdx", ".cjs", ".mjs"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "out", "vendor", "coverage", ".nuxt",
             ".svelte-kit", "__pycache__", "design-contract", ".design-contract"}
MARKUP = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".mdx"}

TW_COLORS = ("slate|gray|zinc|neutral|stone|red|orange|amber|yellow|lime|green|emerald|teal|cyan|sky|"
             "blue|indigo|violet|purple|fuchsia|pink|rose")
TW_PALETTE = re.compile(
    r"(?<![\w-])(?:[a-z0-9]+:)*(?:bg|text|from|via|to|border|ring|fill|stroke|outline|decoration|divide|"
    r"accent|caret|placeholder|shadow)-(" + TW_COLORS + r")-(50|[1-9]00|950)(?:/\d+)?(?![\w-])")
TW_GRADIENT_STOP = re.compile(r"(?<![\w-])(?:[a-z0-9]+:)*(from|via|to)-(" + TW_COLORS + r")-(?:50|[1-9]00|950)")
HEX = re.compile(r"(?<![\w&])#([0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})\b")
RGB = re.compile(r"\brgba?\(\s*([\d.]+%?)[\s,]+([\d.]+%?)[\s,]+([\d.]+%?)(?:\s*[,/]\s*([\d.]+%?))?\s*\)")
FUNC_COLOR = re.compile(r"\b(hsla?|oklch|oklab|lab|lch|hwb)\(")
GRADIENT = re.compile(r"(?:repeating-)?(?:linear|radial|conic)-gradient\(")
FONT_FAMILY = re.compile(r"font-family\s*:\s*([^;}{]+)", re.I)
GOOGLE_FAMILY = re.compile(r"fonts\.googleapis\.com/css2?\?[^\"')\s]*", re.I)
NEXT_FONT = re.compile(r"import\s*\{([^}]*)\}\s*from\s*['\"]next/font/google['\"]")
TW_FONTFAMILY_KEY = re.compile(r"fontFamily\s*:\s*\{([\s\S]*?)\}\s*,?")
ALLOW = re.compile(r"dv-allow:\s*([a-z0-9-]+)(?:\s*(?:--|:|-)\s*(\S[^*\n>]*))?", re.I)
EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF]")
ROUNDED_BIG = re.compile(r"(?<![\w-])(?:[a-z0-9]+:)*rounded(?:-[trblse]{1,2})?-(xl|2xl|3xl)(?![\w-])")
SHADOW_BIG = re.compile(r"(?<![\w-])(?:[a-z0-9]+:)*shadow-(md|lg|xl|2xl)(?![\w-])")
GRID3_TW = re.compile(r"(?<![\w-])(?:[a-z0-9]+:)*grid-cols-3(?![\w-])")
GRID3_CSS = re.compile(r"grid-template-columns\s*:\s*(?:repeat\(\s*3\s*,\s*(?:minmax\([^)]*\)|1fr|auto)\s*\)|"
                       r"(?:1fr\s+){2}1fr\s*[;}\n])", re.I)
RADIUS_DECL = re.compile(r"border-radius\s*:\s*([^;}{]+)", re.I)
CENTER_HERO = re.compile(r"<(section|header|div|main)\b[^>]*class(?:Name)?=[\"'][^\"']*\btext-center\b[^\"']*[\"'][^>]*>"
                         r"[\s\S]{0,800}?<h1\b", re.I)
CSS_HERO_CENTER = re.compile(r"([^{}]*\bhero\b[^{}]*)\{[^}]*text-align\s*:\s*center", re.I)

GENERIC = {"serif", "sans-serif", "monospace", "cursive", "fantasy", "ui-serif", "ui-sans-serif",
           "ui-monospace", "ui-rounded", "inherit", "initial", "unset", "var"}


class Finding:
    __slots__ = ("path", "line", "level", "rule", "message")

    def __init__(self, path, line, level, rule, message):
        self.path, self.line, self.level, self.rule, self.message = path, line, level, rule, message

    def as_dict(self):
        return {"path": str(self.path), "line": self.line, "level": self.level, "rule": self.rule,
                "message": self.message}

    def __str__(self):
        return f"{self.path}:{self.line}: {self.level}[{self.rule}] {self.message}"


# ---------- color helpers ----------
def norm_hex(h):
    h = h.lstrip("#").upper()
    if len(h) in (3, 4):
        h = "".join(c * 2 for c in h[:3])
    return "#" + h[:6]


def _num(v, scale=255):
    v = v.strip()
    return float(v[:-1]) / 100 * scale if v.endswith("%") else float(v)


def rgb_hex(m):
    r, g, b = (max(0, min(255, round(_num(x)))) for x in m.groups()[:3])
    return f"#{r:02X}{g:02X}{b:02X}"


def hue_family(hexc):
    h = hexc.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hh, ll, ss = colorsys.rgb_to_hls(r, g, b)
    if ss < 0.2 or ll < 0.08 or ll > 0.95:
        return "neutral"
    deg = hh * 360
    if 195 <= deg < 250:
        return "blue"
    if 250 <= deg < 300:
        return "purple"
    return "other"


NAMED_PB = {"indigo": "purple", "violet": "purple", "purple": "purple", "blueviolet": "purple",
            "mediumpurple": "purple", "slateblue": "purple", "blue": "blue", "royalblue": "blue",
            "dodgerblue": "blue", "navy": "blue", "cornflowerblue": "blue", "deepskyblue": "blue"}


def line_of(text, idx):
    return text.count("\n", 0, idx) + 1


def split_args(s):
    """Return the content of the parenthesis starting right after index 0 of s ('(' consumed)."""
    depth, out = 1, []
    for ch in s:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                break
        out.append(ch)
    return "".join(out)


# ---------- HTML structure: three identical sibling cards ----------
class CardScanner(HTMLParser):
    """Finds parents with exactly 3 element children that share tag + class and each contain a heading."""
    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
    NOT_CARDS = {"li", "a", "span", "option", "td", "th", "tr", "p", "button", "svg", "path"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []  # [tag, class, line, children: [(tag, class, contains_heading)]]
        self.hits = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = " ".join(sorted((a.get("class") or a.get("classname") or "").split()))
        if tag in self.VOID:
            if self.stack:
                self.stack[-1][3].append((tag, cls, False))
            return
        self.stack.append([tag, cls, self.getpos()[0], []])

    def handle_endtag(self, tag):
        idx = next((i for i in range(len(self.stack) - 1, -1, -1) if self.stack[i][0] == tag), None)
        if idx is None:
            return
        while len(self.stack) > idx:  # tolerate unclosed children
            ntag, ncls, nline, kids = self.stack.pop()
            sigs = {(k[0], k[1]) for k in kids}
            if len(kids) == 3 and len(sigs) == 1 and kids[0][0] not in self.NOT_CARDS and all(k[2] for k in kids):
                self.hits.append(nline)
            heading = ntag in ("h2", "h3", "h4") or any(k[2] for k in kids)
            if self.stack:
                self.stack[-1][3].append((ntag, ncls, heading))


def three_card_lines(text):
    s = CardScanner()
    try:
        s.feed(text)
        s.close()
    except Exception:  # malformed markup must never crash the linter
        pass
    return s.hits


# ---------- the linter ----------
class Linter:
    def __init__(self, contract=None, brand=False):
        self.c = contract or {}
        self.brand = brand
        self.findings = []
        self.suppressed = []
        colors = (self.c.get("contract") or {}).get("colors") or {}
        if not colors and self.c.get("palette"):
            colors = {k: v for k, v in self.c["palette"].items() if isinstance(v, str) and v.startswith("#")}
        self.colors = {k: norm_hex(v) for k, v in colors.items()}
        self.allowed = set(self.colors.values()) | {"#000000", "#FFFFFF"} if colors else set()
        if self.allowed:  # literal colors inside the contract's own shape tokens are allowed too
            tok_text = " ".join(str(v) for v in (self.c.get("tokens") or {}).values())
            self.allowed |= {norm_hex(m.group(0)) for m in HEX.finditer(tok_text)}
            self.allowed |= {rgb_hex(m) for m in RGB.finditer(tok_text)}
        fonts = (self.c.get("contract") or {}).get("fonts") or (
            [self.c["fonts"]["display"], self.c["fonts"]["body"]] if self.c.get("fonts") else [])
        self.fonts = [f for f in fonts if f]
        tokens = self.c.get("tokens") or {}
        self.radius = (self.c.get("contract") or {}).get("radius", tokens.get("radius"))
        self.shadow = (self.c.get("contract") or {}).get("shadow", tokens.get("shadow"))
        sk = self.c.get("skeleton") or {}
        self.centered_ok = bool((self.c.get("contract") or {}).get("centered_ok", sk.get("centered")))
        self.font_seen = {f: False for f in self.fonts}
        self.token_seen = {"bg": False, "text": False, "accent": False}
        self.banned = [f.lower() for f in BANNED_FONTS if f.lower() not in {x.lower() for x in self.fonts}]
        self.overused = [f.lower() for f in OVERUSED_FONTS if f.lower() not in {x.lower() for x in self.fonts}]

    # -- reporting
    def add(self, path, line, level, rule, msg, allow):
        f = Finding(path, line, level, rule, msg)
        if rule in allow:
            self.suppressed.append((f, allow[rule]))
        else:
            self.findings.append(f)

    # -- per file
    def lint_file(self, path):
        try:
            text = Path(path).read_text(encoding="utf-8", errors="replace")
        except OSError as e:
            self.findings.append(Finding(path, 0, "warning", "io", str(e)))
            return
        ext = Path(path).suffix.lower()
        allow = {}
        for m in ALLOW.finditer(text):
            if m.group(2) and m.group(2).strip():
                allow[m.group(1).lower()] = m.group(2).strip()
        self.track_usage(text)
        self.check_fonts(path, text, allow)
        self.check_gradients(path, text, allow)
        self.check_tailwind(path, text, allow)
        if self.allowed and not self.brand:
            self.check_colors(path, text, allow)
        self.check_shape(path, text, allow)
        self.check_layout(path, text, ext, allow)
        if ext in MARKUP:
            for m in EMOJI.finditer(self.markup_only(text)):
                self.add(path, line_of(text, text.find(m.group(0))), "warning", "emoji-icon",
                         f"emoji '{m.group(0)}' in markup; use the direction's imagery (SVG, numerals) instead", allow)
                break

    @staticmethod
    def markup_only(text):
        return re.sub(r"<(style|script)\b[\s\S]*?</\1>", "", text, flags=re.I)

    def track_usage(self, text):
        low = text.lower()
        for f in self.fonts:
            if f.lower() in low or f.replace(" ", "+").lower() in low or f.replace(" ", "_").lower() in low:
                self.font_seen[f] = True
        if "var(--font-display)" in low or "var(--font-body)" in low or "font-display" in low or "font-body" in low:
            # tokens.css / tailwind preset carry the real names; using the variables counts as using the fonts
            if "var(--font-display)" in low or "font-display" in low:
                self.font_seen.update({f: True for f in self.fonts[:1]})
            if "var(--font-body)" in low or "font-body" in low:
                self.font_seen.update({f: True for f in self.fonts[1:2]})
        for k in self.token_seen:
            hexv = self.colors.get(k, "").lower()
            pat = re.compile(r"var\(--" + k + r"\)|(?<![\w-])(?:[a-z0-9]+:)*(?:bg|text|border|from|to|via|fill|stroke|ring|outline|decoration)-" + k + r"(?![\w-])")
            if pat.search(low) or (hexv and hexv in low):
                self.token_seen[k] = True

    def check_fonts(self, path, text, allow):
        if self.brand:
            return
        for m in FONT_FAMILY.finditer(text):
            first = m.group(1).split(",")[0].strip().strip("'\"").strip()
            low = first.lower()
            if low.startswith("var(") or not low:
                continue
            if low in self.banned:
                self.add(path, line_of(text, m.start()), "error", "banned-font",
                         f"primary font '{first}' is a default-AI font; use the contract fonts ({', '.join(self.fonts) or 'see brief'})",
                         allow)
            elif low in self.overused:
                self.add(path, line_of(text, m.start()), "warning", "overused-font",
                         f"primary font '{first}' is overused; prefer the contract fonts", allow)
        for m in GOOGLE_FAMILY.finditer(text):
            for fam in re.findall(r"family=([^:&\"')\s]+)", m.group(0)):
                name = fam.replace("+", " ")
                if name.lower() in self.banned:
                    self.add(path, line_of(text, m.start()), "error", "banned-font",
                             f"Google Fonts loads '{name}', a default-AI font", allow)
        for m in NEXT_FONT.finditer(text):
            for name in (n.strip().split(" as ")[0] for n in m.group(1).split(",")):
                pretty = name.replace("_", " ").strip()
                if pretty.lower() in self.banned:
                    self.add(path, line_of(text, m.start()), "error", "banned-font",
                             f"next/font loads '{pretty}', a default-AI font", allow)
        for m in TW_FONTFAMILY_KEY.finditer(text):
            for fam in re.findall(r"\[\s*['\"]([^'\"]+)['\"]", m.group(1)):
                if fam.lower() in self.banned:
                    self.add(path, line_of(text, m.start()), "error", "banned-font",
                             f"tailwind fontFamily uses '{fam}' first", allow)

    def resolve_colors(self, s):
        out = []
        for m in HEX.finditer(s):
            out.append(norm_hex(m.group(0)))
        for m in RGB.finditer(s):
            try:
                out.append(rgb_hex(m))
            except ValueError:
                pass
        for m in re.finditer(r"var\(--([a-z-]+)", s):
            if m.group(1) in self.colors:
                out.append(self.colors[m.group(1)])
        for w in re.findall(r"\b([a-z]+)\b", s.lower()):
            if w in NAMED_PB:
                out.append({"purple": "#7B3FE4", "blue": "#2563EB"}[NAMED_PB[w]])
        return out

    def check_gradients(self, path, text, allow):
        for m in GRADIENT.finditer(text):
            body = split_args(text[m.end():])
            fams = [hue_family(c) for c in self.resolve_colors(body)]
            chroma = [f for f in fams if f != "neutral"]
            if len(chroma) >= 2 and set(chroma) <= {"blue", "purple"} and "purple" in chroma:
                level = "warning" if self.brand else "error"
                self.add(path, line_of(text, m.start()), level, "ai-gradient",
                         "purple/indigo-to-blue gradient: the #1 AI-look tell; use flat palette fields or the brief's background system",
                         allow)
        for cls in re.finditer(r"class(?:Name)?\s*=\s*(?:\{`|[\"'`])([^\"'`]*)", text):
            stops = TW_GRADIENT_STOP.findall(cls.group(1))
            if len(stops) >= 2:
                fams = {"purple" if c in ("indigo", "violet", "purple", "fuchsia") else
                        "blue" if c in ("blue", "sky", "cyan") else "other" for _, c in stops}
                if fams <= {"purple", "blue"} and "purple" in fams:
                    self.add(path, line_of(text, cls.start()), "warning" if self.brand else "error", "ai-gradient",
                             "Tailwind purple-to-blue gradient (from-/via-/to-)", allow)

    def check_tailwind(self, path, text, allow):
        if self.brand:
            return
        seen = 0
        for m in TW_PALETTE.finditer(text):
            seen += 1
            if seen > 5:
                break
            self.add(path, line_of(text, m.start()), "error", "tailwind-palette",
                     f"'{m.group(0).split(':')[-1]}' is a default Tailwind color; use contract tokens "
                     "(bg-bg, text-text, bg-accent, text-muted, border-line ...)", allow)

    def check_colors(self, path, text, allow):
        reported = 0
        scan = re.sub(r"url\(\s*[\"']?data:[^)]*\)", "", text)  # data-URI SVGs are textures, not palette
        for m in HEX.finditer(scan):
            h = norm_hex(m.group(0))
            if h not in self.allowed:
                reported += 1
                if reported <= 8:
                    self.add(path, line_of(scan, m.start()), "error", "off-token-color",
                             f"{m.group(0)} is not in the contract palette; use a token (var(--accent) ...)", allow)
        for m in RGB.finditer(scan):
            try:
                h = rgb_hex(m)
            except ValueError:
                continue
            if h not in self.allowed:
                reported += 1
                if reported <= 8:
                    self.add(path, line_of(scan, m.start()), "error", "off-token-color",
                             f"{m.group(0)} is not in the contract palette", allow)
        for m in FUNC_COLOR.finditer(scan):
            reported += 1
            if reported <= 8:
                self.add(path, line_of(scan, m.start()), "error", "off-token-color",
                         f"raw {m.group(1)}() color; colors come from contract tokens only", allow)

    def check_shape(self, path, text, allow):
        rounded = list(ROUNDED_BIG.finditer(text))
        zero_radius = str(self.radius).strip() in ("0", "0px")
        if rounded and (zero_radius or len(rounded) >= 3):
            why = "the contract radius is 0" if zero_radius else f"{len(rounded)} uses"
            self.add(path, line_of(text, rounded[0].start()), "error", "rounded-overuse",
                     f"rounded-xl/2xl/3xl ({why}); use rounded-ui (var(--radius)) or none", allow)
        shadows = list(SHADOW_BIG.finditer(text))
        no_soft = str(self.shadow).strip() == "none" or (self.shadow and "px 0 " in str(self.shadow) + " ")
        if shadows and (len(shadows) >= 3 or (self.shadow is not None and no_soft)):
            hint = f"the contract shadow is '{self.shadow}', use shadow-ui" if self.shadow is not None                 else "one depth language per page, from the brief"
            self.add(path, line_of(text, shadows[0].start()), "error", "shadow-overuse",
                     f"soft Tailwind shadows ({len(shadows)} uses); {hint}", allow)
        if self.radius is not None and not self.brand:
            for m in RADIUS_DECL.finditer(text):
                v = m.group(1).strip()
                if "var(" in v or v in ("0", "0px", "50%", "999px", "9999px", "inherit", str(self.radius)):
                    continue
                self.add(path, line_of(text, m.start()), "warning", "raw-radius",
                         f"border-radius: {v} is not the contract radius ({self.radius}); use var(--radius)", allow)
                break

    def check_layout(self, path, text, ext, allow):
        lvl = "warning" if self.brand else "error"
        for m in list(GRID3_TW.finditer(text))[:1] + list(GRID3_CSS.finditer(text))[:1]:
            self.add(path, line_of(text, m.start()), lvl, "three-equal-cards",
                     "three equal columns of cards: the default AI section; use the brief's skeleton "
                     "(unequal bento, index rows, one big feature)", allow)
        if ext in MARKUP:
            for ln in three_card_lines(self.markup_only(text))[:1]:
                self.add(path, ln, lvl, "three-equal-cards",
                         "three identical sibling blocks with headings (icon + title + text cards)", allow)
        if not self.centered_ok:
            m = CENTER_HERO.search(text) or CSS_HERO_CENTER.search(text)
            if m:
                self.add(path, line_of(text, m.start()), lvl, "centered-hero",
                         "centered hero: the brief's skeleton is not centered; follow its wireframe", allow)

    # -- whole project
    def finish(self, root):
        if self.brand:
            return
        for f, seen in self.font_seen.items():
            if not seen:
                self.findings.append(Finding(root, 0, "error", "contract-font",
                                             f"contract font '{f}' is never loaded or used"))
        if self.colors:
            for k, seen in self.token_seen.items():
                if not seen:
                    self.findings.append(Finding(root, 0, "error", "contract-color",
                                                 f"contract color '{k}' ({self.colors.get(k)}) is never used"))


def iter_files(paths):
    for p in paths:
        p = Path(p)
        if p.is_file():
            yield p
            continue
        for dirpath, dirnames, filenames in os.walk(p):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
            for fn in sorted(filenames):
                fp = Path(dirpath) / fn
                if fp.suffix.lower() in EXTS and ".min." not in fn:
                    yield fp


def load_contract(path):
    if path:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    for cand in (Path("design-contract") / "design-brief.json", Path(".design-contract") / "design-brief.json"):
        if cand.exists():
            return json.loads(cand.read_text(encoding="utf-8"))
    return None


def lint(paths, contract=None, brand=False):
    lt = Linter(contract, brand)
    files = list(iter_files(paths))
    for f in files:
        lt.lint_file(f)
    if contract:
        lt.finish("<project>")
    lt.findings.sort(key=lambda f: (str(f.path), f.line))
    return lt, files


def main(argv=None):
    ap = argparse.ArgumentParser(description="Catch the default AI look and contract violations.")
    ap.add_argument("paths", nargs="*", default=["."])
    ap.add_argument("--contract", help="design-brief.json written by seed.py --out")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true", help="warnings fail too")
    ap.add_argument("--brand", action="store_true",
                    help="existing brand/design system: skip font/palette/token rules, keep layout tells as warnings")
    a = ap.parse_args(argv)
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    try:
        contract = load_contract(a.contract)
    except (OSError, ValueError) as e:
        print(f"error: cannot read contract: {e}", file=sys.stderr)
        return 2
    lt, files = lint(a.paths, contract, a.brand)
    errors = [f for f in lt.findings if f.level == "error"]
    warnings = [f for f in lt.findings if f.level == "warning"]
    if a.json:
        print(json.dumps({"files": len(files), "contract": bool(contract),
                          "errors": len(errors), "warnings": len(warnings),
                          "findings": [f.as_dict() for f in lt.findings],
                          "suppressed": [dict(f.as_dict(), reason=r) for f, r in lt.suppressed]}, indent=2))
    else:
        for f in lt.findings:
            print(f)
        for f, r in lt.suppressed:
            print(f"{f.path}:{f.line}: allowed[{f.rule}] {r}")
        note = "" if contract else " (no contract: token/font/palette usage rules skipped; run seed.py --out design-contract)"
        print(f"lint_design: {len(files)} files, {len(errors)} errors, {len(warnings)} warnings, "
              f"{len(lt.suppressed)} allowed{note}")
    return 1 if errors or (a.strict and warnings) else 0


if __name__ == "__main__":
    sys.exit(main())
