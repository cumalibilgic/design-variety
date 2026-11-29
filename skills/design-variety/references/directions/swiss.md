# swiss

> International Typographic Style. Grid, hierarchy, objectivity.

**Best for:** landing, dashboard, tool, portfolio

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Swiss Red | `#F5F5F0` | `#111111` | `#E10600` | `#767676` | 17.3:1 | 4.5:1 |
| White Blue | `#FFFFFF` | `#0A0A0A` | `#0047FF` | `#7A7A7A` | 19.8:1 | 6.3:1 |
| Night Swiss | `#0E0E0E` | `#F2F2F2` | `#FF4D00` | `#8A8A8A` | 17.2:1 | 5.8:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes light/dark; harmonies neutral-plus-one, complementary.

## Fonts (Google Fonts, with fallback)

- display **Archivo** (sans) + body **Archivo** (sans)
- display **Hanken Grotesk** (sans) + body **Hanken Grotesk** (sans)
- display **Schibsted Grotesk** (sans) + body **Schibsted Grotesk** (sans)
- display **Instrument Sans** (sans) + body **Instrument Sans** (sans)
- display **Geist** (sans) + body **Geist** (sans)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `0` |
| `border` | `1px solid var(--text)` |
| `shadow` | `none` |
| `h_case` | `none` |
| `h_weight` | `700` |
| `h_tracking` | `-0.04em` |
| `h_leading` | `0.92` |

## Rules (follow literally)

- Strict 12-column grid; flush-left, ragged-right text; every element aligns to the grid
- One type family, only 3 sizes, with a huge jump between them
- Flat color only; the accent appears in at most one block per screen
- Thin rules and big numerals are the only ornaments
- No shadows, no radius, no decoration

## Signature ideas (pick one, use it 3+ times)

- Giant numerals (8-14rem) as section markers
- A single accent-colored block that anchors each screen
- Visible column-grid overlay toggled with the 'g' key
- Rotated 90deg running headers along the left edge

## Components

- **button**: Flat rectangle in accent or text color, label flush-left with an arrow at the far right
- **card**: Grid cells divided by 1px rules; content aligned to the cell's top-left
- **nav**: Two or three plain words aligned to grid columns, no background
- **form**: Labels in the left column, inputs in the right columns, 1px bottom border only
- **table**: Generous row height, 1px rules, numbers right-aligned in tabular figures

**Voice:** Objective and factual; numbers and nouns, no exclamation marks.

**Imagery:** Flat geometric figures or cropped black-and-white photography; no icons.

## Skeletons that fit (wireframes in ../skeletons.md)

- **asym-grid**: Asymmetric 12-col grid; hero text spans 8 cols, offset right, small note bottom-left
- **dense-table**: Data table as the hero, KPIs as a thin strip above it (not KPI cards)
- **split**: Split screen: fixed left panel, scrolling right panel
- **index-rows**: Index/table-of-contents: full-width list rows with hover reveal instead of cards
- **sidebar-doc**: Persistent left table-of-contents sidebar, reading column, notes in the right margin

## Backgrounds that fit (CSS in ../backgrounds.md)

- **flat**: One solid color. Character comes from type and layout, not the background.
- **line-grid**: Two layered grids (24px minor, 120px major), blueprint style.
- **duotone-split**: A hard-edged vertical split: one third secondary/accent field, two thirds ground.

**Type scales:** perfect-fifth (1.5), golden (1.618), octave (2.0)

**Densities:** regular, compact, airy

## Motion

None or a single 150ms opacity transition

## CSS starter

First palette (Swiss Red), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: swiss / Swiss Red / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Archivo:wght@400;700&display=swap");

:root {
  --bg: #F5F5F0;
  --surface: #E9E9E4;
  --text: #111111;
  --muted: #6A6A6A;
  --accent: #E10600;
  --on-accent: #F5F5F0;
  --secondary: #767676;
  --line: #C1C1BC;
  --font-display: "Archivo", "Avenir Next", "Segoe UI", sans-serif;
  --font-body: "Archivo", "Avenir Next", "Segoe UI", sans-serif;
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
  --border: 1px solid var(--text);
  --shadow: none;
  --h-case: none;
  --h-weight: 700;
  --h-tracking: -0.04em;
  --h-leading: 0.92;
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
