# brutalist

> Raw, blunt, honest. Looks like a printed tool, not a startup.

**Best for:** landing, tool, portfolio, blog, community

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Raw Paper | `#F2F0E6` | `#111111` | `#FF3B00` | `#0038FF` | 16.5:1 | 3.1:1 |
| Hazard | `#FFE600` | `#000000` | `#D00000` | `#000000` | 16.6:1 | 4.5:1 |
| Concrete | `#D9D9D6` | `#0A0A0A` | `#E4002B` | `#0A0A0A` | 14.0:1 | 3.4:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes light/dark; harmonies neutral-plus-one, complementary, tinted-ground.

## Fonts (Google Fonts, with fallback)

- display **Space Grotesk** (sans) + body **JetBrains Mono** (mono)
- display **Archivo Black** (display-sans) + body **IBM Plex Mono** (mono)
- display **Bricolage Grotesque** (sans) + body **Space Mono** (mono)
- display **Dela Gothic One** (display-sans) + body **Martian Mono** (mono)
- display **Anton** (display-sans) + body **Courier Prime** (slab)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `0` |
| `border` | `3px solid var(--text)` |
| `shadow` | `6px 6px 0 var(--text)` |
| `h_case` | `uppercase` |
| `h_weight` | `700` |
| `h_tracking` | `-0.02em` |
| `h_leading` | `0.95` |

## Rules (follow literally)

- Thick 2-4px solid borders on every container; hard offset shadows only, never blur
- Zero radius everywhere; if a radius appears it is one deliberate value, used everywhere
- Headlines huge and uppercase; body in monospace; leading tight
- Expose the structure: visible grid lines, labels like [01], raw HTML-feeling links
- No gradients, no opacity tricks, no glass

## Signature ideas (pick one, use it 3+ times)

- Buttons that physically shift (translate 4px) as their shadow collapses on press
- Bracketed index numbers [01] [02] as the recurring graphic motif
- A raw marquee strip with hard borders
- Visible HTML-ish labels (<section>, href=) printed next to blocks

## Components

- **button**: Rectangular, 3px border, hard offset shadow; on :active translate(4px,4px) and drop the shadow
- **card**: Not a card: a bordered block with a [NN] label in the corner and no padding inside the border's top-left
- **nav**: Bordered strip of plain links separated by vertical rules; current page in inverted colors
- **form**: Thick-bordered inputs, monospace labels ABOVE in uppercase, error text in accent with '!' prefix
- **table**: Full grid lines, header in inverted colors, monospace cells

**Voice:** Blunt, short, a bit funny. Sentences under 10 words. No marketing adjectives.

**Imagery:** No icons. Use [NN] numbers, arrows (->), raw photos with thick borders, or nothing.

## Skeletons that fit (wireframes in ../skeletons.md)

- **asym-grid**: Asymmetric 12-col grid; hero text spans 8 cols, offset right, small note bottom-left
- **index-rows**: Index/table-of-contents: full-width list rows with hover reveal instead of cards
- **poster**: Poster composition: one huge headline, tiny supporting text, big empty space
- **marquee-grid**: A giant running marquee as the hero, then a dense uneven grid
- **terminal-stream**: One prompt/log stream as the page, with a thin status column

## Backgrounds that fit (CSS in ../backgrounds.md)

- **flat**: One solid color. Character comes from type and layout, not the background.
- **dot-grid**: Small dots on a 24px grid, like engineering paper.
- **line-grid**: Two layered grids (24px minor, 120px major), blueprint style.
- **hatch**: Thin 45deg hatching, like an engraving or a print shop proof.
- **duotone-split**: A hard-edged vertical split: one third secondary/accent field, two thirds ground.

**Type scales:** perfect-fifth (1.5), golden (1.618), octave (2.0)

**Densities:** compact, uneven, regular

## Motion

Almost none; crisp instant state changes, the press-shift is the only animation

## CSS starter

First palette (Raw Paper), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: brutalist / Raw Paper / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;700&family=JetBrains+Mono:wght@400;700&display=swap");

:root {
  --bg: #F2F0E6;
  --surface: #E7E4D9;
  --text: #111111;
  --muted: #686868;
  --accent: #FF3B00;
  --on-accent: #111111;
  --secondary: #0038FF;
  --line: #BEBCB2;
  --font-display: "Space Grotesk", "Avenir Next", "Segoe UI", sans-serif;
  --font-body: "JetBrains Mono", ui-monospace, "Cascadia Code", Menlo, Consolas, monospace;
  --step--2: clamp(0.500rem, 0.656rem - 0.173vw, 0.615rem);
  --step--1: clamp(0.750rem, 0.796rem - 0.052vw, 0.784rem);
  --step-0: clamp(1.000rem, 0.956rem + 0.188vw, 1.125rem);
  --step-1: clamp(1.275rem, 1.130rem + 0.620vw, 1.688rem);
  --step-2: clamp(1.626rem, 1.307rem + 1.361vw, 2.531rem);
  --step-3: clamp(2.073rem, 1.466rem + 2.590vw, 3.797rem);
  --step-4: clamp(2.643rem, 1.568rem + 4.586vw, 5.695rem);
  --step-5: clamp(3.369rem, 1.548rem + 7.773vw, 8.543rem);
  --step-6: clamp(4.296rem, 1.297rem + 12.798vw, 12.814rem);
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
  --border: 3px solid var(--text);
  --shadow: 6px 6px 0 var(--text);
  --h-case: uppercase;
  --h-weight: 700;
  --h-tracking: -0.02em;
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
