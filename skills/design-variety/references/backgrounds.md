# Background systems (CSS only)

Generated from `scripts/catalog.py`. No image files; every value comes from the palette tokens.
Cost `medium` means: do not animate it and do not stack it with another textured layer.

## flat - Flat ground

One solid color. Character comes from type and layout, not the background.

- **Cost:** none
- **Directions:** brutalist, editorial, swiss, retro-terminal, dark-luxe, bauhaus, art-deco, wabi-sabi, blueprint, comic-pop, newsprint, wayfinding, scholarly

```css
body { background: var(--bg); }
```

## paper-grain - Paper grain

Fine fractal noise over the ground, like uncoated paper.

- **Cost:** low
- **Directions:** editorial, neo-skeuo, soft-organic, paper-handmade, wabi-sabi, seventies-warm, newsprint, risograph, scholarly

```css
body { background-color: var(--bg); background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .10 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
```

## dot-grid - Dot grid

Small dots on a 24px grid, like engineering paper.

- **Cost:** low
- **Directions:** brutalist, playful-geometric, paper-handmade, memphis-80s, blueprint

```css
body { background-color: var(--bg);
  background-image: radial-gradient(color-mix(in srgb, var(--text) 18%, transparent) 1px, transparent 1.5px);
  background-size: 24px 24px; }
```

## line-grid - Line grid

Two layered grids (24px minor, 120px major), blueprint style.

- **Cost:** low
- **Directions:** brutalist, swiss, cyber-neon, blueprint, vaporwave

```css
body { background-color: var(--bg);
  background-image:
    linear-gradient(color-mix(in srgb, var(--text) 14%, transparent) 1px, transparent 1px),
    linear-gradient(90deg, color-mix(in srgb, var(--text) 14%, transparent) 1px, transparent 1px),
    linear-gradient(color-mix(in srgb, var(--text) 6%, transparent) 1px, transparent 1px),
    linear-gradient(90deg, color-mix(in srgb, var(--text) 6%, transparent) 1px, transparent 1px);
  background-size: 120px 120px, 120px 120px, 24px 24px, 24px 24px; }
```

## hatch - Diagonal hatch

Thin 45deg hatching, like an engraving or a print shop proof.

- **Cost:** low
- **Directions:** brutalist, memphis-80s, newsprint, risograph

```css
body { background-color: var(--bg);
  background-image: repeating-linear-gradient(45deg, color-mix(in srgb, var(--text) 7%, transparent) 0 1px, transparent 1px 9px); }
```

## halftone - Halftone fade

Accent halftone dots that fade out across the top of the page.

- **Cost:** medium
- **Directions:** comic-pop, risograph

```css
body { background-color: var(--bg); position: relative; isolation: isolate; }
body::before { content: ''; position: fixed; inset: 0 0 55% 0; pointer-events: none; z-index: -1;
  background-image: radial-gradient(color-mix(in srgb, var(--accent) 45%, transparent) 30%, transparent 32%);
  background-size: 14px 14px;
  -webkit-mask-image: linear-gradient(to bottom, rgba(0,0,0,1), transparent); mask-image: linear-gradient(to bottom, rgba(0,0,0,1), transparent); }
```

## color-bands - Color bands

Sections alternate bg / surface / accent as full-bleed bands (set on sections, not body).

- **Cost:** none
- **Directions:** playful-geometric, soft-organic, bauhaus, memphis-80s, seventies-warm, wayfinding

```css
body { background: var(--bg); }
main > section:nth-of-type(3n+2) { background: var(--surface); }
main > section:nth-of-type(3n) { background: var(--accent); color: var(--on-accent); }
```

## duotone-split - Duotone split

A hard-edged vertical split: one third secondary/accent field, two thirds ground.

- **Cost:** none
- **Directions:** brutalist, swiss, bauhaus, wayfinding

```css
body { background: linear-gradient(90deg, color-mix(in srgb, var(--secondary) 35%, var(--bg)) 0 34%, var(--bg) 34% 100%); }
```

## soft-mesh - Soft mesh

Two large, blurred-looking radial fields from the palette's accent and secondary (never purple-to-blue).

- **Cost:** low
- **Directions:** soft-organic, glass-aurora, vaporwave

```css
body { background-color: var(--bg);
  background-image:
    radial-gradient(60vw 50vh at 85% 10%, color-mix(in srgb, var(--accent) 22%, transparent), transparent 70%),
    radial-gradient(50vw 50vh at 5% 90%, color-mix(in srgb, var(--secondary) 20%, transparent), transparent 70%); }
```

## scanlines - Scanlines

CRT scanlines plus a soft vignette. Static, never animated.

- **Cost:** low
- **Directions:** retro-terminal, cyber-neon, vaporwave

```css
body { background-color: var(--bg);
  background-image:
    repeating-linear-gradient(0deg, rgba(0,0,0,.22) 0 1px, transparent 1px 3px),
    radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,.45)); }
```

## concentric - Concentric rings

Rings radiating from one corner in accent and secondary.

- **Cost:** low
- **Directions:** bauhaus, memphis-80s, art-deco, seventies-warm

```css
body { background-color: var(--bg);
  background-image: repeating-radial-gradient(circle at 100% 0%, color-mix(in srgb, var(--accent) 14%, transparent) 0 18px,
    transparent 18px 36px, color-mix(in srgb, var(--secondary) 12%, transparent) 36px 54px, transparent 54px 72px); }
```

## sunburst - Sunburst rays

Conic rays from a point above the hero, very low contrast.

- **Cost:** low
- **Directions:** playful-geometric, art-deco, vaporwave, seventies-warm, comic-pop

```css
body { background-color: var(--bg);
  background-image: repeating-conic-gradient(from 0deg at 50% -10%, color-mix(in srgb, var(--accent) 10%, transparent) 0 6deg, transparent 6deg 12deg); }
```

## checker - Checkerboard

A small, low-contrast checkerboard.

- **Cost:** low
- **Directions:** playful-geometric, memphis-80s

```css
body { background-color: var(--bg);
  background-image: conic-gradient(color-mix(in srgb, var(--secondary) 16%, transparent) 25%, transparent 0 50%,
    color-mix(in srgb, var(--secondary) 16%, transparent) 0 75%, transparent 0);
  background-size: 32px 32px; }
```

## vignette-grain - Vignette and grain

Dark edges plus grain; cinematic and quiet.

- **Cost:** low
- **Directions:** retro-terminal, neo-skeuo, dark-luxe, cyber-neon, glass-aurora, art-deco

```css
body { background-color: var(--bg);
  background-image: radial-gradient(ellipse at 50% 30%, transparent 40%, rgba(0,0,0,.5)), url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .10 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
```

## ruled-margin - Ruled notebook

Horizontal ruled lines on the body line-height plus a margin line.

- **Cost:** low
- **Directions:** paper-handmade, scholarly

```css
body { background-color: var(--bg);
  background-image:
    linear-gradient(90deg, transparent 4.5rem, color-mix(in srgb, var(--accent) 45%, transparent) 4.5rem 4.6rem, transparent 4.6rem),
    repeating-linear-gradient(to bottom, transparent 0 calc(1.7em - 1px), color-mix(in srgb, var(--secondary) 30%, transparent) calc(1.7em - 1px) 1.7em); }
```

## tonal-fade - Tonal fade

A barely visible vertical fade from bg to surface (same hue). Depth without a 'gradient look'.

- **Cost:** none
- **Directions:** editorial, neo-skeuo, dark-luxe, soft-organic, glass-aurora, wabi-sabi

```css
body { background: linear-gradient(to bottom, var(--bg), var(--surface)) fixed; }
```
