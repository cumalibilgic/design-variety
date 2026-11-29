"""Cross-direction catalogs: page skeletons, CSS backgrounds, type scales,
densities, font metadata, banned fonts and context profiles.

Directions (data.py) say WHICH of these fit them; this file says WHAT they are.
Everything here is plain data. Edit, then run build_docs.py and the tests.
All strings stay ASCII so the CLI prints fine on any console.
"""

# ---------------------------------------------------------------------------
# Page skeletons. "centered": True means the skeleton is symmetric around a
# centered axis; the brief marks it and lint allows a centered hero only then.
# The generic "centered hero + 3 equal cards" is NOT in this catalog on purpose.
# ---------------------------------------------------------------------------
SKELETONS = {
    "split": {
        "description": "Split screen: fixed left panel, scrolling right panel",
        "types": ["landing", "portfolio", "tool"],
        "hero": "Left half is the hero and stays pinned (name, one line, CTA); right half scrolls through content.",
        "wireframe": r"""
+-------------------+----------------------+
| LOGO              | section 1  (scrolls) |
|                   |----------------------|
| BIG TITLE         | section 2            |
| one line          |----------------------|
| [cta]             | section 3            |
| (sticky, 40%)     | ...                  |
+-------------------+----------------------+""",
        "css": ".split { display: grid; grid-template-columns: minmax(320px, 40%) 1fr; min-height: 100vh; }\n"
               ".split > aside { position: sticky; top: 0; height: 100vh; }\n"
               "@media (max-width: 800px) { .split { grid-template-columns: 1fr; } .split > aside { position: static; height: auto; } }",
    },
    "asym-grid": {
        "description": "Asymmetric 12-col grid; hero text spans 8 cols, offset right, small note bottom-left",
        "types": ["landing", "portfolio", "blog", "ecommerce"],
        "hero": "Headline starts at column 2-3 and spans 8; a small note sits low-left; nothing is centered.",
        "wireframe": r"""
+------------------------------------------+
| logo                      nav nav  [cta] |
|     HEADLINE SPANS COLS 3-10,            |
|     FLUSH LEFT, RAGGED RIGHT             |
| note  |                 | image 4 cols | |
| (low) |                 |              | |
+-------+--------------+--+--------------+-+
| 3 col | 6 col lead   | 3 col side note  |""",
        "css": ".grid { display: grid; grid-template-columns: repeat(12, 1fr); gap: 1.5rem; }\n"
               ".hero-text { grid-column: 3 / span 8; }\n"
               ".hero-note { grid-column: 1 / span 3; align-self: end; }",
    },
    "bento": {
        "description": "Bento grid with deliberately unequal tiles (never a uniform card grid)",
        "types": ["landing", "tool", "dashboard", "ecommerce"],
        "hero": "The largest tile IS the hero (4x3); the rest are 2x2, 2x1, 3x2 - no two tiles the same size side by side.",
        "wireframe": r"""
+------------------------+---------+
|                        |  B 2x2  |
|   A  (hero, 4x3)       |         |
|                        +---------+
|                        |  C 2x1  |
+-----------+------------+---------+
|  D 3x2    |   E 3x1              |
|           +----------------------+""",
        "css": ".bento { display: grid; grid-template-columns: repeat(6, 1fr); grid-auto-rows: 140px; gap: 1rem; }\n"
               ".bento .a { grid-column: span 4; grid-row: span 3; }\n"
               ".bento .b { grid-column: span 2; grid-row: span 2; }\n"
               ".bento .c { grid-column: span 2; }\n"
               ".bento .d { grid-column: span 3; grid-row: span 2; }",
    },
    "long-column": {
        "description": "One long narrow column with oversized numbered sections (manifesto)",
        "types": ["blog", "landing", "portfolio"],
        "hero": "No hero block: the page opens with section 01 and a sentence set huge; the column never exceeds ~38rem.",
        "wireframe": r"""
+------------------------------------------+
|           01                             |
|           A SENTENCE SET HUGE            |
|           body text, 38rem measure       |
|           02                             |
|           next claim, huge               |
|           body ...                       |
|           (single column, left-of-center)|""",
        "css": ".col { max-width: 38rem; margin-left: clamp(1rem, 12vw, 14rem); }\n"
               ".col .num { font-size: clamp(4rem, 10vw, 9rem); line-height: .8; }",
    },
    "bands": {
        "description": "Full-bleed horizontal bands of alternating color, each with a different internal layout",
        "types": ["landing", "ecommerce", "community"],
        "hero": "First band is a solid color field with the headline at one edge; every following band changes both color and inner layout.",
        "wireframe": r"""
+==========================================+
| BAND 1 (accent)  HEADLINE at left edge   |
+==========================================+
| band 2 (bg)   | 2 cols: text | figure    |
+==========================================+
| BAND 3 (text color) one huge stat        |
+==========================================+
| band 4 (surface)  list rows              |""",
        "css": ".band { padding-block: var(--section); }\n"
               ".band:nth-of-type(3n+1) { background: var(--accent); color: var(--on-accent); }\n"
               ".band:nth-of-type(3n+2) { background: var(--surface); }",
    },
    "overlap": {
        "description": "Overlapping layers: cards that overlap the hero and each other, slight rotation",
        "types": ["landing", "portfolio", "community", "game"],
        "hero": "Hero image/shape block is overlapped by the headline and by 2 rotated cards of different sizes.",
        "wireframe": r"""
+------------------------------------------+
|   +----------------+                     |
|   | HEADLINE  +----+------+              |
|   | on shape  | card -2deg|   +-----+    |
|   +-----------|           |   |card |    |
|               +-----------+   |+3deg|    |
|                               +-----+    |""",
        "css": ".overlap > .card { margin-top: -4rem; position: relative; z-index: 1; transform: rotate(-1.5deg); }\n"
               ".overlap > .card:nth-child(even) { transform: rotate(2deg); margin-left: 12%; }",
    },
    "filmstrip": {
        "description": "Horizontal scroll-snap filmstrip for the main content",
        "types": ["portfolio", "ecommerce", "landing"],
        "hero": "A short title bar, then the first frame of a horizontal strip fills the viewport; the next frame peeks in.",
        "wireframe": r"""
+------------------------------------------+
| title                         01 / 07  ->|
+----------------------------+-------------+
|                            |             |
|  FRAME 1 (80vw)            | FRAME 2 ... |
|                            |             |
+----------------------------+-------------+""",
        "css": ".strip { display: flex; overflow-x: auto; scroll-snap-type: x mandatory; gap: 1rem; }\n"
               ".strip > * { flex: 0 0 min(80vw, 520px); scroll-snap-align: start; }",
    },
    "index-rows": {
        "description": "Index/table-of-contents: full-width list rows with hover reveal instead of cards",
        "types": ["portfolio", "blog", "tool", "community"],
        "hero": "A one-line title, then the content list starts immediately: number | title | meta, full width rows.",
        "wireframe": r"""
+------------------------------------------+
| TITLE                         filter ... |
|------------------------------------------|
| 01  Row title                   meta  -> |
|------------------------------------------|
| 02  Row title (hover: preview)  meta  -> |
|------------------------------------------|
| 03  Row title                   meta  -> |""",
        "css": ".row { display: grid; grid-template-columns: 4rem 1fr auto; padding: 1.25rem 0; border-top: var(--border); }\n"
               ".row:hover { padding-left: 1rem; transition: padding .2s; }",
    },
    "poster": {
        "description": "Poster composition: one huge headline, tiny supporting text, big empty space",
        "types": ["landing", "game", "portfolio"],
        "hero": "The headline fills 60-80% of the first screen width, cropped or rotated; supporting text is tiny and pinned to a corner.",
        "wireframe": r"""
+------------------------------------------+
| tiny label                     tiny info |
|                                          |
| HUGE                                     |
|    HEADLINE                              |
|        CROPPED                           |
| tiny text                        [cta]   |
+------------------------------------------+""",
        "css": ".poster { min-height: 100vh; display: grid; grid-template-rows: auto 1fr auto; padding: var(--space-4); }\n"
               ".poster h1 { font-size: clamp(4rem, 16vw, 18rem); line-height: .85; margin: 0; }",
    },
    "dense-table": {
        "description": "Data table as the hero, KPIs as a thin strip above it (not KPI cards)",
        "types": ["dashboard", "tool"],
        "hero": "KPI strip (inline numbers separated by rules) on top, then the table fills the screen.",
        "wireframe": r"""
+------------------------------------------+
| KPI 12.4k | KPI 3.1% | KPI 88 | range v  |
|------------------------------------------|
| col      | col   | col    | col  | col   |
|----------+-------+--------+------+-------|
| row ...                                  |
| row ...  (sticky header, tabular nums)   |""",
        "css": ".kpis { display: flex; gap: 2rem; border-bottom: var(--border); padding: .75rem 0; font-variant-numeric: tabular-nums; }\n"
               "table { width: 100%; border-collapse: collapse; font-variant-numeric: tabular-nums; }\n"
               "th { text-align: left; position: sticky; top: 0; background: var(--bg); }",
    },
    "rail-modules": {
        "description": "Narrow icon rail + modules of mixed sizes, each with its own header style",
        "types": ["dashboard", "tool"],
        "hero": "No hero: a 64px rail and a 12-col module grid where one module spans 8 cols and is visibly primary.",
        "wireframe": r"""
+--+---------------------------------------+
|o | MODULE (8 cols, primary)  | mod (4)   |
|o |                           |           |
|o |---------------------------+-----------|
|o | mod (4) | mod (4) | full-width strip  |
|  |         |         |                   |
+--+---------------------------------------+""",
        "css": ".app { display: grid; grid-template-columns: 64px 1fr; min-height: 100vh; }\n"
               ".modules { display: grid; grid-template-columns: repeat(12, 1fr); gap: 1rem; padding: 1rem; }\n"
               ".modules .wide { grid-column: span 8; } .modules .narrow { grid-column: span 4; }",
    },
    "command-center": {
        "description": "Panel mosaic like a control room: mixed densities, status lights, one dominant panel",
        "types": ["dashboard", "game", "tool"],
        "hero": "One dominant panel takes 2/3 width and full height; small dense panels stack beside it.",
        "wireframe": r"""
+-------------------------+--------+-------+
| MAIN PANEL              | panel  | stat  |
| (2 rows)                |--------+-------|
|                         | log stream     |
|                         |----------------|
|                         | status lights  |
+-------------------------+----------------+""",
        "css": ".mosaic { display: grid; grid-template-columns: 2fr 1fr 1fr; grid-template-rows: 2fr 1fr; gap: 8px; min-height: 100vh; padding: 8px; }\n"
               ".mosaic .main { grid-row: span 2; }",
    },
    "magazine-grid": {
        "description": "Magazine grid: one large lead story, mixed-size secondary items, dateline strip",
        "types": ["blog", "ecommerce", "community"],
        "hero": "Dateline strip, then a lead story spanning 4 of 6 columns and 2 rows; secondary items in mixed sizes.",
        "wireframe": r"""
+------------------------------------------+
| No. 14 - Winter         section  section |
|--------------------------+---------------|
| LEAD STORY (4 cols x 2)  | side item     |
|                          |---------------|
|                          | side item     |
|-------------+------------+---------------|
| wide (3)    | wide (3)                   |""",
        "css": ".mag { display: grid; grid-template-columns: repeat(6, 1fr); gap: 1.5rem; }\n"
               ".mag .lead { grid-column: span 4; grid-row: span 2; } .mag .side { grid-column: span 2; } .mag .wide { grid-column: span 3; }",
    },
    "sidebar-doc": {
        "description": "Persistent left table-of-contents sidebar, reading column, notes in the right margin",
        "types": ["blog", "tool", "portfolio", "community", "landing"],
        "hero": "Title and a one-paragraph abstract at the top of the reading column; the sidebar is visible from the first screen.",
        "wireframe": r"""
+----------+-------------------+-----------+
| CONTENTS | TITLE             |           |
| 1 Intro  | abstract ...      | margin    |
| 2 How    |-------------------| note (1)  |
| 3 Price  | 1. section body   |           |
| 4 FAQ    | ...               | note (2)  |
| (sticky) |                   |           |
+----------+-------------------+-----------+""",
        "css": ".doc { display: grid; grid-template-columns: 14rem minmax(0, 42rem) 1fr; gap: 3rem; }\n"
               ".doc nav { position: sticky; top: 2rem; align-self: start; }\n"
               ".doc aside.note { font-size: var(--step--1); }",
    },
    "zigzag-offset": {
        "description": "Staggered rows that alternate sides and change width; a connecting line runs between them",
        "types": ["landing", "ecommerce", "blog"],
        "hero": "Headline block hugs the right edge; the first content row starts on the left, the next on the right, each a different width.",
        "wireframe": r"""
+------------------------------------------+
|                   HEADLINE (right edge)  |
| +-----------------+                      |
| | row 1 (7 cols)  |--.                   |
| +-----------------+  |  +--------------+ |
|                      '--| row 2 (5)    | |
|      +---------------+  +--------------+ |
|      | row 3 (6)     |                   |""",
        "css": ".zz > :nth-child(odd) { grid-column: 1 / span 7; }\n"
               ".zz > :nth-child(even) { grid-column: 7 / -1; }\n"
               ".zz > :nth-child(3n) { grid-column: 3 / span 6; }",
    },
    "broadsheet": {
        "description": "Newspaper broadsheet: masthead, 4-5 text columns with vertical rules, boxed sidebar",
        "types": ["blog", "landing", "community"],
        "hero": "Masthead across the full width, double rule, then the lead headline spans 3 columns over justified text columns.",
        "wireframe": r"""
+==========================================+
|        THE MASTHEAD  - date - No. 14     |
+==========================================+
| LEAD HEADLINE (3 cols)       | INSIDE    |
|------------------------------| index box |
| col | col | col              |-----------|
| text| text| text             | ad box    |""",
        "css": ".sheet { display: grid; grid-template-columns: repeat(5, 1fr); column-gap: 1.25rem; }\n"
               ".sheet .cols { grid-column: span 4; columns: 3; column-rule: 1px solid var(--line); text-align: justify; hyphens: auto; }",
    },
    "scroll-stack": {
        "description": "Full-viewport sticky sections that stack over each other on scroll like a deck",
        "types": ["landing", "portfolio"],
        "hero": "Section 1 is a full-screen statement; each next section slides up and covers the previous one (position: sticky).",
        "wireframe": r"""
+------------------------------------------+
| SECTION 1 (100vh, sticky top:0)          |
|  +---------------------------------------+
|  | SECTION 2 slides over (top: 2rem)     |
|  |  +------------------------------------+
|  |  | SECTION 3 (top: 4rem)              |
+--+--+------------------------------------+""",
        "css": ".stack > section { position: sticky; top: calc(var(--i, 0) * 2rem); min-height: 100vh; }\n"
               ".stack > section:nth-child(2) { --i: 1; } .stack > section:nth-child(3) { --i: 2; }",
    },
    "marquee-grid": {
        "description": "A giant running marquee as the hero, then a dense uneven grid",
        "types": ["landing", "ecommerce", "community"],
        "hero": "The headline is a full-width marquee in huge type (respecting reduced motion); a meta strip sits under it.",
        "wireframe": r"""
+------------------------------------------+
| logo                              [cta]  |
|==========================================|
| >>> HUGE WORDS RUNNING >>> HUGE WORDS >> |
|==========================================|
| meta | meta | meta                       |
|------+---------------+-------------------|
| 2 col| 5 col         | 3 col  | 2 col    |""",
        "css": ".marquee { overflow: hidden; white-space: nowrap; }\n"
               ".marquee > span { display: inline-block; animation: run 30s linear infinite; }\n"
               "@keyframes run { to { transform: translateX(-50%); } }",
    },
    "canvas-workspace": {
        "description": "App workspace: top toolbar, layers panel left, canvas center, inspector right",
        "types": ["tool", "dashboard", "game"],
        "hero": "No marketing hero: the working canvas is visible immediately with a real example loaded.",
        "wireframe": r"""
+------------------------------------------+
| file  edit  view        [share] [export] |
+--------+-------------------+-------------+
| layers | CANVAS            | inspector   |
| - a    | (real example)    | prop  [  ]  |
| - b    |                   | prop  [  ]  |
+--------+-------------------+-------------+
| status bar                               |""",
        "css": ".ws { display: grid; grid-template: auto 1fr auto / 14rem 1fr 18rem; height: 100vh; }\n"
               ".ws > header, .ws > footer { grid-column: 1 / -1; }",
    },
    "shelf": {
        "description": "Store shelf: one hero product huge, then shelf rows of differently sized products",
        "types": ["ecommerce", "landing"],
        "hero": "One product dominates (6 of 12 cols, tall) next to its story; below, rows mix 1 big + 3 small items.",
        "wireframe": r"""
+------------------------------------------+
| HERO PRODUCT (6 cols) | story, price     |
|  big image            | [add to cart]    |
|-----------------------+------------------|
| shelf: [ big ] [s] [s] [s]   filter v    |
|------------------------------------------|
| shelf: [s] [s] [  big  ] [s]             |""",
        "css": ".shelf { display: grid; grid-template-columns: 2fr 1fr 1fr 1fr; gap: 1rem; border-bottom: var(--border); }\n"
               ".shelf:nth-of-type(even) { grid-template-columns: 1fr 1fr 2fr 1fr; }",
    },
    "timeline-spine": {
        "description": "Vertical spine with entries alternating sides, dates on the spine",
        "types": ["blog", "portfolio", "landing", "community"],
        "hero": "The title sits at the top of the spine like the first entry; there is no separate hero block.",
        "wireframe": r"""
+------------------------------------------+
|             TITLE (top of spine)         |
|                    |                     |
|   entry 2026 ------o                     |
|                    o------ entry 2025    |
|   entry 2024 ------o                     |
|                    |                     |""",
        "css": ".spine { position: relative; display: grid; grid-template-columns: 1fr 2px 1fr; }\n"
               ".spine::before { content: ''; grid-column: 2; background: var(--text); }",
    },
    "terminal-stream": {
        "description": "One prompt/log stream as the page, with a thin status column",
        "types": ["tool", "landing", "game", "community", "dashboard"],
        "hero": "The first screen is a prompt that types the headline; content follows as command output blocks.",
        "wireframe": r"""
+-------------------------------+----------+
| > whoami                      | STATUS   |
| HEADLINE AS OUTPUT            | online o |
| > ls features                 | v2.4.1   |
| [01] ...  [02] ...            |          |
| > _                           | 12:04:33 |
+-------------------------------+----------+""",
        "css": ".term { display: grid; grid-template-columns: 1fr 14rem; min-height: 100vh; }\n"
               ".term pre, .term .out { white-space: pre-wrap; font-family: var(--font-body); }",
    },
    "book-spread": {
        "description": "Two-page book spread: left page is a big numeral or image, right page is text",
        "types": ["portfolio", "blog", "landing", "ecommerce"],
        "hero": "Spread 1: left page holds a huge numeral/figure, right page the title and a paragraph; a gutter line splits them.",
        "wireframe": r"""
+--------------------+|+-------------------+
|                    |||  TITLE            |
|      1             |||  paragraph ...    |
|   (huge numeral    |||                   |
|    or figure)      |||  folio  p. 1      |
+--------------------+|+-------------------+
          spread 2, spread 3 ...""",
        "css": ".spread { display: grid; grid-template-columns: 1fr 1px 1fr; min-height: 90vh; }\n"
               ".spread > .gutter { background: var(--line); }",
    },
    "centered-axis": {
        "description": "Symmetric central axis with framed sections (only where the direction demands symmetry)",
        "types": ["landing", "ecommerce", "portfolio"],
        "centered": True,
        "hero": "A framed, symmetric title block on the central axis with ornament above and below; sections alternate frame shapes.",
        "wireframe": r"""
+------------------------------------------+
|              <> ornament <>              |
|          +--------------------+          |
|          |   TITLE, CENTERED  |          |
|          |   framed, ornament |          |
|          +--------------------+          |
|      [ frame ]  --<>--  [ frame ]        |""",
        "css": ".axis { display: grid; justify-items: center; text-align: center; }\n"
               ".axis .frame { border: var(--border); padding: var(--space-4); }",
    },
    "feed-columns": {
        "description": "Community feed: left rail, main feed with mixed post types, right sticky 'now' column",
        "types": ["community", "blog"],
        "hero": "A compact welcome line above the feed; the feed itself starts in the first screen.",
        "wireframe": r"""
+--------+---------------------+-----------+
| rail   | welcome line        | NOW       |
| home   |---------------------| - event   |
| groups | post (text)         | - member  |
| events | post (image, wide)  |           |
|        | post (poll)         | (sticky)  |
+--------+---------------------+-----------+""",
        "css": ".feed { display: grid; grid-template-columns: 12rem minmax(0, 40rem) 16rem; gap: 2rem; }\n"
               ".feed > aside:last-child { position: sticky; top: 1rem; align-self: start; }",
    },
    "hud-frame": {
        "description": "Full-bleed scene with a heads-up display: content in the four corners and edges",
        "types": ["game", "landing"],
        "hero": "A full-screen scene (CSS shapes) with title bottom-left, stats top-right, CTA bottom-right like a game HUD.",
        "wireframe": r"""
+------------------------------------------+
| [logo]                     HP 87  LV 12  |
|                                          |
|            ( full-bleed scene )          |
|                                          |
| TITLE                                    |
| subtitle                      [ PLAY > ] |
+------------------------------------------+""",
        "css": ".hud { position: relative; min-height: 100vh; }\n"
               ".hud > * { position: absolute; } .hud .tl { top: 1rem; left: 1rem; } .hud .br { bottom: 1rem; right: 1rem; }",
    },
}

