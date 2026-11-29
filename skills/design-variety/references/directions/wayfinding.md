# wayfinding

> Airport / transit signage: color-coded zones, arrows, huge legible type.

**Best for:** tool, dashboard, landing, community, ecommerce

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Airport | `#141414` | `#F5F5F0` | `#FFC400` | `#00A66C` | 16.8:1 | 11.5:1 |
| Metro White | `#F4F4F1` | `#111111` | `#C24100` | `#007A5E` | 17.1:1 | 4.7:1 |
| Highway | `#00553A` | `#FFFFFF` | `#FFD23F` | `#8FD1B0` | 8.9:1 | 6.2:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes dark/light; harmonies neutral-plus-one, complementary; accent hues yellow, orange, green, teal, red.

## Fonts (Google Fonts, with fallback)

- display **Overpass** (sans) + body **Overpass** (sans)
- display **Barlow Condensed** (display-sans) + body **Barlow** (sans)
- display **Atkinson Hyperlegible** (sans) + body **Atkinson Hyperlegible** (sans)
- display **Big Shoulders Display** (display-sans) + body **Public Sans** (sans)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `6px` |
| `border` | `none` |
| `shadow` | `none` |
| `h_case` | `none` |
| `h_weight` | `700` |
| `h_tracking` | `0` |
| `h_leading` | `1.0` |

## Rules (follow literally)

- One message per panel, like a sign; arrows and short labels lead the eye
- Color-coded zones: each section has a letter code and its own color tab
- Huge legible type; small labels get +0.06em tracking; contrast always high
- Pictograms from simple SVG strokes, uniform 2.5px, rounded caps
- Flat plates with a small radius; no shadows, no textures

## Signature ideas (pick one, use it 3+ times)

- Arrow + label direction chips ('-> Gate B12' style) as navigation
- Zone codes (A, B, C) in colored squares marking each section
- A departures-board style status table with flip transitions

## Components

- **button**: A sign plate: arrow pictogram + verb, full-width on mobile
- **card**: A zone plate with letter code tab, one message, one arrow
- **nav**: Direction chips with arrows; current zone highlighted with its color
- **form**: Large fields with pictogram labels; step numbers like gate numbers
- **table**: Departures board: mono times, status column in accent

**Voice:** Instructional and calm; verbs first ('Go to', 'Check'); no jargon.

**Imagery:** Stroke pictograms and arrows only; consistent 2.5px strokes.

## Skeletons that fit (wireframes in ../skeletons.md)

- **dense-table**: Data table as the hero, KPIs as a thin strip above it (not KPI cards)
- **index-rows**: Index/table-of-contents: full-width list rows with hover reveal instead of cards
- **bands**: Full-bleed horizontal bands of alternating color, each with a different internal layout
- **rail-modules**: Narrow icon rail + modules of mixed sizes, each with its own header style
- **split**: Split screen: fixed left panel, scrolling right panel

## Backgrounds that fit (CSS in ../backgrounds.md)

- **flat**: One solid color. Character comes from type and layout, not the background.
- **color-bands**: Sections alternate bg / surface / accent as full-bleed bands (set on sections, not body).
- **duotone-split**: A hard-edged vertical split: one third secondary/accent field, two thirds ground.

**Type scales:** perfect-fourth (1.333), perfect-fifth (1.5)

**Densities:** regular, compact

## Motion

Flip-board: rows flip in with rotateX, 200ms steps

## CSS starter

First palette (Airport), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: wayfinding / Airport / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Overpass:wght@400;700&display=swap");

:root {
  --bg: #141414;
  --surface: #1E1E1E;
  --text: #F5F5F0;
  --muted: #83837F;
  --accent: #FFC400;
  --on-accent: #141414;
  --secondary: #00A66C;
  --line: #404040;
  --font-display: "Overpass", "Avenir Next", "Segoe UI", sans-serif;
  --font-body: "Overpass", "Avenir Next", "Segoe UI", sans-serif;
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
  --radius: 6px;
  --border: none;
  --shadow: none;
  --h-case: none;
  --h-weight: 700;
  --h-tracking: 0;
  --h-leading: 1.0;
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

/* background system: flat (One solid color. Character comes from type and layout, not the background.) */
body { background: var(--bg); }
```
