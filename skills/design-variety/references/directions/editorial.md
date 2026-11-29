# editorial

> Magazine / newspaper. Typography is the design.

**Best for:** blog, landing, portfolio, ecommerce

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Newsprint | `#F4F1EA` | `#161616` | `#D7261E` | `#8A8678` | 16.0:1 | 4.4:1 |
| Ink Night | `#121212` | `#EDE8DC` | `#E8B04B` | `#6F6A5E` | 15.3:1 | 9.6:1 |
| Cream & Forest | `#FBF7EE` | `#1B2A22` | `#2F6B4F` | `#9A8F78` | 14.0:1 | 5.9:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes light/dark; harmonies neutral-plus-one, analogous, monochrome.

## Fonts (Google Fonts, with fallback)

- display **Fraunces** (serif) + body **Instrument Sans** (sans)
- display **Playfair Display** (serif) + body **Source Sans 3** (sans)
- display **Instrument Serif** (display-serif) + body **Geist** (sans)
- display **DM Serif Display** (display-serif) + body **DM Sans** (sans)
- display **Newsreader** (serif) + body **Familjen Grotesk** (sans)
- display **Libre Caslon Display** (display-serif) + body **Karla** (sans)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `0` |
| `border` | `1px solid var(--text)` |
| `shadow` | `none` |
| `h_case` | `none` |
| `h_weight` | `700` |
| `h_tracking` | `-0.02em` |
| `h_leading` | `1.02` |

## Rules (follow literally)

- Large serif display, hairline rules (1px) between sections, never boxes
- Multi-column body text on desktop, drop caps, small-caps kickers, pull quotes
- Generous asymmetric margins; numbered sections and datelines
- Almost no color: ink, paper, one accent used sparingly for kickers and links
- Images get captions and credits like a real publication

## Signature ideas (pick one, use it 3+ times)

- A drop cap on the first paragraph of each section
- Oversized pull quotes breaking the column grid
- A dateline / issue-number strip at the top (No. 14 - Winter 2026)
- Italic accent words inside otherwise roman headlines

## Components

- **button**: Text link with a 1px underline that thickens on hover, or a small-caps label with an arrow; no filled pills
- **card**: No cards: stories separated by hairline rules with kicker, headline, deck, byline
- **nav**: Section names in small caps across a thin rule under the masthead
- **form**: Single underline inputs, serif placeholder in italic, button as a small-caps text link
- **table**: Horizontal hairlines only, old-style numerals, caption above in small caps

**Voice:** Considered and literary; long-form headlines with a twist, decks that explain.

**Imagery:** Photography with captions and credits; no icons; ornaments are typographic (section signs, rules).

## Skeletons that fit (wireframes in ../skeletons.md)

- **magazine-grid**: Magazine grid: one large lead story, mixed-size secondary items, dateline strip
- **long-column**: One long narrow column with oversized numbered sections (manifesto)
- **asym-grid**: Asymmetric 12-col grid; hero text spans 8 cols, offset right, small note bottom-left
- **book-spread**: Two-page book spread: left page is a big numeral or image, right page is text
- **sidebar-doc**: Persistent left table-of-contents sidebar, reading column, notes in the right margin

## Backgrounds that fit (CSS in ../backgrounds.md)

- **flat**: One solid color. Character comes from type and layout, not the background.
- **paper-grain**: Fine fractal noise over the ground, like uncoated paper.
- **tonal-fade**: A barely visible vertical fade from bg to surface (same hue). Depth without a 'gradient look'.

**Type scales:** perfect-fourth (1.333), augmented-fourth (1.414), golden (1.618)

**Densities:** airy, regular, uneven

## Motion

Subtle; underline reveals on links, one gentle fade on load

## CSS starter

First palette (Newsprint), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: editorial / Newsprint / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Fraunces:wght@400;700&family=Instrument+Sans:wght@400;700&display=swap");

:root {
  --bg: #F4F1EA;
  --surface: #E9E5DD;
  --text: #161616;
  --muted: #696969;
  --accent: #D7261E;
  --on-accent: #FFFFFF;
  --secondary: #8A8678;
  --line: #C0BDB6;
  --font-display: "Fraunces", "Iowan Old Style", "Palatino Linotype", Georgia, serif;
  --font-body: "Instrument Sans", "Avenir Next", "Segoe UI", sans-serif;
  --step--2: clamp(0.633rem, 0.743rem - 0.122vw, 0.714rem);
  --step--1: clamp(0.844rem, 0.846rem - 0.002vw, 0.845rem);
  --step-0: clamp(1.000rem, 0.956rem + 0.188vw, 1.125rem);
  --step-1: clamp(1.183rem, 1.072rem + 0.475vw, 1.500rem);
  --step-2: clamp(1.400rem, 1.189rem + 0.900vw, 1.999rem);
  --step-3: clamp(1.656rem, 1.301rem + 1.515vw, 2.665rem);
  --step-4: clamp(1.960rem, 1.399rem + 2.392vw, 3.552rem);
  --step-5: clamp(2.318rem, 1.468rem + 3.630vw, 4.735rem);
  --step-6: clamp(2.743rem, 1.487rem + 5.361vw, 6.312rem);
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
  --border: 1px solid var(--text);
  --shadow: none;
  --h-case: none;
  --h-weight: 700;
  --h-tracking: -0.02em;
  --h-leading: 1.02;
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