# ---------------------------------------------------------------------------
# CSS-only backgrounds. Every one uses tokens only, no image files.
# "cost": rendering cost; "high" ones must not be animated or fixed-position.
# ---------------------------------------------------------------------------
_GRAIN = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E"
          "%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' "
          "stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .10 0'/%3E"
          "%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E\")")

BACKGROUNDS = {
    "flat": {
        "name": "Flat ground",
        "description": "One solid color. Character comes from type and layout, not the background.",
        "cost": "none",
        "css": "body { background: var(--bg); }",
    },
    "paper-grain": {
        "name": "Paper grain",
        "description": "Fine fractal noise over the ground, like uncoated paper.",
        "cost": "low",
        "css": "body { background-color: var(--bg); background-image: " + _GRAIN + "; }",
    },
    "dot-grid": {
        "name": "Dot grid",
        "description": "Small dots on a 24px grid, like engineering paper.",
        "cost": "low",
        "css": "body { background-color: var(--bg);\n"
               "  background-image: radial-gradient(color-mix(in srgb, var(--text) 18%, transparent) 1px, transparent 1.5px);\n"
               "  background-size: 24px 24px; }",
    },
    "line-grid": {
        "name": "Line grid",
        "description": "Two layered grids (24px minor, 120px major), blueprint style.",
        "cost": "low",
        "css": "body { background-color: var(--bg);\n"
               "  background-image:\n"
               "    linear-gradient(color-mix(in srgb, var(--text) 14%, transparent) 1px, transparent 1px),\n"
               "    linear-gradient(90deg, color-mix(in srgb, var(--text) 14%, transparent) 1px, transparent 1px),\n"
               "    linear-gradient(color-mix(in srgb, var(--text) 6%, transparent) 1px, transparent 1px),\n"
               "    linear-gradient(90deg, color-mix(in srgb, var(--text) 6%, transparent) 1px, transparent 1px);\n"
               "  background-size: 120px 120px, 120px 120px, 24px 24px, 24px 24px; }",
    },
    "hatch": {
        "name": "Diagonal hatch",
        "description": "Thin 45deg hatching, like an engraving or a print shop proof.",
        "cost": "low",
        "css": "body { background-color: var(--bg);\n"
               "  background-image: repeating-linear-gradient(45deg, color-mix(in srgb, var(--text) 7%, transparent) 0 1px, transparent 1px 9px); }",
    },
    "halftone": {
        "name": "Halftone fade",
        "description": "Accent halftone dots that fade out across the top of the page.",
        "cost": "medium",
        "css": "body { background-color: var(--bg); position: relative; isolation: isolate; }\n"
               "body::before { content: ''; position: fixed; inset: 0 0 55% 0; pointer-events: none; z-index: -1;\n"
               "  background-image: radial-gradient(color-mix(in srgb, var(--accent) 45%, transparent) 30%, transparent 32%);\n"
               "  background-size: 14px 14px;\n"
               "  -webkit-mask-image: linear-gradient(to bottom, rgba(0,0,0,1), transparent); mask-image: linear-gradient(to bottom, rgba(0,0,0,1), transparent); }",
    },
    "color-bands": {
        "name": "Color bands",
        "description": "Sections alternate bg / surface / accent as full-bleed bands (set on sections, not body).",
        "cost": "none",
        "css": "body { background: var(--bg); }\n"
               "main > section:nth-of-type(3n+2) { background: var(--surface); }\n"
               "main > section:nth-of-type(3n) { background: var(--accent); color: var(--on-accent); }",
    },
    "duotone-split": {
        "name": "Duotone split",
        "description": "A hard-edged vertical split: one third secondary/accent field, two thirds ground.",
        "cost": "none",
        "css": "body { background: linear-gradient(90deg, color-mix(in srgb, var(--secondary) 35%, var(--bg)) 0 34%, var(--bg) 34% 100%); }",
    },
    "soft-mesh": {
        "name": "Soft mesh",
        "description": "Two large, blurred-looking radial fields from the palette's accent and secondary (never purple-to-blue).",
        "cost": "low",
        "css": "body { background-color: var(--bg);\n"
               "  background-image:\n"
               "    radial-gradient(60vw 50vh at 85% 10%, color-mix(in srgb, var(--accent) 22%, transparent), transparent 70%),\n"
               "    radial-gradient(50vw 50vh at 5% 90%, color-mix(in srgb, var(--secondary) 20%, transparent), transparent 70%); }",
    },
    "scanlines": {
        "name": "Scanlines",
        "description": "CRT scanlines plus a soft vignette. Static, never animated.",
        "cost": "low",
        "css": "body { background-color: var(--bg);\n"
               "  background-image:\n"
               "    repeating-linear-gradient(0deg, rgba(0,0,0,.22) 0 1px, transparent 1px 3px),\n"
               "    radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,.45)); }",
    },
    "concentric": {
        "name": "Concentric rings",
        "description": "Rings radiating from one corner in accent and secondary.",
        "cost": "low",
        "css": "body { background-color: var(--bg);\n"
               "  background-image: repeating-radial-gradient(circle at 100% 0%, color-mix(in srgb, var(--accent) 14%, transparent) 0 18px,\n"
               "    transparent 18px 36px, color-mix(in srgb, var(--secondary) 12%, transparent) 36px 54px, transparent 54px 72px); }",
    },
    "sunburst": {
        "name": "Sunburst rays",
        "description": "Conic rays from a point above the hero, very low contrast.",
        "cost": "low",
        "css": "body { background-color: var(--bg);\n"
               "  background-image: repeating-conic-gradient(from 0deg at 50% -10%, color-mix(in srgb, var(--accent) 10%, transparent) 0 6deg, transparent 6deg 12deg); }",
    },
    "checker": {
        "name": "Checkerboard",
        "description": "A small, low-contrast checkerboard.",
        "cost": "low",
        "css": "body { background-color: var(--bg);\n"
               "  background-image: conic-gradient(color-mix(in srgb, var(--secondary) 16%, transparent) 25%, transparent 0 50%,\n"
               "    color-mix(in srgb, var(--secondary) 16%, transparent) 0 75%, transparent 0);\n"
               "  background-size: 32px 32px; }",
    },
    "vignette-grain": {
        "name": "Vignette and grain",
        "description": "Dark edges plus grain; cinematic and quiet.",
        "cost": "low",
        "css": "body { background-color: var(--bg);\n"
               "  background-image: radial-gradient(ellipse at 50% 30%, transparent 40%, rgba(0,0,0,.5)), " + _GRAIN + "; }",
    },
    "ruled-margin": {
        "name": "Ruled notebook",
        "description": "Horizontal ruled lines on the body line-height plus a margin line.",
        "cost": "low",
        "css": "body { background-color: var(--bg);\n"
               "  background-image:\n"
               "    linear-gradient(90deg, transparent 4.5rem, color-mix(in srgb, var(--accent) 45%, transparent) 4.5rem 4.6rem, transparent 4.6rem),\n"
               "    repeating-linear-gradient(to bottom, transparent 0 calc(1.7em - 1px), color-mix(in srgb, var(--secondary) 30%, transparent) calc(1.7em - 1px) 1.7em); }",
    },
    "tonal-fade": {
        "name": "Tonal fade",
        "description": "A barely visible vertical fade from bg to surface (same hue). Depth without a 'gradient look'.",
        "cost": "none",
        "css": "body { background: linear-gradient(to bottom, var(--bg), var(--surface)) fixed; }",
    },
}

