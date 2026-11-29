# Page skeletons

Generated from `scripts/catalog.py`. The brief picks one; build THIS structure, not a centered hero
plus three equal cards. `centered-axis` is the only symmetric skeleton and only some directions use it.

## split

Split screen: fixed left panel, scrolling right panel.

- **Product types:** landing, portfolio, tool
- **Directions:** swiss, neo-skeuo, soft-organic, glass-aurora, wabi-sabi, blueprint, wayfinding
- **Hero:** Left half is the hero and stays pinned (name, one line, CTA); right half scrolls through content.

```text
+-------------------+----------------------+
| LOGO              | section 1  (scrolls) |
|                   |----------------------|
| BIG TITLE         | section 2            |
| one line          |----------------------|
| [cta]             | section 3            |
| (sticky, 40%)     | ...                  |
+-------------------+----------------------+
```

```css
.split { display: grid; grid-template-columns: minmax(320px, 40%) 1fr; min-height: 100vh; }
.split > aside { position: sticky; top: 0; height: 100vh; }
@media (max-width: 800px) { .split { grid-template-columns: 1fr; } .split > aside { position: static; height: auto; } }
```

## asym-grid

Asymmetric 12-col grid; hero text spans 8 cols, offset right, small note bottom-left.

- **Product types:** landing, portfolio, blog, ecommerce
- **Directions:** brutalist, editorial, swiss, dark-luxe, soft-organic, bauhaus, wabi-sabi, seventies-warm
- **Hero:** Headline starts at column 2-3 and spans 8; a small note sits low-left; nothing is centered.

```text
+------------------------------------------+
| logo                      nav nav  [cta] |
|     HEADLINE SPANS COLS 3-10,            |
|     FLUSH LEFT, RAGGED RIGHT             |
| note  |                 | image 4 cols | |
| (low) |                 |              | |
+-------+--------------+--+--------------+-+
| 3 col | 6 col lead   | 3 col side note  |
```

```css
.grid { display: grid; grid-template-columns: repeat(12, 1fr); gap: 1.5rem; }
.hero-text { grid-column: 3 / span 8; }
.hero-note { grid-column: 1 / span 3; align-self: end; }
```

## bento

Bento grid with deliberately unequal tiles (never a uniform card grid).

- **Product types:** landing, tool, dashboard, ecommerce
- **Directions:** neo-skeuo, playful-geometric, cyber-neon, glass-aurora, comic-pop
- **Hero:** The largest tile IS the hero (4x3); the rest are 2x2, 2x1, 3x2 - no two tiles the same size side by side.

```text
+------------------------+---------+
|                        |  B 2x2  |
|   A  (hero, 4x3)       |         |
|                        +---------+
|                        |  C 2x1  |
+-----------+------------+---------+
|  D 3x2    |   E 3x1              |
|           +----------------------+
```

```css
.bento { display: grid; grid-template-columns: repeat(6, 1fr); grid-auto-rows: 140px; gap: 1rem; }
.bento .a { grid-column: span 4; grid-row: span 3; }
.bento .b { grid-column: span 2; grid-row: span 2; }
.bento .c { grid-column: span 2; }
.bento .d { grid-column: span 3; grid-row: span 2; }
```

## long-column

One long narrow column with oversized numbered sections (manifesto).

- **Product types:** blog, landing, portfolio
- **Directions:** editorial, soft-organic, paper-handmade, wabi-sabi, newsprint, scholarly
- **Hero:** No hero block: the page opens with section 01 and a sentence set huge; the column never exceeds ~38rem.

```text
+------------------------------------------+
|           01                             |
|           A SENTENCE SET HUGE            |
|           body text, 38rem measure       |
|           02                             |
|           next claim, huge               |
|           body ...                       |
|           (single column, left-of-center)|
```

```css
.col { max-width: 38rem; margin-left: clamp(1rem, 12vw, 14rem); }
.col .num { font-size: clamp(4rem, 10vw, 9rem); line-height: .8; }
```

## bands

Full-bleed horizontal bands of alternating color, each with a different internal layout.

- **Product types:** landing, ecommerce, community
- **Directions:** playful-geometric, soft-organic, bauhaus, memphis-80s, art-deco, seventies-warm, wayfinding
- **Hero:** First band is a solid color field with the headline at one edge; every following band changes both color and inner layout.

