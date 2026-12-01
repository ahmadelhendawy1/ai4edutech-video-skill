# Optional renderer: HyperFrames (HeyGen)

The built-in renderer (`scripts/render.py`) is the default and needs nothing else. If the agent or person already uses **HyperFrames**, HeyGen's open-source HTML-to-video framework (Apache 2.0), layer 4A can render with it instead. The library and the storyboard stay exactly the same.

- Project: https://github.com/heygen-com/hyperframes
- Docs: https://hyperframes.heygen.com
- Agent skill: `npx skills add heygen-com/hyperframes`

## When to use it

| Use the built-in renderer | Use HyperFrames |
|---|---|
| Lesson videos with our mesh-rigged characters, lip-sync close-ups and Arabic text on canvas | The agent already knows HyperFrames, or you want its ready-made catalog blocks (titles, overlays, layouts) and GSAP timelines |
| Fully offline, Python + Chrome only | Node.js is available and HyperFrames is installed |

## How to use the library with it

1. Fetch the pictures as usual: `python scripts/library.py fetch --storyboard storyboard.json --out assets/`.
2. Create a HyperFrames project (`npx hyperframes init my-video`) and copy `assets/` into it.
3. Build one composition per storyboard shot, using the shot's `duration`, `characters` (the cut-out PNGs), `setting` (the background) and `text`. Put the cue animations at the storyboard's `cues[].at` times.
4. Follow the rules in [motion.md](motion.md):
   - breathing and weight shift on characters;
   - a squash and settle on every pose switch;
   - camera push-ins;
   - text drawn by code only (Arabic right-to-left with the Cairo font).
5. Preview with `npx hyperframes preview`, then render with the HyperFrames CLI (see its docs for the current render command and options).
6. Mix the voice and music with `scripts/assemble.py mix`, and put the mix on the rendered video with ffmpeg.

## Not recommended as the core: Remotion

Remotion (React) also works, but its licence is free only for individuals and companies of up to 3 people. Larger teams, or products that render videos for their users, need a paid licence. Keep it out of the default path.
