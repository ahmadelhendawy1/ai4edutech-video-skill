# Choosing the look (offer it before starting)

Offer the look in the **opening interview**, next to the lesson questions, so the teacher picks it before anything is written. Print the current menu with:

```bash
python scripts/library.py looks                     # the six groups with their example styles
python scripts/library.py styles --visuals none     # the 24 styles drawn fully in code
python scripts/library.py styles --visuals photos   # the 5 documentary styles built on real photos
python scripts/library.py styles --visuals library  # the 21 styles built around library characters/props
```

Every motion style in `index.json` carries `visuals`: `none`, `library` or `photos`. Use that field rather than guessing.

## Trending now (2026)

Suggest these first when the teacher has no preference, and mark them with a star in the menu (`python scripts/library.py styles --trending`):

| Trend | In the skill |
|---|---|
| Kinetic typography (moving text) leads educational reels | `motion-06`, no pictures |
| Animated infographics | `motion-16` data graphics, `motion-47` pictogram poster, no pictures |
| Handmade, tactile textures | `motion-26` crayon rubbings, `motion-44` two-ink risograph, no pictures |
| Pixar-like 3D characters | the 3D library look |
| 2D and 3D mixed | the hybrid look: 3D characters with code-drawn lines, labels and diagrams |

Trends change; this list was checked in December 2026. Re-check it when you have web access and the teacher asks what's popular.

## Finishes for any look

Two optional layers in `engine/finishes.js` sit on top of any look and need no pictures. Offer them in one line after the look is chosen.

| Finish | What it does | How |
|---|---|---|
| Liquid glass cards (كروت زجاجية) | Frosted, see-through cards for titles, labels and captions | `FIN.glassCard(g, x, y, w, h, {r, blur, tint})`, called before the card's text |
| Retro / VHS grain (لمسة ريترو) | Warm film grain, light scanlines, vignette and a faint tape band | `FIN.retro(g, t, W, H, {grain, scanlines, vignette, warmth, wobble})`, called last in `draw(t)` |

Keep the retro finish light on lessons (grain 0.3-0.5) so small Arabic text stays sharp. Both are deterministic, so frame-by-frame rendering stays exact.

## Short reels and series

Besides a full lesson video, offer a **short reel of 20-30 seconds** for phones (9:16): one idea, a hook in the first two seconds, captions on, and a question or recap at the end. A long lesson can become a **series** of short reels, one idea each, with the same look, cast and voice, numbered "1/4, 2/4…". Plan the series in one storyboard file with a `part` on each shot, hand off one voice script per part, and render each part as its own MP4 (`lesson_part1_v1.mp4`…).

## The six groups

| Group | What it is | Needs | Good for |
|---|---|---|---|
| **3D characters** (default) | The 12 library characters in 3D, with props, backgrounds, hands and step-by-step states | Library pictures | Most lessons, stories, younger pupils |
| **Other art styles** | Comic, watercolor and paper for all 12 characters; flat, clay and felt for Gedo, Mona, Omar and Malak only | Library pictures | A softer or storybook look; check the cast has the style first |
| **Drawn in code, no pictures** | 24 styles such as stickman, whiteboard, chalkboard, kinetic typography, infographics, maps, blueprint, pixel art, pictograms, flashcards | Nothing to download | Maths, grammar, vocabulary, processes, data, geography, quick explainers |
| **Documentary with real photos** | 5 styles: museum diorama, naturalist's notebook, news desk, specimen sheet, annotated photo essay | Verified real photos/documents | History, museums, science, space, nature, current topics |
| **Hybrid** | A library presenter explains real photos or code-drawn diagrams | Library + photos or code | Explaining authentic evidence to young pupils |
| **Copy a video's style** | The user shares a video they love; study it, write a style card, save it as a custom style and build in it ([copy-style.md](copy-style.md)) | Whatever the copied style needs | Matching a channel's or a creator's look |
| **3D cartoon with Flow / Veo** | Reference frames and prompts; the teacher generates silent clips in their own account | Library pictures + the teacher's Flow account | A cinematic cartoon; optional and manual |

