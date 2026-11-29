# soft-organic

> Calm, natural, human. Wellness / craft feeling.

**Best for:** landing, ecommerce, blog, tool

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Clay & Sage | `#EFE6DA` | `#2B2A26` | `#B5573B` | `#7C8C6E` | 11.6:1 | 3.9:1 |
| Moss | `#E9EDE0` | `#1F2A1C` | `#4F7A2C` | `#B7C4A0` | 12.6:1 | 4.3:1 |
| Dusk Clay | `#231C19` | `#F0E4D8` | `#E08A5F` | `#4A3A32` | 13.4:1 | 6.4:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes light/dark; harmonies analogous, tinted-ground, monochrome; accent hues orange, red, olive, green, yellow, crimson, teal.

## Fonts (Google Fonts, with fallback)

- display **Young Serif** (display-serif) + body **Nunito Sans** (sans)
- display **Fraunces** (serif) + body **Figtree** (sans)
- display **Gloock** (display-serif) + body **Manrope** (sans)
- display **Lora** (serif) + body **Karla** (sans)
- display **Besley** (serif) + body **Lexend** (sans)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `28px` |
| `border` | `none` |
| `shadow` | `0 12px 30px rgba(60,40,20,.12)` |
| `h_case` | `none` |
| `h_weight` | `700` |
| `h_tracking` | `-0.01em` |
| `h_leading` | `1.1` |

## Rules (follow literally)

- Earthy desaturated palette: clay, sage, sand, ink-brown; no pure black or white
- Large radii, blob shapes, arch-shaped image masks, grain texture
- Rounded serif headings with relaxed line-height (1.6 body)
- Hand-drawn dividers and leaf/stone illustrations in simple SVG
- Whitespace is calm, never cramped

## Signature ideas (pick one, use it 3+ times)

- Arch-shaped (border-radius: 999px 999px 0 0) image frames
- Wavy SVG section dividers between bands
- Hand-drawn underline on the key word of each heading

## Components

- **button**: Soft pill in accent, no border, gentle shadow; hover deepens color slowly
- **card**: Large-radius block on surface color, or an arch-shaped image with text below
- **nav**: Few words in the body font, generous spacing, a leaf/dot marks the active item
- **form**: Rounded fields on surface color, friendly helper text below each field
- **table**: Rounded container, no grid lines, row separators in a tint

**Voice:** Gentle, warm, second person; reassure, never hype.

**Imagery:** Simple hand-drawn SVG leaves/stones, warm natural photos in arch frames.

## Skeletons that fit (wireframes in ../skeletons.md)

- **asym-grid**: Asymmetric 12-col grid; hero text spans 8 cols, offset right, small note bottom-left
- **bands**: Full-bleed horizontal bands of alternating color, each with a different internal layout
- **long-column**: One long narrow column with oversized numbered sections (manifesto)
- **zigzag-offset**: Staggered rows that alternate sides and change width; a connecting line runs between them
- **split**: Split screen: fixed left panel, scrolling right panel

## Backgrounds that fit (CSS in ../backgrounds.md)

- **paper-grain**: Fine fractal noise over the ground, like uncoated paper.
- **soft-mesh**: Two large, blurred-looking radial fields from the palette's accent and secondary (never purple-to-blue).
- **tonal-fade**: A barely visible vertical fade from bg to surface (same hue). Depth without a 'gradient look'.
- **color-bands**: Sections alternate bg / surface / accent as full-bleed bands (set on sections, not body).

**Type scales:** major-third (1.25), perfect-fourth (1.333)

**Densities:** airy, regular

## Motion

Slow and soft: 400-600ms ease, gentle float on illustrations

## CSS starter

First palette (Clay & Sage), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: soft-organic / Clay & Sage / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Young+Serif&family=Nunito+Sans:wght@400;700&display=swap");

:root {
  --bg: #EFE6DA;
  --surface: #E5DACC;
  --text: #2B2A26;
  --muted: #63625E;
  --accent: #B5573B;
  --on-accent: #FFFFFF;
  --secondary: #7C8C6E;
  --line: #BBB2A7;
  --font-display: "Young Serif", Georgia, "Times New Roman", serif;
  --font-body: "Nunito Sans", "Avenir Next", "Segoe UI", sans-serif;
  --step--2: clamp(0.720rem, 0.791rem - 0.079vw, 0.773rem);
  --step--1: clamp(0.879rem, 0.872rem + 0.031vw, 0.900rem);
  --step-0: clamp(1.000rem, 0.956rem + 0.188vw, 1.125rem);
  --step-1: clamp(1.137rem, 1.043rem + 0.404vw, 1.406rem);
  --step-2: clamp(1.294rem, 1.131rem + 0.697vw, 1.758rem);
  --step-3: clamp(1.472rem, 1.216rem + 1.090vw, 2.197rem);
  --step-4: clamp(1.674rem, 1.297rem + 1.611vw, 2.747rem);
  --step-5: clamp(1.904rem, 1.366rem + 2.297vw, 3.433rem);
  --step-6: clamp(2.166rem, 1.418rem + 3.193vw, 4.292rem);
  --space-1: 0.375rem;
  --space-2: 0.75rem;
  --space-3: 1.5rem;
  --space-4: 2.25rem;
  --space-5: 3.75rem;
  --space-6: 6rem;
  --section: clamp(6rem, 12vw, 12rem);
  --measure: 60ch;
  --leading: 1.7;
  --radius: 28px;
  --border: none;
  --shadow: 0 12px 30px rgba(60,40,20,.12);
  --h-case: none;
  --h-weight: 700;
  --h-tracking: -0.01em;
  --h-leading: 1.1;
}

*, *::before, *::after { box-sizing: border-box; }
html { background: var(--bg); color: var(--text); }
body { margin: 0; min-height: 100vh; font-family: var(--font-body); font-size: var(--step-0); line-height: var(--leading); }
h1, h2, h3, h4 { font-family: var(--font-display); font-weight: var(--h-weight); text-transform: var(--h-case);
  letter-spacing: var(--h-tracking); line-height: var(--h-leading); margin: 0 0 .4em; }
h1 { font-size: var(--step-6); }
h2 { font-size: var(--step-4); }
h3 { font-size: var(--step-3); }
small, .small { font-size: var(--step--1); }
p { max-width: var(--measure); }
a { color: inherit; text-decoration-color: var(--accent); text-underline-offset: .2em; }
::selection { background: var(--accent); color: var(--on-accent); }
:focus-visible { outline: 3px solid var(--accent); outline-offset: 3px; }
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation: none !important; transition: none !important; scroll-behavior: auto !important; } }

/* background system: paper-grain (Fine fractal noise over the ground, like uncoated paper.) */
body { background-color: var(--bg); background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .10 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
```