# ---------------------------------------------------------------------------
# Type scales (modular ratios). Steps are generated fluid (375px -> 1440px).
# ---------------------------------------------------------------------------
TYPE_SCALES = {
    "minor-third": 1.2,
    "major-third": 1.25,
    "perfect-fourth": 1.333,
    "augmented-fourth": 1.414,
    "perfect-fifth": 1.5,
    "golden": 1.618,
    "octave": 2.0,
}

# ---------------------------------------------------------------------------
# Density = spacing rhythm. Values feed --space-1..6, --section, --measure.
# ---------------------------------------------------------------------------
DENSITIES = {
    "airy": {"description": "Generous: big section gaps, narrow measure, lots of empty space.",
             "unit": 1.5, "section": "clamp(6rem, 12vw, 12rem)", "measure": "60ch", "leading": "1.7"},
    "regular": {"description": "Balanced default rhythm.",
                "unit": 1.0, "section": "clamp(4rem, 8vw, 7rem)", "measure": "68ch", "leading": "1.6"},
    "compact": {"description": "Tight and information-dense, for tools and data. Small gaps, more per screen.",
                "unit": 0.75, "section": "clamp(2rem, 4vw, 3.5rem)", "measure": "80ch", "leading": "1.45"},
    "uneven": {"description": "Deliberate irregular rhythm: alternate very tight and very loose sections.",
               "unit": 1.0, "section": "clamp(3rem, 6vw, 5rem)", "measure": "64ch", "leading": "1.6",
               "note": "odd sections use calc(var(--section) * 0.4), even ones calc(var(--section) * 2)"},
}

