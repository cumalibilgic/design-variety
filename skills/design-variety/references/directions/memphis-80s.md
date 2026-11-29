# memphis-80s

> 80s Memphis group: confetti shapes, squiggles, loud patterns.

**Best for:** landing, community, ecommerce, game

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Memphis | `#FFF7E6` | `#1A1A1A` | `#E8206F` | `#00A896` | 16.3:1 | 4.0:1 |
| Pool | `#E6FBFF` | `#0B2545` | `#E5386A` | `#F2B705` | 14.4:1 | 3.8:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes light; harmonies triadic, complementary, split-complementary.

## Fonts (Google Fonts, with fallback)

- display **Rubik Mono One** (display-sans) + body **Work Sans** (sans)
- display **Bungee** (display-sans) + body **DM Sans** (sans)
- display **Lilita One** (display-sans) + body **Rubik** (sans)
- display **Bowlby One** (display-sans) + body **Karla** (sans)
- display **Unbounded** (display-sans) + body **Lexend** (sans)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `0` |
| `border` | `3px solid var(--text)` |
| `shadow` | `5px 5px 0 var(--secondary)` |
| `h_case` | `uppercase` |
| `h_weight` | `400` |
| `h_tracking` | `0.01em` |
| `h_leading` | `1.0` |

## Rules (follow literally)

- Scattered confetti: triangles, zigzags, dots, squiggles as absolutely positioned SVG
- Pattern fills (dots, stripes, checker) behind sections
- Clashing but limited palette; black outlines on everything
- Display type is heavy and uppercase; body plain
- Layouts are loose and crooked on purpose

## Signature ideas (pick one, use it 3+ times)

- A zigzag SVG border between sections
- Confetti shapes drifting around the hero
- Checkerboard or dotted pattern panels

## Components

- **button**: Outlined block with secondary-color hard shadow; pattern fill on hover
- **card**: Pattern-filled block (dots/stripes) with a black outline, slightly crooked
- **nav**: Each link in a different shape (circle, triangle, square)
- **form**: Outlined fields with a patterned focus background
- **table**: Black outlines, alternating pattern rows

**Voice:** Loud and silly; ALL CAPS headlines, punchy two-word lines.

**Imagery:** Confetti, zigzags, squiggles, triangles as SVG; no photos needed.

## Skeletons that fit (wireframes in ../skeletons.md)

- **overlap**: Overlapping layers: cards that overlap the hero and each other, slight rotation
- **bands**: Full-bleed horizontal bands of alternating color, each with a different internal layout
- **poster**: Poster composition: one huge headline, tiny supporting text, big empty space
- **marquee-grid**: A giant running marquee as the hero, then a dense uneven grid
- **zigzag-offset**: Staggered rows that alternate sides and change width; a connecting line runs between them
- **shelf**: Store shelf: one hero product huge, then shelf rows of differently sized products

## Backgrounds that fit (CSS in ../backgrounds.md)

- **checker**: A small, low-contrast checkerboard.
- **dot-grid**: Small dots on a 24px grid, like engineering paper.
- **hatch**: Thin 45deg hatching, like an engraving or a print shop proof.
- **concentric**: Rings radiating from one corner in accent and secondary.
- **color-bands**: Sections alternate bg / surface / accent as full-bleed bands (set on sections, not body).

**Type scales:** perfect-fifth (1.5), golden (1.618)

**Densities:** regular, uneven

## Motion

Jumpy: shapes rotate or wiggle on hover, 200ms steps

## CSS starter

First palette (Memphis), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: memphis-80s / Memphis / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Rubik+Mono+One&family=Work+Sans:wght@400;700&display=swap");

:root {
  --bg: #FFF7E6;
  --surface: #F5EBD7;
  --text: #1A1A1A;
  --muted: #6B6B6B;
  --accent: #E8206F;
  --on-accent: #000000;
  --secondary: #00A896;
  --line: #CAC3B2;
  --font-display: "Rubik Mono One", Impact, "Arial Narrow Bold", sans-serif;
  --font-body: "Work Sans", "Avenir Next", "Segoe UI", sans-serif;
  --step--2: clamp(0.500rem, 0.656rem - 0.173vw, 0.615rem);
  --step--1: clamp(0.750rem, 0.796rem - 0.052vw, 0.784rem);
  --step-0: clamp(1.000rem, 0.956rem + 0.188vw, 1.125rem);
  --step-1: clamp(1.275rem, 1.130rem + 0.620vw, 1.688rem);
  --step-2: clamp(1.626rem, 1.307rem + 1.361vw, 2.531rem);
  --step-3: clamp(2.073rem, 1.466rem + 2.590vw, 3.797rem);
  --step-4: clamp(2.643rem, 1.568rem + 4.586vw, 5.695rem);
  --step-5: clamp(3.369rem, 1.548rem + 7.773vw, 8.543rem);
  --step-6: clamp(4.296rem, 1.297rem + 12.798vw, 12.814rem);
  --space-1: 0.25rem;
  --space-2: 0.5rem;
  --space-3: 1rem;
  --space-4: 1.5rem;
  --space-5: 2.5rem;
  --space-6: 4rem;
  --section: clamp(4rem, 8vw, 7rem);
  --measure: 68ch;
  --leading: 1.6;
  --radius: 0;
  --border: 3px solid var(--text);
  --shadow: 5px 5px 0 var(--secondary);
  --h-case: uppercase;
  --h-weight: 400;
  --h-tracking: 0.01em;
  --h-leading: 1.0;
}

*, *::before, *::after { box-sizing: border-box; }
html { background: var(--bg); color: var(--text); }
body { margin: 0; min-height: 100vh; font-family: var(--font-body); font-size: var(--step-0); line-height: var(--leading); }
h1, h2, h3, h4 { font-family: var(--font-display); font-weight: var(--h-weight); text-transform: var(--h-case);
  letter-spacing: var(--h-tracking); line-height: var(--h-leading); margin: 0 0 .4em; }
h1 { font-size: var(--step-4); }
h2 { font-size: var(--step-2); }
h3 { font-size: var(--step-1); }
small, .small { font-size: var(--step--1); }
p { max-width: var(--measure); }
a { color: inherit; text-decoration-color: var(--accent); text-underline-offset: .2em; }
::selection { background: var(--accent); color: var(--on-accent); }
:focus-visible { outline: 3px solid var(--accent); outline-offset: 3px; }
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation: none !important; transition: none !important; scroll-behavior: auto !important; } }

/* background system: checker (A small, low-contrast checkerboard.) */
body { background-color: var(--bg);
  background-image: conic-gradient(color-mix(in srgb, var(--secondary) 16%, transparent) 25%, transparent 0 50%,
    color-mix(in srgb, var(--secondary) 16%, transparent) 0 75%, transparent 0);
  background-size: 32px 32px; }
```
