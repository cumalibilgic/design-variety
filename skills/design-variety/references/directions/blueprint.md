# blueprint

> Technical drawing: grid paper, dimensions, annotations.

**Best for:** tool, dashboard, landing, blog

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Blueprint | `#0B2A5B` | `#E6F0FF` | `#FFD84D` | `#7FB2FF` | 12.2:1 | 10.1:1 |
| Cyanotype | `#0E3B5E` | `#EAF6FF` | `#9BE7FF` | `#5AA9D6` | 10.6:1 | 8.5:1 |
| Drafting | `#EAF1F8` | `#0B2A5B` | `#C8381A` | `#5B7FA6` | 12.3:1 | 4.6:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes dark/light; harmonies complementary, split-complementary; accent hues yellow, orange, red, teal; ground hues blue.

## Fonts (Google Fonts, with fallback)

- display **IBM Plex Mono** (mono) + body **IBM Plex Sans** (sans)
- display **Space Mono** (mono) + body **Space Grotesk** (sans)
- display **Martian Mono** (mono) + body **Chivo** (sans)
- display **Major Mono Display** (display-sans) + body **Public Sans** (sans)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `0` |
| `border` | `1px dashed color-mix(in srgb, var(--text) 70%, transparent)` |
| `shadow` | `none` |
| `h_case` | `uppercase` |
| `h_weight` | `400` |
| `h_tracking` | `0.06em` |
| `h_leading` | `1.15` |

## Rules (follow literally)

- Grid-paper background (two layered linear-gradients, 24px / 120px)
- Dashed outlines, dimension lines with arrows and measurements as labels
- Monospace labels like 'FIG. 3', 'REV. B', 'SCALE 1:2'
- Title block (bordered table) in a corner with project, date, version
- Single highlight color for annotations

## Signature ideas (pick one, use it 3+ times)

- A drawing title block in the bottom-right corner
- Dimension lines with arrowheads around key elements
- Registration crosshair marks at the page corners

## Components

- **button**: Dashed-outline rectangle with a 'REV' style tag; solid accent fill on hover
- **card**: A 'detail' drawing frame with FIG. number and a dimension line
- **nav**: Sheet index: 'SHEET 1/4 OVERVIEW' style tabs
- **form**: Title-block table cells as inputs; labels in tiny uppercase mono
- **table**: Drafting schedule table: thin lines, mono uppercase headers

**Voice:** Precise and annotated; spec-like statements with units and versions.

**Imagery:** Line drawings, dimension lines, exploded diagrams in SVG strokes.

## Skeletons that fit (wireframes in ../skeletons.md)

- **dense-table**: Data table as the hero, KPIs as a thin strip above it (not KPI cards)
- **rail-modules**: Narrow icon rail + modules of mixed sizes, each with its own header style
- **split**: Split screen: fixed left panel, scrolling right panel
- **canvas-workspace**: App workspace: top toolbar, layers panel left, canvas center, inspector right
- **sidebar-doc**: Persistent left table-of-contents sidebar, reading column, notes in the right margin

## Backgrounds that fit (CSS in ../backgrounds.md)

- **line-grid**: Two layered grids (24px minor, 120px major), blueprint style.
- **dot-grid**: Small dots on a 24px grid, like engineering paper.
- **flat**: One solid color. Character comes from type and layout, not the background.

**Type scales:** major-third (1.25), perfect-fourth (1.333)

**Densities:** compact, regular

## Motion

Line-draw: stroke-dashoffset animations on SVG, 600ms

## CSS starter

First palette (Blueprint), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: blueprint / Blueprint / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;700&family=IBM+Plex+Sans:wght@400;700&display=swap");

:root {
  --bg: #0B2A5B;
  --surface: #0D3472;
  --text: #E6F0FF;
  --muted: #919AA8;
  --accent: #FFD84D;
  --on-accent: #0B2A5B;
  --secondary: #7FB2FF;
  --line: #3B5C91;
  --font-display: "IBM Plex Mono", ui-monospace, "Cascadia Code", Menlo, Consolas, monospace;
  --font-body: "IBM Plex Sans", "Avenir Next", "Segoe UI", sans-serif;
  --step--2: clamp(0.720rem, 0.791rem - 0.079vw, 0.773rem);
  --step--1: clamp(0.879rem, 0.872rem + 0.031vw, 0.900rem);
  --step-0: clamp(1.000rem, 0.956rem + 0.188vw, 1.125rem);
  --step-1: clamp(1.137rem, 1.043rem + 0.404vw, 1.406rem);
  --step-2: clamp(1.294rem, 1.131rem + 0.697vw, 1.758rem);
  --step-3: clamp(1.472rem, 1.216rem + 1.090vw, 2.197rem);
  --step-4: clamp(1.674rem, 1.297rem + 1.611vw, 2.747rem);
  --step-5: clamp(1.904rem, 1.366rem + 2.297vw, 3.433rem);
  --step-6: clamp(2.166rem, 1.418rem + 3.193vw, 4.292rem);
  --space-1: 0.1875rem;
  --space-2: 0.375rem;
  --space-3: 0.75rem;
  --space-4: 1.125rem;
  --space-5: 1.875rem;
  --space-6: 3rem;
  --section: clamp(2rem, 4vw, 3.5rem);
  --measure: 80ch;
  --leading: 1.45;
  --radius: 0;
  --border: 1px dashed color-mix(in srgb, var(--text) 70%, transparent);
  --shadow: none;
  --h-case: uppercase;
  --h-weight: 400;
  --h-tracking: 0.06em;
  --h-leading: 1.15;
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

/* background system: line-grid (Two layered grids (24px minor, 120px major), blueprint style.) */
body { background-color: var(--bg);
  background-image:
    linear-gradient(color-mix(in srgb, var(--text) 14%, transparent) 1px, transparent 1px),
    linear-gradient(90deg, color-mix(in srgb, var(--text) 14%, transparent) 1px, transparent 1px),
    linear-gradient(color-mix(in srgb, var(--text) 6%, transparent) 1px, transparent 1px),
    linear-gradient(90deg, color-mix(in srgb, var(--text) 6%, transparent) 1px, transparent 1px);
  background-size: 120px 120px, 120px 120px, 24px 24px, 24px 24px; }
```
