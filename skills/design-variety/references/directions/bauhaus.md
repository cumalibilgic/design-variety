# bauhaus

> Primary shapes, strong diagonals, poster composition.

**Best for:** landing, portfolio, community, blog

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Bauhaus | `#F2EBDD` | `#111111` | `#E63A2E` | `#F2B705` | 15.9:1 | 3.5:1 |
| Primary Blue | `#F4EFE3` | `#0F1B3D` | `#1B4DB3` | `#E63A2E` | 14.7:1 | 6.6:1 |
| Black Field | `#111111` | `#F2EBDD` | `#F2B705` | `#E63A2E` | 15.9:1 | 10.4:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes light/dark; harmonies triadic, complementary; accent hues red, crimson, yellow, orange, blue.

## Fonts (Google Fonts, with fallback)

- display **Jost** (sans) + body **Jost** (sans)
- display **Josefin Sans** (sans) + body **Josefin Sans** (sans)
- display **League Spartan** (sans) + body **Outfit** (sans)
- display **Kanit** (sans) + body **Work Sans** (sans)
- display **Epilogue** (sans) + body **Epilogue** (sans)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `0` |
| `border` | `3px solid var(--text)` |
| `shadow` | `none` |
| `h_case` | `uppercase` |
| `h_weight` | `700` |
| `h_tracking` | `0.02em` |
| `h_leading` | `0.95` |

## Rules (follow literally)

- Red / yellow / blue with black and cream; flat fills only
- Circles, triangles and squares as layout anchors, large and cropped by the edge
- Rotated or vertical text; strong diagonals
- Asymmetric balance; elements bleed off the viewport
- Geometric sans only, tight leading

## Signature ideas (pick one, use it 3+ times)

- A large cropped circle + triangle composition in the hero
- Vertical rotated section labels (writing-mode: vertical-rl)
- Diagonal section dividers via clip-path

## Components

- **button**: Solid primary-color rectangle or circle; label uppercase; no shadow
- **card**: A colored geometric field (square/circle) with text overprinted at an angle
- **nav**: Vertical text labels or a stacked list beside a big shape
- **form**: Thick black underline fields; a circle as the submit button
- **table**: Black rules, a primary-color header band

**Voice:** Declarative, manifesto-like; short nouns and verbs.

**Imagery:** Pure geometry: circles, triangles, squares, cropped by the viewport edge.

## Skeletons that fit (wireframes in ../skeletons.md)

- **poster**: Poster composition: one huge headline, tiny supporting text, big empty space
- **asym-grid**: Asymmetric 12-col grid; hero text spans 8 cols, offset right, small note bottom-left
- **overlap**: Overlapping layers: cards that overlap the hero and each other, slight rotation
- **bands**: Full-bleed horizontal bands of alternating color, each with a different internal layout
- **zigzag-offset**: Staggered rows that alternate sides and change width; a connecting line runs between them

## Backgrounds that fit (CSS in ../backgrounds.md)

- **flat**: One solid color. Character comes from type and layout, not the background.
- **duotone-split**: A hard-edged vertical split: one third secondary/accent field, two thirds ground.
- **concentric**: Rings radiating from one corner in accent and secondary.
- **color-bands**: Sections alternate bg / surface / accent as full-bleed bands (set on sections, not body).

**Type scales:** perfect-fifth (1.5), golden (1.618), octave (2.0)

**Densities:** regular, uneven

## Motion

Geometric: shapes slide in on a straight line, 300ms linear/ease-out

## CSS starter

First palette (Bauhaus), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: bauhaus / Bauhaus / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Jost:wght@400;700&display=swap");

:root {
  --bg: #F2EBDD;
  --surface: #E8DFCF;
  --text: #111111;
  --muted: #666666;
  --accent: #E63A2E;
  --on-accent: #111111;
  --secondary: #F2B705;
  --line: #BEB7AA;
  --font-display: "Jost", "Avenir Next", "Segoe UI", sans-serif;
  --font-body: "Jost", "Avenir Next", "Segoe UI", sans-serif;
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
  --shadow: none;
  --h-case: uppercase;
  --h-weight: 700;
  --h-tracking: 0.02em;
  --h-leading: 0.95;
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

/* background system: flat (One solid color. Character comes from type and layout, not the background.) */
body { background: var(--bg); }
```