# ---------------------------------------------------------------------------
# Fonts. category drives the fallback stack. BANNED never appear in data.py.
# ---------------------------------------------------------------------------
FALLBACKS = {
    "serif": '"Iowan Old Style", "Palatino Linotype", Georgia, serif',
    "sans": '"Avenir Next", "Segoe UI", sans-serif',
    "mono": 'ui-monospace, "Cascadia Code", Menlo, Consolas, monospace',
    "display-serif": 'Georgia, "Times New Roman", serif',
    "display-sans": 'Impact, "Arial Narrow Bold", sans-serif',
    "hand": '"Segoe Print", "Bradley Hand", cursive',
    "slab": 'Rockwell, "Courier New", serif',
    "blackletter": '"Old English Text MT", Georgia, serif',
}

FONT_META = {
    # sans
    "Space Grotesk": "sans", "Bricolage Grotesque": "sans", "Hanken Grotesk": "sans",
    "Schibsted Grotesk": "sans", "Instrument Sans": "sans", "Archivo": "sans", "Public Sans": "sans",
    "Onest": "sans", "Chivo": "sans", "Red Hat Text": "sans", "Red Hat Display": "sans",
    "Epilogue": "sans", "Familjen Grotesk": "sans", "Geist": "sans", "Outfit": "sans", "Sora": "sans",
    "DM Sans": "sans", "Work Sans": "sans", "Karla": "sans", "Manrope": "sans", "Figtree": "sans",
    "Nunito Sans": "sans", "Nunito": "sans", "Quicksand": "sans", "Rubik": "sans", "Fredoka": "sans",
    "Baloo 2": "sans", "Jost": "sans", "Josefin Sans": "sans", "League Spartan": "sans",
    "Plus Jakarta Sans": "sans", "Exo 2": "sans", "Rajdhani": "sans", "Source Sans 3": "sans",
    "IBM Plex Sans": "sans", "Libre Franklin": "sans", "Zen Kaku Gothic New": "sans", "Noto Sans": "sans",
    "Comic Neue": "sans", "Lexend": "sans", "Mulish": "sans", "Overpass": "sans", "Barlow": "sans",
    "Atkinson Hyperlegible": "sans", "Darker Grotesque": "sans", "Anybody": "sans", "Syne": "sans",
    "Kanit": "sans", "Oxanium": "sans", "Tektur": "sans", "Chakra Petch": "sans", "Pixelify Sans": "sans",
    # display sans (heavy/condensed/decorative)
    "Archivo Black": "display-sans", "Rubik Mono One": "display-sans", "Bungee": "display-sans",
    "Lilita One": "display-sans", "Righteous": "display-sans", "Audiowide": "display-sans",
    "Bagel Fat One": "display-sans", "Bangers": "display-sans", "Luckiest Guy": "display-sans",
    "Anton": "display-sans", "Michroma": "display-sans", "Orbitron": "display-sans",
    "Syncopate": "display-sans", "Monoton": "display-sans", "Unbounded": "display-sans",
    "Big Shoulders Display": "display-sans", "Barlow Condensed": "display-sans", "Bebas Neue": "display-sans",
    "Oswald": "display-sans", "Dela Gothic One": "display-sans", "Titan One": "display-sans",
    "Chewy": "display-sans", "Bowlby One": "display-sans", "Silkscreen": "display-sans",
    "Major Mono Display": "display-sans", "Poiret One": "display-sans", "Tenor Sans": "display-sans",
    "Federo": "display-sans",
    # serif
    "Fraunces": "serif", "Newsreader": "serif", "Literata": "serif", "Crimson Pro": "serif",
    "EB Garamond": "serif", "Source Serif 4": "serif", "Besley": "serif", "Spectral": "serif",
    "Lora": "serif", "Gelasio": "serif", "Cardo": "serif", "Vollkorn": "serif", "Alegreya": "serif",
    "Libre Baskerville": "serif", "Libre Caslon Text": "serif", "Old Standard TT": "serif",
    "Cormorant Garamond": "serif", "Cormorant": "serif", "Bodoni Moda": "serif",
    "Shippori Mincho": "serif", "Playfair Display": "serif", "Cinzel": "serif",
    # display serif
    "Instrument Serif": "display-serif", "DM Serif Display": "display-serif", "Young Serif": "display-serif",
    "Gloock": "display-serif", "Italiana": "display-serif", "Marcellus": "display-serif",
    "Limelight": "display-serif", "Abril Fatface": "display-serif", "Shrikhand": "display-serif",
    "Yeseva One": "display-serif", "Rozha One": "display-serif", "Libre Caslon Display": "display-serif",
    "IM Fell English": "display-serif",
    # slab
    "Zilla Slab": "slab", "Alfa Slab One": "slab", "Ultra": "slab", "Courier Prime": "slab",
    "Special Elite": "slab",
    # mono
    "JetBrains Mono": "mono", "IBM Plex Mono": "mono", "Space Mono": "mono", "Share Tech Mono": "mono",
    "VT323": "mono", "Martian Mono": "mono",
    # hand
    "Caveat": "hand", "Permanent Marker": "hand", "Reenie Beanie": "hand", "Kalam": "hand",
    "Patrick Hand": "hand", "Gochi Hand": "hand",
    # blackletter
    "UnifrakturCook": "blackletter", "Grenze Gotisch": "blackletter", "Pirata One": "blackletter",
}

