# glass-aurora

> Atmospheric depth. Use only when it is truly the right fit.

**Best for:** landing, tool, dashboard

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Aurora | `#0A0F24` | `#EAF0FF` | `#7CF2D4` | `#8B7CFF` | 16.6:1 | 14.0:1 |
| Dusk Glass | `#140B24` | `#F4EAFF` | `#FF9ED1` | `#7C9CFF` | 16.4:1 | 10.0:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes dark; harmonies analogous, complementary, split-complementary; accent hues teal, green, pink, orange, yellow, crimson.

## Fonts (Google Fonts, with fallback)

- display **Plus Jakarta Sans** (sans) + body **Plus Jakarta Sans** (sans)
- display **Manrope** (sans) + body **Onest** (sans)
- display **Sora** (sans) + body **Figtree** (sans)
- display **Syne** (sans) + body **Instrument Sans** (sans)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `24px` |
| `border` | `1px solid rgba(255,255,255,.18)` |
| `shadow` | `0 20px 60px rgba(0,0,0,.4)` |
| `h_case` | `none` |
| `h_weight` | `700` |
| `h_tracking` | `-0.02em` |
| `h_leading` | `1.08` |

## Rules (follow literally)

- Blurred color fields behind translucent frosted panels (backdrop-filter: blur(24px))
- ONE glass hero surface; everything else is quiet and solid
- Check text contrast over glass; add a tinted backing layer if needed
- Thin 1px light borders, large soft shadows
- Never purple-to-blue gradient hero; use the palette's accent fields

## Signature ideas (pick one, use it 3+ times)

- Slowly drifting blurred orbs behind the glass
- A frosted floating nav pill
- Inner 1px highlight on the top edge of every glass panel

## Components

- **button**: Solid accent pill (not glass) so it reads; secondary is a 1px light-border ghost
- **card**: Only one frosted panel per screen; other blocks are solid surface
- **nav**: Floating frosted pill, centered or top-right
- **form**: Solid surface fields with light borders, accent focus ring
- **table**: Solid surface, soft row separators, accent selected row

**Voice:** Calm and confident; short sentences; no buzzwords like 'unleash'.

**Imagery:** Abstract color fields from the palette; no 3D blobs in purple-blue.

## Skeletons that fit (wireframes in ../skeletons.md)

- **bento**: Bento grid with deliberately unequal tiles (never a uniform card grid)
- **split**: Split screen: fixed left panel, scrolling right panel
- **rail-modules**: Narrow icon rail + modules of mixed sizes, each with its own header style
- **scroll-stack**: Full-viewport sticky sections that stack over each other on scroll like a deck

## Backgrounds that fit (CSS in ../backgrounds.md)

- **soft-mesh**: Two large, blurred-looking radial fields from the palette's accent and secondary (never purple-to-blue).
- **vignette-grain**: Dark edges plus grain; cinematic and quiet.
- **tonal-fade**: A barely visible vertical fade from bg to surface (same hue). Depth without a 'gradient look'.

**Type scales:** major-third (1.25), perfect-fourth (1.333), augmented-fourth (1.414)

**Densities:** regular, airy

## Motion

Slow ambient drift (20-40s loops) + 250ms ease interactions

## CSS starter

First palette (Aurora), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: glass-aurora / Aurora / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;700&display=swap");

:root {
  --bg: #0A0F24;
  --surface: #121933;
  --text: #EAF0FF;
  --muted: #7C828F;
  --accent: #7CF2D4;
  --on-accent: #0A0F24;
  --secondary: #8B7CFF;
  --line: #343B54;
  --font-display: "Plus Jakarta Sans", "Avenir Next", "Segoe UI", sans-serif;
  --font-body: "Plus Jakarta Sans", "Avenir Next", "Segoe UI", sans-serif;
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
  --radius: 24px;
  --border: 1px solid rgba(255,255,255,.18);
  --shadow: 0 20px 60px rgba(0,0,0,.4);
  --h-case: none;
  --h-weight: 700;
  --h-tracking: -0.02em;
  --h-leading: 1.08;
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

/* background system: soft-mesh (Two large, blurred-looking radial fields from the palette's accent and secondary (never purple-to-blue).) */
body { background-color: var(--bg);
  background-image:
    radial-gradient(60vw 50vh at 85% 10%, color-mix(in srgb, var(--accent) 22%, transparent), transparent 70%),
    radial-gradient(50vw 50vh at 5% 90%, color-mix(in srgb, var(--secondary) 20%, transparent), transparent 70%); }
```
