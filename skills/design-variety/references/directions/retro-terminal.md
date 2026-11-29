# retro-terminal

> CRT / hacker terminal. Functional nostalgia.

**Best for:** tool, dashboard, landing, game, community

## Palettes (contrast verified)

| Name | bg | text | accent | secondary | text/bg | accent/bg |
|---|---|---|---|---|---|---|
| Phosphor | `#08100B` | `#C9F7D2` | `#39FF88` | `#1B3A27` | 16.3:1 | 14.5:1 |
| Amber CRT | `#120C04` | `#FFD79A` | `#FFA21F` | `#3A2A10` | 14.3:1 | 9.7:1 |
| Cool CRT | `#060B14` | `#CFE8FF` | `#4DA3FF` | `#16304F` | 15.6:1 | 7.5:1 |

Accent is for large text, borders and fills (>= 3:1). Body text always uses `text`.
Briefs also add `surface`, `muted` (>= 4.5:1) and `line`.

Generated palettes (OKLCH): themes dark; harmonies monochrome, tinted-ground; accent hues green, yellow, orange, teal, olive.

## Fonts (Google Fonts, with fallback)

- display **VT323** (mono) + body **IBM Plex Mono** (mono)
- display **JetBrains Mono** (mono) + body **JetBrains Mono** (mono)
- display **Share Tech Mono** (mono) + body **Share Tech Mono** (mono)
- display **Silkscreen** (display-sans) + body **Martian Mono** (mono)
- display **Major Mono Display** (display-sans) + body **Space Mono** (mono)

## Shape tokens

| Token | Value |
|---|---|
| `radius` | `0` |
| `border` | `1px solid var(--accent)` |
| `shadow` | `0 0 14px color-mix(in srgb, var(--accent) 40%, transparent)` |
| `h_case` | `none` |
| `h_weight` | `400` |
| `h_tracking` | `0` |
| `h_leading` | `1.1` |

## Rules (follow literally)

- Monospace everywhere; the accent is the 'phosphor' color, body text is dimmer
- Prompt-style UI: `> command`, blinking block cursor, ASCII box drawing for panels
- Glow via text-shadow, subtle scanlines via repeating-linear-gradient overlay
- Keyboard-first: visible shortcuts like [F1] Help, working focus rings
- Nothing rounded, no images unless dithered/pixelated

## Signature ideas (pick one, use it 3+ times)

- A boot-sequence line-by-line reveal on first load (skippable)
- ASCII-art logo and ASCII progress bars [#####-----]
- A status bar pinned to the bottom with clock, version and 'online' light

## Components

- **button**: [ LABEL ] in brackets; inverted colors on focus/hover; shortcut key shown
- **card**: ASCII-framed panel (+--- title ---+) using borders and a label in the top border
- **nav**: Function-key bar: [F1] Home [F2] Docs [F3] Pricing
- **form**: Prompt lines: `> email: _` with a blinking block cursor; errors as `ERR:` lines
- **table**: Fixed-width columns, header underlined with dashes, rows hover-inverted

**Voice:** Terse system messages; lowercase commands; dry humor in error messages.

**Imagery:** ASCII art, dithered pixel images, box-drawing diagrams; never glossy icons.

## Skeletons that fit (wireframes in ../skeletons.md)

- **command-center**: Panel mosaic like a control room: mixed densities, status lights, one dominant panel
- **rail-modules**: Narrow icon rail + modules of mixed sizes, each with its own header style
- **index-rows**: Index/table-of-contents: full-width list rows with hover reveal instead of cards
- **terminal-stream**: One prompt/log stream as the page, with a thin status column

## Backgrounds that fit (CSS in ../backgrounds.md)

- **scanlines**: CRT scanlines plus a soft vignette. Static, never animated.
- **flat**: One solid color. Character comes from type and layout, not the background.
- **vignette-grain**: Dark edges plus grain; cinematic and quiet.

**Type scales:** minor-third (1.2), major-third (1.25), perfect-fourth (1.333)

**Densities:** compact, regular

## Motion

Stepped: steps() easing, typewriter reveal, blinking cursor

## CSS starter

First palette (Phosphor), first font pair, first scale, density and background. Your brief's `design-contract/tokens.css` replaces this.

```css
/* design-variety contract: retro-terminal / Phosphor / seed None
   Binding: no colors, fonts, radii or shadows outside these tokens. */
@import url("https://fonts.googleapis.com/css2?family=VT323&family=IBM+Plex+Mono:wght@400;700&display=swap");

:root {
  --bg: #08100B;
  --surface: #101B14;
  --text: #C9F7D2;
  --muted: #5E8968;
  --accent: #39FF88;
  --on-accent: #08100B;
  --secondary: #1B3A27;
  --line: #323B35;
  --font-display: "VT323", ui-monospace, "Cascadia Code", Menlo, Consolas, monospace;
  --font-body: "IBM Plex Mono", ui-monospace, "Cascadia Code", Menlo, Consolas, monospace;
  --step--2: clamp(0.781rem, 0.822rem - 0.046vw, 0.812rem);
  --step--1: clamp(0.901rem, 0.888rem + 0.055vw, 0.938rem);
  --step-0: clamp(1.000rem, 0.956rem + 0.188vw, 1.125rem);
  --step-1: clamp(1.110rem, 1.025rem + 0.361vw, 1.350rem);
  --step-2: clamp(1.232rem, 1.096rem + 0.583vw, 1.620rem);
  --step-3: clamp(1.368rem, 1.165rem + 0.866vw, 1.944rem);
  --step-4: clamp(1.518rem, 1.231rem + 1.224vw, 2.333rem);
  --step-5: clamp(1.685rem, 1.293rem + 1.674vw, 2.799rem);
  --step-6: clamp(1.870rem, 1.346rem + 2.237vw, 3.359rem);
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
  --shadow: 0 0 14px color-mix(in srgb, var(--accent) 40%, transparent);
  --h-case: none;
  --h-weight: 400;
  --h-tracking: 0;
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

/* background system: scanlines (CRT scanlines plus a soft vignette. Static, never animated.) */
body { background-color: var(--bg);
  background-image:
    repeating-linear-gradient(0deg, rgba(0,0,0,.22) 0 1px, transparent 1px 3px),
    radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,.45)); }
```
