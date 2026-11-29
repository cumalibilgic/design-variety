# Typography

All fonts are on Google Fonts. The brief prints the import URL, and `tokens.css` already imports it with `display=swap` and a category fallback stack. The full list of pairs, fallbacks, banned fonts and scales is in `fonts.md`, generated from the data.

## Banned as the primary family

Inter, Inter Tight, Roboto, Arial, Helvetica, Open Sans, Poppins, Segoe UI and system-ui are allowed only when the user or an existing brand asks for them (`lint_design.py` reports `banned-font`). Montserrat, Lato, Raleway and Nunito are overused and get a warning.

## Pairings by mood (examples; the brief decides)

| Mood | Display | Body |
|---|---|---|
| Editorial | Fraunces, Instrument Serif, Newsreader, Libre Caslon Display | Instrument Sans, Source Sans 3, Familjen Grotesk |
| Brutalist | Space Grotesk 700, Archivo Black, Dela Gothic One | JetBrains Mono, IBM Plex Mono, Martian Mono |
| Swiss | Archivo, Hanken Grotesk, Schibsted Grotesk, Geist | the same family, lighter |
| Luxe | Cormorant Garamond, Bodoni Moda, Cinzel | Jost, Red Hat Text, Spectral |
| Playful | Fredoka, Baloo 2, Titan One, Chewy | Figtree, Quicksand, Mulish |
| Technical | Chakra Petch, Orbitron, Tektur | Space Mono, Rajdhani, Oxanium |
| Handmade | Caveat, Permanent Marker, Kalam | Courier Prime, Libre Baskerville, Cardo |
| Signage | Overpass, Barlow Condensed, Big Shoulders Display | Barlow, Public Sans, Atkinson Hyperlegible |
| Scholarly | Newsreader, EB Garamond, Crimson Pro | Source Sans 3, IBM Plex Sans |

## Scale

The brief picks a modular ratio (minor third 1.2 up to octave 2.0). `tokens.css` defines fluid steps from `--step--2` to `--step-6`, and the brief names the h1/h2/h3 steps. Never guess sizes:

```css
h1 { font-size: var(--step-5); }   /* the brief says which step */
.label { font-size: var(--step--1); }
```

## Rules

- Big display type is a design element. Let it be 6-12rem on desktop when the direction allows.
- Tight leading on headings (0.9-1.1), relaxed on body (`var(--leading)`).
- Small uppercase labels: `letter-spacing: 0.08-0.15em`, at `--step--1`.
- Use `font-variant-numeric: tabular-nums` for data.
- Limit the page to the 2 contract families and 3-4 weights.
