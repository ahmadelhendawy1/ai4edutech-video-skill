# Engine (layer 4A)

Two complete, working pages to copy from. Each is one HTML file with a deterministic `draw(t)`, rendered frame by frame with `scripts/render.py`.

| File | What it shows |
|---|---|
| `lesson_example_16x9.html` | 16:9 lesson ("water changes shape"): rigged puppets, pose pictures, Mona's close-up lip-sync from the voice (`a/env.json`), timeline holds fitted to recorded voices, Arabic captions and bubbles (Cairo font) |
| `reel_example_9x16.html` | 9:16 reel ("adjective + preposition"): mesh rig on every pose (breathing, weight shift, head turns, blinks, arm drift), solid pose switches with squash and settle, text chips with animated strike-through, podium, phone quiz, confetti |

## How to make a new video

1. `python scripts/library.py fetch --storyboard storyboard.json --out a/`, then copy or resize what the page needs into `a/` (the examples expect flat names such as `a/nour_wave.png` and `a/bg_library.jpg`, plus `a/meta.json` with each pose's width, height and foot centre `cx`).
2. Copy the example closest to your ratio, keep the helper functions, and rewrite only:
   - `NAMES` (the assets);
   - the `RIG` table (eye, neck and arm points for each pose you use);
   - `draw(t)`: one block per shot, with times taken from the storyboard;
   - `events()`: the sound effects.
3. Fonts:
   - Arabic: Cairo, from `npm pack @fontsource/cairo`;
   - English: Nunito, from `@fontsource/nunito`.
   - Both are free (OFL). Put the `woff2` files in `a/`.
4. Check stills: `python scripts/render.py page.html stills/ --size 1080x1920 --shots 1,5,9`.
5. Render everything: `python scripts/render.py page.html frames/ --size 1080x1920`.

The page needs `window.DUR`, `window.draw(t)` and `window.READY = true` once fonts and pictures are loaded, and must draw on `<canvas id="c">`.


## Finishes: glass cards and retro grain (v1.6)

`finishes.js` adds two optional layers that work on any page. Copy it next to the page and load it before the page script:

```html
<script src="finishes.js"></script>
```

- `FIN.glassCard(g, x, y, w, h, {r: 24, blur: 14, tint: 'rgba(255,255,255,.22)'})`: a frosted glass card. Call it first, then draw the card's text on top.
- `FIN.retro(g, t, W, H, {grain: .4, scanlines: .3, vignette: .4, warmth: .35, wobble: .3})`: warm film grain, scanlines, vignette and a faint tape band. Call it last in `draw(t)`.

Both work in the page's design units (the `setTransform` scale is handled) and are deterministic: the same `t` always gives the same frame.

## External evidence composition (v1.4)

The examples and Python helpers are unchanged; they do not interpret `evidence` or `source_refs`. The agent must extend its copied page explicitly:

1. Use the selected sourcing mode and [source guide](../reference/sources-and-assets.md). Keep approved downloaded originals under `evidence/` with registry IDs; never loosen `library.py` restrictions or put external IDs in library fields.
2. Add each evidence image to the page's asset map, preload/decode it and load fonts before setting `READY`. For video evidence, implement deterministic time-based frame selection in the renderer, or compose in an editor and verify; these engine examples do not supply a general video-evidence player.
3. Draw the evidence with preserved aspect ratio in a source panel/full-screen layer. Draw library characters/props independently. Add verified pointers, text and required credits as separate layers; keep essential detail unobstructed. Recompose for both ratios.
4. Inspect stills and scene transitions after fonts/assets load. Repeat representative frame times out of order to check deterministic rendering. A missing evidence file, pending rights or unresolved factual label blocks that dependent shot.
5. Preserve originals, record modifications and actual uses in the register, and include matching credits in delivery. Do not label a copied sample page as an implemented sourcing pipeline.
