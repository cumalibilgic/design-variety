# seventies-warm

> 70s warm: rounded type, earthy oranges, stripes and sunbursts.

**Best for:** landing, ecommerce, blog, community

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Harvest | `#F6E7C8` | `#3B2314` | `#C2410C` | `#E3A72F` | 12.0:1 | 4.2:1 |
| Avocado | `#EFE9CF` | `#2C2A14` | `#B4451F` | `#6B7F2A` | 11.9:1 | 4.5:1 |
| Brown Room | `#2A180F` | `#F6E7C8` | `#F2A33A` | `#C0562B` | 13.9:1 | 8.2:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes light/dark; harmonies analogous, tinted-ground, complementary; accent hues orange, yellow, olive, red, crimson.

## Fonts (Google Fonts, with fallback)

- display **Bagel Fat One** (display-sans) + body **DM Sans** (sans)
- display **Shrikhand** (display-serif) + body **Work Sans** (sans)
- display **Abril Fatface** (display-serif) + body **Nunito Sans** (sans)
- display **Yeseva One** (display-serif) + body **Karla** (sans)
- display **Ultra** (slab) + body **Figtree** (sans)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `40px` |
| `border` | `none` |
| `shadow` | `none` |
| `h_case` | `none` |
| `h_weight` | `400` |
| `h_tracking` | `-0.01em` |
| `h_leading` | `1.0` |

## Rules (follow literally)

- Warm earth palette; rainbow-stripe motif in 3-4 tones (arcs or horizontal bands)
- Fat, soft display type with tight leading; pill-shaped buttons and tags
- Sunburst and concentric circle backgrounds
- Grain texture overlay, slightly faded photography
- Generous curves everywhere, no hard corners

## Signature ideas (pick one, use it 3+ times)

- Concentric stripe arcs (repeating-radial-gradient) behind the hero
- Pill tags in alternating palette colors
- Wavy stripe dividers between sections

## Components

- **button**: Fat pill in accent with a second stripe color offset behind it
- **card**: Rounded 40px block with a stripe band across the top
- **nav**: Pill links; active pill is filled with a stripe
- **form**: Pill-shaped fields on a cream surface
- **table**: Rounded container with stripe header

**Voice:** Groovy, warm, friendly; a wink of nostalgia without parody.

**Imagery:** Stripe arcs, sunbursts, faded warm photography.

## Skeletons that fit (wireframes in ../skeletons.md)

- **bands**: Full-bleed horizontal bands of alternating color, each with a different internal layout
- **asym-grid**: Asymmetric 12-col grid; hero text spans 8 cols, offset right, small note bottom-left
- **magazine-grid**: Magazine grid: one large lead story, mixed-size secondary items, dateline strip
- **zigzag-offset**: Staggered rows that alternate sides and change width; a connecting line runs between them
- **shelf**: Store shelf: one hero product huge, then shelf rows of differently sized products

## Backgrounds that fit (CSS in ../backgrounds.md)

- **concentric**: Rings radiating from one corner in accent and secondary.
- **sunburst**: Conic rays from a point above the hero, very low contrast.
- **paper-grain**: Fine fractal noise over the ground, like uncoated paper.
- **color-bands**: Sections alternate bg / surface / accent as full-bleed bands (set on sections, not body).

**Type scales:** perfect-fourth (1.333), perfect-fifth (1.5), golden (1.618)

**Densities:** regular, airy

## Motion

Easy and rolling: 400ms ease-in-out, gentle slides

## CSS starter

First palette (Harvest), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: seventies-warm / Harvest / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Bagel+Fat+One&family=DM+Sans:wght@400;700&display=swap");

:root {
  --bg: #F6E7C8;
  --surface: #EDDBB6;
  --text: #3B2314;
  --muted: #7A5E4E;
  --accent: #C2410C;
  --on-accent: #FFFFFF;
  --secondary: #E3A72F;
  --line: #C2B396;
  --font-display: "Bagel Fat One", Impact, "Arial Narrow Bold", sans-serif;
  --font-body: "DM Sans", "Avenir Next", "Segoe UI", sans-serif;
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
  --radius: 40px;
  --border: none;
  --shadow: none;
  --h-case: none;
  --h-weight: 400;
  --h-tracking: -0.01em;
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

/* background system: concentric (Rings radiating from one corner in accent and secondary.) */
body { background-color: var(--bg);
  background-image: repeating-radial-gradient(circle at 100% 0%, color-mix(in srgb, var(--accent) 14%, transparent) 0 18px,
    transparent 18px 36px, color-mix(in srgb, var(--secondary) 12%, transparent) 36px 54px, transparent 54px 72px); }
```
