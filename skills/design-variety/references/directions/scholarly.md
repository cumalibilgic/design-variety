# scholarly

> Academic paper / research journal: footnotes, figures, calm authority.

**Best for:** blog, landing, tool, portfolio, community

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Journal | `#FFFEF8` | `#1A1A1A` | `#9E1B32` | `#5B6770` | 17.2:1 | 7.8:1 |
| Archive | `#F1ECE1` | `#22201C` | `#1F5C4A` | `#8C7B5E` | 13.8:1 | 6.6:1 |
| Night Reading | `#15171A` | `#E6E1D6` | `#D9A441` | `#5C636B` | 13.8:1 | 8.0:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes light/dark; harmonies neutral-plus-one, monochrome; accent hues crimson, red, green, teal, olive.

## Fonts (Google Fonts, with fallback)

- display **Newsreader** (serif) + body **Newsreader** (serif)
- display **EB Garamond** (serif) + body **Source Sans 3** (sans)
- display **Crimson Pro** (serif) + body **IBM Plex Sans** (sans)
- display **Source Serif 4** (serif) + body **Source Serif 4** (serif)
- display **Literata** (serif) + body **Martian Mono** (mono)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `0` |
| `border` | `1px solid color-mix(in srgb, var(--text) 30%, transparent)` |
| `shadow` | `none` |
| `h_case` | `none` |
| `h_weight` | `700` |
| `h_tracking` | `0` |
| `h_leading` | `1.15` |

## Rules (follow literally)

- One readable measure (62-70ch) with sidenotes in the margin on desktop
- Numbered sections (1, 1.1, 1.2), figure captions 'Fig. 2 -', footnote markers
- An abstract box at the top; small caps for authors and labels
- Tables with booktabs-style rules (top, mid, bottom), no vertical lines
- Ink only; the accent is for links and citation markers

## Signature ideas (pick one, use it 3+ times)

- Margin sidenotes aligned with the line that references them
- Fig./Table numbering with a caption under every visual
- A 'Cite this page' block with a copy button

## Components

- **button**: Small-caps text link with a superscript arrow; primary as a bordered rectangle
- **card**: No cards: numbered sections, abstract box, figure frames with captions
- **nav**: Table of contents with section numbers
- **form**: Plain labeled fields in a two-column definition list
- **table**: Booktabs: thick top and bottom rule, thin mid rule, no verticals

**Voice:** Precise, measured, evidence first; numbers with sources.

**Imagery:** Charts and diagrams as figures with captions; no decorative illustration.

## Skeletons that fit (wireframes in ../skeletons.md)

- **sidebar-doc**: Persistent left table-of-contents sidebar, reading column, notes in the right margin
- **long-column**: One long narrow column with oversized numbered sections (manifesto)
- **index-rows**: Index/table-of-contents: full-width list rows with hover reveal instead of cards
- **book-spread**: Two-page book spread: left page is a big numeral or image, right page is text
- **timeline-spine**: Vertical spine with entries alternating sides, dates on the spine

## Backgrounds that fit (CSS in ../backgrounds.md)

- **flat**: One solid color. Character comes from type and layout, not the background.
- **paper-grain**: Fine fractal noise over the ground, like uncoated paper.
- **ruled-margin**: Horizontal ruled lines on the body line-height plus a margin line.

**Type scales:** minor-third (1.2), major-third (1.25), perfect-fourth (1.333)

**Densities:** regular, airy

## Motion

None beyond footnote highlight on hover/target

## CSS starter

First palette (Journal), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: scholarly / Journal / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Newsreader:wght@400;700&display=swap");

:root {
  --bg: #FFFEF8;
  --surface: #F4F2EB;
  --text: #1A1A1A;
  --muted: #717171;
  --accent: #9E1B32;
  --on-accent: #FFFEF8;
  --secondary: #5B6770;
  --line: #CAC9C4;
  --font-display: "Newsreader", "Iowan Old Style", "Palatino Linotype", Georgia, serif;
  --font-body: "Newsreader", "Iowan Old Style", "Palatino Linotype", Georgia, serif;
  --step--2: clamp(0.781rem, 0.822rem - 0.046vw, 0.812rem);
  --step--1: clamp(0.901rem, 0.888rem + 0.055vw, 0.938rem);
  --step-0: clamp(1.000rem, 0.956rem + 0.188vw, 1.125rem);
  --step-1: clamp(1.110rem, 1.025rem + 0.361vw, 1.350rem);
  --step-2: clamp(1.232rem, 1.096rem + 0.583vw, 1.620rem);
  --step-3: clamp(1.368rem, 1.165rem + 0.866vw, 1.944rem);
  --step-4: clamp(1.518rem, 1.231rem + 1.224vw, 2.333rem);
  --step-5: clamp(1.685rem, 1.293rem + 1.674vw, 2.799rem);
  --step-6: clamp(1.870rem, 1.346rem + 2.237vw, 3.359rem);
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
  --border: 1px solid color-mix(in srgb, var(--text) 30%, transparent);
  --shadow: none;
  --h-case: none;
  --h-weight: 700;
  --h-tracking: 0;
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

/* background system: flat (One solid color. Character comes from type and layout, not the background.) */
body { background: var(--bg); }
```
