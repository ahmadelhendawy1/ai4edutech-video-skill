# Story mode

Use story mode when the teacher (or any user) wants a **story** instead of a straight explainer: an animated story, a moral tale, a character adventure that teaches a lesson, a series of story episodes, or a story they already wrote and want turned into a video.

The writing rules come from [story/storyteller.md](story/storyteller.md) (cinematic storyteller: فصحى narration, natural dialogue, scene-driven, earned suspense, faithful to the user's plot). Read it, plus [story/style-dna.md](story/style-dna.md), before writing. This page says how to fit those rules into a video.

## When to switch it on

- The user says story / قصة / حكاية / حدوتة / episode / حلقة / adventure / "make it a story", or sends a story, synopsis or chapter.
- In the opening interview, if the subject could go either way, ask once: "Do you want an explainer, or a short story that teaches the lesson?" / «تحب الفيديو شرح مباشر، ولا قصة قصيرة بتعلّم الدرس؟»

Save `mode: story` in `project-state.json`. Everything else in the workflow (look, ratio, voice handoff, render once on the real audio, checks) stays the same.

## Step 1: brainstorm before writing

Unless the user already gave the plot, offer **three short story ideas** in one message, each with:

- a title and a one-line hook (place + ordinary moment + the change that starts the story),
- the lead and helpers, using **library characters** for library looks (Gedo, Mona, Omar, Malak, Karim, Salma, Nour, Yassin, Teta, Zaki, Kitto, Hoody), or any characters for code-drawn and Flow looks,
- the problem, the turning point, and how it ends,
- for lessons: exactly where the story shows the learning goal,
- a suggested length and whether it fits one video or a series.

Make the three ideas genuinely different (for example a mystery, a funny mishap, a small adventure). Mark one as recommended. Let the user pick, mix or change; then write. If the user gave a plot, skip the ideas and keep **every beat they gave** in order (storyteller rule 2).

Egyptian Arabic for the brainstorm message: «عندي ٣ أفكار للقصة، اختار واحدة أو قولي نعدّل إيه:»

## Step 2: size the story to the video

Narration pace is about **2 words per second** (see SKILL.md). Plan the story to the target length; don't write a novel chapter for a one-minute video.

| Video length | Scenes | Spoken words (about) | Notes |
|---|---|---|---|
| 20-30 s reel | 2-3 | 40-60 | One moment, one turn, one clear line at the end |
| 1 min | 4-5 | 110-130 | Opening hook, problem, attempt, turn, ending |
| 2 min | 6-8 | 220-260 | Room for one twist and one quiet moment |
| 3-5 min | 8-12 | 350-600 | Full arc; consider a series instead for phones |
| Series | 3-6 parts | per part as above | One story bible; each part ends on an earned change, the last part resolves |

The storyteller's "12-16 scenes" is for written chapters; in video, scale it down with this table and keep each scene's goal, action, obstacle and turn.

## Step 3: write the story as a script

Write the full story in the storyteller format, with numbered scenes (`### 1. …`). Then mark it up for video:

- **Narrator lines** (فصحى) and **character lines** (each character's own dialect: Egyptian for modern Egyptian characters, فصحى where the storyteller rules say so). Label every spoken line with its speaker.
- Keep spoken lines short: one or two sentences each. Show what can be shown instead of narrating it.
- Each scene becomes 1-3 **shots** in `storyboard.json` (≤ 8 s each for Flow looks), with the scene number on every shot.
- For a series, keep `story-bible.md` ([template](story/story-bible.md)) in the project and update it after each part.

Show the user the finished story text before the voice handoff when it is longer than a reel, and accept edits; the story is the contract for the audio.

## Step 4: voices for a story

Stories have several speakers, so the voice handoff changes:

- **One narrator only** is the simplest: the narrator reads everything, including short quoted lines. Good for reels.
- **Narrator + characters:** give the teacher a separate, numbered script per speaker (`voice-script_narrator.txt`, `voice-script_malak.txt` …) and the order of lines in `voice-map.json`, as [voice-handoff.md](voice-handoff.md) describes for dialogue. Suggest voices that match each character's age and gender; the on-screen speaker must match the voice (hard rule 5).
- The teacher's own recording of all parts is welcome; ask for a short pause between lines.

## Step 5: build, render once, check

Continue with the normal workflow: build scenes while the teacher records, align to the real audio, render once. Extra checks for stories:

- Every story beat the user gave is on screen, in order.
- The speaker shown (lip-sync close-up or pose) is the one speaking.
- The ending lands: a continuing part ends on an earned change; a finished story resolves the conflict.
- Story text on screen (titles, names, signs) is added in code, Arabic right-to-left; no AI-drawn text.
