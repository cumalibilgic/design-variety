# paper-handmade

> Notebook, zine, cut-and-paste collage.

**Best for:** blog, landing, portfolio, community

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Notebook | `#F6F0E0` | `#23231F` | `#D9381E` | `#2F6DB5` | 13.9:1 | 4.1:1 |
| Kraft | `#D9C3A0` | `#2A1F14` | `#A3201A` | `#2E4A7D` | 9.4:1 | 4.4:1 |
| Chalkboard | `#1F2A26` | `#F2F0E6` | `#FFD54A` | `#7DD3C0` | 13.0:1 | 10.5:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes light/dark; harmonies complementary, triadic, neutral-plus-one.

## Fonts (Google Fonts, with fallback)

- display **Caveat** (hand) + body **Courier Prime** (slab)
- display **Permanent Marker** (hand) + body **Libre Baskerville** (serif)
- display **Reenie Beanie** (hand) + body **Special Elite** (slab)
- display **Kalam** (hand) + body **Cardo** (serif)
- display **Gochi Hand** (hand) + body **Zilla Slab** (slab)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `4px 12px 6px 10px` |
| `border` | `2px solid var(--text)` |
| `shadow` | `3px 4px 0 rgba(0,0,0,.22)` |
| `h_case` | `none` |
| `h_weight` | `400` |
| `h_tracking` | `0` |
| `h_leading` | `1.0` |

## Rules (follow literally)

- Paper texture background, tape strips, pins, torn edges, doodles
- Mixed typefaces like a ransom note; hand-written annotations in the margins
- Slightly crooked layouts; items rotate -3..3 degrees and overlap
- Limited ink colors; highlighter-marker strokes behind key words
- Irregular border-radius to look hand-cut

## Signature ideas (pick one, use it 3+ times)

- Tape pieces (semi-transparent rotated rectangles) holding each card
- Highlighter strokes behind key words (linear-gradient background)
- Margin doodles / arrows with handwritten notes

## Components

- **button**: A hand-cut paper label with irregular radius and a marker underline; peels up on hover
- **card**: A paper scrap taped at one corner, rotated slightly, irregular edges
- **nav**: Handwritten tabs sticking out of a notebook edge
- **form**: Lines on ruled paper; the handwritten font for labels, typewriter font for input
- **table**: Hand-ruled table with slightly uneven lines; highlighter on the key row

**Voice:** Personal, first person, annotated; asides in the margins.

**Imagery:** Doodles, arrows, tape, scanned-looking textures (CSS only); no icon sets.

## Skeletons that fit (wireframes in ../skeletons.md)

- **overlap**: Overlapping layers: cards that overlap the hero and each other, slight rotation
- **long-column**: One long narrow column with oversized numbered sections (manifesto)
- **magazine-grid**: Magazine grid: one large lead story, mixed-size secondary items, dateline strip
- **timeline-spine**: Vertical spine with entries alternating sides, dates on the spine
- **zigzag-offset**: Staggered rows that alternate sides and change width; a connecting line runs between them
- **feed-columns**: Community feed: left rail, main feed with mixed post types, right sticky 'now' column

## Backgrounds that fit (CSS in ../backgrounds.md)

- **paper-grain**: Fine fractal noise over the ground, like uncoated paper.
- **ruled-margin**: Horizontal ruled lines on the body line-height plus a margin line.
- **dot-grid**: Small dots on a 24px grid, like engineering paper.

**Type scales:** perfect-fourth (1.333), perfect-fifth (1.5)

**Densities:** regular, uneven

## Motion

Playful: small rotations on hover, items 'peel' up 2px

## CSS starter

First palette (Notebook), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: paper-handmade / Notebook / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Caveat:wght@400;700&family=Courier+Prime:wght@400;700&display=swap");

:root {
  --bg: #F6F0E0;
  --surface: #ECE4D1;
  --text: #23231F;
  --muted: #686863;
  --accent: #D9381E;
  --on-accent: #FFFFFF;
  --secondary: #2F6DB5;
  --line: #C2BCAD;
  --font-display: "Caveat", "Segoe Print", "Bradley Hand", cursive;
  --font-body: "Courier Prime", Rockwell, "Courier New", serif;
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
  --radius: 4px 12px 6px 10px;
  --border: 2px solid var(--text);
  --shadow: 3px 4px 0 rgba(0,0,0,.22);
  --h-case: none;
  --h-weight: 400;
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

/* background system: paper-grain (Fine fractal noise over the ground, like uncoated paper.) */
body { background-color: var(--bg); background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .10 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
```