```text
+==========================================+
| BAND 1 (accent)  HEADLINE at left edge   |
+==========================================+
| band 2 (bg)   | 2 cols: text | figure    |
+==========================================+
| BAND 3 (text color) one huge stat        |
+==========================================+
| band 4 (surface)  list rows              |
```

```css
.band { padding-block: var(--section); }
.band:nth-of-type(3n+1) { background: var(--accent); color: var(--on-accent); }
.band:nth-of-type(3n+2) { background: var(--surface); }
```

## overlap

Overlapping layers: cards that overlap the hero and each other, slight rotation.

- **Product types:** landing, portfolio, community, game
- **Directions:** playful-geometric, paper-handmade, bauhaus, memphis-80s, vaporwave, comic-pop, risograph
- **Hero:** Hero image/shape block is overlapped by the headline and by 2 rotated cards of different sizes.

```text
+------------------------------------------+
|   +----------------+                     |
|   | HEADLINE  +----+------+              |
|   | on shape  | card -2deg|   +-----+    |
|   +-----------|           |   |card |    |
|               +-----------+   |+3deg|    |
|                               +-----+    |
```

```css
.overlap > .card { margin-top: -4rem; position: relative; z-index: 1; transform: rotate(-1.5deg); }
.overlap > .card:nth-child(even) { transform: rotate(2deg); margin-left: 12%; }
```

## filmstrip

Horizontal scroll-snap filmstrip for the main content.

- **Product types:** portfolio, ecommerce, landing
- **Directions:** dark-luxe, art-deco
- **Hero:** A short title bar, then the first frame of a horizontal strip fills the viewport; the next frame peeks in.

```text
+------------------------------------------+
| title                         01 / 07  ->|
+----------------------------+-------------+
|                            |             |
|  FRAME 1 (80vw)            | FRAME 2 ... |
|                            |             |
+----------------------------+-------------+
```

```css
.strip { display: flex; overflow-x: auto; scroll-snap-type: x mandatory; gap: 1rem; }
.strip > * { flex: 0 0 min(80vw, 520px); scroll-snap-align: start; }
```

## index-rows

Index/table-of-contents: full-width list rows with hover reveal instead of cards.

- **Product types:** portfolio, blog, tool, community
- **Directions:** brutalist, swiss, retro-terminal, newsprint, wayfinding, scholarly
- **Hero:** A one-line title, then the content list starts immediately: number | title | meta, full width rows.

```text
+------------------------------------------+
| TITLE                         filter ... |
|------------------------------------------|
| 01  Row title                   meta  -> |
|------------------------------------------|
| 02  Row title (hover: preview)  meta  -> |
|------------------------------------------|
| 03  Row title                   meta  -> |
```

```css
.row { display: grid; grid-template-columns: 4rem 1fr auto; padding: 1.25rem 0; border-top: var(--border); }
.row:hover { padding-left: 1rem; transition: padding .2s; }
```

## poster

Poster composition: one huge headline, tiny supporting text, big empty space.

- **Product types:** landing, game, portfolio
- **Directions:** brutalist, dark-luxe, bauhaus, memphis-80s, art-deco, wabi-sabi, vaporwave, risograph
- **Hero:** The headline fills 60-80% of the first screen width, cropped or rotated; supporting text is tiny and pinned to a corner.

```text
+------------------------------------------+
| tiny label                     tiny info |
|                                          |
| HUGE                                     |
|    HEADLINE                              |
|        CROPPED                           |
| tiny text                        [cta]   |
+------------------------------------------+
```

```css
.poster { min-height: 100vh; display: grid; grid-template-rows: auto 1fr auto; padding: var(--space-4); }
.poster h1 { font-size: clamp(4rem, 16vw, 18rem); line-height: .85; margin: 0; }
```

## dense-table

Data table as the hero, KPIs as a thin strip above it (not KPI cards).

- **Product types:** dashboard, tool
- **Directions:** swiss, blueprint, wayfinding
- **Hero:** KPI strip (inline numbers separated by rules) on top, then the table fills the screen.

```text
+------------------------------------------+
| KPI 12.4k | KPI 3.1% | KPI 88 | range v  |
|------------------------------------------|
| col      | col   | col    | col  | col   |
|----------+-------+--------+------+-------|
| row ...                                  |
| row ...  (sticky header, tabular nums)   |
```

