#!/usr/bin/env python3
"""Rebuild the comparison docs from examples/*.html.

  docs/screenshots/<name>.png         desktop (1440x1000)
  docs/screenshots/<name>-375.png     mobile (375x812)
  docs/index.html                     comparison page (screenshots + each brief)
  docs/comparison.png                 contact sheet for the README (needs Pillow)

Needs a Chromium browser (Chrome, Chromium or Edge). Set CHROME=/path/to/browser
if it is not found. Run from anywhere:  python docs/make_comparison.py
"""
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SHOTS = DOCS / "screenshots"
sys.path.insert(0, str(ROOT / "skills" / "design-variety" / "scripts"))
sys.path.insert(0, str(ROOT / "tools"))
from build_examples import HEADER, brief_for  # noqa: E402


def find_browser():
    cands = [os.environ.get("CHROME"), shutil.which("google-chrome"), shutil.which("chromium"),
             shutil.which("chromium-browser"), shutil.which("chrome"), shutil.which("msedge"),
             r"C:\Program Files\Google\Chrome\Application\chrome.exe",
             r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
             r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
             "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    for c in cands:
        if c and Path(c).exists():
            return c
    sys.exit("No Chromium browser found; set CHROME=/path/to/chrome")


def shoot(browser, page, out, size, profile):
    subprocess.run([browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={profile}",
                    "--virtual-time-budget=6000", f"--screenshot={out}", f"--window-size={size}", page.as_uri()],
                   check=True, capture_output=True, timeout=180)


def crop(path, width):
    try:
        from PIL import Image
    except ImportError:
        return  # keep the uncropped shot
    img = Image.open(path)
    img.crop((0, 0, width, img.height)).save(path, optimize=True)


def pages():
    out = []
    for p in sorted((ROOT / "examples").glob("*.html")):
        text = p.read_text(encoding="utf-8")
        m = HEADER.search(text)
        out.append((p, brief_for(text), m.group(0)[5:-4].replace("Brief: ", "") if m else None))
    return out


def swatches(b):
    pal = b["palette"]
    keys = ["bg", "surface", "text", "accent", "secondary"]
    return "".join(f'<span class="sw" style="background:{pal[k]}" title="{k} {pal[k]}"></span>' for k in keys)


def build_index(items):
    cards = []
    for p, b, cmd in items:
        name = p.stem
        if b is None:
            meta = ('<p class="bad">Without the skill: Inter, purple-blue gradient, centered hero, '
                    'three equal cards, emoji icons. <code>lint_design.py</code> reports 5 errors.</p>')
            title = "Default AI look"
        else:
            title = b["direction"]
            pal = b["palette"]
            meta = (f'<p class="sws">{swatches(b)}</p><dl>'
                    f'<dt>Palette</dt><dd>{html.escape(pal["name"])} ({pal["source"]})</dd>'
                    f'<dt>Fonts</dt><dd>{b["fonts"]["display"]} / {b["fonts"]["body"]}</dd>'
                    f'<dt>Skeleton</dt><dd>{b["skeleton"]["key"]}</dd>'
                    f'<dt>Background</dt><dd>{b["background"]["key"]}</dd>'
                    f'<dt>Scale</dt><dd>{b["type_scale"]["name"]}, {b["density"]["key"]}</dd></dl>'
                    f'<pre>{html.escape(cmd or "")}</pre>')
        cards.append(f"""<article class="card">
  <h2>{html.escape(title)}</h2>
  <div class="shots"><a href="../examples/{name}.html"><img src="screenshots/{name}.png" alt="{html.escape(title)} at 1440px" loading="lazy"></a>
    <img class="m" src="screenshots/{name}-375.png" alt="{html.escape(title)} at 375px" loading="lazy"></div>
  {meta}
</article>""")
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>design-variety: same product, different directions</title>
<style>
  body {{ margin: 0; background: #16181d; color: #e8e6e1; font: 16px/1.5 "Segoe UI", system-ui, sans-serif; }}
  header {{ max-width: 1280px; margin: 0 auto; padding: 48px 24px 8px; }}
  h1 {{ font-size: 2.4rem; margin: 0 0 8px; }} header p {{ color: #a9adb6; max-width: 70ch; }}
  main {{ max-width: 1280px; margin: 0 auto; padding: 24px; display: grid; grid-template-columns: repeat(auto-fill, minmax(560px, 1fr)); gap: 32px; }}
  .card {{ background: #1f2229; border: 1px solid #2f333d; padding: 20px; }}
  .card h2 {{ margin: 0 0 12px; font-size: 1.3rem; color: #7cf2d4; }} .card:first-child h2 {{ color: #ff6b6b; }}
  .shots {{ display: grid; grid-template-columns: 1fr 96px; gap: 12px; align-items: start; }}
  .shots img {{ width: 100%; display: block; border: 1px solid #3a3f4b; }}
  .sws {{ display: flex; gap: 6px; margin: 12px 0 4px; }} .sw {{ width: 28px; height: 28px; border: 1px solid #555; display: inline-block; }}
  dl {{ display: grid; grid-template-columns: 7rem 1fr; gap: 2px 12px; margin: 8px 0; }} dt {{ color: #8b909a; }} dd {{ margin: 0; }}
  pre {{ white-space: pre-wrap; font-size: .78rem; color: #a9adb6; background: #16181d; padding: 8px; }}
  .bad {{ color: #ffb3b3; }} code {{ color: #e8e6e1; }}
</style></head><body>
<header><h1>Same product, same prompt, {len(items) - 1} briefs</h1>
<p>A coffee subscription built without the skill (first card) and from {len(items) - 1} <code>seed.py</code> commands.
Every skill-built page passes <code>lint_design.py</code> against its own contract. Desktop at 1440px, mobile at 375px.
Regenerate with <code>python docs/make_comparison.py</code>.</p></header>
<main>
{chr(10).join(cards)}
</main></body></html>
"""


def contact_sheet(items):
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print("Pillow not installed: skipped docs/comparison.png")
        return

    def font(size, bold=False):
        for name in (("DejaVuSans-Bold.ttf", "arialbd.ttf", "Arial Bold.ttf") if bold else
                     ("DejaVuSansMono.ttf", "consola.ttf", "Menlo.ttc")):
            for base in ("/usr/share/fonts/truetype/dejavu", r"C:\Windows\Fonts", "/Library/Fonts", "/System/Library/Fonts"):
                if Path(base, name).exists():
                    return ImageFont.truetype(str(Path(base, name)), size)
        return ImageFont.load_default()

    cols, W, H, pad, cap = 4, 560, 389, 20, 58
    rows = (len(items) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * W + (cols + 1) * pad, rows * (H + cap + pad) + pad), "#16181d")
    d = ImageDraw.Draw(sheet)
    fb, fr = font(20, True), font(14)
    for i, (p, b, _) in enumerate(items):
        x, y = pad + (i % cols) * (W + pad), pad + (i // cols) * (H + cap + pad)
        img = Image.open(SHOTS / f"{p.stem}.png").convert("RGB").resize((W, H), Image.LANCZOS)
        sheet.paste(img, (x, y))
        d.rectangle([x - 1, y - 1, x + W, y + H], outline="#555555")
        title = "WITHOUT the skill" if b is None else b["direction"]
        sub = "Inter, gradient, centered hero, 3 cards" if b is None else \
            f"{b['skeleton']['key']} / {b['background']['key']} / {b['fonts']['display']}"
        d.text((x, y + H + 8), title, font=fb, fill="#ff6b6b" if b is None else "#7CF2D4")
        d.text((x, y + H + 34), sub, font=fr, fill="#9aa0a6")
    sheet.save(DOCS / "comparison.png", optimize=True)
    print("comparison.png", sheet.size)


def main():
    browser = find_browser()
    SHOTS.mkdir(parents=True, exist_ok=True)
    items = pages()
    with tempfile.TemporaryDirectory() as profile:
        for p, _, _ in items:
            shoot(browser, p, SHOTS / f"{p.stem}.png", "1440,1000", profile)
            # headless windows have a minimum width, so lay the page out in a 375px iframe
            frame = Path(profile) / "m.html"
            frame.write_text(f'<body style="margin:0;background:#16181d"><iframe src="{p.as_uri()}" '
                             'style="border:0;width:375px;height:812px;display:block"></iframe>', encoding="utf-8")
            shoot(browser, frame, SHOTS / f"{p.stem}-375.png", "600,812", profile)
            crop(SHOTS / f"{p.stem}-375.png", 375)
            print("shot", p.name)
    with open(DOCS / "index.html", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(build_index(items))
    contact_sheet(items)


if __name__ == "__main__":
    main()
