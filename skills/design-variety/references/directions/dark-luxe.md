# dark-luxe

> Quiet luxury. Dark, restrained, expensive.

**Best for:** landing, ecommerce, portfolio

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Midnight Gold | `#0B0B0E` | `#EDE6D6` | `#C8A45C` | `#2A2A31` | 15.8:1 | 8.3:1 |
| Bordeaux | `#14090C` | `#F0E3D8` | `#C9A27A` | `#3A1A22` | 15.5:1 | 8.3:1 |
| Emerald Noir | `#07100D` | `#E8EFE9` | `#B8A25A` | `#14332A` | 16.5:1 | 7.7:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes dark; harmonies monochrome, neutral-plus-one, tinted-ground; accent hues yellow, orange, olive, crimson, teal, green.

## Fonts (Google Fonts, with fallback)

- display **Cormorant Garamond** (serif) + body **Red Hat Text** (sans)
- display **Bodoni Moda** (serif) + body **Jost** (sans)
- display **Italiana** (display-serif) + body **Work Sans** (sans)
- display **Cinzel** (serif) + body **Spectral** (serif)
- display **Tenor Sans** (display-sans) + body **Cormorant** (serif)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `0` |
| `border` | `1px solid color-mix(in srgb, var(--accent) 45%, transparent)` |
| `shadow` | `none` |
| `h_case` | `none` |
| `h_weight` | `400` |
| `h_tracking` | `0.02em` |
| `h_leading` | `1.1` |

## Rules (follow literally)

- Near-black background, one muted metallic accent; never more than 2 colors on screen
- Thin serif display; small caps labels with 0.25em letter-spacing
- Very large spacing, 1px hairlines, tiny refined details
- Photography full-bleed and desaturated; no icons
- Only slow fades; no bounce, no scale pops

## Signature ideas (pick one, use it 3+ times)

- Hairline gold rules that draw in on scroll
- Letter-spaced uppercase micro-labels above every heading
- A monogram / crest as the logo mark

## Components

- **button**: Ghost button: 1px accent hairline, letter-spaced uppercase label, no fill until hover
- **card**: No cards: content floats in space separated by hairlines
- **nav**: Tiny letter-spaced uppercase words, widely spaced, centered logo mark optional
- **form**: Underline-only fields, labels as micro uppercase text, generous height
- **table**: Hairline rows, numbers in the serif, no backgrounds

**Voice:** Understated and slow; few words, no exclamation marks, no prices shouted.

**Imagery:** Full-bleed, desaturated photography; a monogram; no icons at all.

## Skeletons that fit (wireframes in ../skeletons.md)

- **poster**: Poster composition: one huge headline, tiny supporting text, big empty space
- **filmstrip**: Horizontal scroll-snap filmstrip for the main content
- **asym-grid**: Asymmetric 12-col grid; hero text spans 8 cols, offset right, small note bottom-left
- **book-spread**: Two-page book spread: left page is a big numeral or image, right page is text
- **scroll-stack**: Full-viewport sticky sections that stack over each other on scroll like a deck

## Backgrounds that fit (CSS in ../backgrounds.md)

- **flat**: One solid color. Character comes from type and layout, not the background.
- **vignette-grain**: Dark edges plus grain; cinematic and quiet.
- **tonal-fade**: A barely visible vertical fade from bg to surface (same hue). Depth without a 'gradient look'.

**Type scales:** golden (1.618), perfect-fifth (1.5), augmented-fourth (1.414)

**Densities:** airy

## Motion

Slow, cinematic fades and parallax (500-800ms ease-out)

## CSS starter

First palette (Midnight Gold), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: dark-luxe / Midnight Gold / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;700&family=Red+Hat+Text:wght@400;700&display=swap");

:root {
  --bg: #0B0B0E;
  --surface: #151519;
  --text: #EDE6D6;
  --muted: #867F71;
  --accent: #C8A45C;
  --on-accent: #0B0B0E;
  --secondary: #2A2A31;
  --line: #353539;
  --font-display: "Cormorant Garamond", "Iowan Old Style", "Palatino Linotype", Georgia, serif;
  --font-body: "Red Hat Text", "Avenir Next", "Segoe UI", sans-serif;
  --step--2: clamp(0.430rem, 0.602rem - 0.191vw, 0.557rem);
  --step--1: clamp(0.695rem, 0.764rem - 0.077vw, 0.746rem);
  --step-0: clamp(1.000rem, 0.956rem + 0.188vw, 1.125rem);
  --step-1: clamp(1.340rem, 1.171rem + 0.722vw, 1.820rem);
  --step-2: clamp(1.795rem, 1.390rem + 1.727vw, 2.945rem);
  --step-3: clamp(2.406rem, 1.575rem + 3.545vw, 4.765rem);
  --step-4: clamp(3.223rem, 1.643rem + 6.741vw, 7.710rem);
  --step-5: clamp(4.319rem, 1.447rem + 12.254vw, 12.475rem);
  --step-6: clamp(5.787rem, 0.717rem + 21.631vw, 20.185rem);
  --space-1: 0.375rem;
  --space-2: 0.75rem;
  --space-3: 1.5rem;
  --space-4: 2.25rem;
  --space-5: 3.75rem;
  --space-6: 6rem;
  --section: clamp(6rem, 12vw, 12rem);
  --measure: 60ch;
  --leading: 1.7;
  --radius: 0;
  --border: 1px solid color-mix(in srgb, var(--accent) 45%, transparent);
  --shadow: none;
  --h-case: none;
  --h-weight: 400;
  --h-tracking: 0.02em;
  --h-leading: 1.1;
}

*, *::before, *::after { box-sizing: border-box; }
html { background: var(--bg); color: var(--text); }
body { margin: 0; min-height: 100vh; font-family: var(--font-body); font-size: var(--step-0); line-height: var(--leading); }
h1, h2, h3, h4 { font-family: var(--font-display); font-weight: var(--h-weight); text-transform: var(--h-case);
  letter-spacing: var(--h-tracking); line-height: var(--h-leading); margin: 0 0 .4em; }
h1 { font-size: var(--step-3); }
h2 { font-size: var(--step-2); }
h3 { font-size: var(--step-1); }
small, .small { font-size: var(--step--1); }
p { max-width: var(--measure); }
a { color: inherit; text-decoration-color: var(--accent); text-underline-offset: .2em; }
::selection { background: var(--accent); color: var(--on-accent); }
:focus-visible { outline: 3px solid var(--accent); outline-offset: 3px; }
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation: none !important; transition: none !important; scroll-behavior: auto !important; } }

/* background system: flat (One solid color. Character comes from type and layout, not the background.) */
body { background: var(--bg); }
```