# Fonts that only ship one weight (no ":wght@" in the URL) or need special weights.
SINGLE_WEIGHT = {
    "VT323", "Archivo Black", "Share Tech Mono", "Instrument Serif", "DM Serif Display",
    "Young Serif", "Gloock", "Italiana", "Permanent Marker", "Reenie Beanie",
    "Rubik Mono One", "Bungee", "Lilita One", "Limelight", "Righteous", "Audiowide",
    "Bagel Fat One", "Shrikhand", "Abril Fatface", "Bangers", "Luckiest Guy", "Anton",
    "Michroma", "Marcellus", "Special Elite", "Monoton", "UnifrakturCook", "Bebas Neue",
    "Dela Gothic One", "Titan One", "Chewy", "Bowlby One", "Major Mono Display", "Poiret One",
    "Tenor Sans", "Federo", "Yeseva One", "Rozha One", "Libre Caslon Display", "IM Fell English",
    "Alfa Slab One", "Ultra", "Patrick Hand", "Gochi Hand", "Pirata One",
}
FONT_WEIGHTS = {  # families whose weight list is not 400;700
    "Silkscreen": "400;700",
    "Courier Prime": "400;700",
    "Old Standard TT": "400;700",
    "Libre Baskerville": "400;700",
    "Cardo": "400;700",
    "Kalam": "400;700",
}

