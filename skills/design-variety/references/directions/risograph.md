# risograph

> Risograph print: two spot inks, overprint, misregistration, grain.

**Best for:** landing, portfolio, community, ecommerce, blog

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Fluoro Pink | `#F4EFE6` | `#1C1B1A` | `#D63B72` | `#00A95C` | 15.0:1 | 3.9:1 |
| Sunflower | `#FFF6D6` | `#1F1A17` | `#C8401A` | `#3255A4` | 15.9:1 | 4.6:1 |
| Night Riso | `#1B1A1F` | `#F2ECE0` | `#FF48B0` | `#FFE800` | 14.7:1 | 5.6:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes light/dark; harmonies complementary, split-complementary, triadic; accent hues pink, crimson, orange, teal, green, yellow.

## Fonts (Google Fonts, with fallback)

- display **Bricolage Grotesque** (sans) + body **Karla** (sans)
- display **Darker Grotesque** (sans) + body **Space Mono** (mono)
- display **Anybody** (sans) + body **Work Sans** (sans)
- display **Syne** (sans) + body **Epilogue** (sans)
- display **Bowlby One** (display-sans) + body **Courier Prime** (slab)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `0` |
| `border` | `none` |
| `shadow` | `none` |
| `h_case` | `none` |
| `h_weight` | `700` |
| `h_tracking` | `-0.03em` |
| `h_leading` | `0.9` |

## Rules (follow literally)

- Two (max three) spot inks; overlapping shapes use mix-blend-mode: multiply to make a third color
- Slight misregistration: the headline has a copy in the second ink offset by 2-3px
- Grain over flat fills; halftone is the only gradient allowed
- Chunky grotesque display at huge sizes; small monospace or plain captions
- Shapes cut like stencils; imperfect alignment is intentional

## Signature ideas (pick one, use it 3+ times)

- Misregistered headline: second-ink copy offset by 3px with multiply blend
- Overprinted circles / blobs producing a third color where they overlap
- Halftone strip fading at the edge of each section

## Components

- **button**: Flat ink block with a misregistered second-ink shadow (offset, multiply)
- **card**: Ink shape (circle, arch, stencil) with text overprinted
- **nav**: Plain words in ink color; active one has a second-ink blob behind
- **form**: Thick ink underline fields; submit is a stencil-cut block
- **table**: Ink rules, second-ink header band with multiply

**Voice:** Indie and direct; zine-like headlines, small-print jokes.

**Imagery:** Overprinted shapes, halftone photos in one ink, stencil cut-outs.

## Skeletons that fit (wireframes in ../skeletons.md)

- **overlap**: Overlapping layers: cards that overlap the hero and each other, slight rotation
- **poster**: Poster composition: one huge headline, tiny supporting text, big empty space
- **marquee-grid**: A giant running marquee as the hero, then a dense uneven grid
- **magazine-grid**: Magazine grid: one large lead story, mixed-size secondary items, dateline strip
- **zigzag-offset**: Staggered rows that alternate sides and change width; a connecting line runs between them

## Backgrounds that fit (CSS in ../backgrounds.md)

- **paper-grain**: Fine fractal noise over the ground, like uncoated paper.
- **halftone**: Accent halftone dots that fade out across the top of the page.
- **hatch**: Thin 45deg hatching, like an engraving or a print shop proof.

**Type scales:** perfect-fifth (1.5), golden (1.618), octave (2.0)

**Densities:** regular, uneven

## Motion

Minimal; ink layers slide 3px into register on hover (200ms)

## CSS starter

First palette (Fluoro Pink), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: risograph / Fluoro Pink / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@400;700&family=Karla:wght@400;700&display=swap");

:root {
  --bg: #F4EFE6;
  --surface: #E9E3D9;
  --text: #1C1B1A;
  --muted: #696867;
  --accent: #D63B72;
  --on-accent: #000000;
  --secondary: #00A95C;
  --line: #C0BBB2;
  --font-display: "Bricolage Grotesque", "Avenir Next", "Segoe UI", sans-serif;
  --font-body: "Karla", "Avenir Next", "Segoe UI", sans-serif;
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
  --border: none;
  --shadow: none;
  --h-case: none;
  --h-weight: 700;
  --h-tracking: -0.03em;
  --h-leading: 0.9;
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

/* background system: paper-grain (Fine fractal noise over the ground, like uncoated paper.) */
body { background-color: var(--bg); background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .10 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
```