```css
.kpis { display: flex; gap: 2rem; border-bottom: var(--border); padding: .75rem 0; font-variant-numeric: tabular-nums; }
table { width: 100%; border-collapse: collapse; font-variant-numeric: tabular-nums; }
th { text-align: left; position: sticky; top: 0; background: var(--bg); }
```

## rail-modules

Narrow icon rail + modules of mixed sizes, each with its own header style.

- **Product types:** dashboard, tool
- **Directions:** retro-terminal, neo-skeuo, cyber-neon, glass-aurora, blueprint, wayfinding
- **Hero:** No hero: a 64px rail and a 12-col module grid where one module spans 8 cols and is visibly primary.

```text
+--+---------------------------------------+
|o | MODULE (8 cols, primary)  | mod (4)   |
|o |                           |           |
|o |---------------------------+-----------|
|o | mod (4) | mod (4) | full-width strip  |
|  |         |         |                   |
+--+---------------------------------------+
```

```css
.app { display: grid; grid-template-columns: 64px 1fr; min-height: 100vh; }
.modules { display: grid; grid-template-columns: repeat(12, 1fr); gap: 1rem; padding: 1rem; }
.modules .wide { grid-column: span 8; } .modules .narrow { grid-column: span 4; }
```

## command-center

Panel mosaic like a control room: mixed densities, status lights, one dominant panel.

- **Product types:** dashboard, game, tool
- **Directions:** retro-terminal, cyber-neon, vaporwave
- **Hero:** One dominant panel takes 2/3 width and full height; small dense panels stack beside it.

```text
+-------------------------+--------+-------+
| MAIN PANEL              | panel  | stat  |
| (2 rows)                |--------+-------|
|                         | log stream     |
|                         |----------------|
|                         | status lights  |
+-------------------------+----------------+
```

```css
.mosaic { display: grid; grid-template-columns: 2fr 1fr 1fr; grid-template-rows: 2fr 1fr; gap: 8px; min-height: 100vh; padding: 8px; }
.mosaic .main { grid-row: span 2; }
```

## magazine-grid

Magazine grid: one large lead story, mixed-size secondary items, dateline strip.

- **Product types:** blog, ecommerce, community
- **Directions:** editorial, paper-handmade, seventies-warm, comic-pop, newsprint, risograph
- **Hero:** Dateline strip, then a lead story spanning 4 of 6 columns and 2 rows; secondary items in mixed sizes.

```text
+------------------------------------------+
| No. 14 - Winter         section  section |
|--------------------------+---------------|
| LEAD STORY (4 cols x 2)  | side item     |
|                          |---------------|
|                          | side item     |
|-------------+------------+---------------|
| wide (3)    | wide (3)                   |
```

```css
.mag { display: grid; grid-template-columns: repeat(6, 1fr); gap: 1.5rem; }
.mag .lead { grid-column: span 4; grid-row: span 2; } .mag .side { grid-column: span 2; } .mag .wide { grid-column: span 3; }
```

## sidebar-doc

Persistent left table-of-contents sidebar, reading column, notes in the right margin.

- **Product types:** blog, tool, portfolio, community, landing
- **Directions:** editorial, swiss, blueprint, scholarly
- **Hero:** Title and a one-paragraph abstract at the top of the reading column; the sidebar is visible from the first screen.

```text
+----------+-------------------+-----------+
| CONTENTS | TITLE             |           |
| 1 Intro  | abstract ...      | margin    |
| 2 How    |-------------------| note (1)  |
| 3 Price  | 1. section body   |           |
| 4 FAQ    | ...               | note (2)  |
| (sticky) |                   |           |
+----------+-------------------+-----------+
```

```css
.doc { display: grid; grid-template-columns: 14rem minmax(0, 42rem) 1fr; gap: 3rem; }
.doc nav { position: sticky; top: 2rem; align-self: start; }
.doc aside.note { font-size: var(--step--1); }
```

## zigzag-offset

Staggered rows that alternate sides and change width; a connecting line runs between them.

- **Product types:** landing, ecommerce, blog
- **Directions:** playful-geometric, soft-organic, paper-handmade, bauhaus, memphis-80s, seventies-warm, risograph
- **Hero:** Headline block hugs the right edge; the first content row starts on the left, the next on the right, each a different width.

```text
+------------------------------------------+
|                   HEADLINE (right edge)  |
| +-----------------+                      |
| | row 1 (7 cols)  |--.                   |
| +-----------------+  |  +--------------+ |
|                      '--| row 2 (5)    | |
|      +---------------+  +--------------+ |
|      | row 3 (6)     |                   |
```

