# newsprint

> Broadsheet newspaper: columns, rules, mastheads.

**Best for:** blog, landing, tool, community

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Broadsheet | `#E8E2D0` | `#1A1A1A` | `#B3261E` | `#6B6552` | 13.4:1 | 5.0:1 |
| Pink Paper | `#FFF1E5` | `#1A1A1A` | `#0F5499` | `#807973` | 15.7:1 | 6.9:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes light; harmonies neutral-plus-one, complementary; ground hues yellow, orange, crimson.

## Fonts (Google Fonts, with fallback)

- display **Old Standard TT** (serif) + body **Libre Franklin** (sans)
- display **UnifrakturCook** (blackletter) + body **Libre Baskerville** (serif)
- display **Abril Fatface** (display-serif) + body **Libre Franklin** (sans)
- display **Pirata One** (blackletter) + body **Vollkorn** (serif)
- display **Libre Caslon Text** (serif) + body **Chivo** (sans)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `0` |
| `border` | `1px solid var(--text)` |
| `shadow` | `none` |
| `h_case` | `none` |
| `h_weight` | `700` |
| `h_tracking` | `-0.01em` |
| `h_leading` | `1.05` |

## Rules (follow literally)

- Masthead with title, date, edition and a double rule underneath
- 3-5 column text with vertical column rules; justified text with hyphenation
- Headline hierarchy: kicker, headline, deck (subhead), byline
- Tiny type in sidebars: weather box, 'inside' index, classified-style ads
- Halftone / grayscale images with captions

## Signature ideas (pick one, use it 3+ times)

- A masthead with a blackletter or heavy-serif title and double rule
- A 'Today / Inside' index box in the sidebar
- Classified-ad-style bordered boxes for calls to action

## Components

- **button**: Classified-ad box: bordered, condensed caps, 'CALL NOW' style
- **card**: An article block: kicker, headline, deck, byline, column text
- **nav**: Section index under the masthead: NEWS | PRICES | LETTERS
- **form**: A 'clip this coupon' dashed box with lined fields
- **table**: Stock-listing style table: tiny type, dense, rules

**Voice:** Journalistic: headline, deck, then facts; third person.

**Imagery:** Grayscale halftone photos with captions; no icons.

## Skeletons that fit (wireframes in ../skeletons.md)

- **broadsheet**: Newspaper broadsheet: masthead, 4-5 text columns with vertical rules, boxed sidebar
- **magazine-grid**: Magazine grid: one large lead story, mixed-size secondary items, dateline strip
- **index-rows**: Index/table-of-contents: full-width list rows with hover reveal instead of cards
- **long-column**: One long narrow column with oversized numbered sections (manifesto)
- **feed-columns**: Community feed: left rail, main feed with mixed post types, right sticky 'now' column

## Backgrounds that fit (CSS in ../backgrounds.md)

- **paper-grain**: Fine fractal noise over the ground, like uncoated paper.
- **flat**: One solid color. Character comes from type and layout, not the background.
- **hatch**: Thin 45deg hatching, like an engraving or a print shop proof.

**Type scales:** perfect-fourth (1.333), augmented-fourth (1.414), golden (1.618)

**Densities:** compact, regular

## Motion

None; at most underline on link hover

## CSS starter

First palette (Broadsheet), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: newsprint / Broadsheet / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Old+Standard+TT:wght@400;700&family=Libre+Franklin:wght@400;700&display=swap");

:root {
  --bg: #E8E2D0;
  --surface: #DED7C1;
  --text: #1A1A1A;
  --muted: #5F5F5F;
  --accent: #B3261E;
  --on-accent: #E8E2D0;
  --secondary: #6B6552;
  --line: #B4AF9D;
  --font-display: "Old Standard TT", "Iowan Old Style", "Palatino Linotype", Georgia, serif;
  --font-body: "Libre Franklin", "Avenir Next", "Segoe UI", sans-serif;
  --step--2: clamp(0.633rem, 0.743rem - 0.122vw, 0.714rem);
  --step--1: clamp(0.844rem, 0.846rem - 0.002vw, 0.845rem);
  --step-0: clamp(1.000rem, 0.956rem + 0.188vw, 1.125rem);
  --step-1: clamp(1.183rem, 1.072rem + 0.475vw, 1.500rem);
  --step-2: clamp(1.400rem, 1.189rem + 0.900vw, 1.999rem);
  --step-3: clamp(1.656rem, 1.301rem + 1.515vw, 2.665rem);
  --step-4: clamp(1.960rem, 1.399rem + 2.392vw, 3.552rem);
  --step-5: clamp(2.318rem, 1.468rem + 3.630vw, 4.735rem);
  --step-6: clamp(2.743rem, 1.487rem + 5.361vw, 6.312rem);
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
  --border: 1px solid var(--text);
  --shadow: none;
  --h-case: none;
  --h-weight: 700;
  --h-tracking: -0.01em;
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

/* background system: paper-grain (Fine fractal noise over the ground, like uncoated paper.) */
body { background-color: var(--bg); background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .10 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
```
