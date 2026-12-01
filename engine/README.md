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
