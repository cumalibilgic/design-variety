# design-variety

[![tests](https://github.com/cumalibilgic/design-variety/actions/workflows/test.yml/badge.svg)](https://github.com/cumalibilgic/design-variety/actions/workflows/test.yml)

**Stop AI-built UIs from all looking the same.** A Claude Code skill.

![The default AI look vs. seven directions chosen by the skill](docs/comparison.png)

## The problem

Left alone, AI coding assistants converge on one look: purple-blue gradient, Inter, a centered hero, three identical cards, `rounded-2xl` + `shadow-lg` everywhere. Changing the colors is not enough. In v1 of this skill the colors already varied, yet three of the four example pages still had a hero stacked over three equal columns. The model drifts back to the default on every axis it is not told about. Even when it is told, it slips back to Tailwind and shadcn defaults while writing the code.

## How v2 fixes it

```
 seed.py  ->  brief (every axis chosen)  ->  design contract  ->  build  ->  lint_design.py  ->  squint test
   ^            direction, palette,          tokens.css,                    errors block            screenshot or
   |            fonts, skeleton,             Tailwind preset/theme          "done"                  text checklist
 context        background, scale,           brief .md/.json
 + memory       density, components
```

1. **Choose every axis, with randomness, before any code.** `seed.py` picks one of **23 design directions** and then, inside it: a palette, a font pair, one of **26 page skeletons** (each with an ASCII wireframe and a hero instruction), one of **16 CSS-only backgrounds**, a type-scale ratio, a spacing density, a signature detail, component notes, voice and imagery.
2. **Palettes are unlimited but safe.** The **62 curated palettes** are mixed with an OKLCH generator that uses harmony rules (monochrome, analogous, complementary, split-complementary, triadic, neutral-plus-one, tinted-ground). Contrast is guaranteed by construction: body text >= 7:1, muted >= 4.5:1, accent >= 3:1, text on accent >= 4.5:1. Blue and violet hues are down-weighted on purpose.
3. **Context-aware, still random.** `--project` seeds the pick from the project name, so the same project always gets the same brief. `--context "law firm, serious"` or `--context "çocuklar için oyun"` narrows the pool to fitting directions. A kids app and a law firm never share a direction.
4. **Cross-project memory.** `--remember` avoids recent directions, hue families, fonts, skeletons, backgrounds and palettes, and balances light and dark themes. A broken or missing memory file is ignored.
5. **A binding contract, not a suggestion.** `--out design-contract` writes `tokens.css`, a Tailwind v3 preset and a v4 `@theme`. The Tailwind files *replace* the default palette, radii and shadows, so `bg-indigo-500`, `rounded-2xl` and `shadow-lg` stop existing.
6. **A linter that says no.** `lint_design.py` fails on banned fonts, purple-blue gradients, default Tailwind colors, off-token colors, rounded/shadow overuse, three-equal-card sections, centered heroes and contract fonts or colors that are never used. SKILL.md does not let the model finish while errors remain.
7. **A squint test.** Screenshots at 1440px and 375px are compared with the brief, with a text checklist as the fallback when no browser is available.

Brand mode keeps an existing design system: no random pick, and lint runs with `--brand`. If the user names a style ("brutalist olsun"), that style wins.

## Install

```bash
# project-level
mkdir -p .claude/skills && cp -r skills/design-variety .claude/skills/
# or user-level
mkdir -p ~/.claude/skills && cp -r skills/design-variety ~/.claude/skills/
```

```powershell
Copy-Item -Recurse skills\design-variety $HOME\.claude\skills\
```

Then ask for any UI ("build a landing page for my bakery", "kahve dükkanım için bir site yap"). The skill triggers on its own. It needs Python 3.8+ and uses only the standard library.

## Usage

```bash
cd skills/design-variety
python3 scripts/seed.py --type landing                                   # random brief
python3 scripts/seed.py --type landing --project "Karga Coffee" \
        --context "coffee subscription, warm" --remember --out design-contract
python3 scripts/seed.py --type dashboard --dark                          # dark, dashboard-friendly
python3 scripts/seed.py --direction brutalist                            # user asked for a style
python3 scripts/seed.py --palette generated --skeleton bento --background dot-grid
python3 scripts/seed.py --json | --list | --forget
python3 scripts/lint_design.py src --contract design-contract/design-brief.json
python3 scripts/lint_design.py src --brand                               # existing design system
```

| Flag | What it does |
|---|---|
| `--type` | landing, dashboard, portfolio, ecommerce, tool, blog, game, community |
| `--project NAME` | seed derived from the name: the same project gets the same brief |
| `--context TEXT` | sector / audience / mood keywords (EN + TR) steer the pick |
| `--remember` / `--forget` | multi-axis memory in `~/.design-variety/history.json` (`DESIGN_VARIETY_HOME` overrides) |
| `--out DIR` | write the contract: `tokens.css`, `tailwind.preset.cjs`, `tailwind.theme.css`, `design-brief.md/.json` |
| `--palette` | `auto` (default), `curated` or `generated` |
| `--skeleton`, `--background` | force one axis |
| `--direction`, `--dark`, `--light`, `--seed`, `--json`, `--list` | as in v1 |

Lint rules: `banned-font`, `overused-font`, `ai-gradient`, `tailwind-palette`, `off-token-color`, `rounded-overuse`, `shadow-overuse`, `three-equal-cards`, `centered-hero`, `contract-font`, `contract-color`, `emoji-icon`, `raw-radius`. A real exception goes in that file as `/* dv-allow: <rule> -- <reason> */`. A dv-allow without a reason does not count.

## Before / after (same `tools/measure_variety.py`, 500 seeds)

| Metric | v1 | v2 |
|---|---|---|
| Directions / top share | 20 / 6.6% | 23 / 5.6% |
| Distinct palettes / top share | 53 / 3.4% | 355 / 2.0% |
| Distinct display fonts | 55 | 95 |
| Layouts (skeletons) | 13 | 25 of 26 hit in this sample (all 26 reachable; tests check it) |
| Backgrounds / type scales / densities | not in brief | 16 / 7 / 4 |
| Top accent hue family | red 36.6% | orange 28.0% |
| Blue + purple accents | 8.0% | 3.2% |
| Dark share | 47% | 56% |
| Distinct (direction, palette, font, layout) combos | 309 | 478 |
| With `--remember`: consecutive same accent hue / layout / font / background | 23% / 9% / 0.2% / n.a. | 10% / 0% / 0% / 0% |
| Example pages with a three-equal-cards section (lint) | 3 of 4 | 0 of 7 |

Consecutive briefs share 1.67 of 11 axes on average in v2, against 1.23 of 8 in v1. That is about 15% of the axes in both cases, but v2 controls three more axes.

## Examples

`examples/` has the same product (a coffee subscription) built without the skill and in seven directions. Each page starts with the `seed.py` command that produced its brief. The tests lint every page against that contract. `docs/index.html` shows them side by side at 1440px and 375px.

| File | Direction | Skeleton | Background |
|---|---|---|---|
| `00-default-ai.html` | what you get **without** the skill | centered hero + 3 cards | purple-blue gradient |
| `01-brutalist.html` | brutalist, Hazard | marquee-grid | hatch |
| `02-editorial.html` | editorial, Ink Night | magazine-grid | paper-grain |
| `03-dark-luxe.html` | dark-luxe, Bordeaux | filmstrip | vignette-grain |
| `04-playful-geometric.html` | playful-geometric, Candy | bento | dot-grid |
| `05-retro-terminal.html` | retro-terminal, generated amber | terminal-stream | scanlines |
| `06-risograph.html` | risograph, generated pink + green | overlap | halftone |
| `07-wayfinding.html` | wayfinding, Highway | split | duotone-split |

Rebuild the screenshots with `python docs/make_comparison.py`. It needs Chrome, Chromium or Edge, plus Pillow for the contact sheet.

## Does the skill trigger by itself?

- `tests/test_docs.py` checks that the SKILL.md description stays under 1024 characters and contains English and Turkish trigger words (website, landing page, dashboard, web app, arayüz, açılış sayfası, panel ...).
- `python tools/check_trigger.py` runs 12 real prompts (8 should trigger, 4 should not, EN + TR) through `claude -p` in a throwaway project and reports whether the Skill tool was called. It costs tokens, so it is not part of CI.

## Repo layout

```
skills/design-variety/
  SKILL.md                  short binding workflow (modes, 7 steps)
  scripts/
    data.py                 the 23 directions            <- edit this
    catalog.py              skeletons, backgrounds, scales, densities, fonts, context keywords
    palette_gen.py          OKLCH palette generator with contrast guarantee
    seed.py                 brief generator (CLI)
    tokens.py               contract writer (CSS, Tailwind v3/v4, md, json)
    lint_design.py          AI-look and contract linter (CLI)
    build_docs.py           regenerates references/ from data.py and catalog.py
  references/               directions/*.md, skeletons.md, backgrounds.md, fonts.md,
                            anti-patterns.md, typography.md, self-critique.md
tests/                      variety thresholds, palettes, context, memory, contract, lint, examples, docs
tools/                      measure_variety.py, build_examples.py, check_trigger.py
examples/  docs/            demo pages, screenshots, comparison page
```

## Extending

- **New direction**: copy an entry in `scripts/data.py`. Give it at least 4 font pairs, 4 skeletons and 3 backgrounds, plus a `palette_gen` profile, components, voice and imagery.
- **New skeleton or background**: add it to `scripts/catalog.py` (wireframe, hero and CSS; backgrounds may only use tokens), then list it under the directions it fits.
- **New sector or mood keywords**: edit `CONTEXTS` / `MOODS` in `scripts/catalog.py`.
- Then run:

```bash
python3 skills/design-variety/scripts/build_docs.py
python3 tools/build_examples.py
python3 -m unittest discover -s tests
```

The tests fail on low contrast, a banned font, an unreachable catalog entry, a variety threshold breach, stale docs or an example that drifts from its contract.

## Türkçe özet

**Sorun:** Yapay zekâyla yapılan siteler hep aynı görünüyor: mor-mavi gradient, Inter, ortalanmış hero, 3 eş kart, `rounded-2xl`. Model bir stil seçmiyor, her eksende en olası varsayılana kayıyor. Kod yazarken de Tailwind ve shadcn varsayılanlarına dönüyor.

**Çözüm:**
- `seed.py`, kod yazılmadan önce her ekseni rastgele ama uyumlu biçimde seçiyor: 23 yön, OKLCH palet (kontrast garantili), font çifti, wireframe'li 26 iskelet, 16 CSS arka plan, tip ölçeği, yoğunluk ve bileşen dili.
- `--project` aynı projeye hep aynı brief'i veriyor.
- `--context "avukatlık bürosu"` sektöre uygun yönleri seçiyor; Türkçe anahtar kelimeleri de tanıyor.
- `--remember` son projelerde kullanılan yön, renk ailesi, font, iskelet ve arka planı tekrarlatmıyor.
- `--out design-contract` bağlayıcı token dosyalarını yazıyor (CSS ve Tailwind; Tailwind'in varsayılan renkleri silinir).
- `lint_design.py` yasak font, mor-mavi gradient, token dışı renk, 3 eş kart ve ortalı hero gibi kalıpları hata olarak raporluyor. Hata varken iş bitmiş sayılmıyor.
- Mevcut bir marka varsa rastgelelik kapanıyor (`--brand`). Kullanıcı bir stil isterse o stil uygulanıyor.

**Kurulum:** `skills/design-variety` klasörünü `.claude/skills/` içine kopyala. Python 3.8+ yeterli, ek paket gerekmiyor.

**Genişletme:**
1. Yeni yön için `scripts/data.py` dosyasını düzenle.
2. İskelet, arka plan veya anahtar kelime için `scripts/catalog.py` dosyasını düzenle.
3. `build_docs.py`, `tools/build_examples.py` ve testleri çalıştır.

## License

MIT