# Default-AI fonts. Never the primary family unless the user/brand asks for them.
BANNED_FONTS = ["Inter", "Inter Tight", "Roboto", "Arial", "Helvetica", "Helvetica Neue", "Open Sans",
                "Poppins", "Segoe UI", "system-ui", "-apple-system", "BlinkMacSystemFont", "sans-serif"]
# Overused: allowed, but lint warns if one of them is the primary family.
OVERUSED_FONTS = ["Montserrat", "Lato", "Raleway", "Nunito", "Source Sans Pro", "Ubuntu"]

# ---------------------------------------------------------------------------
# Context profiles: sector / audience / mood keywords (EN + TR, ASCII-folded
# when matched) -> directions to prefer or avoid. Prefer = weight x3, avoid = 0.
# ---------------------------------------------------------------------------
CONTEXTS = {
    "kids": {
        "keywords": ["kid", "kids", "child", "children", "toddler", "baby", "toy", "preschool",
                     "cocuk", "bebek", "oyuncak", "anaokul", "kres", "ilkokul"],
        "prefer": ["playful-geometric", "memphis-80s", "comic-pop", "seventies-warm", "paper-handmade",
                   "risograph", "bauhaus", "soft-organic"],
        "avoid": ["dark-luxe", "newsprint", "retro-terminal", "cyber-neon", "wabi-sabi", "scholarly",
                  "blueprint", "glass-aurora", "art-deco", "swiss", "brutalist", "vaporwave", "editorial"],
        "theme": "light",
    },
    "legal": {
        "keywords": ["law", "legal", "attorney", "lawyer", "notary", "compliance", "court",
                     "avukat", "hukuk", "noter", "mahkeme", "arabulucu"],
        "prefer": ["editorial", "swiss", "scholarly", "newsprint", "dark-luxe", "wabi-sabi", "art-deco"],
        "avoid": ["comic-pop", "memphis-80s", "vaporwave", "playful-geometric", "cyber-neon",
                  "paper-handmade", "seventies-warm", "risograph", "retro-terminal", "glass-aurora"],
    },
    "finance": {
        "keywords": ["bank", "finance", "fintech", "invest", "accounting", "insurance", "payment", "wealth",
                     "banka", "finans", "yatirim", "muhasebe", "sigorta", "odeme", "borsa"],
        "prefer": ["swiss", "editorial", "wayfinding", "blueprint", "dark-luxe", "neo-skeuo", "scholarly", "bauhaus"],
        "avoid": ["comic-pop", "memphis-80s", "vaporwave", "paper-handmade", "risograph", "seventies-warm"],
    },
    "health": {
        "keywords": ["health", "clinic", "wellness", "yoga", "therapy", "spa", "meditation", "dental", "care",
                     "saglik", "klinik", "terapi", "meditasyon", "dis hekim", "diyet", "psikolog"],
        "prefer": ["soft-organic", "wabi-sabi", "scholarly", "editorial", "seventies-warm", "swiss", "paper-handmade"],
        "avoid": ["cyber-neon", "retro-terminal", "comic-pop", "vaporwave", "memphis-80s", "brutalist"],
    },
    "food": {
        "keywords": ["coffee", "cafe", "restaurant", "bakery", "food", "kitchen", "wine", "bar", "brewery", "tea",
                     "kahve", "kafe", "restoran", "firin", "pastane", "yemek", "mutfak", "sarap", "lokanta", "cay"],
        "prefer": ["editorial", "seventies-warm", "paper-handmade", "soft-organic", "risograph", "art-deco",
                   "dark-luxe", "brutalist", "newsprint", "bauhaus", "playful-geometric"],
        "avoid": ["cyber-neon", "blueprint", "retro-terminal", "glass-aurora", "scholarly", "wayfinding"],
    },
    "devtools": {
        "keywords": ["developer", "api", "sdk", "cli", "devtools", "database", "infra", "open source",
                     "kubernetes", "terminal", "compiler", "devops",
                     "yazilim", "gelistirici", "sunucu", "veritabani"],
        "prefer": ["retro-terminal", "blueprint", "brutalist", "swiss", "cyber-neon", "wayfinding",
                   "scholarly", "neo-skeuo"],
        "avoid": ["art-deco", "seventies-warm", "comic-pop", "memphis-80s", "soft-organic", "wabi-sabi", "dark-luxe"],
    },
    "luxury": {
        "keywords": ["fashion", "luxury", "jewel", "perfume", "boutique", "hotel", "couture", "watch",
                     "moda", "luks", "mucevher", "parfum", "butik", "otel", "saat"],
        "prefer": ["dark-luxe", "art-deco", "editorial", "wabi-sabi", "swiss", "bauhaus", "brutalist"],
        "avoid": ["comic-pop", "retro-terminal", "blueprint", "memphis-80s", "playful-geometric", "wayfinding"],
    },
    "culture": {
        "keywords": ["music", "band", "festival", "gallery", "art", "museum", "artist", "club", "theatre",
                     "theater", "zine", "record",
                     "muzik", "galeri", "sanat", "muze", "sanatci", "konser", "tiyatro", "plak"],
        "prefer": ["brutalist", "risograph", "bauhaus", "memphis-80s", "vaporwave", "editorial", "swiss",
                   "paper-handmade", "cyber-neon", "art-deco"],
        "avoid": ["scholarly", "wayfinding", "neo-skeuo"],
    },
    "gaming": {
        "keywords": ["game", "gaming", "esports", "arcade", "player", "oyun", "espor", "oyuncu"],
        "prefer": ["cyber-neon", "retro-terminal", "comic-pop", "vaporwave", "memphis-80s",
                   "playful-geometric", "brutalist"],
        "avoid": ["scholarly", "wabi-sabi", "newsprint", "dark-luxe", "editorial"],
    },
    "education": {
        "keywords": ["course", "university", "research", "academy", "learning", "lesson", "study", "paper",
                     "ders", "egitim", "universite", "arastirma", "akademi", "kurs", "ogrenci", "tez"],
        "prefer": ["scholarly", "editorial", "swiss", "paper-handmade", "blueprint", "bauhaus", "wayfinding"],
        "avoid": ["vaporwave", "cyber-neon", "dark-luxe", "glass-aurora"],
    },
    "civic": {
        "keywords": ["nonprofit", "charity", "ngo", "civic", "government", "municipality", "volunteer", "union",
                     "dernek", "vakif", "belediye", "gonullu", "sivil", "kooperatif"],
        "prefer": ["newsprint", "editorial", "wayfinding", "risograph", "paper-handmade", "swiss", "bauhaus",
                   "soft-organic"],
        "avoid": ["dark-luxe", "vaporwave", "cyber-neon", "glass-aurora", "art-deco"],
    },
    "travel": {
        "keywords": ["travel", "airline", "transit", "logistics", "real estate", "tour", "booking", "rental",
                     "seyahat", "tur", "ulasim", "lojistik", "emlak", "gayrimenkul", "kiralama"],
        "prefer": ["wayfinding", "editorial", "swiss", "seventies-warm", "art-deco", "soft-organic", "bauhaus"],
        "avoid": ["comic-pop", "retro-terminal", "cyber-neon"],
    },
    "engineering": {
        "keywords": ["architecture", "engineering", "construction", "manufacturing", "hardware", "robotics",
                     "mimar", "muhendis", "insaat", "uretim", "fabrika", "donanim"],
        "prefer": ["blueprint", "swiss", "brutalist", "bauhaus", "wayfinding", "neo-skeuo"],
        "avoid": ["comic-pop", "memphis-80s", "vaporwave", "seventies-warm"],
    },
}

