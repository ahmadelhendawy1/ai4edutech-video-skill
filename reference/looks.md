# Choosing the look (offer it before starting)

Offer the look in the **opening interview**, next to the lesson questions, so the teacher picks it before anything is written. Print the current menu with:

```bash
python scripts/library.py looks                     # the six groups with their example styles
python scripts/library.py styles --visuals none     # the 24 styles drawn fully in code
python scripts/library.py styles --visuals photos   # the 5 documentary styles built on real photos
python scripts/library.py styles --visuals library  # the 21 styles built around library characters/props
```

Every motion style in `index.json` carries `visuals`: `none`, `library` or `photos`. Use that field rather than guessing.

## The six groups

| Group | What it is | Needs | Good for |
|---|---|---|---|
| **3D characters** (default) | The 12 library characters in 3D, with props, backgrounds, hands and step-by-step states | Library pictures | Most lessons, stories, younger pupils |
| **Other art styles** | Comic, watercolor and paper for all 12 characters; flat, clay and felt for Gedo, Mona, Omar and Malak only | Library pictures | A softer or storybook look; check the cast has the style first |
| **Drawn in code, no pictures** | 24 styles such as stickman, whiteboard, chalkboard, kinetic typography, infographics, maps, blueprint, pixel art, pictograms, flashcards | Nothing to download | Maths, grammar, vocabulary, processes, data, geography, quick explainers |
| **Documentary with real photos** | 5 styles: museum diorama, naturalist's notebook, news desk, specimen sheet, annotated photo essay | Verified real photos/documents | History, museums, science, space, nature, current topics |
| **Hybrid** | A library presenter explains real photos or code-drawn diagrams | Library + photos or code | Explaining authentic evidence to young pupils |
| **3D cartoon with Flow / Veo** | Reference frames and prompts; the teacher generates silent clips in their own account | Library pictures + the teacher's Flow account | A cinematic cartoon; optional and manual |

## How to offer it

**Show the picture first.** The style chooser picture shows every look as a square with its name in Arabic and English:

- In the skill: `docs/style-chooser.jpg`
- Online: https://raw.githubusercontent.com/ahmadelhendawy1/ai4edutech-video-skill/main/docs/style-chooser.jpg
- On GitHub: https://github.com/ahmadelhendawy1/ai4edutech-video-skill/blob/main/docs/style-chooser.jpg

If you can send files or show images in the chat, send `docs/style-chooser.jpg` with the menu. Otherwise give the online link so the teacher can open it. Then list the choices in text as below; the teacher answers with a number or a style name.

Keep it to one short list with the default marked, and let the teacher answer in their own words. Suggest the one or two groups that fit the subject.

English:
"Which look would you like? 1) 3D characters (default) 2) another art style: comic, watercolor, paper 3) drawn in code with no pictures: stickman, whiteboard, chalkboard, moving text, infographics, maps 4) a documentary with real photos (museums, science, space) 5) a mix 6) a 3D cartoon you generate in Google Flow."

Egyptian Arabic:
"تحب الفيديو يبقى بأنهي شكل؟ ١) شخصيات 3D (الأساسي) ٢) ستايل رسم تاني: كوميك، ألوان مائية، ورق ٣) رسم بالكود من غير صور: ستيك مان، سبورة بيضاء، سبورة طباشير، كلام متحرك، إنفوجراف، خرايط ٤) وثائقي بصور حقيقية (متاحف، علوم، فضاء) ٥) مزيج ٦) كرتون 3D تعمله إنت على Google Flow."

A teacher who already said what they want ("stickman", "museum photos", "no characters") has answered: don't ask again. Save the choice as `look` (`3d`, `art:<style>`, `code:<motion-id>`, `photos:<motion-id>`, `hybrid`, `flow`) in `project-state.json`, and set `visual_source_mode` to match: `photos` and `hybrid` with real photos need `verified_sources_plus_library` (see [sources-and-assets.md](sources-and-assets.md)).

## Building each group

- **3D and other art styles:** the normal library route (`library.py sweep`, `pose`, `fetch`). For a missing style picture, use the 3D picture and the style recipe, as the hard rules say.
- **Drawn in code:** don't fetch library pictures. Draw everything in the engine page with SVG or canvas, following the style's `implementation`, `palette`, `font` and `entry`. Characters in these styles are drawn too (stick figures, silhouettes, pictograms), so cast rules about library poses and lip-sync mouths don't apply; the narrator's voice still follows the agreed voice. Text is still added in code, Arabic right-to-left. Maps (`motion-22`, `motion-48`) are drawn from public-domain map data, not from photos; register that data like any other source.
- **Documentary:** follow [sources-and-assets.md](sources-and-assets.md) end to end: find, verify, check reuse terms, register each photo in `source-register.json`, keep photos unchanged and add annotations in code, and credit them in `CREDITS.md` and an end card. If a needed photo can't be verified or reused, say so and agree an alternative (a code-drawn diagram or a clearly labelled reconstruction).
- **Hybrid:** combine the routes above; keep evidence shots and presenter shots clearly separate in the storyboard.
- **Flow / Veo:** [flow-veo.md](flow-veo.md).

Motion rules ([motion.md](motion.md)) apply to every group: code-drawn figures breathe, anticipate and settle too.
