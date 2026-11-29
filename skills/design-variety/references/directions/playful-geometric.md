# playful-geometric

> Bold shapes, stickers, toy-like energy.

**Best for:** landing, community, game, ecommerce, tool

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Sunny | `#FFF1C9` | `#1F1A3D` | `#E8431F` | `#3D5AFE` | 14.7:1 | 3.6:1 |
| Candy | `#FFE3EC` | `#2B1B3D` | `#D61F69` | `#00B8A9` | 13.2:1 | 4.1:1 |
| Night Toy | `#1B1535` | `#FFF4E0` | `#FFC93C` | `#FF5C8A` | 16.0:1 | 11.3:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes light/dark; harmonies triadic, complementary, split-complementary.

## Fonts (Google Fonts, with fallback)

- display **Fredoka** (sans) + body **Figtree** (sans)
- display **Baloo 2** (sans) + body **Quicksand** (sans)
- display **Rubik** (sans) + body **Rubik** (sans)
- display **Titan One** (display-sans) + body **Lexend** (sans)
- display **Chewy** (display-sans) + body **Mulish** (sans)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `20px` |
| `border` | `3px solid var(--text)` |
| `shadow` | `4px 4px 0 var(--text)` |
| `h_case` | `none` |
| `h_weight` | `700` |
| `h_tracking` | `0` |
| `h_leading` | `1.05` |

## Rules (follow literally)

- Big flat color blocks; circles, pills and blobs as layout shapes
- Thick outlines and hard offset shadows, slight rotations (-2 to 3deg) on cards
- Rounded chunky display font, bouncy cubic-bezier easing
- Stickers, badges and hand-drawn squiggles as decoration
- Friendly, jokey microcopy

## Signature ideas (pick one, use it 3+ times)

- Round sticker badges rotated on corners ('New!', '100% fun')
- Squiggle SVG underline under key words
- Buttons that wobble on hover

## Components

- **button**: Chunky pill with 3px outline and hard shadow; wobbles on hover, squashes on press
- **card**: Outlined blob or rounded block, rotated -2..3deg, each a different palette color
- **nav**: Pill tabs with outlines; the active one is filled and slightly rotated
- **form**: Big rounded inputs with 3px outlines; success shows a sticker
- **table**: Rounded outlined container, zebra rows in tinted palette colors

**Voice:** Cheerful and jokey; short exclamations allowed; speak to the user as 'you'.

**Imagery:** Simple SVG blobs, circles, squiggles and stickers; no stock photos, no emoji icons.

## Skeletons that fit (wireframes in ../skeletons.md)

- **overlap**: Overlapping layers: cards that overlap the hero and each other, slight rotation
- **bands**: Full-bleed horizontal bands of alternating color, each with a different internal layout
- **bento**: Bento grid with deliberately unequal tiles (never a uniform card grid)
- **zigzag-offset**: Staggered rows that alternate sides and change width; a connecting line runs between them
- **hud-frame**: Full-bleed scene with a heads-up display: content in the four corners and edges

## Backgrounds that fit (CSS in ../backgrounds.md)

- **color-bands**: Sections alternate bg / surface / accent as full-bleed bands (set on sections, not body).
- **dot-grid**: Small dots on a 24px grid, like engineering paper.
- **checker**: A small, low-contrast checkerboard.
- **sunburst**: Conic rays from a point above the hero, very low contrast.

**Type scales:** perfect-fourth (1.333), perfect-fifth (1.5)

**Densities:** regular, uneven

## Motion

Bouncy: cubic-bezier(.34,1.56,.64,1), 250-400ms

## CSS starter

First palette (Sunny), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: playful-geometric / Sunny / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Fredoka:wght@400;700&family=Figtree:wght@400;700&display=swap");

:root {
  --bg: #FFF1C9;
  --surface: #F6E5B5;
  --text: #1F1A3D;
  --muted: #67648D;
  --accent: #E8431F;
  --on-accent: #000000;
  --secondary: #3D5AFE;
  --line: #CABD96;
  --font-display: "Fredoka", "Avenir Next", "Segoe UI", sans-serif;
  --font-body: "Figtree", "Avenir Next", "Segoe UI", sans-serif;
  --step--2: clamp(0.633rem, 0.743rem - 0.122vw, 0.714rem);
  --step--1: clamp(0.844rem, 0.846rem - 0.002vw, 0.845rem);
  --step-0: clamp(1.000rem, 0.956rem + 0.188vw, 1.125rem);
  --step-1: clamp(1.183rem, 1.072rem + 0.475vw, 1.500rem);
  --step-2: clamp(1.400rem, 1.189rem + 0.900vw, 1.999rem);
  --step-3: clamp(1.656rem, 1.301rem + 1.515vw, 2.665rem);
  --step-4: clamp(1.960rem, 1.399rem + 2.392vw, 3.552rem);
  --step-5: clamp(2.318rem, 1.468rem + 3.630vw, 4.735rem);
  --step-6: clamp(2.743rem, 1.487rem + 5.361vw, 6.312rem);
  --space-1: 0.25rem;
  --space-2: 0.5rem;
  --space-3: 1rem;
  --space-4: 1.5rem;
  --space-5: 2.5rem;
  --space-6: 4rem;
  --section: clamp(4rem, 8vw, 7rem);
  --measure: 68ch;
  --leading: 1.6;
  --radius: 20px;
  --border: 3px solid var(--text);
  --shadow: 4px 4px 0 var(--text);
  --h-case: none;
  --h-weight: 700;
  --h-tracking: 0;
  --h-leading: 1.05;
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

/* background system: color-bands (Sections alternate bg / surface / accent as full-bleed bands (set on sections, not body).) */
body { background: var(--bg); }
main > section:nth-of-type(3n+2) { background: var(--surface); }
main > section:nth-of-type(3n) { background: var(--accent); color: var(--on-accent); }
```
