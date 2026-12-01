---
name: ai4edutech-video-skill
description: Turn a lesson into a finished educational video using the AI4EduTech Asset Library (GitHub, mirrored on Hugging Face), either as code-based 2.5D motion graphics or as a 3D cartoon made with Google Flow / Veo. Use for lesson videos, explainer reels, animated stories for Arab and Egyptian classrooms.
---

# AI4EduTech Video Skill

**Made by Ahmad Elhendawy · [AI4EduTech.com](https://ai4edutech.com)**

You **assemble** videos from a ready library; you don't invent pictures. Everything heavy (character descriptions, poses, styles, scenes, camera moves) is already in the library index.

- **Library (pictures + index), main copy:** https://github.com/ahmadelhendawy1/ai4edutech-asset-library
- **Index:** `https://raw.githubusercontent.com/ahmadelhendawy1/ai4edutech-asset-library/main/index.json`
- **Mirror:** https://huggingface.co/datasets/Ahmadelhendawy/ai4edutech-asset-library (same files, same paths)

`scripts/library.py` downloads from GitHub first, because Claude's default network settings allow GitHub but not Hugging Face. It falls back to Hugging Face on its own. Only the pictures a video needs are downloaded; never clone the whole library (about 1.4 GB).
- **This skill:** https://github.com/ahmadelhendawy1/ai4edutech-video-skill

## Setup (once)

The scripts, engine pages and references live in the GitHub repo. If `scripts/` is not next to this file, get them first:

```bash
git clone https://github.com/ahmadelhendawy1/ai4edutech-video-skill
# or download https://github.com/ahmadelhendawy1/ai4edutech-video-skill/archive/refs/heads/main.zip
pip install numpy pillow playwright && playwright install chromium   # plus ffmpeg
```

## Library status (v1.0, December 2026)

| What | Count |
|---|---|
| Characters | 12, all in **3d**; all 12 also in **comic**, **watercolor** and **paper**; only Gedo, Mona, Omar and Malak in **flat**, **clay** and **felt** |
| Character pose pictures | 676 (each with an original and a preview) |
| Objects | 636 in 20 categories, English and Arabic names |
| Backgrounds | 66 across 7 styles |
| Flags | 249 countries, flat and waving |
| Motion helpers | 15 hands, 43 step-by-step states, 20 lip-sync mouths |

Missing style pictures are made **on demand**: take the 3d picture of the same character and pose as reference, apply the style recipe from `index.json`, cut it out, and save it back with the naming pattern. Don't batch-generate whole styles.

## The six layers

Each layer reads and writes plain files, so different agents can do different layers.

| # | Layer | Input → output | Tools |
|---|---|---|---|
| 1 | **Lesson** | teacher's lesson → `script.md` (goal, lines, language, ratio, length) | interview (one compact round) |
| 2 | **Storyboard** | script → `storyboard.json` (the single source of truth) | `scripts/library.py search`, [reference/storyboard.md](reference/storyboard.md) |
| 3 | **Voice** | storyboard narration → voice files + real shot lengths | ElevenLabs (or the teacher's recording) |
| 4A | **Render: motion graphics** | storyboard + library cut-outs → frames | `library.py fetch`, `engine/`, `scripts/render.py` |
| 4A+ | *(optional)* **Render with HyperFrames** | same inputs, HeyGen's HTML-to-video framework | [reference/hyperframes.md](reference/hyperframes.md) |
| 4B | **Render: Flow / Veo** | storyboard + library originals → one clip per shot | `scripts/flow_prompts.py`, a browser agent on Google Flow |
| 5 | **Assemble** | frames or clips + voice + music → MP4 | `scripts/sound.py`, `scripts/assemble.py` |
| 6 | **Check** | MP4 → pass, or a list of shots to redo | frame checks ([reference/checks.md](reference/checks.md)) |

## Workflow

1. **Ask once** for what's missing: lesson text, language (Egyptian Arabic or English), ratio (9:16 or 16:9), length, look (`3d` by default, or another style), output (motion graphics, Flow movie or both).
2. **Script:** short lines, one idea per line. Arabic audience copy is Egyptian colloquial, never Modern Standard Arabic.
3. **Storyboard:** split into shots of 4–8 seconds. Pick characters, poses, setting, camera, objects and on-screen text from the index (`library.py search <words>`, English or Arabic). Mark cue words: "when the narrator says *apple*, the apple drops".
4. **Voice first.** Generate the narration, then set each shot's `duration` from the real audio. Use word timings (or silence gaps) to set the cue times. **Narration is the clock.**
5. **Render:**
   - **4A motion graphics:** `python scripts/library.py fetch --storyboard storyboard.json --out a/`, then write the page from the engine (see [engine/README.md](engine/README.md)). Check stills with `render.py --shots`, then render all frames.
   - **4B Flow / Veo:** `python scripts/flow_prompts.py storyboard.json --out flow/`. For each shot, add the listed ingredient pictures (the `original` versions), paste the prompt, generate **without speech**, and save as `clips/NN_<shot>.mp4`. See [reference/flow-veo.md](reference/flow-veo.md).
6. **Assemble:**
   - Make the music and effects: `python scripts/sound.py events.json <seconds> music.wav`.
   - Mix: `python scripts/assemble.py mix --music music.wav --voice narration.mp3 --out mix.wav` (or `--lines lines.json` for separate voice files).
   - Build the video: `assemble.py frames` (4A) or `assemble.py clips` (4B).
7. **Check** before delivering ([reference/checks.md](reference/checks.md)). Report honestly what wasn't checked.

## Hard rules

1. **No AI-drawn text.** Image and video models never write words, letters or numbers. All text is added in code or in the editor, Arabic right-to-left.
2. **Library first.** Use library pictures. If a style is missing for a character, make it from the 3D picture with that style's recipe in `index.json`, then save it back using the naming pattern.
3. **Consistency:**
   - Every Flow shot starts from library pictures (ingredients or start frame).
   - Every prompt includes the character's fixed description from the index.
   - Shots stay ≤ 8 s.
4. **Our own voice.** Flow / Veo clips are generated silent. Narration is added afterwards, so the voice and Egyptian accent stay the same in every shot.
5. **Motion that feels real (4A):** follow [reference/motion.md](reference/motion.md):
   - Characters: breathing, weight shift, blinks, head turns, anticipation and settle on every pose change.
   - Scene: soft contact shadows, camera push-ins and drifts, depth blur.
6. **No brand logo** in lesson videos unless the person asks for one.
7. **Never overwrite** a delivered file: write `_v2`, `_v3`. Always tell the person where the files are.
8. **Respect the library's download limits:** download only what the storyboard needs, keep the cache, and if you use the Hugging Face mirror, set `HF_TOKEN` to a free Hugging Face token.

## Files

```
scripts/library.py       index: info, search (EN/AR), pose (style -> character -> pose, 3d fallback), fetch with cache
scripts/flow_prompts.py  storyboard -> Flow/Veo prompts + ingredient links per shot (flow_shots.md / .json)
scripts/render.py        headless-Chrome frame renderer for engine pages (stills with --shots)
scripts/sound.py         synthesised music bed + sound effects from an events list
scripts/assemble.py      mix (voice over ducked music), frames -> MP4, Flow clips -> MP4
engine/                  two working engine pages (16:9 lesson with lip-sync, 9:16 reel with mesh rig) + README
reference/               storyboard format, Flow/Veo guide, motion rules, checks, index format, HyperFrames option
examples/                storyboard_prepositions.json (a 41 s 9:16 reel)
```

Requirements: Python 3.10+, `numpy`, `pillow`, `playwright` (`playwright install chromium`), `ffmpeg`.

---

*AI4EduTech Video Skill · made by Ahmad Elhendawy · AI4EduTech.com*
