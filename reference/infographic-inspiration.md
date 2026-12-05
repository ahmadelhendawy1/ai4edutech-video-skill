# Infographic inspiration: the Nano Banana prompt book

The **Super Designer / Nano Banana prompt book** (AI4EduTech, 344 bilingual prompts in 34 categories: glass boards, Pixar glass mind maps, timelines, flow maps, posters, match worksheets, "lesson as a metaphor", Nexus 2026, Morphic Glass Plus…) is a catalogue of proven infographic **looks and layouts** for lessons. Use it when the user wants a "cool infographic" video, a summary card, a mind map, a timeline or a poster-like scene.

It was written for an image generator, so **don't paste a prompt and put the picture in the video as it is**: generated pictures carry AI-drawn text (often wrong, never right-to-left Arabic you control) and can't animate piece by piece. Use it in one of three ways:

| Way | What you take from the prompt | What you make | Best for |
|---|---|---|---|
| **1. Rebuild in code (default)** | canvas, style, layout, background, palette, how many nodes/cards | the same infographic drawn on canvas with real Arabic text, each piece animating in on the voice | mind maps, flow maps, timelines, glass boards, comparisons, summary cards |
| **2. Plate + code** | style and background | a **text-free** background plate from Nano Banana (add: *"No text, no letters, no labels, empty glass cards"*), then cards, labels, arrows and numbers drawn in code on top | Pixar classroom / museum / adventure scenes, "lesson as a metaphor" |
| **3. Story frame** | the metaphor ("lesson as a museum", "as a journey", "as a recipe") | the structure of the script or story: sections become scenes | story mode, series, hooks |

## Steps

1. **Unlock the book.** It ships locked (`library/nano-banana/nanabana_prompts.enc`). Ask the user once for the book password (buyers get it from AI4EduTech) and pass it with `--password` or `NANO_BANANA_PASSWORD`; never write it into a file, a commit or the video. `check` confirms it. No password, or a wrong one: say so in one line and carry on with the built-in looks in [looks.md](looks.md).
2. **Find candidates** for the lesson (subject, topic, shape):
   ```bash
   python scripts/infographic_ideas.py check --password "<pw>"
   python scripts/infographic_ideas.py find "<topic words>" --password "<pw>" [--subject sciences] [--tag "Morphic Glass"] [--shape 9:16]
   python scripts/infographic_ideas.py show "<id>" --password "<pw>" [--ar]
   ```
   Offer the user two or three (title + one line each) only if the look isn't decided yet; otherwise pick the best and say which.
3. **Turn the prompt into a scene plan.** Keep: layout (centre orb + 8 capsules; vertical steps; left-to-right timeline), surfaces (glass cards, chalk board, neon), palette, background, the character's place (small Pixar teacher in the corner = a cast character from the library). Drop: resolution words ("8K", "Ultra-HD"), "Nano Banana PRO", and any text the picture would carry.
4. **Map it to this skill's parts:**
   - **Glass / Morphic Glass / Nexus** → `engine/finishes.js` `FIN.glassCard` for cards and capsules, a soft gradient or library background behind.
   - **Board & blackboard designs** → chalk/whiteboard look, handwriting reveal on the voice.
   - **Pixar mind maps** → centre node pops first, branches draw out one per spoken idea, labels 1–2 words.
   - **Timelines / flow maps / processes** → nodes appear in order on the voice, a progress line grows between them.
   - **Posters / stickers / certificates** → end card or thumbnail (rendered still, text in code).
   - **Pixar teacher or students** → library cast (`library.py looks`) in the matching style, never a new AI face per scene.
   - **Retro / neon / watercolour** → `FIN.retro` and the matching look from [looks.md](looks.md).
5. **Animate it on the voice:** one piece per spoken idea, entrance 0.3–0.5 s, hold the full infographic 2–3 s at the end so it can be read (or screenshot).
6. **Checks** as usual ([checks.md](checks.md)): Arabic right to left, no AI text, no logo, nothing clipped, readable on a phone.

## Prompts with placeholders

Many prompts carry `{{LESSON_TOPIC}}`, `{{SUBJECT}}`, `{{GRADE_LEVEL}}`. Fill them from the teacher interview when you make a plate (way 2) or a thumbnail. "Topic exists = auto-filled branches; no topic = blank nodes" prompts are good for plates: ask for the blank version.

## Where the book lives

Locked with AES-256 in `library/nano-banana/nanabana_prompts.enc` (in this skill and on GitHub). `scripts/infographic_ideas.py` unlocks it in memory with the password (Python `cryptography`, or the `openssl` command); the open book is never saved. If the teacher wants a still infographic rather than a video, the separate **Nano Banana infographic skill** interviews them and writes the finished image prompt.