```css
.zz > :nth-child(odd) { grid-column: 1 / span 7; }
.zz > :nth-child(even) { grid-column: 7 / -1; }
.zz > :nth-child(3n) { grid-column: 3 / span 6; }
```

## broadsheet

Newspaper broadsheet: masthead, 4-5 text columns with vertical rules, boxed sidebar.

- **Product types:** blog, landing, community
- **Directions:** newsprint
- **Hero:** Masthead across the full width, double rule, then the lead headline spans 3 columns over justified text columns.

```text
+==========================================+
|        THE MASTHEAD  - date - No. 14     |
+==========================================+
| LEAD HEADLINE (3 cols)       | INSIDE    |
|------------------------------| index box |
| col | col | col              |-----------|
| text| text| text             | ad box    |
```

```css
.sheet { display: grid; grid-template-columns: repeat(5, 1fr); column-gap: 1.25rem; }
.sheet .cols { grid-column: span 4; columns: 3; column-rule: 1px solid var(--line); text-align: justify; hyphens: auto; }
```

## scroll-stack

Full-viewport sticky sections that stack over each other on scroll like a deck.

- **Product types:** landing, portfolio
- **Directions:** dark-luxe, glass-aurora
- **Hero:** Section 1 is a full-screen statement; each next section slides up and covers the previous one (position: sticky).

```text
+------------------------------------------+
| SECTION 1 (100vh, sticky top:0)          |
|  +---------------------------------------+
|  | SECTION 2 slides over (top: 2rem)     |
|  |  +------------------------------------+
|  |  | SECTION 3 (top: 4rem)              |
+--+--+------------------------------------+
```

```css
.stack > section { position: sticky; top: calc(var(--i, 0) * 2rem); min-height: 100vh; }
.stack > section:nth-child(2) { --i: 1; } .stack > section:nth-child(3) { --i: 2; }
```

## marquee-grid

A giant running marquee as the hero, then a dense uneven grid.

- **Product types:** landing, ecommerce, community
- **Directions:** brutalist, memphis-80s, risograph
- **Hero:** The headline is a full-width marquee in huge type (respecting reduced motion); a meta strip sits under it.

```text
+------------------------------------------+
| logo                              [cta]  |
|==========================================|
| >>> HUGE WORDS RUNNING >>> HUGE WORDS >> |
|==========================================|
| meta | meta | meta                       |
|------+---------------+-------------------|
| 2 col| 5 col         | 3 col  | 2 col    |
```

```css
.marquee { overflow: hidden; white-space: nowrap; }
.marquee > span { display: inline-block; animation: run 30s linear infinite; }
@keyframes run { to { transform: translateX(-50%); } }
```

## canvas-workspace

App workspace: top toolbar, layers panel left, canvas center, inspector right.

- **Product types:** tool, dashboard, game
- **Directions:** neo-skeuo, cyber-neon, blueprint
- **Hero:** No marketing hero: the working canvas is visible immediately with a real example loaded.

```text
+------------------------------------------+
| file  edit  view        [share] [export] |
+--------+-------------------+-------------+
| layers | CANVAS            | inspector   |
| - a    | (real example)    | prop  [  ]  |
| - b    |                   | prop  [  ]  |
+--------+-------------------+-------------+
| status bar                               |
```

```css
.ws { display: grid; grid-template: auto 1fr auto / 14rem 1fr 18rem; height: 100vh; }
.ws > header, .ws > footer { grid-column: 1 / -1; }
```

## shelf

Store shelf: one hero product huge, then shelf rows of differently sized products.

- **Product types:** ecommerce, landing
- **Directions:** neo-skeuo, memphis-80s, seventies-warm
- **Hero:** One product dominates (6 of 12 cols, tall) next to its story; below, rows mix 1 big + 3 small items.

```text
+------------------------------------------+
| HERO PRODUCT (6 cols) | story, price     |
|  big image            | [add to cart]    |
|-----------------------+------------------|
| shelf: [ big ] [s] [s] [s]   filter v    |
|------------------------------------------|
| shelf: [s] [s] [  big  ] [s]             |
```

```css
.shelf { display: grid; grid-template-columns: 2fr 1fr 1fr 1fr; gap: 1rem; border-bottom: var(--border); }
.shelf:nth-of-type(even) { grid-template-columns: 1fr 1fr 2fr 1fr; }
```

