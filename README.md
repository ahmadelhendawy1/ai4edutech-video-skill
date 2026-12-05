# AI4EduTech Video Skill v1.9

Teacher-first educational video production combining the AI4EduTech Asset Library with optional verified external evidence. Start with [SKILL.md](SKILL.md).

## Choose the look first (v1.5)

Before anything is written, the teacher picks one of six looks: 3D library characters (default), another art style (comic, watercolor, paper; flat, clay and felt for four characters), **a style drawn fully in code with no pictures** (24 styles: stickman, whiteboard, chalkboard, kinetic typography, infographics, maps, blueprint, pixel art…), **a documentary with real verified photos** (museums, science, space, nature), a hybrid, or an optional Google Flow / Veo cartoon. Print the menu with `python scripts/library.py looks`; filter styles with `python scripts/library.py styles --visuals none|library|photos`. See [reference/looks.md](reference/looks.md).

![Style chooser](docs/style-chooser.jpg)

**New in v1.9:** copy the editing style of any video you love: the skill studies it frame by frame, writes a style card, saves it as your own reusable style and makes your lesson in it (the style, never the content). See [reference/copy-style.md](reference/copy-style.md).

**New in v1.8:** story mode: when someone wants a story instead of an explainer, the skill brainstorms three ideas, writes the chosen one as a cinematic story (فصحى narration, natural dialogue), fits it to the video length and gives each speaker a voice script. See [reference/story-mode.md](reference/story-mode.md).

**New in v1.7:** the first ready-made style, kinetic typography: write the lines, time them to the recording with `scripts/kinetic_timing.py`, and render `engine/style_kinetic_9x16.html`.

**New in v1.6:** trending styles are starred, two finishes work on any look (liquid glass cards and a retro grain, in `engine/finishes.js`), and a lesson can be a short 20-30 s reel or a series of reels.

## Sourcing workflow (v1.4)

- Ten topic categories: history/archaeology, science, space, geography/environment, art/culture, literature/languages, mathematics, engineering/technology, business/economics and current events.
- Five source roles: facts, visuals, data, audio and production techniques. Accuracy, media availability and reuse permission are checked separately.
- Interview choices: library only / teacher materials + library / verified sources + materials + library; presenter-led / documentary / hybrid; selected narration voice. Ask only missing, relevant questions.
- Blend authentic evidence with library characters/props and code-drawn annotations; keep originals distinct from reconstructions. Register sources, link claims/shots, and deliver accurate credits.

See [teacher interview](reference/teacher-workflow.md), [source guide](reference/sources-and-assets.md), [storyboard fields](reference/storyboard.md), and [empty register](templates/source-register.json).

## Production

Interview and choose the look → extract/check lesson → choose format/sourcing/presentation/voice → verify claims and plan reusable media → script/storyboard → immediate manual voice handoff → build scenes while teacher records → align actual uploaded narration → render → inspect exported MP4 → deliver script, editable project, sources and credits. Documentary mode needs no presenter. Flow is optional: prepare inspected reference frames/prompts, then the teacher generates and downloads clips manually.

The library index, six Python scripts and two HTML engine examples are retained unchanged from v1.3. This is a workflow/documentation update, not a repair of legacy rendering/assembly defects, an automatic external-source downloader, or an automatic evidence renderer. The agent must acquire approved media and implement its composition in the copied scene page. Rendering/OCR/alignment depend on available host tools; third-party access is not guaranteed.

## Library route and setup

Library pictures/index: https://github.com/ahmadelhendawy1/ai4edutech-asset-library

Keep the library downloader's GitHub host/path restrictions. External evidence is a separate registered local input; never bypass those restrictions or silently substitute unrelated artwork.

```bash
pip install numpy pillow playwright faster-whisper
playwright install chromium
# Also provide ffmpeg on PATH.
python scripts/library.py info
python scripts/library.py search apple
```

Use an appropriate isolated environment for dependencies. Follow the host's installation instructions to use this skill; packaging this folder does not install it globally.

Made by Ahmad Elhendawy · [AI4EduTech.com](https://ai4edutech.com). Bundled code: MIT. The library's stated image license is CC BY 4.0; preserve required attribution. External media has its own item-specific terms; it is not relicensed by this package.