## How to offer it

**Show the picture first.** The style chooser picture shows every look as a square with its name in Arabic and English:

- In the skill: `docs/style-chooser.jpg`
- Online: https://raw.githubusercontent.com/ahmadelhendawy1/ai4edutech-video-skill/main/docs/style-chooser.jpg
- On GitHub: https://github.com/ahmadelhendawy1/ai4edutech-video-skill/blob/main/docs/style-chooser.jpg

If you can send files or show images in the chat, send `docs/style-chooser.jpg` with the menu. Otherwise give the online link so the teacher can open it. Then list the choices in text as below; the teacher answers with a number or a style name.

Keep it to one short list with the default marked, and let the teacher answer in their own words. Suggest the one or two groups that fit the subject.

English:
"Which look would you like? 1) 3D characters (default) 2) another art style: comic, watercolor, paper 3) drawn in code with no pictures: stickman, whiteboard, chalkboard, moving text, infographics, maps 4) a documentary with real photos (museums, science, space) 5) a mix 6) a 3D cartoon you generate in Google Flow. Trending now: moving text, infographics and the 3D characters. Want a finish on top: glass cards or a retro grain? And is it a full lesson video, or a short 20-30 second reel (or a series of reels)?"

Egyptian Arabic:
"تحب الفيديو يبقى بأنهي شكل؟ ١) شخصيات 3D (الأساسي) ٢) ستايل رسم تاني: كوميك، ألوان مائية، ورق ٣) رسم بالكود من غير صور: ستيك مان، سبورة بيضاء، سبورة طباشير، كلام متحرك، إنفوجراف، خرايط ٤) وثائقي بصور حقيقية (متاحف، علوم، فضاء) ٥) مزيج ٦) كرتون 3D تعمله إنت على Google Flow. الرائج دلوقتي: الكلام المتحرك والإنفوجراف وشخصيات الـ3D. وتحب لمسة زيادة: كروت زجاجية ولا لمسة ريترو؟ والفيديو درس كامل، ولا ريل قصير ٢٠-٣٠ ثانية (أو سلسلة ريلز)؟"

A teacher who already said what they want ("stickman", "museum photos", "no characters") has answered: don't ask again. Save the choice as `look` (`3d`, `art:<style>`, `code:<motion-id>`, `photos:<motion-id>`, `hybrid`, `flow`) in `project-state.json`, and set `visual_source_mode` to match: `photos` and `hybrid` with real photos need `verified_sources_plus_library` (see [sources-and-assets.md](sources-and-assets.md)).

## Building each group

- **3D and other art styles:** the normal library route (`library.py sweep`, `pose`, `fetch`). For a missing style picture, use the 3D picture and the style recipe, as the hard rules say.
- **Kinetic typography (`motion-06`) has a ready page:** `engine/style_kinetic_9x16.html` with `scripts/kinetic_timing.py`; see [engine/README.md](../engine/README.md). Use it as is.
- **Drawn in code:** don't fetch library pictures. Draw everything in the engine page with SVG or canvas, following the style's `implementation`, `palette`, `font` and `entry`. Characters in these styles are drawn too (stick figures, silhouettes, pictograms), so cast rules about library poses and lip-sync mouths don't apply; the narrator's voice still follows the agreed voice. Text is still added in code, Arabic right-to-left. Maps (`motion-22`, `motion-48`) are drawn from public-domain map data, not from photos; register that data like any other source.
- **Documentary:** follow [sources-and-assets.md](sources-and-assets.md) end to end: find, verify, check reuse terms, register each photo in `source-register.json`, keep photos unchanged and add annotations in code, and credit them in `CREDITS.md` and an end card. If a needed photo can't be verified or reused, say so and agree an alternative (a code-drawn diagram or a clearly labelled reconstruction).
- **Hybrid:** combine the routes above; keep evidence shots and presenter shots clearly separate in the storyboard.
- **Flow / Veo:** [flow-veo.md](flow-veo.md).

Motion rules ([motion.md](motion.md)) apply to every group: code-drawn figures breathe, anticipate and settle too.
