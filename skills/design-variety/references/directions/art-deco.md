# art-deco

> 1920s geometry: symmetry, gold lines, fans and sunbursts.

**Best for:** landing, ecommerce, portfolio

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Gatsby | `#0B1F1E` | `#F2E8CF` | `#D4AF37` | `#1E4D4A` | 14.0:1 | 8.1:1 |
| Black Gold | `#0A0A0A` | `#F3E9D2` | `#C9A227` | `#2B2B2B` | 16.4:1 | 8.2:1 |
| Champagne | `#F5EFE0` | `#1B2A2A` | `#8A6A12` | `#2E5E5A` | 13.0:1 | 4.4:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes dark/light; harmonies monochrome, neutral-plus-one, complementary; accent hues yellow, orange, olive, teal, green.

## Fonts (Google Fonts, with fallback)

- display **Limelight** (display-serif) + body **Josefin Sans** (sans)
- display **Cinzel** (serif) + body **Spectral** (serif)
- display **Marcellus** (display-serif) + body **Jost** (sans)
- display **Poiret One** (display-sans) + body **Lora** (serif)
- display **Federo** (display-sans) + body **Cormorant Garamond** (serif)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `0` |
| `border` | `3px double var(--accent)` |
| `shadow` | `none` |
| `h_case` | `uppercase` |
| `h_weight` | `400` |
| `h_tracking` | `0.15em` |
| `h_leading` | `1.15` |

## Rules (follow literally)

- Strict symmetry; centered axes; stepped/chamfered corners
- Gold double-line frames around content; fan and sunburst motifs in SVG
- Uppercase, widely tracked display type
- Two-tone palette with metallic accent
- Ornamental dividers (diamond with lines) between sections

## Signature ideas (pick one, use it 3+ times)

- A sunburst / fan SVG behind the hero heading
- Stepped-corner frames (clip-path polygon) on cards
- Diamond-and-line divider between every section

## Components

- **button**: Double-line framed rectangle with chamfered corners; tracked uppercase label
- **card**: Stepped-corner frame with a fan ornament at the top
- **nav**: Symmetric: links split evenly on both sides of a centered emblem
- **form**: Double-rule framed fields, labels in tracked caps
- **table**: Double rule top and bottom, gold header text

**Voice:** Grand and ceremonious; invitations rather than calls to action.

**Imagery:** Fans, sunbursts, chevrons and stepped frames in SVG; gilded line art.

## Skeletons that fit (wireframes in ../skeletons.md)

- **centered-axis**: Symmetric central axis with framed sections (only where the direction demands symmetry)
- **poster**: Poster composition: one huge headline, tiny supporting text, big empty space
- **bands**: Full-bleed horizontal bands of alternating color, each with a different internal layout
- **filmstrip**: Horizontal scroll-snap filmstrip for the main content
- **book-spread**: Two-page book spread: left page is a big numeral or image, right page is text

## Backgrounds that fit (CSS in ../backgrounds.md)

- **sunburst**: Conic rays from a point above the hero, very low contrast.
- **concentric**: Rings radiating from one corner in accent and secondary.
- **flat**: One solid color. Character comes from type and layout, not the background.
- **vignette-grain**: Dark edges plus grain; cinematic and quiet.

**Type scales:** perfect-fourth (1.333), augmented-fourth (1.414), golden (1.618)

**Densities:** airy, regular

## Motion

Elegant: 600ms fade/scale from 0.98, line-draw on frames

## CSS starter

First palette (Gatsby), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: art-deco / Gatsby / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Limelight&family=Josefin+Sans:wght@400;700&display=swap");

:root {
  --bg: #0B1F1E;
  --surface: #122B29;
  --text: #F2E8CF;
  --muted: #918871;
  --accent: #D4AF37;
  --on-accent: #0B1F1E;
  --secondary: #1E4D4A;
  --line: #384D4C;
  --font-display: "Limelight", Georgia, "Times New Roman", serif;
  --font-body: "Josefin Sans", "Avenir Next", "Segoe UI", sans-serif;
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
  --border: 3px double var(--accent);
  --shadow: none;
  --h-case: uppercase;
  --h-weight: 400;
  --h-tracking: 0.15em;
  --h-leading: 1.15;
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

/* background system: sunburst (Conic rays from a point above the hero, very low contrast.) */
body { background-color: var(--bg);
  background-image: repeating-conic-gradient(from 0deg at 50% -10%, color-mix(in srgb, var(--accent) 10%, transparent) 0 6deg, transparent 6deg 12deg); }
```
