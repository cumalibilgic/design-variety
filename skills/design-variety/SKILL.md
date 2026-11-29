---
name: design-variety
description: Use for ANY visual front-end work - website, site, landing page, homepage, web app, dashboard, admin panel, portfolio, blog, online shop / e-commerce page, SaaS UI, app screen, UI components, HTML/CSS, React, Next.js, Vue, Svelte or Tailwind UI, a redesign, or "make it look better". Also Turkish requests - web sitesi, site, açılış sayfası, landing, arayüz, ekran, panel, yönetim paneli, gösterge paneli, uygulama arayüzü, mobil uygulama ekranı, tasarım, tema, portfolyo, blog, e-ticaret sayfası, "daha güzel yap". Before any UI code it picks a random but coherent design brief (direction, contrast-checked OKLCH palette, font pair, page skeleton, CSS background, type scale), writes it as binding tokens (CSS variables + Tailwind preset) and lints the result, so the output never falls back to the generic AI look (purple-blue gradient, Inter, centered hero, three equal cards, rounded-2xl). Skip the random pick only when the project already has its own brand or design system.
---

# Design Variety

Left alone, Claude drifts to one look: purple-blue gradient, Inter, centered hero, three equal cards, `rounded-2xl` + `shadow-lg`. The cause is that no style is ever *chosen*. This skill chooses one with randomness, turns it into tokens you must use, and checks the code afterwards. Scripts live in this skill's `scripts/` folder (use `python` instead of `python3` on Windows).

## 0. Pick the mode first

- **Brand mode**: the project already has a design system (custom colors/fonts in `tailwind.config.*`, a tokens or theme file, CSS variables, a brand guide) or the user gave brand colors/fonts. Do NOT randomize. Keep their tokens, still follow steps 4-6, and lint with `--brand`.
- **Override**: the user named a style ("brutalist olsun", "make it feel like a newspaper"). Their words win: `--direction <name>` if one in `references/directions/INDEX.md` matches, otherwise pass their words in `--context`.
- **Random** (default): everything else.

## 1. Generate the contract

```bash
python3 scripts/seed.py --type landing --project "Project Name" --context "sector, audience, mood" --remember --out design-contract
```

- `--type`: landing | dashboard | portfolio | ecommerce | tool | blog | game | community.
- `--project`: the seed comes from the name, so re-running for the same project gives the same brief.
- `--context`: free text in English or Turkish. Sector and mood steer the pick (a kids app and a law firm never get the same direction), and there is still randomness inside the fit.
- `--remember`: skips the directions, hue families, fonts, skeletons and backgrounds used by recent projects.
- If the brief truly clashes with the product, rerun with `--seed N` or `--direction`, and say why. Never fall back to defaults quietly.
- If Python is unavailable, open `references/directions/INDEX.md` and take row number (current minute mod 23) + 1. Then pick its first skeleton and background.

## 2. Read only what you need

The printed brief (it includes the wireframe and component notes), then `references/directions/<direction>.md`. Open `references/skeletons.md` / `references/backgrounds.md` only for the chosen keys.

## 3. Wire the tokens before any markup (binding)

- Any stack: load `design-contract/tokens.css` first. It has the palette, fonts, type steps, spacing, shape tokens, base styles and the background system.
- Tailwind v3: `presets: [require('./design-contract/tailwind.preset.cjs')]`. Tailwind v4: `@import "./design-contract/tailwind.theme.css";` after `@import "tailwindcss";`. Both remove the default palette, radii and shadows.
- Colors: only `bg surface text muted accent on-accent secondary line`. No hex/rgb/hsl in components and no `bg-indigo-500`-style classes. For a missing state color, use `color-mix()` from the tokens and say so.
- Fonts: only the two contract fonts. Shape: `var(--radius)`, `var(--border)`, `var(--shadow)` (`rounded-ui`, `shadow-ui` in Tailwind). Size: `var(--step-N)` (`text-step-N`).

## 4. Build the brief literally

- **Skeleton**: build the wireframe and the hero exactly as described. "Centered hero + three equal cards" is forbidden. Only the `centered-axis` skeleton may center the hero.
- **Background**: tokens.css already applies the system. Do not add another texture layer.
- **Components, voice, imagery**: as the brief says (button, card, nav, form, table). Write real, specific copy, never lorem ipsum.
- **Signature**: put the brief's signature element in 3+ places.
- **Rules**: follow the direction rules literally. They are concrete on purpose.
- **Always**: visible focus, `prefers-reduced-motion`, 44px tap targets, and a deliberately designed 375px layout.

## 5. Lint, fix, repeat

```bash
python3 scripts/lint_design.py src --contract design-contract/design-brief.json
```

Point it at the folders you wrote. Fix every error and rerun until it reports 0 errors; do not finish before that. For a genuine exception, add `/* dv-allow: <rule> -- <reason> */` in that file and tell the user.

## 6. Squint test

Follow `references/self-critique.md`. If you can take screenshots (Playwright, a browser preview, headless Chrome), capture 1440px and 375px and compare them with the brief. If you cannot, use the text checklist there. Ask: "Blurred, could this be any other AI-made site?" If yes, push the direction harder (scale, skeleton, signature), not the details.

## 7. Report

In three lines, say the direction, palette, fonts, skeleton and background. Then list any deviation from the brief with its reason, and the final lint result.

## References (open on demand)

- `references/directions/INDEX.md`: all directions; `references/directions/<name>.md`: one mini design system each
- `references/skeletons.md`: page skeletons with ASCII wireframes and CSS
- `references/backgrounds.md`: CSS-only background systems
- `references/fonts.md`: font pairs, fallbacks, banned fonts, type scales, densities
- `references/anti-patterns.md`: AI-look tells, mapped to lint rules
- `references/typography.md`: type rules
- `references/self-critique.md`: screenshot and text checklists
