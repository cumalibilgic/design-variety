# Self-critique: the squint test

Run this after `lint_design.py` reports 0 errors. The linter catches code-level tells. This step catches the ones you can only see.

## A. With screenshots (preferred)

Use whatever you have: Playwright, a browser preview pane, or headless Chrome:

```bash
chrome --headless=new --hide-scrollbars --window-size=1440,1000 --screenshot=shot-1440.png file:///path/index.html
chrome --headless=new --hide-scrollbars --window-size=375,812  --screenshot=shot-375.png  file:///path/index.html
```

On Windows the binary is usually `"C:\Program Files\Google\Chrome\Application\chrome.exe"`. On macOS it is `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"`.

Look at both images and answer each item with yes or no:

1. **Squint**: blur your eyes (or picture the image at 10% size). Is the first screen's composition the brief's skeleton, or a centered block over three boxes?
2. **Palette**: are the bg and accent from the contract visibly dominant? Does any purple/blue gradient show up?
3. **Type**: is the display font clearly visible and at least 3x the body size in the hero? Do the two fonts look different from each other?
4. **Background**: is the background system visible (grain, grid, bands...) without hurting readability?
5. **Signature**: can you point to the signature element in 3 places?
6. **Mobile**: was the 375px layout designed on purpose, or is it just a stacked desktop layout?
7. **Swap test**: if you replaced the logo with another product's name, would the page still feel made for this product? (It should not feel generic.)

Any "no" on 1, 2, 3 or 7 means: change the structure, not the details.

## B. Without screenshots (text checklist)

Read your own markup and CSS from top to bottom:

- [ ] The first `<section>`/`<header>` matches the brief's wireframe (count the columns and check the alignment).
- [ ] No element has both `text-align: center` / `text-center` and an `h1`, unless the skeleton is `centered-axis`.
- [ ] No section has 3 children of the same class, each with a heading and text.
- [ ] The h1 uses `var(--font-display)` and `var(--step-N)` with N = the brief's h1 step.
- [ ] `tokens.css` (or the Tailwind preset/theme) is loaded before every other stylesheet.
- [ ] Grep for `#`, `rgb(`, `hsl(` in your components: every hit is inside the contract folder.
- [ ] The signature element appears at least 3 times (search for its class name).
- [ ] A `@media (max-width: ...)` block changes the layout, not only the font sizes.
- [ ] Hover and focus states use the direction's component notes (e.g. a press-shift, a hairline thickening).
- [ ] The copy is specific to the product (names, numbers, places). No "Feature 1" or "Lorem".

## C. When it still looks generic

Push in this order and stop as soon as it reads as intentional:

1. Scale: make the hero type bigger (use the next `--step`).
2. Skeleton: exaggerate the asymmetry or the overlap in the wireframe.
3. Signature: make it bigger and repeat it.
4. Background: make the texture a bit stronger, while body text stays at 7:1.
5. Re-roll: run `seed.py --seed <new>` with the same `--project` and context, and say why you re-rolled.