MOODS = {
    "calm": {"keywords": ["calm", "serene", "quiet", "minimal", "peaceful", "sakin", "huzur", "sade", "dingin"],
             "prefer": ["wabi-sabi", "soft-organic", "scholarly", "swiss", "editorial"],
             "avoid": ["memphis-80s", "comic-pop", "cyber-neon", "vaporwave"], "density": "airy"},
    "playful": {"keywords": ["playful", "fun", "cheerful", "silly", "eglenceli", "nese", "sevimli"],
                "prefer": ["playful-geometric", "memphis-80s", "comic-pop", "seventies-warm", "risograph", "paper-handmade"],
                "avoid": ["scholarly", "dark-luxe", "swiss"]},
    "serious": {"keywords": ["serious", "trust", "professional", "corporate", "reliable", "ciddi", "guven",
                             "profesyonel", "kurumsal"],
                "prefer": ["editorial", "swiss", "scholarly", "newsprint", "wayfinding", "dark-luxe"],
                "avoid": ["comic-pop", "memphis-80s", "vaporwave", "playful-geometric"]},
    "luxurious": {"keywords": ["luxurious", "premium", "elegant", "exclusive", "zarif", "sik", "seckin", "lux"],
                  "prefer": ["dark-luxe", "art-deco", "editorial", "wabi-sabi"],
                  "avoid": ["comic-pop", "memphis-80s", "playful-geometric", "retro-terminal", "wayfinding"]},
    "energetic": {"keywords": ["energetic", "bold", "loud", "vibrant", "cesur", "enerjik", "canli", "iddiali"],
                  "prefer": ["brutalist", "bauhaus", "memphis-80s", "comic-pop", "cyber-neon", "risograph"],
                  "avoid": ["wabi-sabi", "scholarly"]},
    "technical": {"keywords": ["technical", "precise", "data", "analytics", "teknik", "hassas", "veri", "analiz"],
                  "prefer": ["blueprint", "retro-terminal", "swiss", "wayfinding", "cyber-neon"],
                  "avoid": ["seventies-warm", "soft-organic", "comic-pop"], "density": "compact"},
    "warm": {"keywords": ["warm", "cozy", "friendly", "homey", "sicak", "samimi", "dostane", "ev yapimi"],
             "prefer": ["seventies-warm", "soft-organic", "paper-handmade", "editorial", "risograph"],
             "avoid": ["cyber-neon", "swiss", "blueprint", "retro-terminal"]},
    "raw": {"keywords": ["raw", "edgy", "punk", "rebel", "underground", "ham", "asi", "sert"],
            "prefer": ["brutalist", "risograph", "paper-handmade", "newsprint"],
            "avoid": ["dark-luxe", "glass-aurora", "art-deco"]},
    "nostalgic": {"keywords": ["nostalgic", "retro", "vintage", "nostalji", "eski", "klasik"],
                  "prefer": ["seventies-warm", "vaporwave", "retro-terminal", "art-deco", "newsprint", "memphis-80s"],
                  "avoid": []},
    "futuristic": {"keywords": ["futuristic", "future", "sci-fi", "space", "futuristik", "gelecek", "uzay"],
                   "prefer": ["cyber-neon", "glass-aurora", "blueprint"],
                   "avoid": ["paper-handmade", "newsprint", "seventies-warm"]},
}