## timeline-spine

Vertical spine with entries alternating sides, dates on the spine.

- **Product types:** blog, portfolio, landing, community
- **Directions:** paper-handmade, scholarly
- **Hero:** The title sits at the top of the spine like the first entry; there is no separate hero block.

```text
+------------------------------------------+
|             TITLE (top of spine)         |
|                    |                     |
|   entry 2026 ------o                     |
|                    o------ entry 2025    |
|   entry 2024 ------o                     |
|                    |                     |
```

```css
.spine { position: relative; display: grid; grid-template-columns: 1fr 2px 1fr; }
.spine::before { content: ''; grid-column: 2; background: var(--text); }
```

## terminal-stream

One prompt/log stream as the page, with a thin status column.

- **Product types:** tool, landing, game, community, dashboard
- **Directions:** brutalist, retro-terminal
- **Hero:** The first screen is a prompt that types the headline; content follows as command output blocks.

```text
+-------------------------------+----------+
| > whoami                      | STATUS   |
| HEADLINE AS OUTPUT            | online o |
| > ls features                 | v2.4.1   |
| [01] ...  [02] ...            |          |
| > _                           | 12:04:33 |
+-------------------------------+----------+
```

```css
.term { display: grid; grid-template-columns: 1fr 14rem; min-height: 100vh; }
.term pre, .term .out { white-space: pre-wrap; font-family: var(--font-body); }
```

## book-spread

Two-page book spread: left page is a big numeral or image, right page is text.

- **Product types:** portfolio, blog, landing, ecommerce
- **Directions:** editorial, dark-luxe, art-deco, wabi-sabi, scholarly
- **Hero:** Spread 1: left page holds a huge numeral/figure, right page the title and a paragraph; a gutter line splits them.

```text
+--------------------+|+-------------------+
|                    |||  TITLE            |
|      1             |||  paragraph ...    |
|   (huge numeral    |||                   |
|    or figure)      |||  folio  p. 1      |
+--------------------+|+-------------------+
          spread 2, spread 3 ...
```

```css
.spread { display: grid; grid-template-columns: 1fr 1px 1fr; min-height: 90vh; }
.spread > .gutter { background: var(--line); }
```

## centered-axis

Symmetric central axis with framed sections (only where the direction demands symmetry).

- **Product types:** landing, ecommerce, portfolio
- **Directions:** art-deco
- **Hero:** A framed, symmetric title block on the central axis with ornament above and below; sections alternate frame shapes.

```text
+------------------------------------------+
|              <> ornament <>              |
|          +--------------------+          |
|          |   TITLE, CENTERED  |          |
|          |   framed, ornament |          |
|          +--------------------+          |
|      [ frame ]  --<>--  [ frame ]        |
```

```css
.axis { display: grid; justify-items: center; text-align: center; }
.axis .frame { border: var(--border); padding: var(--space-4); }
```

## feed-columns

Community feed: left rail, main feed with mixed post types, right sticky 'now' column.

- **Product types:** community, blog
- **Directions:** paper-handmade, newsprint
- **Hero:** A compact welcome line above the feed; the feed itself starts in the first screen.

```text
+--------+---------------------+-----------+
| rail   | welcome line        | NOW       |
| home   |---------------------| - event   |
| groups | post (text)         | - member  |
| events | post (image, wide)  |           |
|        | post (poll)         | (sticky)  |
+--------+---------------------+-----------+
```

```css
.feed { display: grid; grid-template-columns: 12rem minmax(0, 40rem) 16rem; gap: 2rem; }
.feed > aside:last-child { position: sticky; top: 1rem; align-self: start; }
```

## hud-frame

Full-bleed scene with a heads-up display: content in the four corners and edges.

- **Product types:** game, landing
- **Directions:** playful-geometric, cyber-neon, vaporwave, comic-pop
- **Hero:** A full-screen scene (CSS shapes) with title bottom-left, stats top-right, CTA bottom-right like a game HUD.

```text
+------------------------------------------+
| [logo]                     HP 87  LV 12  |
|                                          |
|            ( full-bleed scene )          |
|                                          |
| TITLE                                    |
| subtitle                      [ PLAY > ] |
+------------------------------------------+
```

```css
.hud { position: relative; min-height: 100vh; }
.hud > * { position: absolute; } .hud .tl { top: 1rem; left: 1rem; } .hud .br { bottom: 1rem; right: 1rem; }
```
