# neo-skeuo

> Tactile, physical objects: knobs, paper, leather, metal.

**Best for:** tool, landing, dashboard, ecommerce

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Leather | `#2B2118` | `#F1E3CF` | `#D9923B` | `#5A4633` | 12.5:1 | 6.1:1 |
| Aluminum | `#E4E7EB` | `#1D2128` | `#C2410C` | `#9AA3AF` | 13.0:1 | 4.2:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes light/dark; harmonies analogous, neutral-plus-one, complementary.

## Fonts (Google Fonts, with fallback)

- display **Outfit** (sans) + body **Public Sans** (sans)
- display **Sora** (sans) + body **DM Sans** (sans)
- display **Red Hat Display** (sans) + body **Red Hat Text** (sans)
- display **Lexend** (sans) + body **Karla** (sans)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `14px` |
| `border` | `1px solid rgba(0,0,0,.25)` |
| `shadow` | `inset 0 1px 0 rgba(255,255,255,.35), 0 2px 6px rgba(0,0,0,.25), 0 12px 28px rgba(0,0,0,.18)` |
| `h_case` | `none` |
| `h_weight` | `700` |
| `h_tracking` | `-0.01em` |
| `h_leading` | `1.1` |

## Rules (follow literally)

- Layered inset/outer shadows to fake real material; one light direction across the whole UI
- Real-feeling controls: toggles, dials, sliders with grooves and highlights
- Subtle noise or grain texture on large surfaces (SVG feTurbulence data-URI)
- Stitching, embossing or engraved labels for headings
- Controls have clear pressed states (inset shadow)

## Signature ideas (pick one, use it 3+ times)

- A rotary dial or slider as the main control, built from CSS
- Engraved (text-shadow highlight) section labels
- Screw heads or stitched borders on panels

## Components

- **button**: Raised key with top highlight and bottom shadow; pressed = inset shadow, 1px down
- **card**: A physical panel: bevel, screws or stitching, consistent top-left light
- **nav**: A machined tab strip; active tab looks pushed in
- **form**: Recessed (inset) fields; toggles and dials instead of plain checkboxes where it fits
- **table**: Recessed tray with engraved header labels

**Voice:** Warm and concrete, like a product manual for a well-made object.

**Imagery:** CSS-built objects (dials, LEDs, knobs) and close-up material photos; no flat icon sets.

## Skeletons that fit (wireframes in ../skeletons.md)

- **rail-modules**: Narrow icon rail + modules of mixed sizes, each with its own header style
- **bento**: Bento grid with deliberately unequal tiles (never a uniform card grid)
- **split**: Split screen: fixed left panel, scrolling right panel
- **canvas-workspace**: App workspace: top toolbar, layers panel left, canvas center, inspector right
- **shelf**: Store shelf: one hero product huge, then shelf rows of differently sized products

## Backgrounds that fit (CSS in ../backgrounds.md)

- **paper-grain**: Fine fractal noise over the ground, like uncoated paper.
- **tonal-fade**: A barely visible vertical fade from bg to surface (same hue). Depth without a 'gradient look'.
- **vignette-grain**: Dark edges plus grain; cinematic and quiet.

**Type scales:** major-third (1.25), perfect-fourth (1.333)

**Densities:** regular, compact

## Motion

Physical: 120-200ms ease-out presses, slight overshoot on toggles

## CSS starter

First palette (Leather), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: neo-skeuo / Leather / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Outfit:wght@400;700&family=Public+Sans:wght@400;700&display=swap");

:root {
  --bg: #2B2118;
  --surface: #382B20;
  --text: #F1E3CF;
  --muted: #9A8D7A;
  --accent: #D9923B;
  --on-accent: #2B2118;
  --secondary: #5A4633;
  --line: #5B4F45;
  --font-display: "Outfit", "Avenir Next", "Segoe UI", sans-serif;
  --font-body: "Public Sans", "Avenir Next", "Segoe UI", sans-serif;
  --step--2: clamp(0.720rem, 0.791rem - 0.079vw, 0.773rem);
  --step--1: clamp(0.879rem, 0.872rem + 0.031vw, 0.900rem);
  --step-0: clamp(1.000rem, 0.956rem + 0.188vw, 1.125rem);
  --step-1: clamp(1.137rem, 1.043rem + 0.404vw, 1.406rem);
  --step-2: clamp(1.294rem, 1.131rem + 0.697vw, 1.758rem);
  --step-3: clamp(1.472rem, 1.216rem + 1.090vw, 2.197rem);
  --step-4: clamp(1.674rem, 1.297rem + 1.611vw, 2.747rem);
  --step-5: clamp(1.904rem, 1.366rem + 2.297vw, 3.433rem);
  --step-6: clamp(2.166rem, 1.418rem + 3.193vw, 4.292rem);
  --space-1: 0.25rem;
  --space-2: 0.5rem;
  --space-3: 1rem;
  --space-4: 1.5rem;
  --space-5: 2.5rem;
  --space-6: 4rem;
  --section: clamp(4rem, 8vw, 7rem);
  --measure: 68ch;
  --leading: 1.6;
  --radius: 14px;
  --border: 1px solid rgba(0,0,0,.25);
  --shadow: inset 0 1px 0 rgba(255,255,255,.35), 0 2px 6px rgba(0,0,0,.25), 0 12px 28px rgba(0,0,0,.18);
  --h-case: none;
  --h-weight: 700;
  --h-tracking: -0.01em;
  --h-leading: 1.1;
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

/* background system: paper-grain (Fine fractal noise over the ground, like uncoated paper.) */
body { background-color: var(--bg); background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .10 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
```
