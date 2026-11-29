# wabi-sabi

> Japanese minimalism: emptiness, imperfection, ink and paper.

**Best for:** portfolio, blog, ecommerce, landing

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Washi | `#F3EEE3` | `#2A2723` | `#B23A2E` | `#8C857A` | 12.8:1 | 5.1:1 |
| Sumi | `#14130F` | `#E9E4D7` | `#D9604E` | `#4A463E` | 14.6:1 | 5.1:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes light/dark; harmonies neutral-plus-one, monochrome; accent hues red, crimson, orange, olive.

## Fonts (Google Fonts, with fallback)

- display **Shippori Mincho** (serif) + body **Zen Kaku Gothic New** (sans)
- display **Cormorant** (serif) + body **Noto Sans** (sans)
- display **EB Garamond** (serif) + body **Karla** (sans)
- display **Spectral** (serif) + body **Work Sans** (sans)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `2px` |
| `border` | `1px solid color-mix(in srgb, var(--text) 25%, transparent)` |
| `shadow` | `none` |
| `h_case` | `none` |
| `h_weight` | `400` |
| `h_tracking` | `0.04em` |
| `h_leading` | `1.3` |

## Rules (follow literally)

- Extreme whitespace; at most 3-4 elements per screen
- Vertical writing for one key element (writing-mode: vertical-rl)
- A single small hanko-red accent mark; the rest is ink on paper
- Asymmetric, off-center compositions; ink-wash or brush texture on one image
- No boxes or shadows; only hairlines and space

## Signature ideas (pick one, use it 3+ times)

- A small red square seal (hanko) with a character as logo
- Vertical title text beside the main content
- Ink-wash gradient circle (enso) as a hero motif

## Components

- **button**: Plain text with a short hairline under it; the red seal marks the primary action
- **card**: No cards: items float in space with a hairline and a small number
- **nav**: Three quiet words, one of them vertical, far from each other
- **form**: One field at a time, hairline underline, lots of space
- **table**: Avoid tables; if needed, hairlines only and generous row height

**Voice:** Sparse and poetic; say less; leave silences (short paragraphs).

**Imagery:** One ink-wash or textured image per screen; enso circle; no icons.

## Skeletons that fit (wireframes in ../skeletons.md)

- **asym-grid**: Asymmetric 12-col grid; hero text spans 8 cols, offset right, small note bottom-left
- **long-column**: One long narrow column with oversized numbered sections (manifesto)
- **poster**: Poster composition: one huge headline, tiny supporting text, big empty space
- **book-spread**: Two-page book spread: left page is a big numeral or image, right page is text
- **split**: Split screen: fixed left panel, scrolling right panel

## Backgrounds that fit (CSS in ../backgrounds.md)

- **paper-grain**: Fine fractal noise over the ground, like uncoated paper.
- **flat**: One solid color. Character comes from type and layout, not the background.
- **tonal-fade**: A barely visible vertical fade from bg to surface (same hue). Depth without a 'gradient look'.

**Type scales:** augmented-fourth (1.414), perfect-fifth (1.5)

**Densities:** airy

## Motion

Very slow, quiet fades (800-1200ms); nothing moves unless needed

## CSS starter

First palette (Washi), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: wabi-sabi / Washi / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@400;700&family=Zen+Kaku+Gothic+New:wght@400;700&display=swap");

:root {
  --bg: #F3EEE3;
  --surface: #E8E2D5;
  --text: #2A2723;
  --muted: #6A6661;
  --accent: #B23A2E;
  --on-accent: #F3EEE3;
  --secondary: #8C857A;
  --line: #BFBAB0;
  --font-display: "Shippori Mincho", "Iowan Old Style", "Palatino Linotype", Georgia, serif;
  --font-body: "Zen Kaku Gothic New", "Avenir Next", "Segoe UI", sans-serif;
  --step--2: clamp(0.563rem, 0.699rem - 0.151vw, 0.663rem);
  --step--1: clamp(0.796rem, 0.821rem - 0.028vw, 0.815rem);
  --step-0: clamp(1.000rem, 0.956rem + 0.188vw, 1.125rem);
  --step-1: clamp(1.228rem, 1.100rem + 0.545vw, 1.591rem);
  --step-2: clamp(1.507rem, 1.246rem + 1.115vw, 2.249rem);
  --step-3: clamp(1.850rem, 1.382rem + 1.998vw, 3.181rem);
  --step-4: clamp(2.272rem, 1.488rem + 3.343vw, 4.497rem);
  --step-5: clamp(2.789rem, 1.532rem + 5.363vw, 6.359rem);
  --step-6: clamp(3.424rem, 1.464rem + 8.365vw, 8.992rem);
  --space-1: 0.375rem;
  --space-2: 0.75rem;
  --space-3: 1.5rem;
  --space-4: 2.25rem;
  --space-5: 3.75rem;
  --space-6: 6rem;
  --section: clamp(6rem, 12vw, 12rem);
  --measure: 60ch;
  --leading: 1.7;
  --radius: 2px;
  --border: 1px solid color-mix(in srgb, var(--text) 25%, transparent);
  --shadow: none;
  --h-case: none;
  --h-weight: 400;
  --h-tracking: 0.04em;
  --h-leading: 1.3;
}

*, *::before, *::after { box-sizing: border-box; }
html { background: var(--bg); color: var(--text); }
body { margin: 0; min-height: 100vh; font-family: var(--font-body); font-size: var(--step-0); line-height: var(--leading); }
h1, h2, h3, h4 { font-family: var(--font-display); font-weight: var(--h-weight); text-transform: var(--h-case);
  letter-spacing: var(--h-tracking); line-height: var(--h-leading); margin: 0 0 .4em; }
h1 { font-size: var(--step-5); }
h2 { font-size: var(--step-3); }
h3 { font-size: var(--step-2); }
small, .small { font-size: var(--step--1); }
p { max-width: var(--measure); }
a { color: inherit; text-decoration-color: var(--accent); text-underline-offset: .2em; }
::selection { background: var(--accent); color: var(--on-accent); }
:focus-visible { outline: 3px solid var(--accent); outline-offset: 3px; }
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation: none !important; transition: none !important; scroll-behavior: auto !important; } }

/* background system: paper-grain (Fine fractal noise over the ground, like uncoated paper.) */
body { background-color: var(--bg); background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .10 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
```
