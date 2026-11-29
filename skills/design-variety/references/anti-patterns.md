# AI-look tells and replacements

The `Lint rule` column names the `lint_design.py` rule that catches the tell. "eye" means only the squint test (`self-critique.md`) can catch it.

| Tell | Why it reads as generic | Do instead | Lint rule |
|---|---|---|---|
| Purple/indigo-to-blue gradient | The single most common AI palette | The brief's palette and background system; flat fields are fine | `ai-gradient` |
| Inter / Roboto / Arial / system-ui as the primary font | Zero typographic voice | The contract's display + body pair | `banned-font` |
| Default Tailwind colors (`bg-indigo-500`, `text-gray-600`) | The framework's palette, not yours | `bg-bg`, `text-text`, `bg-accent`, `text-muted`, `border-line` | `tailwind-palette` |
| Hex values sprinkled in components | The palette drifts with every edit | Tokens only; `color-mix()` for tints | `off-token-color` |
| Centered hero: H1, subtitle, two buttons | Every template ever | The brief's skeleton (split, poster, asymmetric, index...) | `centered-hero` |
| 3 equal cards: icon, title, text | Filler structure | Unequal bento, numbered rows, one big feature | `three-equal-cards` |
| `rounded-2xl` + `shadow-lg` everywhere | One radius, one depth, no character | `var(--radius)` / `var(--shadow)` from the direction | `rounded-overuse`, `shadow-overuse` |
| Brief fonts/colors chosen but never used | The brief was read, then ignored | Load tokens.css first and use the variables | `contract-font`, `contract-color` |
| Emoji as icons | Cheap and identical | The direction's imagery: SVG shapes, numerals, or no icons | `emoji-icon` (warning) |
| "Trusted by" strip with fake logos | Fake social proof | Remove it, or use real numbers with personality | eye |
| Gray-50 page, white cards | No atmosphere | The brief's background system | eye |
| Glassmorphism on every panel | Overused | At most one glass surface, and only in glass-aurora | eye |
| Fade-up on every element | Motion without intent | The direction's motion line: one load sequence and purposeful hovers | eye |
| Lorem ipsum / "Feature One" | Looks unfinished | Real, specific copy in the brief's voice | eye |
| The same button style for every action | No hierarchy | Primary / secondary / quiet, as in the component notes | eye |

## Self-test

Cover the logo. If someone could not tell this page from 20 others you have built, change the direction, not the details.
