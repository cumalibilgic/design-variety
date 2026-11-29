# Changelog

## 2.0.0 - 2026-11-29

### Added
- OKLCH palette generator (`palette_gen.py`) with seven harmony rules and guaranteed contrast (text >= 7:1, muted >= 4.5:1, accent >= 3:1, on-accent >= 4.5:1). Blue and violet hues are down-weighted.
- Catalogs (`catalog.py`): 26 page skeletons with ASCII wireframes and hero instructions, 16 CSS-only backgrounds, 7 type scales, 4 densities, font metadata with fallback stacks, banned and overused font lists, and sector and mood keywords (EN + TR).
- Three directions: risograph, wayfinding, scholarly (23 in total). Every direction now has 4+ font pairs, 4+ skeletons, 3+ backgrounds, a generator profile, component notes, voice and imagery.
- `seed.py --project` (deterministic seed from the name), `--context` (sector and mood steering), `--palette`, `--skeleton`, `--background`, `--out` (design contract), `--forget`.
- Design contract (`tokens.py`): `tokens.css`, Tailwind v3 preset and v4 `@theme` that replace the default palette, radii and shadows, plus `design-brief.md/.json`.
- `lint_design.py`: 13 rules for AI-look tells and contract drift, `dv-allow` suppressions with a required reason, and `--brand` mode.
- `references/skeletons.md`, `backgrounds.md` and `fonts.md` (generated), and `self-critique.md` (squint test).
- Examples rebuilt in seven directions; `tools/build_examples.py` keeps their token blocks in sync.
- `docs/index.html` comparison page with 1440px and 375px screenshots; `make_comparison.py` now works on Windows, macOS and Linux.
- `tools/measure_variety.py` (variety metrics) and `tools/check_trigger.py` (live skill-trigger check).
- Tests: variety thresholds, generated palettes, context, memory file robustness, contract files, lint fixtures, examples against their contracts, docs/SKILL.md/README in sync.

### Changed
- SKILL.md rewritten as a short workflow: brand / override / random modes, contract first, lint until clean, squint test. The description carries EN + TR trigger words.
- `--remember` now covers direction, accent hue family, fonts, skeleton, background and palette, and balances light and dark. v1 memory files are migrated, and corrupt or unwritable files are ignored.
- Inter, Inter Tight, Montserrat, Lato and Nunito removed from all font pairs.
- `references/layouts.md` replaced by the generated `skeletons.md`. `anti-patterns.md` maps each tell to a lint rule.

## 1.0.0

- 20 directions, 49 contrast-checked palettes, `seed.py` with `--type`, `--remember`, `--dark/--light`, `--direction`, `--seed`, `--json`, `--list`, generated direction docs, 17 tests.
