# vaporwave

> 90s-internet nostalgia: sunsets, grids, chrome and windows.

**Best for:** landing, community, game

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Miami | `#130B2B` | `#F5ECFF` | `#FF71CE` | `#01CDFE` | 16.5:1 | 7.7:1 |
| Sunset Grid | `#1A0B2E` | `#FFF1E6` | `#FFB86C` | `#FF4D9D` | 16.8:1 | 10.9:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes dark; harmonies complementary, analogous, split-complementary; accent hues pink, orange, yellow, teal; ground hues violet, pink.

## Fonts (Google Fonts, with fallback)

- display **Righteous** (display-sans) + body **Space Grotesk** (sans)
- display **Syncopate** (display-sans) + body **Chivo** (sans)
- display **Audiowide** (display-sans) + body **DM Sans** (sans)
- display **Monoton** (display-sans) + body **Oxanium** (sans)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `6px` |
| `border` | `2px solid var(--accent)` |
| `shadow` | `0 0 22px color-mix(in srgb, var(--accent) 40%, transparent)` |
| `h_case` | `uppercase` |
| `h_weight` | `400` |
| `h_tracking` | `0.12em` |
| `h_leading` | `1.1` |

## Rules (follow literally)

- Sun-disc with horizontal cut stripes (pink to orange, NOT purple to blue)
- Perspective grid floor made with CSS transform: perspective + repeating gradients
- Retro OS windows with title bars for content panels
- Widely tracked uppercase headings; Japanese katakana decorative text
- Keep body text on solid dark panels for legibility

## Signature ideas (pick one, use it 3+ times)

- A striped sun disc over a perspective grid in the hero
- Draggable-looking window chrome with fake minimize/close buttons
- Katakana ornament text running vertically

## Components

- **button**: Beveled 90s OS button inside a window, or a neon-outlined capsule
- **card**: A retro OS window with title bar and fake controls
- **nav**: A taskbar at the bottom with a 'start' button
- **form**: Window dialog with beveled fields and OK / Cancel
- **table**: File-explorer list view inside a window

**Voice:** Ironic, dreamy, a little absurd; mixed English and katakana ornaments.

**Imagery:** Sun discs, grid floors, statues, OS windows built with CSS.

## Skeletons that fit (wireframes in ../skeletons.md)

- **poster**: Poster composition: one huge headline, tiny supporting text, big empty space
- **overlap**: Overlapping layers: cards that overlap the hero and each other, slight rotation
- **command-center**: Panel mosaic like a control room: mixed densities, status lights, one dominant panel
- **hud-frame**: Full-bleed scene with a heads-up display: content in the four corners and edges

## Backgrounds that fit (CSS in ../backgrounds.md)

- **line-grid**: Two layered grids (24px minor, 120px major), blueprint style.
- **scanlines**: CRT scanlines plus a soft vignette. Static, never animated.
- **sunburst**: Conic rays from a point above the hero, very low contrast.
- **soft-mesh**: Two large, blurred-looking radial fields from the palette's accent and secondary (never purple-to-blue).

**Type scales:** perfect-fifth (1.5), golden (1.618)

**Densities:** regular

## Motion

Slow drift: grid floor scrolls endlessly, 8-12s linear

## CSS starter

First palette (Miami), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: vaporwave / Miami / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Righteous&family=Space+Grotesk:wght@400;700&display=swap");

:root {
  --bg: #130B2B;
  --surface: #1D143C;
  --text: #F5ECFF;
  --muted: #877F90;
  --accent: #FF71CE;
  --on-accent: #130B2B;
  --secondary: #01CDFE;
  --line: #3E385C;
  --font-display: "Righteous", Impact, "Arial Narrow Bold", sans-serif;
  --font-body: "Space Grotesk", "Avenir Next", "Segoe UI", sans-serif;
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
  --border: 2px solid var(--accent);
  --shadow: 0 0 22px color-mix(in srgb, var(--accent) 40%, transparent);
  --h-case: uppercase;
  --h-weight: 400;
  --h-tracking: 0.12em;
  --h-leading: 1.1;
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

/* background system: line-grid (Two layered grids (24px minor, 120px major), blueprint style.) */
body { background-color: var(--bg);
  background-image:
    linear-gradient(color-mix(in srgb, var(--text) 14%, transparent) 1px, transparent 1px),
    linear-gradient(90deg, color-mix(in srgb, var(--text) 14%, transparent) 1px, transparent 1px),
    linear-gradient(color-mix(in srgb, var(--text) 6%, transparent) 1px, transparent 1px),
    linear-gradient(90deg, color-mix(in srgb, var(--text) 6%, transparent) 1px, transparent 1px);
  background-size: 120px 120px, 120px 120px, 24px 24px, 24px 24px; }
```
