# cyber-neon

> Night-city HUD. Dense, glowing, technical.

**Best for:** dashboard, tool, game, landing, community

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Neon Magenta | `#0A0614` | `#EDE7FF` | `#FF2E9A` | `#00E5FF` | 16.7:1 | 5.8:1 |
| Cyan Grid | `#050B14` | `#DDF4FF` | `#00E5FF` | `#FF2E9A` | 17.3:1 | 12.8:1 |
| Acid | `#0B0B06` | `#F3F2DC` | `#E6FF00` | `#7C3CFF` | 17.4:1 | 17.5:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes dark; harmonies complementary, split-complementary, triadic.

## Fonts (Google Fonts, with fallback)

- display **Orbitron** (display-sans) + body **Rajdhani** (sans)
- display **Chakra Petch** (sans) + body **Space Mono** (mono)
- display **Michroma** (display-sans) + body **Exo 2** (sans)
- display **Tektur** (sans) + body **Oxanium** (sans)
- display **Unbounded** (display-sans) + body **Martian Mono** (mono)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `0` |
| `border` | `1px solid var(--accent)` |
| `shadow` | `0 0 18px color-mix(in srgb, var(--accent) 50%, transparent)` |
| `h_case` | `uppercase` |
| `h_weight` | `700` |
| `h_tracking` | `0.08em` |
| `h_leading` | `1.1` |

## Rules (follow literally)

- Dark base with 1-2 saturated neon accents; glow only on interactive or key elements
- Angular clipped corners via clip-path polygon; thin bordered panels
- Data readouts with tiny uppercase labels and tabular numbers
- Subtle grid or scanline background, never a gradient hero
- Status chips and corner brackets as ornaments

## Signature ideas (pick one, use it 3+ times)

- Corner-bracket decorations on panels ([ ])
- A live-feeling ticker with fake telemetry
- Glitch (clip + offset) effect on hover for the logo

## Components

- **button**: Clipped-corner (clip-path) block with neon border; glow intensifies on focus
- **card**: Thin-bordered panel with corner brackets and a tiny uppercase label
- **nav**: Uppercase tracked labels with an underline scanner that moves to the active item
- **form**: Dark inset fields with neon focus line and blinking caret
- **table**: Dense rows, tabular nums, status chips, glowing selected row

**Voice:** Clipped, technical, a little dramatic; system-status language.

**Imagery:** Wireframe shapes, telemetry readouts, corner brackets; no stock photos.

## Skeletons that fit (wireframes in ../skeletons.md)

- **command-center**: Panel mosaic like a control room: mixed densities, status lights, one dominant panel
- **rail-modules**: Narrow icon rail + modules of mixed sizes, each with its own header style
- **bento**: Bento grid with deliberately unequal tiles (never a uniform card grid)
- **hud-frame**: Full-bleed scene with a heads-up display: content in the four corners and edges
- **canvas-workspace**: App workspace: top toolbar, layers panel left, canvas center, inspector right

## Backgrounds that fit (CSS in ../backgrounds.md)

- **line-grid**: Two layered grids (24px minor, 120px major), blueprint style.
- **scanlines**: CRT scanlines plus a soft vignette. Static, never animated.
- **vignette-grain**: Dark edges plus grain; cinematic and quiet.

**Type scales:** major-third (1.25), perfect-fourth (1.333), perfect-fifth (1.5)

**Densities:** compact, regular

## Motion

Snappy 120-200ms; short glitch flicker; no easing bounce

## CSS starter

First palette (Neon Magenta), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: cyber-neon / Neon Magenta / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&family=Rajdhani:wght@400;700&display=swap");

:root {
  --bg: #0A0614;
  --surface: #140E21;
  --text: #EDE7FF;
  --muted: #827C91;
  --accent: #FF2E9A;
  --on-accent: #0A0614;
  --secondary: #00E5FF;
  --line: #342F41;
  --font-display: "Orbitron", Impact, "Arial Narrow Bold", sans-serif;
  --font-body: "Rajdhani", "Avenir Next", "Segoe UI", sans-serif;
  --step--2: clamp(0.720rem, 0.791rem - 0.079vw, 0.773rem);
  --step--1: clamp(0.879rem, 0.872rem + 0.031vw, 0.900rem);
  --step-0: clamp(1.000rem, 0.956rem + 0.188vw, 1.125rem);
  --step-1: clamp(1.137rem, 1.043rem + 0.404vw, 1.406rem);
  --step-2: clamp(1.294rem, 1.131rem + 0.697vw, 1.758rem);
  --step-3: clamp(1.472rem, 1.216rem + 1.090vw, 2.197rem);
  --step-4: clamp(1.674rem, 1.297rem + 1.611vw, 2.747rem);
  --step-5: clamp(1.904rem, 1.366rem + 2.297vw, 3.433rem);
  --step-6: clamp(2.166rem, 1.418rem + 3.193vw, 4.292rem);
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
  --border: 1px solid var(--accent);
  --shadow: 0 0 18px color-mix(in srgb, var(--accent) 50%, transparent);
  --h-case: uppercase;
  --h-weight: 700;
  --h-tracking: 0.08em;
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

/* background system: line-grid (Two layered grids (24px minor, 120px major), blueprint style.) */
body { background-color: var(--bg);
  background-image:
    linear-gradient(color-mix(in srgb, var(--text) 14%, transparent) 1px, transparent 1px),
    linear-gradient(90deg, color-mix(in srgb, var(--text) 14%, transparent) 1px, transparent 1px),
    linear-gradient(color-mix(in srgb, var(--text) 6%, transparent) 1px, transparent 1px),
    linear-gradient(90deg, color-mix(in srgb, var(--text) 6%, transparent) 1px, transparent 1px);
  background-size: 120px 120px, 120px 120px, 24px 24px, 24px 24px; }
```
