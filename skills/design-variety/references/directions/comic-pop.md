# comic-pop

> Comic book panels, halftone, speech bubbles.

**Best for:** game, community, landing, ecommerce

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Pop | `#FFF3B0` | `#111111` | `#D90429` | `#0057B8` | 16.8:1 | 4.7:1 |
| Halftone | `#FFFFFF` | `#111111` | `#E01E5A` | `#08A8A3` | 18.9:1 | 4.7:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes light; harmonies complementary, triadic.

## Fonts (Google Fonts, with fallback)

- display **Bangers** (display-sans) + body **Comic Neue** (sans)
- display **Luckiest Guy** (display-sans) + body **Patrick Hand** (hand)
- display **Anton** (display-sans) + body **Rubik** (sans)
- display **Titan One** (display-sans) + body **Kalam** (hand)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `6px` |
| `border` | `3px solid var(--text)` |
| `shadow` | `5px 5px 0 var(--text)` |
| `h_case` | `uppercase` |
| `h_weight` | `400` |
| `h_tracking` | `0.02em` |
| `h_leading` | `1.0` |

## Rules (follow literally)

- Content in comic panels with thick borders and varied sizes (CSS grid with spans)
- Halftone dot pattern (radial-gradient) as shading
- Speech/thought bubbles for tooltips and testimonials
- Action words (POW!) as decorative starbursts, used sparingly
- Headings slightly rotated and uppercase

## Signature ideas (pick one, use it 3+ times)

- Speech-bubble tooltips with a CSS tail
- Starburst badge (clip-path star) for the primary call to action
- Halftone dots fading across the hero background

## Components

- **button**: Starburst or chunky outlined block with hard shadow; POW-scale on press
- **card**: A comic panel with a caption box in the top-left corner
- **nav**: Caption boxes ('MEANWHILE...') as links
- **form**: Speech bubble fields; errors as a 'thought bubble'
- **table**: Panel grid with thick borders; header in a caption box

**Voice:** Narration boxes and sound effects; energetic, second person.

**Imagery:** Halftone, starbursts, speech bubbles, action lines in SVG/CSS.

## Skeletons that fit (wireframes in ../skeletons.md)

- **bento**: Bento grid with deliberately unequal tiles (never a uniform card grid)
- **overlap**: Overlapping layers: cards that overlap the hero and each other, slight rotation
- **magazine-grid**: Magazine grid: one large lead story, mixed-size secondary items, dateline strip
- **hud-frame**: Full-bleed scene with a heads-up display: content in the four corners and edges

## Backgrounds that fit (CSS in ../backgrounds.md)

- **halftone**: Accent halftone dots that fade out across the top of the page.
- **sunburst**: Conic rays from a point above the hero, very low contrast.
- **flat**: One solid color. Character comes from type and layout, not the background.

**Type scales:** perfect-fifth (1.5), golden (1.618)

**Densities:** regular, compact

## Motion

Punchy: scale(1.06) with 120ms; shake on error

## CSS starter

First palette (Pop), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: comic-pop / Pop / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Bangers&family=Comic+Neue:wght@400;700&display=swap");

:root {
  --bg: #FFF3B0;
  --surface: #F6E796;
  --text: #111111;
  --muted: #686868;
  --accent: #D90429;
  --on-accent: #FFF3B0;
  --secondary: #0057B8;
  --line: #CABF7D;
  --font-display: "Bangers", Impact, "Arial Narrow Bold", sans-serif;
  --font-body: "Comic Neue", "Avenir Next", "Segoe UI", sans-serif;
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
  --radius: 6px;
  --border: 3px solid var(--text);
  --shadow: 5px 5px 0 var(--text);
  --h-case: uppercase;
  --h-weight: 400;
  --h-tracking: 0.02em;
  --h-leading: 1.0;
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

/* background system: halftone (Accent halftone dots that fade out across the top of the page.) */
body { background-color: var(--bg); position: relative; isolation: isolate; }
body::before { content: ''; position: fixed; inset: 0 0 55% 0; pointer-events: none; z-index: -1;
  background-image: radial-gradient(color-mix(in srgb, var(--accent) 45%, transparent) 30%, transparent 32%);
  background-size: 14px 14px;
  -webkit-mask-image: linear-gradient(to bottom, rgba(0,0,0,1), transparent); mask-image: linear-gradient(to bottom, rgba(0,0,0,1), transparent); }
```
